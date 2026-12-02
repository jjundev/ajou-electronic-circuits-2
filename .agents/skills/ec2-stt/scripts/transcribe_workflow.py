#!/usr/bin/env python3
"""
run_workflow entry script for high-speed parallel EC2 STT transcription.

Uses an asyncio.Semaphore worker pool over `parallel()` with per-chunk exception
isolation so a single safety-filter block never cancels sibling chunks. Any
failed or empty chunks are automatically resplit into 3 subchunks via
`prepare_segments.py --resplit` and transcribed in a second pass.
"""

import asyncio
import json
import os
import subprocess
import sys


DONE_SCHEMA = {"type": "string"}


def build_prompt(
    mp4_path: str,
    md_path: str,
    prompt_guide: str,
    timestamps: bool = False,
    speakers: str = "",
) -> str:
    """Build the Direct-to-Disk verbatim STT prompt for one chunk."""
    extra_rules = []
    if timestamps:
        extra_rules.append(
            "- Include timestamps as `MM:SS` on its own line before each spoken block (`MM:SS\\n발화내용`)."
        )
    if speakers:
        extra_rules.append(
            f"- Diarization enabled ({speakers}): prefix every speaker change with `**라벨:** 발화내용`."
        )
    extra_block = ("\n" + "\n".join(extra_rules)) if extra_rules else ""

    return f"""You are a verbatim STT transcription agent for Electronic Circuits 2 (전자회로2, Prof. Ikjin Kwon).
Target video: {mp4_path}
Output file: {md_path}

{prompt_guide}

Instructions:
1. Call `read_file` on target video.
2. Immediately call `write_file` to save ALL spoken Korean words verbatim into the output file (Overwrite=True). Group 2~4 sentences per paragraph.{extra_block}
3. Call `finish` with "Done".
4. Strict Guardrails:
   - Output the transcript ONLY to disk via `write_file`; pass ONLY "Done" to `finish`.
   - Do NOT output transcript text in your chat response or `finish`.
   - Do NOT draft or analyze transcripts in thinking tokens.
   - Do NOT run ffmpeg, ffprobe, audio slicing, or search external tools."""


def is_nonempty_file(path: str) -> bool:
    return os.path.isfile(path) and os.path.getsize(path) > 0


async def transcribe_one(
    sem: asyncio.Semaphore,
    mp4_path: str,
    md_path: str,
    label: str,
    prompt_guide: str,
    model: str,
    timestamps: bool,
    speakers: str,
) -> dict:
    """Run a single chunk agent under semaphore with exception isolation."""
    prompt = build_prompt(mp4_path, md_path, prompt_guide, timestamps, speakers)
    async with sem:
        try:
            await agent(
                prompt=prompt,
                schema=DONE_SCHEMA,
                role=f"STT {label}",
                type_name="self",
                model=model,
            )
            if not is_nonempty_file(md_path):
                return {"label": label, "ok": False, "error": "empty or missing output"}
            return {"label": label, "ok": True, "md_path": md_path}
        except Exception as exc:
            return {"label": label, "ok": False, "error": str(exc)}


async def main() -> dict:
    manifest_path = args["manifest_path"]
    context_path = args["context_path"]
    model = args.get("model", "inherit")
    concurrency = int(args.get("concurrency", 12))
    timestamps = bool(args.get("timestamps", False))
    speakers = args.get("speakers", "")
    repo = args.get("repo") or (WORKSPACES[0] if WORKSPACES else os.getcwd())

    with open(manifest_path, "r", encoding="utf-8-sig") as f:
        manifest = json.load(f)
    with open(context_path, "r", encoding="utf-8-sig") as f:
        context = json.load(f)

    prompt_guide = context["prompt_guide"]
    segments = manifest["segments"]
    sem = asyncio.Semaphore(concurrency)

    def chunk_md_path(seg: dict) -> str:
        return seg["mp3_path"].rsplit(".", 1)[0] + ".md"

    phase(f"Primary transcription ({len(segments)} chunks, concurrency={concurrency}, model={model})")
    primary_results = await parallel(
        segments,
        lambda seg: transcribe_one(
            sem=sem,
            mp4_path=seg["mp4_path"],
            md_path=chunk_md_path(seg),
            label=f"part{int(seg['part_num']):02d}",
            prompt_guide=prompt_guide,
            model=model,
            timestamps=timestamps,
            speakers=speakers,
        ),
    )

    failed_segs = [
        seg for seg, res in zip(segments, primary_results) if not res.get("ok")
    ]
    log(f"Primary pass complete: {len(segments) - len(failed_segs)}/{len(segments)} succeeded.")

    recovered_count = 0
    still_failed: list[dict] = []

    if failed_segs:
        phase(f"Resplit recovery ({len(failed_segs)} failed chunk(s))")
        prepare_script = os.path.join(
            repo, ".agents", "skills", "ec2-stt", "scripts", "prepare_segments.py"
        )
        sub_tasks: list[dict] = []

        for seg in failed_segs:
            log(f"Resplitting part{int(seg['part_num']):02d}: {seg['mp3_path']}")
            proc = subprocess.run(
                [sys.executable, prepare_script, "--resplit", seg["mp3_path"], "--parts", "3", "--json"],
                capture_output=True,
                text=True,
                check=True,
            )
            resplit_data = json.loads(proc.stdout)
            for sub in resplit_data["segments"]:
                sub_tasks.append({
                    "parent_part": seg["part_num"],
                    "sub_index": sub["sub_index"],
                    "mp4_path": sub["mp4_path"],
                    "md_path": sub["md_path"],
                })

        sub_results = await parallel(
            sub_tasks,
            lambda sub: transcribe_one(
                sem=sem,
                mp4_path=sub["mp4_path"],
                md_path=sub["md_path"],
                label=f"part{int(sub['parent_part']):02d}_{sub['sub_index']}",
                prompt_guide=prompt_guide,
                model=model,
                timestamps=timestamps,
                speakers=speakers,
            ),
        )

        failed_parents = set()
        for sub, res in zip(sub_tasks, sub_results):
            if not res.get("ok"):
                failed_parents.add(sub["parent_part"])
                still_failed.append({"label": res["label"], "error": res.get("error")})
        recovered_count = len(failed_segs) - len(failed_parents)
        log(f"Recovery pass complete: {recovered_count}/{len(failed_segs)} chunk(s) recovered.")

    summary = {
        "total_segments": len(segments),
        "primary_succeeded": len(segments) - len(failed_segs),
        "resplit_attempted": len(failed_segs),
        "resplit_recovered": recovered_count,
        "failed": still_failed,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return summary


await main()
