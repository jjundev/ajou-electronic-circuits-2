#!/usr/bin/env python3
"""전자회로2 기말고사 실전 대비 모의고사 (v1) 16:9 와이드스크린 문제지 PDF 렌더러.

저장소 공식 워크북 템플릿(workbook/templates/problem.html)과
video-16x9.css 규격을 100% 사용하여 문제지 PDF만 빌드합니다(해설지 PDF 미생성).
"""

import base64
import json
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "workbook"))

import yaml
from mdsub import to_html
from render import inject, load_template, render_pdf

BASE = Path(__file__).resolve().parent
ASSETS = BASE / ".assets"
MD_DIR = ASSETS / "md"
FIG_DIR = ASSETS / "figures"
PDF_PATH = BASE / "기말고사대비_v1-문제.pdf"


def parse_sections(text: str) -> dict[str, str]:
    """Split markdown body by top-level ## headings."""
    sections: dict[str, str] = {}
    current_title = ""
    current_lines: list[str] = []

    for line in text.splitlines():
        if line.startswith("## "):
            if current_title:
                sections[current_title] = "\n".join(current_lines).strip()
            current_title = line[3:].strip()
            current_lines = []
        elif current_title:
            current_lines.append(line)

    if current_title:
        sections[current_title] = "\n".join(current_lines).strip()
    return sections


def load_svg_figure(fig_name: str, total_figs: int = 1) -> dict:
    svg_path = FIG_DIR / fig_name
    if not svg_path.is_file():
        raise FileNotFoundError(f"회로 SVG 없음: {svg_path}")
    raw = svg_path.read_text(encoding="utf-8")
    root = ET.fromstring(raw)
    vb = root.attrib.get("viewBox", "0 0 560 320").split()
    w = float(vb[2])
    h = float(vb[3])

    b64 = base64.b64encode(svg_path.read_bytes()).decode("ascii")
    src = f"data:image/svg+xml;base64,{b64}"

    # Match 중간고사대비/v1/build_exam_pdf.py sizing for video-16x9 .fig-band
    base_w_mm = 90.0 if total_figs > 1 else 115.0
    h_mm = round(base_w_mm * (h / w), 1)

    return {
        "src": src,
        "w_mm": base_w_mm,
        "h_mm": h_mm,
    }


def build_exam_data() -> dict:
    selection = json.loads((ASSETS / "selection.json").read_text(encoding="utf-8"))
    display_titles = json.loads((ASSETS / "display-titles.json").read_text(encoding="utf-8"))

    meta = {
        "mode": "problems",
        "title": selection["exam_title"],
        "chapter": 0,
        "total": len(selection["problems"]),
        "layout": "video-16x9",
    }

    problems = []
    for item in selection["problems"]:
        num = item["number"]
        md_file = MD_DIR / f"Q{num}.md"
        raw_text = md_file.read_text(encoding="utf-8")
        parts = raw_text.split("---")
        fm = yaml.safe_load(parts[1])
        body = "---".join(parts[2:])

        sections = parse_sections(body)
        orig_text = sections.get("원문", "")
        cond_text = sections.get("조건", "")
        ask_text = sections.get("구할 것", "")

        q_id = fm["id"]
        title = display_titles.get(q_id, item["title"])
        fig_names = item.get("figures", [])
        figs = [load_svg_figure(fn, len(fig_names)) for fn in fig_names]

        score = item["score"]
        chapter = item["chapter"]
        prob_entry = {
            "id": q_id,
            "kind": "기출",
            "number": str(num),
            "title": title,
            "section": f"기말 모의 v1 · {chapter} · {score}점 · Closed book, 풀이과정 필수",
            "book_page": None,
            "difficulty": 0,
            "sol": False,
            "original_lang": "ko",
            "html": {
                "original": to_html(orig_text),
                "conditions": to_html(cond_text),
                "ask": to_html(ask_text),
            },
            "figures": figs,
        }
        problems.append(prob_entry)

    return {"meta": meta, "problems": problems}


def main() -> int:
    data = build_exam_data()
    template = load_template("problems", layout="video-16x9")
    html_content = inject(template, data)

    with tempfile.TemporaryDirectory(prefix=".final-v1-pdf-", dir=BASE) as tmpdir:
        html_path = Path(tmpdir) / "기말고사대비_v1-문제.html"
        html_path.write_text(html_content, encoding="utf-8", newline="\n")
        print(f"Rendering {PDF_PATH.name} (video-16x9, {len(data['problems'])} problems)...")
        overflow = render_pdf(html_path, PDF_PATH)

    if overflow:
        print(f"ERROR: Overflow detected on pages: {overflow}", file=sys.stderr)
        return 1

    print(f"SUCCESS: {PDF_PATH} rendered with zero overflow.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
