#!/usr/bin/env python3
"""전자회로2 기말고사 파이널 정리노트 HTML 빌더 (미니멀 리팩터링판).

저장소 공식 ec2-review-pack 정리노트 템플릿(note-template.html + circuit-figure.css)에
12개 화면 조각(.final-note-src/fragments/s00~s11.html)과 무채색 기억 테스트(가림막) UI를
조립하여 단독 열람 가능한 기말고사대비/파이널정리노트.html을 생성합니다.
"""

from __future__ import annotations

import html
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
FINAL_DIR = SRC_DIR.parent
ROOT = FINAL_DIR.parent

MANIFEST_PATH = SRC_DIR / "manifest.json"
FRAG_DIR = SRC_DIR / "fragments"
OUT_HTML = FINAL_DIR / "파이널정리노트.html"

TEMPLATE_PATH = ROOT / ".claude" / "skills" / "ec2-review-pack" / "assets" / "note-template.html"
CIRCUIT_CSS_PATH = ROOT / ".claude" / "skills" / "ec2-review-pack" / "assets" / "circuit-figure.css"

EXTRA_CSS = """
    /* ---------- 파이널 정리노트 미니멀 오버라이드 ---------- */
    :root { --measure: 760px; }

    body {
      line-height: 1.75;
      letter-spacing: 0.005em;
    }
    main { padding: var(--s6) var(--s5) var(--s7); }
    .js main > section > h2 { color: var(--ink-2); font-weight: 600; margin: 0 0 var(--s2); }
    .topic h3 {
      margin: 0 0 var(--s4);
      letter-spacing: -0.01em;
      line-height: 1.38;
    }
    p { margin: 0 0 12px; }
    ul, ol { margin: 8px 0 14px; }
    li { line-height: 1.72; }
    li + li { margin-top: 8px; }
    ol.steps li { margin: 10px 0; }
    code {
      padding: 1px 5px;
      border-radius: 4px;
      background: var(--surface);
      font-size: 0.88em;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }
    /* 인라인 수식 좌우 숨구멍 */
    :not(.katex-display) > .katex { padding: 0 0.14em; }

    /* 다색 강조 절제 → 무채색 통일 */
    .layer { margin-top: var(--s5); padding-top: var(--s5); }
    .layer-title { color: var(--ink); margin-bottom: var(--s3); }
    .layer.eli5 .layer-title,
    .layer.prof .layer-title,
    .layer.warn .layer-title { color: var(--ink); }
    .layer.warn {
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: var(--s4);
      margin-top: var(--s5);
    }
    .layer.warn .layer-title { font-size: var(--fs-body); font-weight: 700; margin-bottom: var(--s2); }
    .layer.formal h4.sub {
      margin: var(--s5) 0 var(--s3);
      padding-left: var(--s3);
      border-left: 2px solid var(--ink-2);
      font-size: var(--fs-body);
      font-weight: 700;
      line-height: 1.45;
      color: var(--ink);
    }

    /* 상단 기억 테스트 버튼 (무채색 절제) */
    .recall-toggle {
      display: inline-flex; align-items: center; gap: 6px;
      min-height: 36px; padding: 0 12px;
      border: 1px solid var(--line); border-radius: 999px;
      background: var(--surface); color: var(--ink);
      font: 600 var(--fs-label)/1 var(--font);
      cursor: pointer; white-space: nowrap;
      transition: background-color 140ms ease, border-color 140ms ease, color 140ms ease;
    }
    .recall-toggle[aria-pressed="true"] {
      background: var(--ink); border-color: var(--ink); color: var(--bg);
    }

    /* 기억 인출 가림막 (.recall) — 중립 회색 톤 */
    .recall {
      border-radius: 4px;
      transition: filter 150ms ease, opacity 150ms ease, background-color 150ms ease;
    }
    body.recall-mode .recall:not(.is-revealed) {
      display: inline-block;
      background: var(--surface);
      border: 1px dashed var(--ink-2);
      padding: 0 5px;
      cursor: pointer;
      user-select: none;
      filter: blur(6px);
      opacity: 0.35;
    }
    body.recall-mode div.recall:not(.is-revealed),
    body.recall-mode p.recall:not(.is-revealed) {
      display: block;
      padding: var(--s2) var(--s3);
    }
    body.recall-mode .recall:not(.is-revealed):hover {
      opacity: 0.55;
      filter: blur(4px);
    }
    body.recall-mode .recall.is-revealed {
      cursor: pointer;
      background: var(--surface);
      padding: 0 3px;
    }
    .recall-hint {
      display: none; margin: 0 0 var(--s4); padding: var(--s2) var(--s3);
      border-radius: var(--radius); background: var(--surface);
      border: 1px solid var(--line);
      font-size: var(--fs-small); color: var(--ink-2);
    }
    body.recall-mode .recall-hint { display: block; }

    /* 핵심 트리거 박스 · 그리드 · 카드 (무채색) */
    .trigger-card {
      background: var(--surface);
      border: 1px solid var(--line);
      border-left: 3px solid var(--ink-2);
      border-radius: var(--radius);
      padding: 12px 16px;
      margin: 0 0 var(--s5);
      font-size: var(--fs-sub);
      line-height: 1.65;
    }
    .trigger-card p { margin: 0; }
    .playbook-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 14px;
      margin: var(--s4) 0;
    }
    .mini-card {
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: 14px 16px;
    }
    .mini-card h4 {
      margin: 0 0 8px;
      font-size: var(--fs-body);
      font-weight: 700;
      color: var(--ink);
      line-height: 1.4;
    }
    .mini-card p, .mini-card ul { margin: 6px 0 0; font-size: var(--fs-sub); line-height: 1.68; }
    .mini-card ul { padding-left: 1.2em; }
    .mini-card li + li { margin-top: 6px; }

    /* 표 여백 및 열 폭 정리 */
    .table-wrap { width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; margin: var(--s3) 0 var(--s4); }
    .compact-table th, .compact-table td {
      padding: 10px 12px;
      font-size: var(--fs-small);
      line-height: 1.55;
      vertical-align: top;
    }
    .compact-table th { white-space: nowrap; color: var(--ink-2); font-weight: 600; }
    .compact-table td:first-child, .compact-table th:first-child { min-width: auto; white-space: nowrap; }
    .compact-table .katex { white-space: nowrap; }

    /* 무채색 단일 태그 */
    .pill-tag {
      display: inline-block;
      padding: 1px 7px;
      border-radius: 4px;
      font-size: var(--fs-label);
      font-weight: 600;
      background: var(--bg);
      border: 1px solid var(--line);
      color: var(--ink-2);
      margin-right: 6px;
      white-space: nowrap;
    }

    /* 감점 함정 리스트 (s10) — 무채색, 줄바꿈 버그 차단 */
    .trap-list { display: flex; flex-direction: column; gap: 12px; margin: var(--s4) 0; }
    .trap-item {
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: 14px 16px;
    }
    .trap-item .trap-head {
      display: flex; align-items: baseline; gap: 10px;
      font-weight: 700; line-height: 1.45; margin-bottom: 10px; color: var(--ink);
    }
    .trap-num {
      flex: none; white-space: nowrap;
      color: var(--ink-2); font-variant-numeric: tabular-nums; font-weight: 700;
    }
    .trap-row {
      display: flex; align-items: baseline; gap: 8px;
      margin: 0; font-size: var(--fs-sub); line-height: 1.65;
    }
    .trap-row + .trap-row { margin-top: 6px; }
    .trap-bad { color: var(--ink-2); }
    .trap-good { color: var(--ink); font-weight: 600; }
    .trap-tag {
      flex: none; white-space: nowrap;
      font-size: 12px; font-weight: 700; line-height: 1.4;
      padding: 1px 6px; border-radius: 4px;
      border: 1px solid var(--line); background: var(--bg); color: var(--ink-2);
    }
    .trap-tag.good { border-color: var(--ink-2); color: var(--ink); }

    /* 퀵 드릴 카드 (s11) */
    .drill-group { margin: var(--s5) 0; }
    .drill-card {
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: 12px 16px;
      margin: 10px 0;
    }
    .drill-card summary {
      font-weight: 600; cursor: pointer; list-style: none;
      display: flex; align-items: flex-start; gap: 10px;
      min-height: 32px; color: var(--ink); line-height: 1.6;
    }
    .drill-card summary::-webkit-details-marker { display: none; }
    .drill-qnum {
      flex: none; white-space: nowrap; margin-top: 2px;
      font-size: 12px; font-weight: 700; color: var(--ink-2);
      padding: 1px 7px; border-radius: 4px;
      background: var(--bg); border: 1px solid var(--line);
    }
    .drill-ans {
      margin-top: 10px; padding-top: 10px;
      border-top: 1px dashed var(--line);
      font-size: var(--fs-sub); line-height: 1.68;
    }
    .drill-ans p { margin: 0 0 6px; }
    .drill-ans p:last-child { margin-bottom: 0; }

    /* 체크리스트 */
    .check-box-list { list-style: none; padding: 0; margin: var(--s3) 0; display: flex; flex-direction: column; gap: 10px; }
    .check-box-list li { margin: 0; }
    .check-box-list label { display: flex; align-items: flex-start; gap: 10px; cursor: pointer; font-size: var(--fs-sub); line-height: 1.65; }
    .check-box-list input[type="checkbox"] { margin-top: 5px; accent-color: var(--ink); width: 16px; height: 16px; flex: none; }

    /* 우측 요약 패널 여백 */
    .sum .flow li { margin: 8px 0; line-height: 1.65; }
    .sum .eq-list li { padding: 10px 0; line-height: 1.6; }

    /* 인라인 SVG: sticky·높이 제한 해제 + 본문 폭 확대 + 모노크롬/단일강조 팔레트 */
    .figure.circuit,
    .js .layer .circuit {
      position: static;
      top: auto;
      z-index: auto;
      margin: var(--s5) 0;
      padding: 0;
      border-bottom: 0;
      background: transparent;
      text-align: center;
    }
    .figure.circuit svg,
    .js .layer .circuit svg,
    .js .layer:has(> .circuit ~ .circuit) > .circuit svg {
      display: block;
      width: 100%;
      max-width: 100%;
      max-height: none;
      height: auto;
      margin: 0 auto;
    }
    .figure.circuit figcaption,
    .js .layer .circuit figcaption {
      margin-top: 10px;
      font-size: var(--fs-small);
      color: var(--ink-2);
      line-height: 1.55;
      min-height: 0;
    }
    .fig-box { fill: var(--surface); stroke: var(--line); stroke-width: 1.25; }
    .fig-fill-surf { fill: var(--bg); stroke: var(--ink); stroke-width: 1.8; }
    .fig-ink { stroke: var(--ink); fill: none; stroke-width: 1.9; stroke-linecap: round; stroke-linejoin: round; }
    .fig-accent { stroke: var(--accent); fill: none; stroke-width: 2.3; stroke-linecap: round; stroke-linejoin: round; }
    .fig-dash { stroke: var(--ink-2); fill: none; stroke-width: 1.4; stroke-dasharray: 5 4; stroke-linecap: round; }
    .fig-dot-ink { fill: var(--ink); }
    .fig-dot { fill: var(--accent); }
    .fig-title { fill: var(--ink); font-size: 14px; font-weight: 700; }
    .fig-text { fill: var(--ink); font-size: 13px; font-weight: 600; }
    .fig-muted { fill: var(--ink-2); font-size: 12px; font-weight: 500; }
    .fig-label-accent { fill: var(--accent-ink); font-size: 13px; font-weight: 700; }

    /* 모바일 가로 오버플로 차단 */
    .content { overflow-x: hidden; }
    main, main > section, article.topic, .layer, .drow > *, .mini-card, .trigger-card, .trap-item, .drill-card, .table-wrap {
      min-width: 0; max-width: 100%;
    }
    .katex-display { max-width: 100%; overflow-x: auto; overflow-y: hidden; margin: 10px 0; }
    @media (max-width: 560px) {
      .drow { grid-template-columns: minmax(0, 1fr); }
      .recall-toggle { padding: 0 8px; font-size: 12px; }
      .brand { font-size: 15px; }
      .js .layer .circuit figcaption:not(.circuit-state) { display: block; }
    }
    @media print {
      .recall-toggle, .recall-hint { display: none !important; }
      body.recall-mode .recall:not(.is-revealed) {
        filter: none !important; opacity: 1 !important; border: 0 !important; background: transparent !important; padding: 0 !important;
      }
      .drill-card, .trap-item, .figure.circuit { break-inside: avoid; }
    }
"""

EXTRA_JS = """
  <script id="final-cram-ui">
    (function () {
      const store = {
        get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
        set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
      };

      const RANGE = document.body.dataset.range || 'ec2-final-cram-2026-2';
      const CHK_KEY = 'ec2-final-checks:' + RANGE;
      const RECALL_KEY = 'ec2-final-recall:' + RANGE;

      // 1) 상단 바에 "기억 테스트" 토글 버튼 주입 (기본 펼침)
      const topbarInner = document.querySelector('.topbar-inner');
      const themeBtn = document.getElementById('theme-toggle');
      const recallBtn = document.createElement('button');
      recallBtn.type = 'button';
      recallBtn.id = 'recall-toggle';
      recallBtn.className = 'recall-toggle';
      recallBtn.textContent = '기억 테스트';
      recallBtn.title = '핵심 공식·판단 가림막 켜기/끄기';
      if (topbarInner && themeBtn) topbarInner.insertBefore(recallBtn, themeBtn);

      let recallOn = Boolean(store.get(RECALL_KEY, false));
      function syncRecall() {
        document.body.classList.toggle('recall-mode', recallOn);
        recallBtn.setAttribute('aria-pressed', String(recallOn));
        recallBtn.textContent = recallOn ? '가림막 ON' : '기억 테스트';
        document.querySelectorAll('.recall').forEach((el) => {
          if (recallOn) {
            el.setAttribute('tabindex', '0');
            el.setAttribute('role', 'button');
            el.setAttribute('aria-label', '클릭하여 확인');
          } else {
            el.classList.remove('is-revealed');
            el.removeAttribute('tabindex');
            el.removeAttribute('role');
            el.removeAttribute('aria-label');
          }
        });
      }
      recallBtn.addEventListener('click', () => {
        recallOn = !recallOn;
        store.set(RECALL_KEY, recallOn);
        syncRecall();
      });
      document.addEventListener('click', (e) => {
        if (!recallOn) return;
        const el = e.target.closest('.recall');
        if (!el) return;
        el.classList.toggle('is-revealed');
      });
      document.addEventListener('keydown', (e) => {
        if (!recallOn) return;
        if (e.key !== 'Enter' && e.key !== ' ') return;
        const el = e.target.closest && e.target.closest('.recall');
        if (!el) return;
        e.preventDefault();
        el.classList.toggle('is-revealed');
      });

      // 2) s11 실전 체크박스 상태 저장
      const savedChecks = store.get(CHK_KEY, {});
      document.querySelectorAll('input[data-check-id]').forEach((cb) => {
        const cid = cb.dataset.checkId;
        cb.checked = Boolean(savedChecks[cid]);
        cb.addEventListener('change', () => {
          savedChecks[cid] = cb.checked;
          store.set(CHK_KEY, savedChecks);
        });
      });

      window.addEventListener('DOMContentLoaded', () => { syncRecall(); });
      setTimeout(() => { syncRecall(); }, 0);
    })();
  </script>
"""

FORBIDDEN_HTML_PATTERNS = [
    (r"`", "마크다운 백틱(`) 잔존 — <code>로 교체 필요"),
    (r"[❌✅]", "유채색 이모지(❌/✅) 금지"),
    (r"pill-tag\s+(warn|supp|danger)", "다색 pill-tag 변형 금지"),
    (r"\b(FREQ-01|FREQ-02|SCALE-01|solution-style\.md|circuit-01|circuit-02|gain-01|notation-01|calc-01)\b", "내부 규칙 ID 노출 금지"),
    (r"참고\s*회차", "불필요한 참고 회차 메타 텍스트 금지"),
    (r"pin-summary-box|약점\s*표시|약점만\s*보기", "삭제된 약점 표시 UI 언급 금지"),
]

FORBIDDEN_SVG_CLASSES = {
    "fig-supp",
    "fig-warn",
    "fig-danger",
    "fig-label-supp",
    "fig-label-warn",
    "fig-label-danger",
}


def scope_svg_ids(markup: str, prefix: str) -> str:
    """Ensure every id inside fragments/SVGs is globally unique across the document."""
    ids = re.findall(r'\bid="([^"]+)"', markup)
    if not ids:
        return markup
    seen: set[str] = set()
    unique_ids: list[str] = []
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
    """Validate summary block, minimal palette/text rules, SVG XML/stroke safety, and figcaption KaTeX traps."""
    if '<div class="sum" hidden>' not in markup and '<div class="sum" hidden="">' not in markup:
        raise ValueError(f"{frag_id}: <div class='sum' hidden> 요약 블록 누락")

    for pattern, msg in FORBIDDEN_HTML_PATTERNS:
        if re.search(pattern, markup):
            raise ValueError(f"{frag_id}: {msg}")

    for cap in re.findall(r"<figcaption\b[^>]*>(.*?)</figcaption>", markup, re.S):
        if r"\sqrt" in cap:
            raise ValueError(f"{frag_id}: <figcaption> 내부에 KaTeX \\sqrt 금지 (유니코드 √ 사용)")

    for idx, svg in enumerate(re.findall(r"<svg\b.*?</svg>", markup, re.S), 1):
        try:
            root = ET.fromstring(svg)
        except ET.ParseError as exc:
            raise ValueError(f"{frag_id} SVG #{idx} XML 파싱 오류: {exc}") from exc
        if re.search(r"\bstyle\s*=", svg):
            raise ValueError(f"{frag_id} SVG #{idx}: 인라인 style 속성 금지")
        if re.search(r"#[0-9a-fA-F]{3,6}\b", svg):
            raise ValueError(f"{frag_id} SVG #{idx}: 하드코딩 hex 색 금지")
        if "data-node-color" in svg:
            raise ValueError(f"{frag_id} SVG #{idx}: 다색 data-node-color 금지 (모노크롬 + 단일 강조 원칙)")
        for el in root.iter():
            tag = el.tag.split("}")[-1]
            cls_tokens = set(el.attrib.get("class", "").split())
            bad_cls = cls_tokens & FORBIDDEN_SVG_CLASSES
            if bad_cls:
                raise ValueError(f"{frag_id} SVG #{idx}: 금지된 다색 SVG 클래스 {sorted(bad_cls)}")
            if tag == "path":
                if "fig-muted" in cls_tokens:
                    raise ValueError(
                        f"{frag_id} SVG #{idx}: <path>에 class='fig-muted' 금지 (axis/fig-dash 사용)"
                    )
                d = el.attrib.get("d", "")
                fill = el.attrib.get("fill")
                is_closed = ("Z" in d) or ("z" in d)
                if (not is_closed) and fill != "none":
                    raise ValueError(
                        f"{frag_id} SVG #{idx}: 열린 <path class='{el.attrib.get('class', '')}'>에 fill='none' 명시 필수"
                    )


def main() -> int:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    circuit_css = CIRCUIT_CSS_PATH.read_text(encoding="utf-8").rstrip()

    toc_links: list[str] = []
    sections_html: list[str] = []
    total_topics = 0
    total_svgs = 0
    total_text_chars = 0

    for sec in manifest["sections"]:
        sec_id = sec["id"]
        sec_title = sec["title"]
        toc_label = sec.get("toc_label", sec_title)
        toc_links.append(f'<a href="#{html.escape(sec_id)}">{html.escape(toc_label)}</a>')

        articles: list[str] = []
        for topic in sec["topics"]:
            tid = topic["id"]
            ttitle = topic["title"]
            frag_path = FRAG_DIR / f"{tid}.html"
            if not frag_path.is_file():
                raise FileNotFoundError(f"조각 파일 없음: {frag_path}")
            raw_frag = frag_path.read_text(encoding="utf-8").strip()
            validate_fragment(tid, raw_frag)
            scoped = scope_svg_ids(raw_frag, tid)
            total_svgs += len(re.findall(r"<svg\b", scoped))

            no_svg = re.sub(r"<svg\b.*?</svg>", "", raw_frag, flags=re.S)
            visible_text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", no_svg)).strip()
            total_text_chars += len(visible_text)

            recall_banner = (
                '<p class="recall-hint">기억 테스트 ON — 흐린 칸을 머릿속으로 떠올린 뒤 클릭해 확인하세요.</p>'
            )
            articles.append(
                f'<article class="topic" id="{html.escape(tid)}">'
                f"<h3>{html.escape(ttitle)}</h3>"
                f"{recall_banner}"
                f"{scoped}"
                f"</article>"
            )
            total_topics += 1

        sections_html.append(
            f'<section id="{html.escape(sec_id)}">'
            f"<h2>{html.escape(sec_title)}</h2>"
            f"{''.join(articles)}"
            f"</section>"
        )

    values = {
        "PAGE_TITLE": html.escape(manifest["title"]),
        "DESCRIPTION": html.escape(manifest["description"]),
        "CIRCUIT_STYLES": circuit_css + "\n" + EXTRA_CSS.strip(),
        "RANGE": html.escape(manifest["range"]),
        "TOC": "".join(toc_links),
        "TITLE": html.escape(manifest["title"]),
        "SUBTITLE": html.escape(manifest["subtitle"]),
        "SECTIONS": "".join(sections_html),
        "FOOTER": html.escape(manifest["footer"]),
        "SCRIPTS": EXTRA_JS.strip(),
    }

    rendered = template.replace(
        '<strong class="brand">정리노트</strong>',
        f'<strong class="brand">{html.escape(manifest["brand"])}</strong>',
        1,
    )
    for key, val in values.items():
        rendered = rendered.replace("{{" + key + "}}", val)

    leftovers = re.findall(r"\{\{[A-Z0-9_]+\}\}", rendered)
    if leftovers:
        raise RuntimeError(f"미치환 템플릿 슬롯 존재: {leftovers}")

    OUT_HTML.write_text(rendered, encoding="utf-8", newline="\n")
    print(
        f"SUCCESS: {OUT_HTML} generated ({len(rendered):,} bytes, {len(manifest['sections'])} sections, "
        f"{total_topics} screens, {total_svgs} inline SVGs, {total_text_chars:,} text chars)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
