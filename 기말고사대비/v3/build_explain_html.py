#!/usr/bin/env python3
"""전자회로2 기말고사 실전 대비 모의고사 (v3) 최신 v2 문제해설 HTML 빌더.

저장소 공식 ec2-problem-explain v2 템플릿(note-template.html + circuit-figure.css)을
재사용하여 .assets/md/Q1~Q6.md, .assets/figures/*.svg, .assets/fragments/p1~p6.html을
단독 열람 가능한 문제해설_기말고사대비_v3.html로 조립합니다.
"""

import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "workbook"))

from mdsub import to_html

BASE = Path(__file__).resolve().parent
ASSETS = BASE / ".assets"
MD_DIR = ASSETS / "md"
FIG_DIR = ASSETS / "figures"
FRAG_DIR = ASSETS / "fragments"
OUT_HTML = BASE / "문제해설_기말고사대비_v3.html"
PDF_NAME = "기말고사대비_v3-문제.pdf"

TEMPLATE_PATH = ROOT / ".claude" / "skills" / "ec2-problem-explain" / "assets" / "note-template.html"
CIRCUIT_CSS_PATH = ROOT / ".claude" / "skills" / "ec2-review-pack" / "assets" / "circuit-figure.css"


def parse_sections(text: str) -> dict[str, str]:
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


def scope_svg_ids(markup: str, prefix: str) -> str:
    """Prefix SVG element IDs inside a fragment to guarantee document-wide uniqueness."""
    ids = re.findall(r'\bid="([^"]+)"', markup)
    if not ids:
        return markup
    seen = set()
    unique_ids = []
    for i in ids:
        if i in seen:
            raise ValueError(f"{prefix}: 중복 ID 발견: {i}")
        seen.add(i)
        unique_ids.append(i)
    result = markup
    for old_id in unique_ids:
        new_id = f"{prefix}-{old_id}"
        result = result.replace(f'id="{old_id}"', f'id="{new_id}"')
        result = result.replace(f'href="#{old_id}"', f'href="#{new_id}"')
        result = result.replace(f'url(#{old_id})', f'url(#{new_id})')
    return result


def validate_fragment(frag_id: str, markup: str) -> None:
    """Structural, XML, and SVG stroke/fill safety validation for each v2 explanation fragment."""
    if 'data-explanation="solve"' not in markup:
        raise ValueError(f"{frag_id}: data-explanation='solve' 구역 누락")
    if '<div class="sum" hidden>' not in markup and '<div class="sum" hidden="">' not in markup:
        raise ValueError(f"{frag_id}: <div class='sum' hidden> 누락")
    if 'data-answer-final' not in markup:
        raise ValueError(f"{frag_id}: data-answer-final 누락")
    for idx, svg in enumerate(re.findall(r"<svg\b.*?</svg>", markup, re.S), 1):
        try:
            root = ET.fromstring(svg)
        except ET.ParseError as exc:
            raise ValueError(f"{frag_id} SVG #{idx} XML 오류: {exc}") from exc
        if re.search(r'\bstyle\s*=', svg):
            raise ValueError(f"{frag_id} SVG #{idx}: 인라인 style 속성 금지")
        if re.search(r'#[0-9a-fA-F]{3,6}\b', svg):
            raise ValueError(f"{frag_id} SVG #{idx}: 하드코딩 hex 색 금지")
        # Guard against solid black unintended fill on open multi-segment stroke paths
        for el in root.iter():
            tag = el.tag.split("}")[-1]
            if tag == "path":
                cls = el.attrib.get("class", "")
                d = el.attrib.get("d", "")
                fill = el.attrib.get("fill")
                is_closed = "Z" in d or "z" in d
                if (not is_closed) and fill is None and any(
                    k in cls for k in ("mark-ml", "axis", "plot", "guide", "curve", "bode")
                ):
                    raise ValueError(
                        f"{frag_id} SVG #{idx}: 열린 <path class='{cls}'>에 fill='none' 명시 필요"
                    )


def build_problem_pane(prob_id: str, md_path: Path, fig_names: list[str], source_basis: str) -> str:
    raw = md_path.read_text(encoding="utf-8")
    parts = raw.split("---")
    body = "---".join(parts[2:])
    sections = parse_sections(body)

    cond_html = to_html(sections.get("조건", ""))
    ask_html = to_html(sections.get("구할 것", ""))
    orig_html = to_html(sections.get("원문", ""))

    figs_html = []
    for fn in fig_names:
        rel = f".assets/figures/{quote(fn)}"
        label = Path(fn).stem
        figs_html.append(
            f'<figure class="figure"><img src="{rel}" alt="{html.escape(label)} 회로도"></figure>'
        )

    source_note = f'<p class="exam-origin"><strong>출제 근거:</strong> {html.escape(source_basis)}</p>'
    reading = (
        f'<div class="layer formal" data-source-problem="{prob_id}">'
        f"<h4>주어진 조건</h4>"
        f'<div data-source-field="conditions">{cond_html}</div>'
        f"<h4>구할 것</h4>"
        f'<div data-source-field="ask">{ask_html}</div>'
        f"{''.join(figs_html)}"
        f"{source_note}"
        f"</div>"
    )
    original = (
        f'<details class="original" data-original-problem="{prob_id}">'
        f"<summary>원문 보기</summary>"
        f"{orig_html}"
        f"</details>"
    )
    return f'<div class="problem-pane" data-problem-for="{prob_id}">{reading}{original}</div>'


def main() -> int:
    selection = json.loads((ASSETS / "selection.json").read_text(encoding="utf-8"))
    display_titles = json.loads((ASSETS / "display-titles.json").read_text(encoding="utf-8"))

    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    circuit_css = CIRCUIT_CSS_PATH.read_text(encoding="utf-8").rstrip()
    extra_css = """
    .exam-origin { font-size: var(--fs-small); color: var(--ink-2); margin-top: var(--s3); padding-top: var(--s2); border-top: 1px dashed var(--line); }
    .panel-meta .exam-badge { display: inline-block; margin-right: 6px; padding: 1px 7px; border-radius: 999px; background: var(--surface); border: 1px solid var(--line); font-weight: 600; color: var(--ink); font-size: var(--fs-label); }
    .problem-pane figure img { width: 100%; max-width: 520px; height: auto; background: #ffffff; border-radius: var(--radius); padding: 8px; border: 1px solid var(--line); }
    """

    articles = []
    toc_items = []
    has_pdf = (BASE / PDF_NAME).is_file()

    for item in selection["problems"]:
        frag_id = item["frag_id"]
        num = item["number"]
        q_id = item["id"]
        short_title = display_titles.get(q_id, item["title"])
        heading = f"Q{num}. {short_title}"
        score = item["score"]
        chapter = item["chapter"]
        category = item["category"]
        source_basis = item["source_basis"]

        md_path = MD_DIR / f"Q{num}.md"
        frag_path = FRAG_DIR / f"{frag_id}.html"
        if not frag_path.is_file():
            raise FileNotFoundError(f"해설 조각 없음: {frag_path}")

        frag_markup = frag_path.read_text(encoding="utf-8").strip()
        validate_fragment(frag_id, frag_markup)
        scoped_frag = scope_svg_ids(frag_markup, frag_id)

        problem_pane = build_problem_pane(frag_id, md_path, item.get("figures", []), source_basis)
        pdf_link = (
            f' · <a href="{quote(PDF_NAME, safe="")}" target="_blank" rel="noopener noreferrer">문제지 PDF 보기</a>'
            if has_pdf
            else ""
        )
        meta_html = (
            f'<p class="panel-meta">'
            f'<span class="exam-badge">{score}점</span>'
            f'<span class="exam-badge">{html.escape(chapter)}</span>'
            f'{html.escape(category)} · {html.escape(source_basis)}{pdf_link}'
            f"</p>"
        )

        articles.append(
            f'<article class="topic" id="{frag_id}">'
            f"<h3>{html.escape(heading)}</h3>"
            f"{meta_html}"
            f"{problem_pane}"
            f"{scoped_frag}"
            f"</article>"
        )
        toc_items.append(f'<li><a href="#{frag_id}">{html.escape(heading)} ({score}점)</a></li>')

    title = "전자회로2 기말고사 실전 모의고사 (v3) 문제해설"
    values = {
        "PAGE_TITLE": html.escape(title),
        "BRAND": "기말 모의 v3 해설",
        "DESCRIPTION": "2026-2 전자회로2 기말고사 예상 모의고사 (v3) 6문항·100점 회로 연결 문제해설이에요.",
        "TOC": '<ul class="toc-list">' + "".join(toc_items) + "</ul>",
        "TITLE": html.escape(title),
        "SUBTITLE": "트위스트·함정·진단 심화형(CG·능동 인덕터 · 3저항 λ>0 V-C · 양귀환 C-C · Tow-Thomas LPF 감도 · SK K=4 함정·결함 RLC · fT 역설) · 회로 위치(㉠㉡㉢)와 SymPy 검산까지 정리해요.",
        "SECTIONS": '<section id="problems"><h2>문항별 해설 (총 6문항 · 100점)</h2>' + "".join(articles) + "</section>",
        "FOOTER": "2026-2 아주대학교 전자회로2 기말고사 대비 v3 · Closed book, 풀이과정 필수 · 해설지 PDF 미생성(HTML 전용).",
        "SCRIPTS": "",
        "RANGE": "ec2-final-mock-v3-explain",
        "CIRCUIT_STYLES": circuit_css + "\n" + extra_css.strip(),
    }

    rendered = template
    for key, val in values.items():
        rendered = rendered.replace("{{" + key + "}}", val)

    leftovers = re.findall(r"\{\{[A-Z0-9_]+\}\}", rendered)
    if leftovers:
        raise RuntimeError(f"미치환 템플릿 슬롯 존재: {leftovers}")

    OUT_HTML.write_text(rendered, encoding="utf-8", newline="\n")
    print(f"SUCCESS: {OUT_HTML} generated ({len(rendered):,} bytes, {len(articles)} problems).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
