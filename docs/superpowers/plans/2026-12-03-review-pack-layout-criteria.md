# 복습팩 라벨-소자 기계 판정·기준 제안 큐·계약 정합성 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 1202 실행에서 드러난 계약 불일치(bind 순서, 경로, 지시문, 위젯 CSS, 동시 한도)를 바로잡는다. 또 라벨-소자 간격을 실행기가 직접 재서 판정하게 하고, 리뷰어의 새 기준은 사용자가 결정하는 제안 큐로 보낸다.

**Architecture:** Part 1은 문서와 작은 코드 변경이다. Part 2는 `layout_probe`에 정책 기반 소자 측정을 넣고, 같은 정책을 작성자 probe와 기존 `structural-precheck` 기계 리뷰에 연결한다. 그다음 새 모듈 `pack_criteria.py`가 리뷰어 제안의 수집, 사용자 결정 기록, 발행 차단을 맡는다. Part 3은 1202 노트 하나를 경로 선택 뒤 고친다.

**Tech Stack:** Python 3.10+ 표준 라이브러리, Playwright(기존 설치본), pytest/unittest.

**Spec:** `docs/superpowers/specs/2026-12-03-review-pack-layout-criteria-design.md`

## Global Constraints

- 새 의존성 금지. 브라우저는 기존 `workbook/browser_runtime.py`·`vendor_route.py`를 쓴다.
- 비테스트 `.py`의 텍스트 쓰기는 `encoding='utf-8', newline='\n'`, 하위 Python 호출은 `sys.executable`(`tests/test_host_portability.py`).
- `LAYOUT_POLICY_V2 = {"wire_em":0.6,"loc_em":0.25,"own_em":0.3,"own_arrow_em":0.15,"foreign_em":0.6,"overlap_em":0.05,"ambiguous_em":0.1,"arrow_kinds":["arrow","look","zarrow"]}` — 값 그대로.
- `layout_contract`가 없는 RUN과 `--policy` 없는 `layout_probe` 호출은 지금과 바이트 단위로 같은 결과를 낸다(`symbol_gaps` 키도 추가하지 않는다).
- `references/solution-style.md`는 손으로 고치지 않는다. 카드 수정 뒤 `python workbook/learning_style.py build --repo .`로 다시 만든다.
- references 문서는 기존 문체(한다체)를 따른다.
- 테스트: `python -m pytest .claude/skills/ec2-review-pack/tests -n 12 --dist worksteal -p no:cacheprovider` (저장소 루트).
- 커밋 메시지 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

- `<g transform>` 안의 라벨·소자 → 화면 좌표(CTM)로 재야 한다(Task 4 `test_transformed_group_measured_in_screen_space`).
- `data-label-for`가 없는 id나 `data-symbol`이 아닌 요소를 가리킴 → `unknown-owner` 결함(Task 4 `test_label_for_unknown_target`).
- `data-symbol`이 하나도 없는 옛 회로 → `symbol_gaps` 빈 목록, 예외 없음(Task 4 `test_svg_without_symbols_has_no_symbol_gaps`).
- `structural-precheck` 중 브라우저 실패 → action 실패 `layout_unavailable`, 통과 아님(Task 6 `test_layout_failure_fails_structural_precheck`).
- 작성자 등 리뷰가 아닌 역할의 `proposals` → 거부(Task 7 `test_non_review_role_proposal_rejected`).

---

## Part 1 — 계약 정합성

### Task 1: bind 전 도달을 식별 가능한 대기 오류로

**Files:**
- Modify: `.claude/skills/ec2-review-pack/scripts/pack_flow.py` (상수·함수 추가)
- Modify: `.claude/skills/ec2-review-pack/scripts/pack_approvals.py:497-498`
- Modify: `.claude/skills/ec2-review-pack/scripts/pack_parallel.py:671-672`
- Modify: `.claude/skills/ec2-review-pack/references/delegation.md:9`, `references/worker-prompt.md:21-29`
- Test: `.claude/skills/ec2-review-pack/tests/test_pack_approvals.py`, `tests/test_skill_files.py`

**Interfaces:**
- Produces: `pack_flow.AWAITING_BIND = 'awaiting bind'`; `pack_flow.require_bound(task: dict) -> str` — `task['agent_id']`가 비어 있지 않은 문자열이면 그 값을 반환하고, 아니면 `FlowError(f"{AWAITING_BIND}: agent ID not bound yet")`.

- [ ] **Step 1: 실패 테스트 작성**

```python
# test_pack_approvals.py
def test_require_bound_reports_awaiting_bind():
    with pytest.raises(flow.FlowError, match=r'^awaiting bind: '):
        flow.require_bound({'agent_id': None})
    assert flow.require_bound({'agent_id': 'a1'}) == 'a1'

def test_unbound_blind_build_receipt_reports_awaiting_bind(tmp_path):
    from pack_receipts import build_receipt
    run, _ = blind_run(tmp_path)
    brief, decisions, submission = compact(run, 'explain-blind', 'solver', bind=False)
    write(decisions, {t: dict(status='pass', method='numerical', conclusion=t, evidence='fixture',
                              residual=0, tolerance=1) for t in brief['approval_plan']['pending']})
    with pytest.raises(flow.FlowError, match='awaiting bind'):
        build_receipt(flow.inspect_state(run), 'explain-blind', brief['attempt'], submission)
```

같은 파일의 `compact(run, tid, reviewer)` 도우미에 키워드 인자 `bind=True`를 추가하고, `False`이면 `flow.bind_task` 호출을 건너뛰게 한다(기존 호출은 그대로).

`test_skill_files.py`에는 `worker-prompt.md`에 `awaiting bind`와 `최대 10회`가 있는지 확인하는 `test_worker_prompt_retries_awaiting_bind`를 추가한다.

- [ ] **Step 2: 실패 확인**
Run: `python -m pytest .claude/skills/ec2-review-pack/tests/test_pack_approvals.py -k awaiting_bind -p no:cacheprovider`
Expected: FAIL (`require_bound` 없음 / 메시지 `bound reviewer required`)

- [ ] **Step 3: 구현**
`pack_approvals.py:497-498`은 `reviewer = f.require_bound(task)`로 바꾼다. `pack_parallel.py:671-672`의 검사는 `f.require_bound(task)`로 바꾼다. 문서는 다음처럼 고친다.
  - `delegation.md:9`: "`dispatch`의 작업을 전부 claim하고, 같은 메시지에서 작업자를 띄운 뒤, 돌아온 실제 ID로 곧바로 각각 bind한다."
  - `worker-prompt.md`의 명령 블록 아래: "`build-receipt`나 `check`의 reason이 `awaiting bind`로 시작하면 메인의 bind를 기다리는 중이다. 30초 뒤 같은 명령을 다시 실행하고, 최대 10회 뒤에도 같으면 `blocked`로 반환한다."

- [ ] **Step 4: 통과 확인** — Step 2 명령과 `tests/test_skill_files.py`. Expected: PASS
- [ ] **Step 5: Commit** — `fix(review-pack): report pre-bind handoff as awaiting bind and fix bind order docs`

### Task 2: 경로·지시문 문구 정합성과 재발 방지 테스트

**Files:**
- Modify: `references/content-rules.md:40-41`, `references/execution-guide.md:84,108`, `references/problem-selection.md:9,50`, `references/worker-prompt.md:9,24,29`, `references/runner-contract.md:23`, `references/delegation.md:9`
- Test: `tests/test_skill_files.py`

**Interfaces:** 없음(문서).

- [ ] **Step 1: 실패 테스트 작성** (`test_skill_files.py`)

```python
def test_references_do_not_hardcode_parent_run_scratch_or_selection_outputs(self):
    banned = [r'<RUN>/work/<sid>', r'<RUN>/sections/<sid>\.html',
              r'--(catalog|selection)-out\s+"?(<RUN>|\$RUN)']
    for path in (SKILL / "references").glob("*.md"):
        text = path.read_text(encoding="utf-8")
        for pattern in banned:
            with self.subTest(path=path.name, pattern=pattern):
                self.assertIsNone(re.search(pattern, text))

def test_worker_prompt_names_author_section_and_review_evidence(self):
    text = (SKILL / "references" / "worker-prompt.md").read_text(encoding="utf-8")
    self.assertIn("`author-<섹션>`만", text)
    self.assertIn("reviews는 비울 수 없다", text)

def test_dispatch_docs_bound_slots_by_host_limit(self):
    for name in ("runner-contract.md", "delegation.md"):
        self.assertIn("동시 작업자 한도", (SKILL / "references" / name).read_text(encoding="utf-8"))
```

- [ ] **Step 2: 실패 확인** — `python -m pytest .claude/skills/ec2-review-pack/tests/test_skill_files.py -p no:cacheprovider` → FAIL
- [ ] **Step 3: 문서 수정** (정해진 문구)
  - `content-rules.md:40`: "출력: 브리프 `required_outputs`의 `sections/<sid>.html` 한 파일만." `:41`: "임시·보조 파일은 브리프 `allowed_output_roots`의 첫 경로 아래 `work/`에만 둔다."
  - `execution-guide.md:108`: 같은 규칙으로 고쳐 쓴다(각 작성자의 임시 폴더 = 자기 브리프의 `allowed_output_roots[0]/work/`). `:84`: `--catalog-out`과 출력 경로를 `<작업 폴더>`(브리프 `allowed_output_roots[0]`)로 바꾼다.
  - `problem-selection.md:9`: "병렬 RUN의 선발자는 이 명령을 실행하지 않고 브리프 `candidates`를 읽는다." 레거시 예시는 `<작업 폴더>/exam-catalog`로 바꾼다. `:50`: 모든 `--*-out`, `--selection-manifest`, `--selection-review`를 `<작업 폴더>/…`로, `--candidates-input`을 브리프 `candidates`로 바꾼다.
  - `worker-prompt.md:24,29`: "author만" → "`author-<섹션>`만(`explain-author`는 실행하지 않는다)". `:9` 끝에 "content-review·browser-qa가 done이면 reviews는 비울 수 없다. report와 실제 검토 근거 파일 경로를 넣는다."를 덧붙인다.
  - `runner-contract.md:23`, `delegation.md:9`: "호스트의 동시 작업자 한도(Claude Code 서브에이전트 20개)에서 이미 실행 중인 수를 뺀 값을 `next --slots`로 준다."
- [ ] **Step 4: 통과 확인** — Step 2 명령 PASS
- [ ] **Step 5: Commit** — `docs(review-pack): point worker paths at brief fields and bound dispatch slots`

### Task 3: 위젯 SVG 규칙이 KaTeX SVG를 건드리지 않게

**Files:**
- Modify: `.claude/skills/ec2-review-pack/assets/note-template.html:131`, `.claude/skills/ec2-problem-explain/assets/note-template.html:136`
- Test: `.claude/skills/ec2-review-pack/tests/test_readability_browser.py`

- [ ] **Step 1: 실패 테스트 작성** — `test_widget_svg_rule_skips_katex_svg`. 기존 테스트처럼 두 템플릿의 `<style>`을 `set_content`로 넣는다. 본문은 다음과 같다.
  `<div class="widget"><span class="katex"><svg id="root" width="400em" height="1.08em"></svg></span><svg id="plot" viewBox="0 0 10 10"></svg></div>`
  단언(1280 뷰포트):
  - `#plot`의 너비 == `.widget`의 content 너비
  - `#root`의 computed `background-color` == `rgba(0, 0, 0, 0)`
  - `#root`의 너비 != `.widget`의 content 너비
- [ ] **Step 2: 실패 확인** — `python -m pytest .claude/skills/ec2-review-pack/tests/test_readability_browser.py -k katex -p no:cacheprovider` → FAIL
- [ ] **Step 3: 구현** — 두 템플릿의 선택자를 `.widget svg:not(.katex svg)`로 바꾼다.
- [ ] **Step 4: 통과 확인** — PASS
- [ ] **Step 5: Commit** — `fix(templates): keep widget svg sizing off KaTeX radicals`

---

## Part 2 — 라벨-소자 기계 판정과 기준 제안 큐

### Task 4: `layout_probe`의 정책 기반 소자 측정

**Files:**
- Modify: `.claude/skills/ec2-review-pack/scripts/layout_probe.py` (docstring, `_MEASURE`, `_walk_topics`, `probe`, `main`)
- Test: `.claude/skills/ec2-review-pack/tests/test_layout_probe.py`

**Interfaces:**
- Produces:
  - `LAYOUT_POLICY_V2: dict` (Global Constraints 값)
  - `probe(html, widths, themes, *, pack_paths=None, require_figures=True, policy: dict | None = None) -> dict`
  - CLI `--policy PATH`(JSON 파일)
  - `policy`가 있으면 각 check에 `symbol_gaps: list[dict]`가 생긴다. 키는 `svg_id, topic, text, relation, gap_em, min_em, symbol, symbol_id`이고, `relation ∈ {'unknown-owner','overlap','ambiguous','own','foreign'}`.
  - `policy`가 있을 때 `label_gaps` 항목에도 `topic`이 생긴다.
  - `topic`은 `svg.closest('article.topic, section[id]')?.id ?? null`이다.
  - `policy`가 있으면 `wire_em`, `loc_em`이 기존 `GAP_EM`, `LOC_GAP_EM`을 대신한다.

판정 순서(라벨 하나에 대해, `[data-symbol]` 밖의 보이는 `<text>`만):
1. `data-label-for`가 있는데 그 id의 `[data-symbol]`이 없으면 `unknown-owner` 하나만 내고 끝낸다.
2. 어느 소자와든 간격 `< overlap_em`이면 `overlap` 하나만 내고 끝낸다.
3. `data-label-for`가 없고 (둘째 − 첫째) `< ambiguous_em`이면서 둘째 `< foreign_em`이면 `ambiguous` 하나만 내고 끝낸다.
4. 자기 소자(`data-label-for` 대상, 없으면 가장 가까운 소자) 간격 `< own_em`이면 `own`을 낸다. 자기 소자의 `data-symbol`이 `arrow_kinds` 안이면 기준은 `own_arrow_em`이다.
5. 자기 소자를 뺀 가장 가까운 소자 간격 `< foreign_em`이면 `foreign`을 낸다. 4와 5는 둘 다 나올 수 있다.

간격은 라벨 `getBoundingClientRect()`에서 소자 그룹 안 도형(`path, line, polyline, polygon, circle, rect, ellipse`)의 잉크를 따라 찍은 점(화면 좌표, 약 1.5px 간격, 최대 400점)까지의 최소 거리를 글자 크기로 나눈 값이다. 도선 측정과 같은 방식이다.

- [ ] **Step 1: 실패 테스트 작성** (`_probe(tmp_path, body, '--policy', str(policy_file))` 사용, 13px 글꼴)
  - `test_svg_without_symbols_has_no_symbol_gaps` — 기존 `SVG` 고정본 + policy → 모든 check의 `symbol_gaps == []`. policy가 없으면 `'symbol_gaps' not in check`.
  - `test_own_symbol_gap_uses_0_3em_and_arrow_0_15em` — 세로 저항 `<g data-symbol="resistor" id="r1"><path d="M100 20v60"/></g>`에 라벨 두 개를 둔다. 잉크에서 2px 떨어진 `R1`과 6px 떨어진 `R2`(`text-anchor="end"`, `x=98`과 `x=94`)를 두면 relation은 `R1`만 `own`이다. 화살표 그룹(`data-symbol="arrow"`)에서 3px 떨어진 `Z1`은 결함이 아니다.
  - `test_foreign_symbol_within_0_6em_is_flagged` — `R1`이 r1에서 4px, 다른 소자 c1에서 6px → `foreign` 하나.
  - `test_overlap_ambiguous_and_label_for` — 잉크 위 라벨 → `overlap`. 두 소자에서 각각 5px·5.5px 떨어진 라벨 → `ambiguous`. 같은 라벨에 `data-label-for="r1"` → `ambiguous` 없음.
  - `test_label_for_unknown_target` — `data-label-for="nope"` → `unknown-owner`.
  - `test_transformed_group_measured_in_screen_space` — 소자와 라벨을 `<g transform="translate(40 0) scale(2)">` 안에 둬도 결과가 변환 없는 고정본과 같다.
  - `test_items_carry_enclosing_topic_or_section_id` — `<article class="topic" id="s1-a">` 안 SVG → `topic == 's1-a'`. `<section id="why">` 안 SVG → `'why'`.
- [ ] **Step 2: 실패 확인** — `python -m pytest .claude/skills/ec2-review-pack/tests/test_layout_probe.py -p no:cacheprovider` → 새 테스트 FAIL, 기존 테스트 PASS
- [ ] **Step 3: 구현** — `_MEASURE`에 `policy` 인자를 넘긴다. `_walk_topics`·`probe`·`main`으로 policy를 전달하고, 종료 코드 계산(`main`의 defects)에 `symbol_gaps`를 더한다. docstring에 `symbol_gaps`를 설명한다.
- [ ] **Step 4: 통과 확인** — Step 2 명령 PASS
- [ ] **Step 5: Commit** — `feat(layout-probe): measure label-to-symbol gaps under an explicit policy`

### Task 5: RUN 계약과 작성자 probe 연결

**Files:**
- Modify: `scripts/pack_flow.py:400-407` (`init_run`), `scripts/pack_probe.py` (`run_layout`, `_defects`, `fragment_probe`)
- Test: `tests/test_pack_probe.py`

**Interfaces:**
- Consumes: `layout_probe.LAYOUT_POLICY_V2`, CLI `--policy`
- Produces:
  - 병렬 init 상태에 `layout_contract == 1`, `layout_policy == LAYOUT_POLICY_V2`(복사본)
  - `pack_probe.run_layout(preview: Path, out: Path, policy: dict | None = None)` — policy가 있으면 `<out>.policy.json`을 쓰고 `--policy`로 넘긴다
  - `fragment_probe`는 `layout_contract`면 `functools.partial(run_layout, policy=state['layout_policy'])`를 기본 측정기로 쓴다. 테스트용 `layout=` 인자는 지금처럼 `(preview, out)` 두 인자다
  - `_defects`는 `symbol_gaps`도 센다

- [ ] **Step 1: 실패 테스트 작성**
  - `test_parallel_init_sets_layout_policy` — 기존 `test_parallel_init_sets_probe_contract` 방식. 레거시 init에는 두 키가 없다.
  - `test_probe_passes_run_policy_to_layout(monkeypatch)` — `pack_probe.run_layout`을 `policy`를 기록하는 가짜로 바꾸고 `layout=` 없이 `fragment_probe` 호출 → 기록된 policy가 `LAYOUT_POLICY_V2`와 같다.
  - `test_probe_counts_symbol_gaps` — `layout=` 가짜가 `symbol_gaps` 1건을 반환 → `status == 'defects'`, `layout.defects == 1`.
- [ ] **Step 2: 실패 확인** — `python -m pytest .claude/skills/ec2-review-pack/tests/test_pack_probe.py -p no:cacheprovider` → FAIL
- [ ] **Step 3: 구현** — 위 Interfaces대로
- [ ] **Step 4: 통과 확인** — PASS
- [ ] **Step 5: Commit** — `feat(review-pack): freeze the layout policy per RUN and apply it to author probes`

### Task 6: `structural-precheck`의 레이아웃 기계 결함과 측정 규칙 보호

**Files:**
- Modify: `scripts/pack_parallel.py:1102-1139` (`machine_report`), `:1293-1299` (MACHINE_REVIEW 분기), 새 함수 `layout_issues`, `layout_findings`
- Modify: `scripts/pack_findings.py` (`MEASURED_RULES`, `record_findings` 검사)
- Test: `tests/test_pack_findings.py`

**Interfaces:**
- Consumes: `layout_probe.probe(..., policy=)`, `findings.owner_of`
- Produces:
  - `pack_findings.MEASURED_RULES = frozenset({'LAYOUT-label-wire', 'LAYOUT-label-symbol'})`
  - `pack_parallel.layout_issues(report: dict, manifest: dict) -> list[dict]` — 순수 함수. 각 check의 `label_gaps`→`LAYOUT-label-wire`, `symbol_gaps`→`LAYOUT-label-symbol`. 출력은 `rule, target(=topic), defect, severity, owner_task, evidence`.
    - `defect = f"{svg_id} '{text}' {relation}"`. 도선 간격 항목의 relation은 `wire`이고, 수치는 넣지 않는다.
    - `owner_task = owner_of(topic)`. topic이 없으면 `assemble-note`.
    - severity는 `overlap`·`unknown-owner`면 `Important`, 나머지는 `Minor`.
    - `(rule, target, defect)`가 같은 항목은 하나로 합친다. evidence에는 가장 작은 `gap_em`, `min_em`, 해당 화면 목록(`1280-light` 등)을 적는다.
  - `pack_parallel.layout_findings(state, note: Path, manifest: dict) -> list[dict]`
    - `layout_contract`가 없으면 `[]`.
    - 있으면 `layout_probe.probe(note, [1280, 375], ['light', 'dark'], policy=state['layout_policy'], require_figures=False)`를 돌려 `layout_issues`에 넘긴다.
    - probe 예외는 `f.FlowError('layout_unavailable: ' + str(exc))`로 바꾼다.
  - `machine_report(..., paths=None, extra=())` — `extra` 항목을 `issues`에 덧붙인다.

- [ ] **Step 1: 실패 테스트 작성**
  - `test_layout_issues_dedupes_views_and_keeps_numbers_out_of_defect` — 가짜 report의 두 check에 같은 라벨이 `gap_em` 0.21과 0.24로 나온다 → 결과 1건, `defect`에 숫자 없음, evidence에 `0.21`, owner `author-s1`.
  - `test_layout_issues_without_topic_belongs_to_assemble_note`
  - `test_human_review_cannot_report_measured_rule(note_run)` — `submit_review(note_run, 'style-audit', [defect('LAYOUT-label-symbol')])` → `FlowError`, match `measured rule belongs to structural-precheck`.
  - `test_layout_failure_fails_structural_precheck(note_run, monkeypatch)` — `layout_contract`를 켜고 `layout_probe.probe`를 예외로 바꾼 뒤 직접 호출 경로(`run_action`)로 실행 → action이 `done`이 아니고 detail에 `layout_unavailable`.
  - `test_symbol_gap_machine_finding_resolves_after_repair(note_run)` — `pytest.importorskip('playwright')`. s1 조각에 소자 2px 옆 라벨이 있는 회로를 넣고 재조립 → `structural-precheck`가 `needs_fix`, 결함 담당 `author-s1`. 라벨을 옮겨 `request_and_repair` 후 재실행 → 해당 결함 `resolved`. 기존 `test_structural_error_accepts_and_rechecks_its_own_correction`의 흐름을 따른다.
- [ ] **Step 2: 실패 확인** — `python -m pytest .claude/skills/ec2-review-pack/tests/test_pack_findings.py -k "layout or measured" -p no:cacheprovider` → FAIL
- [ ] **Step 3: 구현** — MACHINE_REVIEW 분기에서 `machine_report(state, root, problems, note, m, extra=layout_findings(state, note, m))`. `record_findings`는 `review_id != MACHINE_REVIEW and item.get('rule') in MEASURED_RULES`이면 위 메시지로 거부한다.
- [ ] **Step 4: 통과 확인** — Step 2 명령과 `test_pack_graph.py`, `test_parallel_pack_integration.py` PASS
- [ ] **Step 5: Commit** — `feat(review-pack): adjudicate label spacing in structural-precheck and keep measured rules machine-only`

### Task 7: 리뷰어 기준 제안 수집과 발행 차단

**Files:**
- Create: `scripts/pack_criteria.py`
- Modify: `scripts/pack_receipts.py:373-374` (`submission_fields`), `scripts/pack_parallel.py` (`validate_worker` 574~, `register_review` 719~), `scripts/pack_findings.py:529-536` (`blocked_reason`)
- Test: Create `tests/test_pack_criteria.py`

**Interfaces:**
- Produces:
  - `PROPOSAL_KINDS = ('probe-gap', 'new-criterion')`
  - `proposal_id(kind: str, rule: str, metric: str) -> str` — `'prop-' + sha1(f'{kind}|{rule}|{metric}')[:12]`
  - `check_proposals(task: dict, proposals: object) -> list[dict]` — 리뷰 역할(`findings.LEDGER_REVIEWS`)이 아닌데 비어 있지 않으면 `FlowError('proposals only from review roles')`. 각 항목 키는 정확히 `{kind, rule, metric, observed, proposed, targets, evidence}`, `kind ∈ PROPOSAL_KINDS`, 문자열은 비어 있지 않음, `targets`는 비어 있지 않은 문자열 목록이다. 어기면 `FlowError('invalid criterion proposal')`.
  - `record_proposals(state: dict, task: dict, receipt: dict) -> None` — `state['criterion_proposals'][pid]`를 만들거나 합친다. 새로 만들 때는 `{id, kind, rule, metric, targets:[…], observations:[…], decision: None}`. 합칠 때는 targets 합집합을 만들고, observations에 `{review_id, attempt, observed, proposed, evidence}`를 덧붙인다.
  - `undecided(state: dict) -> list[str]` — 결정이 없는 pid를 정렬해서 반환. defer 결정은 미결로 치지 않는다.
  - `submission_fields`의 허용 필드에 `proposals`를 더한다.

- [ ] **Step 1: 실패 테스트 작성** (`tests/test_pack_criteria.py`)
  - `test_review_proposals_merge_by_kind_rule_metric` — style-audit와 content-review가 같은 `(new-criterion, CIRCUIT-02, label-symbol-own)`를 서로 다른 target으로 냄 → 제안 1건, targets 합집합, observations 2건.
  - `test_non_review_role_proposal_rejected` — `check_proposals({'role': 'author', ...}, [valid])` → FlowError.
  - `test_malformed_proposal_rejected` — 키 누락, 알 수 없는 kind, 빈 targets → 각각 FlowError.
  - `test_submission_fields_accepts_proposals` — `proposals` 필드가 든 worker.json이 통과하고, 모르는 필드는 여전히 거부.
  - `test_undecided_proposal_blocks_publish` — `blocked_reason(state, 'publish-pack')`(결함·감사 조건은 충족한 상태) → `'undecided criterion proposals: prop-…'`. 결정을 기록하면 `None`.
- [ ] **Step 2: 실패 확인** — `python -m pytest .claude/skills/ec2-review-pack/tests/test_pack_criteria.py -p no:cacheprovider` → FAIL
- [ ] **Step 3: 구현** — `validate_worker`에서 `pack_criteria.check_proposals(task, receipt.get('proposals', []))`, `register_review`에서 `record_proposals`, `blocked_reason('publish-pack')`의 결함 검사 뒤에 `undecided` 검사.
- [ ] **Step 4: 통과 확인** — PASS, `test_pack_receipts.py`·`test_pack_findings.py`도 PASS
- [ ] **Step 5: Commit** — `feat(review-pack): collect reviewer criterion proposals and block publish until decided`

### Task 8: 사용자 결정 기록 `criterion decide`·`criterion list`

**Files:**
- Modify: `scripts/pack_criteria.py`, `scripts/pack_cli.py` (서브명령 등록 60~90, 분기 150~)
- Test: `tests/test_pack_criteria.py`

**Interfaces:**
- Consumes: Task 7의 `state['criterion_proposals']`, Task 5의 `state['layout_policy']`
- Produces:
  - `DECISION_FIELDS = {'schema_version','id','run_id','proposal_id','decision','scope','value','approved_by','human_request','request_ref','reason'}`
  - `decide_criterion(run: Path, decision_path: Path) -> dict` — `authorize_extra_fix`(`pack_flow.py:1115`)와 같은 방식:
    - 절대 경로만 받는다.
    - 필드 집합이 정확히 같아야 한다. `schema_version == 1`, `run_id`는 현재 RUN, `approved_by == 'user'`, 문자열은 비어 있지 않아야 한다.
    - `decision ∈ {adopt, reject, defer}`, `scope ∈ {run, skill}`.
    - adopt + run이면 제안의 `metric`이 `layout_policy`의 키이고 `0 < value <= 2`인 숫자여야 한다. 그 밖에는 `value is None`.
    - 기존 결정이 `defer`가 아닌 제안은 거부한다. RUN status가 `complete`이면 거부한다.
    - `RUN/criteria/<id>.json`에 불변 사본을 쓴다. 같은 id로 같은 내용이면 재사용하고, 다르면 거부한다.
    - `state['criterion_decisions'][id] = {path, sha256, proposal_id, decision, scope, value}`를 기록하고, 제안의 `decision = id`로 둔다.
    - adopt + run이면 `layout_policy[metric] = value`로 바꾸고, `structural-precheck` action이 있으면 `stale`로 만든 뒤 `refresh_tasks`를 부른다.
  - `list_criteria(run: Path) -> dict` — `{proposals, decisions, layout_policy}`(읽기 전용)
  - CLI: `criterion list --run`, `criterion decide --run --decision <abs>`

- [ ] **Step 1: 실패 테스트 작성**
  - `test_decision_requires_exact_user_fields` — 필드 누락·추가, `approved_by='main'`, 다른 run_id → 각각 거부.
  - `test_adopt_run_updates_policy_and_stales_precheck` — `metric='own_em'`, `value=0.25` → `layout_policy['own_em'] == 0.25`, `actions['structural-precheck']['status'] == 'stale'`.
  - `test_adopt_run_rejects_unmeasured_metric_and_bad_value` — metric `label-symbol-own-max` 또는 value 3 → 거부. 같은 내용을 `scope='skill'`로 내면 허용, policy는 그대로.
  - `test_defer_can_be_followed_once_and_final_decisions_cannot` — defer → adopt 허용 → reject 거부.
  - `test_same_decision_id_is_idempotent_only_for_identical_bytes`
  - `test_cli_criterion_list_and_decide` — `run_pack_cli('criterion', 'decide', ...)` 종료 코드 0, 다시 다른 내용으로 1. `criterion list` 출력에 제안 포함.
- [ ] **Step 2: 실패 확인** — `python -m pytest .claude/skills/ec2-review-pack/tests/test_pack_criteria.py -p no:cacheprovider` → FAIL
- [ ] **Step 3: 구현** — 위 Interfaces대로
- [ ] **Step 4: 통과 확인** — PASS, `test_pack_cli.py` PASS
- [ ] **Step 5: Commit** — `feat(review-pack): record user criterion decisions and apply run-scoped thresholds`

### Task 9: 규칙·역할 문서

**Files:**
- Modify: `references/solution-style/cards/circuit-02-svg-port.md:7` 다음 줄, `references/content-rules.md:28,101`, `references/review-prompt.md:39`(+ 개인화 감사·내용 리뷰 절), `references/execution-guide.md:103`, `references/worker-prompt.md:9`, `references/runner-contract.md`(기존 RUN 수정 절), `references/delegation.md`, `references/browser-check.md:78`
- Regenerate: `references/solution-style.md` (`python workbook/learning_style.py build --repo .`)
- Test: `tests/test_skill_files.py`

정해진 문구:
- **라벨-소자 규칙(카드·content-rules·review-prompt·execution-guide에 똑같이):** "라벨과 소자 기호: 자기 소자와 0.3em 이상(화살표 라벨은 0.15em), 다른 소자와 0.6em 이상 띄우고 겹치지 않는다. 어느 소자의 라벨인지 애매하면 `data-label-for`로 소자 id를 적는다. 측정과 판정은 structural-precheck가 한다."
- **review-prompt 분류(감사·리뷰 절 공통):** "측정 목록(라벨-도선, 라벨-소자, 겹침)의 수치는 판정하지 않는다. 측정 결과가 화면과 다르면 `probe-gap` 제안, 측정 목록에 없는 수치 기준은 `new-criterion` 제안으로 `## Proposal` 절과 submission `proposals`에 적는다. 수치가 아닌 판단만 Critical·Important·Minor 결함으로 적는다."
- **worker-prompt:9:** `proposals` 필드 형식 `{kind, rule, metric, observed, proposed, targets, evidence}`(리뷰 역할만)
- **runner-contract:** `criterion list`·`criterion decide`의 JSON 필드와 발행 차단 규칙(defer 허용)
- **delegation:** "메인은 제안을 스스로 결정하지 않는다. 사용자에게 제안별 선택지를 묻고 답한 원문을 `human_request`에 그대로 적는다."
- **browser-check:78:** `symbol_gaps`를 검사 항목에 추가

- [ ] **Step 1: 실패 테스트 작성** — `test_label_symbol_rule_is_shared`: 정해진 라벨-소자 문장이 카드·`content-rules.md`·`review-prompt.md`·`execution-guide.md`·컴파일된 `solution-style.md`에 모두 있는지 확인. `test_review_prompt_routes_numbers_to_proposals`: `## Proposal`, `probe-gap`, `new-criterion`이 있는지 확인.
- [ ] **Step 2: 실패 확인** — `python -m pytest .claude/skills/ec2-review-pack/tests/test_skill_files.py -p no:cacheprovider` → FAIL
- [ ] **Step 3: 문서 수정과 재생성** — 카드를 고치고 `python workbook/learning_style.py lint --repo .` → `style lint PASS`, 그다음 `build --repo .`
- [ ] **Step 4: 통과 확인** — `test_skill_files.py`와 전체 스위트 PASS
- [ ] **Step 5: Commit** — `docs(review-pack): document label-symbol spacing, machine adjudication and criterion proposals`

### Task 10: 전체 검증

- [ ] **Step 1:** 전체 스위트(Global Constraints 명령) PASS. 이어서 `EC2_TEST_CLI=subprocess`, `EC2_TEST_BROWSER=real` 완전 재현 모드로 한 번(`tests/README.md`).
- [ ] **Step 2:** 11개 정리노트(1028~1202)마다 `python .claude/skills/ec2-review-pack/scripts/layout_probe.py <노트> --widths 1280 --themes light --policy <V2 JSON> --out <scratch>`을 돌려 `symbol_gaps`의 고유 라벨 수를 센다. Expected: 전체 150~200건(설계 실측 161건에 ambiguous·unknown-owner 재분류 차이). 1202는 `fig-circuit-s2-divider`의 `ZS` `own` 한 건뿐. 결과를 사용자에게 보고한다.

---

## Part 3 — 1202 노트

### Task 11: 1202 Z_S 라벨 수정 (실행 전 경로 선택 필요)

1202 RUN(`~/.cache/ec2-review-pack/1202-20261203-002921`)은 `complete`라 수정 요청을 받지 않는다. 발행된 확인문제 `.pack/자료_확인문제_1202_Active_Filters/binding.json`의 `logical_inputs`는 노트 HTML·MD·회로 SVG 해시를 고정한다. 실행자는 이 Task 전에 사용자에게 P 또는 R을 받는다.

**경로 P(직접 수정):**
- **Files:** `복습노트/1202/정리노트_1202_Active_Filters.html`(`fig-circuit-s2-divider`의 `Z_S` `<text>`), `복습노트/1202/.assets/figures_1202/fig-circuit-s2-divider.svg`(같은 라벨)
- [ ] **Step 1:** Task 10 Step 2 결과에서 해당 라벨의 `gap_em`(약 0.29)과 소자 위치를 확인한다.
- [ ] **Step 2:** 두 파일의 같은 `<text>` 좌표를 소자에서 멀어지는 방향으로 같은 양만큼 옮긴다. 목표는 0.3em 이상이고 다른 소자·도선과 0.6em 이상이다.
- [ ] **Step 3:** V2 policy로 노트를 다시 재서 `symbol_gaps == []`와 `label_gaps == []`를 확인하고, 독립 SVG를 브라우저 두 테마로 열어 화면을 확인한다.
- [ ] **Step 4:** `binding.json`은 고치지 않는다. 노트·SVG 해시가 확인문제 binding과 달라졌다는 사실을 사용자에게 보고한다.
- [ ] **Step 5:** 사용자가 커밋을 요청하면 `fix(1202): move Z_S label clear of its impedance symbol`

**경로 R(새 RUN):** Part 1·2가 병합된 뒤 `pack_cli.py init --repo <REPO> --range 1202`로 병렬 RUN을 새로 시작한다. 이전 설명 백업과 발행 흐름은 기존 계약대로 진행한다. 이 계획 밖의 일반 실행이다.
