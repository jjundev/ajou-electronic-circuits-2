# Solution-Style Atomic Rule Cards & Brief Slicing Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 109KB 단일 산문 `.claude/skills/ec2-review-pack/references/solution-style.md`를 표준 라이브러리 전용 `registry.json` + 35줄 이하 고정 4칸 원자 서브카드(`cards/*.md`) 체계로 전환하고, 기존 단일 파일 계약을 자동 컴파일 산출물로 보존하면서 서브에이전트에게는 문항·역할별 3~6KB 슬라이스 브리프와 보수적 자동 비적용(`[auto-router]`) 선채움을 제공한다.

**Architecture:** `.claude/skills/ec2-review-pack/references/solution-style/registry.json`과 `cards/*.md`를 단일 진실 원본으로 두고, `workbook/learning_style.py`가 스키마 검증(`lint`), 기존 경로 `references/solution-style.md`로의 결정론적 컴파일(`build`), 물리적 표면 신호 기반 보수적 라우팅 및 브리프 조립을 모두 Python 표준 라이브러리만으로 수행한다. `ec2-problem-explain`의 `extract`/`build`는 문항별 브리프(`style-briefs/pN.md`) 생성 및 명백한 비적용 규칙(`FREQ-01`·`02`, 순수 정성 문항의 `UNIT-01`·`CALC-02`) 선채움을 수행하고, `ec2-review-pack`(`style_brief_contract = 1`)은 비회로 워커의 프로필 로딩을 면제하며 노트·SVG·문항 작성자에게 각각의 슬라이스 브리프를 전달한다.

**Tech Stack:** Python 3.10+ 표준 라이브러리 (`json`, `re`, `hashlib`, `pathlib`, `argparse`), `pytest` / `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-01-solution-style-cards-design.md`

## Global Constraints

- `workbook/learning_style.py`는 반드시 **Python 3.10+ 표준 라이브러리만** 사용한다 (`import yaml`, `import tomllib` 절대 금지 — `manifest.py`·`check_html.py`의 stdlib 전용 계약 준수).
- 비-테스트 `.py` 파일의 모든 텍스트 파일 쓰기(`write_text`, `open(..., 'w')`)에는 반드시 `encoding='utf-8', newline='\n'`을 명시하고 서브프로세스 Python 호출에는 `sys.executable`만 사용한다 (`tests/test_host_portability.py` 강제).
- `.claude/skills/ec2-review-pack/references/solution-style.md`는 심볼릭 링크로 대체하지 않고 `learning_style.py build`가 만드는 실제 정규 파일로 유지한다 (`epe_source.py`의 심볼릭 링크 입력 차단 준수).
- 상위 14개 규칙 ID와 순서(`UNIT-01`, `CALC-01`, `CALC-02`, `CIRCUIT-01`, `CIRCUIT-02`, `GAIN-01`, `DEGEN-01`, `SCALE-01`, `BIAS-01`, `NOTATION-01`, `EXPLAIN-01`, `CORRECT-01`, `FREQ-01`, `FREQ-02`)는 그대로 유지한다.
- 서브카드(`cards/*.md`, `00-preamble.md` 제외)는 최대 **35줄** 이내이며 필수 4칸 불릿(`- **조건:**`, `- **규칙:**`, `- **패턴:**`, `- **검수:**`)과 `❌`·`✅` 예시를 포함해야 하고, 고고학 표지(`- **관찰:**`, `- **확신도:**`, `## 변경 이력`, `## 내부 리뷰어 부록`)를 포함할 수 없다.
- `circuit-02-svg-port.md` 본문에는 `.claude/skills/ec2-review-pack/tests/test_skill_files.py:133` 호환을 위해 `"위치 표시 예외"` 문구를 반드시 포함한다.
- `registry.json`이 없는 임시 테스트 저장소(`tmp_path`에 `solution-style.md` 단일 파일만 생성하는 기존 테스트 픽스처)에서는 기존 단일 파일 동작으로 폴백하여 기존 테스트 20개를 깨뜨리지 않는다.
- 기발행 `복습노트/0902`~`1127` 산출물과 교과서·기출 원본 MD 798개는 수정하지 않는다.

## Review Focus

1. **다중 장 기출문제에서 일부 소문항만 커패시터를 다루는 경우** (예: `2023-1_중간-Q1`처럼 `textbook_chapters: [10, 11]`, `section` 없음, 소문항 (2)에 Miller 용량 등장): `FREQ-01`·`FREQ-02`가 누락 없이 활성으로 분류되어야 하며 `auto_not_applicable`로 빠져서는 안 된다. → Task 3 `test_router_includes_freq_on_multichapter_exam_or_capacitor_symbol`.
2. **서브카드 `패턴` 예시 안의 코드 펜스에 `### FAKE-01`이 있거나 코드 펜스가 닫히지 않은 경우**: 정상 펜스 내부의 `###`는 규칙 제목으로 오인되지 않아야 하며, 닫히지 않은 코드 펜스는 뒤따르는 카드를 삼키기 전에 `lint_style`이 즉시 거부해야 한다. → Task 1 `test_lint_rejects_unclosed_code_fence_and_ignores_fenced_headings`.
3. **수식 첨자 숫자(`$M_1$`, `$Q_2$`, `$r_{o1}$`)만 있는 순수 정성·기호 문항**: 첨자 숫자를 수치 입력으로 오판하지 않고 `numeric` 비활성(`UNIT-01`·`CALC-02` 자동 `not_applicable`)으로 분류하되, 실제 숫자·`=`·`%`·`\approx`가 하나라도 있으면 즉시 `numeric`을 켜야 한다. → Task 3 `test_numeric_signal_ignores_subscript_digits_but_catches_real_values`.
4. **`[auto-router]`가 일부 규칙을 선채움한 직후 리뷰어 검토 없이 `publish`를 시도하는 경우**: 선채움은 비적용 칸만 채울 뿐 `item['status'] == 'not_run'`과 나머지 활성 규칙 빈칸이 남아 있으므로 `publish_explanation`이 반드시 차단되어야 한다. → Task 4 `test_prefilled_audit_still_blocks_publish_until_reviewer_completes_active_rules`.
5. **병렬 복습팩에서 문항별 `style-briefs/pN.md` 생성 시 `explain-blind-pN` 봉인 오염 방지**: 브리프 파일이 `sealed/pN/` 폴더 내부에 들어가면 블라인드 검산자의 입력 무결성 검사(`test_pack_graph.py:750`)가 깨지고 힌트가 노출되므로 반드시 `sealed/` 외부(`style-briefs/pN.md`)에 분리 저장해야 한다. → Task 5 `test_style_brief_contract_slices_workers_without_polluting_blind_sealed_dir`.

---

## File Structure

- **Created:**
  - `docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md` — 기존 `solution-style.md`에서 분리한 손풀이 관찰 표, 적용 예시 6개, 내부 리뷰어 부록, `CORRECT-01` 문항별 오기 사례 11건, 변경 이력 아카이브.
  - `.claude/skills/ec2-review-pack/references/solution-style/registry.json` — 14개 상위 규칙과 서브카드 메타데이터·신호·표면 매핑 정의(표준 라이브러리 JSON).
  - `.claude/skills/ec2-review-pack/references/solution-style/cards/00-preamble.md` 및 25개 서브카드 `.md` — 각 35줄 이하, 4칸 규격의 원자 규칙 카드 원본.
- **Modified:**
  - `workbook/learning_style.py` — 레지스트리 로더, 카드 스키마 린터(`lint`), `solution-style.md` 컴파일러(`build`), 동기화 검증, 표면 신호 라우터 및 브리프 조립 함수/CLI 추가.
  - `.claude/skills/ec2-review-pack/references/solution-style.md` — `learning_style.py build`로 생성된 경량 컴파일 산출물로 교체.
  - `.claude/skills/ec2-problem-explain/scripts/epe_source.py`, `epe_contract.py`, `epe_cli.py` — `extract` 시 문항별 슬라이스 브리프·라우팅 JSON 생성 및 `build` 시 보수적 `auto_not_applicable` 선채움.
  - `.claude/skills/ec2-problem-explain/SKILL.md`, `references/authoring.md`, `references/verification.md` — 본문 중복 규칙 제거 및 슬라이스 브리프 참조 지시 반영.
  - `.claude/skills/ec2-review-pack/scripts/pack_flow.py`, `pack_parallel.py` — `style_brief_contract = 1` 도입, 비회로 워커 프로필 면제, 노트·SVG·문항 작성자 슬라이스 브리프 주입.
  - `.claude/skills/ec2-review-pack/references/worker-prompt.md`, `content-rules.md`, `review-prompt.md` 및 `.claude/skills/ec2-update-solution-style/SKILL.md` — `style_brief` 열람 규칙과 카드 기반 업데이트·린트·빌드 절차 반영.
  - `workbook/tests/test_learning_style.py`, `.claude/skills/ec2-problem-explain/tests/test_personalized_pipeline.py`, `.claude/skills/ec2-review-pack/tests/test_parallel_pack_integration.py` — 각 태스크 단위·통합 회귀 테스트 추가.

---

### Task 1: Registry Schema, Card Linter, and Deterministic Compiler (`workbook/learning_style.py`)

**Files:**
- Modify: `workbook/learning_style.py:16-166`
- Test: `workbook/tests/test_learning_style.py`

**Interfaces:**
- Consumes: Python 3.10+ stdlib (`argparse`, `hashlib`, `json`, `pathlib`, `re`, `sys`, `typing`).
- Produces in `workbook/learning_style.py`:
  - `STYLE_DIR: str = '.claude/skills/ec2-review-pack/references/solution-style'`
  - `REGISTRY_PATH: str = '.claude/skills/ec2-review-pack/references/solution-style/registry.json'`
  - `has_registry(repo: Path) -> bool`
  - `load_registry(repo: Path) -> dict` (raises `LearningStyleError` on malformed JSON or schema violations)
  - `lint_style(repo: Path, *, check_compiled: bool = True) -> list[str]`
  - `build_style_markdown(repo: Path) -> str`
  - `write_compiled_style(repo: Path) -> Path`
  - Updated `read_style(repo: Path) -> StyleSnapshot`: returns existing `{'path': STYLE_PATH, 'sha256': ..., 'rule_ids': [...]}`; if `has_registry(repo)` is `True` and `(repo / STYLE_PATH).read_bytes() != build_style_markdown(repo).encode('utf-8')`, raises `LearningStyleError('규칙 카드와 solution-style.md 동기화 불일치: build 필요')`.
  - CLI subcommands: `learning_style.py lint --repo <PATH>` and `learning_style.py build --repo <PATH>`.

- [ ] **Step 1: Write failing unit tests for card linting, unclosed fences, deterministic LF build, and drift detection**

Append to `workbook/tests/test_learning_style.py`:

```python
from learning_style import (
    REGISTRY_PATH,
    STYLE_PATH,
    build_style_markdown,
    has_registry,
    lint_style,
    write_compiled_style,
)


def write_registry_repo(tmp_path, *, card_body=None, max_lines=35, history_exists=True):
    base = tmp_path / '.claude/skills/ec2-review-pack/references/solution-style'
    cards = base / 'cards'
    cards.mkdir(parents=True)
    if history_exists:
        hist = tmp_path / 'docs/learning/solution-style-updates/2026-10-21-note.md'
        hist.parent.mkdir(parents=True)
        hist.write_text('# Archive\n', encoding='utf-8', newline='\n')
    (cards / '00-preamble.md').write_text('# 전자회로2 개인 풀이 방식\n\n공통 원칙.\n', encoding='utf-8', newline='\n')
    default_body = (
        '#### unit-01: 공학 단위\n'
        '- **조건:** 수치 계산이 있는 문항.\n'
        '- **규칙:** V·mA·kΩ·mS 단위를 유지한다.\n'
        '- **패턴:**\n'
        '  - ❌ `100e-6 * 5000`\n'
        '  - ✅ `0.1 mA * 5 kΩ = 0.5 V`\n'
        '- **검수:** 단위 환산 인자 $10^3$ 누락이 없는가?\n'
    )
    (cards / 'unit-01.md').write_text(card_body or default_body, encoding='utf-8', newline='\n')
    registry = {
        'schema_version': 2,
        'version_date': '2026-12-01',
        'max_card_lines': max_lines,
        'preamble': 'cards/00-preamble.md',
        'rules': [{
            'id': 'UNIT-01',
            'title': '공학 단위와 환산',
            'auto_na_signal': 'numeric',
            'cards': [{
                'card_id': 'unit-01',
                'file': 'cards/unit-01.md',
                'surfaces': ['explain', 'note', 'pdf'],
                'signals': ['numeric'],
                'history_refs': ['docs/learning/solution-style-updates/2026-10-21-note.md'],
            }],
        }],
    }
    (tmp_path / REGISTRY_PATH).write_text(json.dumps(registry, ensure_ascii=False, indent=2) + '\n',
                                          encoding='utf-8', newline='\n')
    return tmp_path


def test_build_is_deterministic_lf_and_read_style_detects_registry_drift(tmp_path):
    repo = write_registry_repo(tmp_path)
    assert has_registry(repo) is True
    out = write_compiled_style(repo)
    assert b'\r\n' not in out.read_bytes()
    assert lint_style(repo) == []
    snap = read_style(repo)
    assert snap['rule_ids'] == ['UNIT-01']
    # Mutating a source card without rebuilding must fail read_style/check_style
    card = repo / '.claude/skills/ec2-review-pack/references/solution-style/cards/unit-01.md'
    card.write_text(card.read_text(encoding='utf-8') + '<!-- drift -->\n', encoding='utf-8', newline='\n')
    with pytest.raises(LearningStyleError, match='동기화 불일치'):
        read_style(repo)


def test_lint_rejects_oversized_card_missing_slots_and_archaeology(tmp_path):
    repo = write_registry_repo(tmp_path, max_lines=5)
    errors = lint_style(repo, check_compiled=False)
    assert any('35' in e or '줄' in e for e in errors)

    bad_card = '#### unit-01: 제목\n- **관찰:** 과거 필기\n- **조건:** c\n'
    repo2 = write_registry_repo(tmp_path / 'r2', card_body=bad_card, history_exists=False)
    errors2 = lint_style(repo2, check_compiled=False)
    assert any('관찰' in e for e in errors2)
    assert any('패턴' in e for e in errors2)
    assert any('history_refs' in e for e in errors2)


def test_lint_rejects_unclosed_code_fence_and_ignores_fenced_headings(tmp_path):
    fenced_ok = (
        '#### unit-01: 공학 단위\n'
        '- **조건:** 수치 문항.\n'
        '- **규칙:** 단위를 유지한다.\n'
        '- **패턴:**\n'
        '  - ❌ 나쁜 예\n'
        '  - ✅ 좋은 예:\n'
        '```md\n'
        '### FAKE-99: 코드 펜스 안 가짜 규칙\n'
        '```\n'
        '- **검수:** 단위가 맞는가?\n'
    )
    repo = write_registry_repo(tmp_path / 'ok', card_body=fenced_ok)
    write_compiled_style(repo)
    assert lint_style(repo) == []
    assert read_style(repo)['rule_ids'] == ['UNIT-01']

    unclosed = fenced_ok.replace('```\n- **검수:**', '- **검수:**')
    repo_bad = write_registry_repo(tmp_path / 'bad', card_body=unclosed)
    assert any('코드 펜스' in e for e in lint_style(repo_bad, check_compiled=False))
```

- [ ] **Step 2: Run pytest to verify the new tests fail**

Run: `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -k "registry or unclosed_code_fence or oversized" -v`
Expected: FAIL with `ImportError: cannot import name 'REGISTRY_PATH' from 'learning_style'`.

- [ ] **Step 3: Implement registry loader, card linter, compiler, sync check, and CLI `lint`/`build` in `workbook/learning_style.py`**

Implement using stdlib only (`json`, `re`, `hashlib`, `pathlib`, `argparse`) with `encoding='utf-8', newline='\n'` on all writes:
- `lint_style(repo, *, check_compiled=True)`:
  - Validates `registry.json` (`schema_version == 2`, `max_card_lines == 35`, non-empty `rules`, each rule ID matches `^[A-Z][A-Z0-9]*-[0-9]{2}$` with no duplicates, `auto_na_signal in (None, 'numeric', 'freq')`).
  - Validates `preamble` file exists and has balanced fences.
  - For each sub-card in `rule['cards']`: checks `surfaces <= VALID_SURFACES`, `signals <= VALID_SIGNALS` (non-empty), `history_refs` files exist inside `repo`, card file exists, line count `<= max_card_lines`, first line starts with `f"#### {card['card_id']}: "`, all `REQUIRED_CARD_SLOTS` appear outside code fences, `'❌'` and `'✅'` appear in the card, none of `FORBIDDEN_CARD_MARKERS` appear, no `### ` H3 heading appears outside code fences inside a sub-card, and code fences (` ``` ` / `~~~`) are properly closed.
  - If `check_compiled` is `True`, verifies `(repo / STYLE_PATH)` exists and its bytes equal `build_style_markdown(repo).encode('utf-8')`.
- `build_style_markdown(repo)`:
  - Starts with `<!-- AUTO-GENERATED FROM .claude/skills/ec2-review-pack/references/solution-style/registry.json — DO NOT EDIT DIRECTLY -->\n`, followed by `preamble` content, `\n## 적용 규칙\n`, and for each rule in `registry['rules']`: `\n### {rule['id']}: {rule['title']}\n\n` + joined sub-card contents + deduplicated relative Markdown links (`[근거 기록](../../../../{ref})`) for `history_refs`, ending with a single `\n`.
- `CLI`: add `lint` (`--repo`) and `build` (`--repo`) subparsers to `main()`.

- [ ] **Step 4: Run `workbook/tests/test_learning_style.py` and `tests/test_host_portability.py` to verify PASS**

Run: `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py tests/test_host_portability.py -q`
Expected: PASS (all existing 29 tests + new tests + host portability AST checks pass).

- [ ] **Step 5: Commit Task 1**

```powershell
git add workbook/learning_style.py workbook/tests/test_learning_style.py
git commit -m "feat(style): add stdlib card registry linter and deterministic compiler"
```

---

### Task 2: Migrate 109KB `solution-style.md` into Archive + `registry.json` + 25 Atomic Cards

**Files:**
- Create: `docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md`
- Create: `.claude/skills/ec2-review-pack/references/solution-style/registry.json`
- Create: `.claude/skills/ec2-review-pack/references/solution-style/cards/00-preamble.md` and 25 sub-card `.md` files listed in Spec §1
- Modify: `.claude/skills/ec2-review-pack/references/solution-style.md` (via `learning_style.py build`)
- Test: `workbook/tests/test_learning_style.py`, `.claude/skills/ec2-review-pack/tests/test_skill_files.py`, `.claude/skills/ec2-problem-explain/tests/test_skill_files.py`

**Interfaces:**
- Consumes: `lint_style`, `write_compiled_style`, `read_style` from Task 1.
- Produces:
  - Complete `registry.json` + 26 `.md` files (`00-preamble.md` + 25 sub-cards) preserving the exact 14 parent rule IDs: `['UNIT-01', 'CALC-01', 'CALC-02', 'CIRCUIT-01', 'CIRCUIT-02', 'GAIN-01', 'DEGEN-01', 'SCALE-01', 'BIAS-01', 'NOTATION-01', 'EXPLAIN-01', 'CORRECT-01', 'FREQ-01', 'FREQ-02']`.
  - Compiled `.claude/skills/ec2-review-pack/references/solution-style.md` (`< 48,000` bytes, down from `109,336` bytes, containing `"위치 표시 예외"`).

- [ ] **Step 1: Write the failing repo-migration verification test**

Append to `workbook/tests/test_learning_style.py`:

```python
REPO_ROOT = Path(__file__).resolve().parents[2]
EXPECTED_FOURTEEN_IDS = [
    'UNIT-01', 'CALC-01', 'CALC-02', 'CIRCUIT-01', 'CIRCUIT-02',
    'GAIN-01', 'DEGEN-01', 'SCALE-01', 'BIAS-01', 'NOTATION-01',
    'EXPLAIN-01', 'CORRECT-01', 'FREQ-01', 'FREQ-02',
]


def test_real_repo_registry_passes_lint_and_preserves_fourteen_rule_ids():
    assert has_registry(REPO_ROOT) is True
    assert lint_style(REPO_ROOT) == []
    snap = read_style(REPO_ROOT)
    assert snap['rule_ids'] == EXPECTED_FOURTEEN_IDS
    compiled_bytes = (REPO_ROOT / STYLE_PATH).read_bytes()
    assert len(compiled_bytes) < 48_000
    assert '위치 표시 예외' in compiled_bytes.decode('utf-8')
```

- [ ] **Step 2: Run pytest to verify it fails before migration**

Run: `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py::test_real_repo_registry_passes_lint_and_preserves_fourteen_rule_ids -v`
Expected: FAIL with `assert has_registry(REPO_ROOT) is True` (`False`).

- [ ] **Step 3: Archive historical sections and author `registry.json` + `00-preamble.md` + 25 atomic cards, then run `build` & `lint`**

1. Move the observation source table (`H0909`..`H0923`), worked examples (`E9.05`..`P9.30`), internal reviewer appendix (`## 내부 리뷰어 부록`), `CORRECT-01`'s 11 problem-specific notes, and `## 변경 이력` verbatim into `docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md`.
2. Author `00-preamble.md` (core approximations $g_mr_o\gg1, g_mR_e\gg1$, concise solving priority 1–6, concise explanation order, one-equation-per-row rule) and the 25 sub-cards (`<= 35` lines each, 4 mandatory slots `조건`·`규칙`·`패턴`·`검수` with crisp `❌` vs `✅` LaTeX/SVG examples, preserving every active circuit/SVG/math rule without prose bloat; include `"위치 표시 예외"` in `circuit-02-svg-port.md`).
3. Set `auto_na_signal` in `registry.json` to `"numeric"` on `UNIT-01` and `CALC-02`, `"freq"` on `FREQ-01` and `FREQ-02`, and `null` on the remaining 10 parent rules. Assign accurate `surfaces` (`"note"` omitted on problem-only layout rules if any; `"svg"` included ONLY on `circuit-02-svg-port` and `notation-01-svg-font`; final review F6 added `freq-02-cap-table`, which holds the FREQ-02 SVG drawing rules) and `signals` per Spec §1–§2.
4. Run `python workbook/learning_style.py build --repo .` and `python workbook/learning_style.py lint --repo .`.

- [ ] **Step 4: Run migration & skill link/contract test suites to verify PASS**

Run:
```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -q
python -B -m pytest -p no:cacheprovider .claude/skills/ec2-review-pack/tests/test_skill_files.py -q
python -B -m pytest -p no:cacheprovider .claude/skills/ec2-problem-explain/tests/test_skill_files.py -q
```
Expected: All 3 test suites PASS (`style lint PASS`, link reachability in `ec2-review-pack/tests/test_skill_files.py` resolves every `../../../../docs/...` link).

- [ ] **Step 5: Commit Task 2**

```powershell
git add docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md .claude/skills/ec2-review-pack/references/solution-style .claude/skills/ec2-review-pack/references/solution-style.md workbook/tests/test_learning_style.py
git commit -m "refactor(style): decompose solution-style into 25 atomic rule cards and archive observations"
```

---

### Task 3: Conservative Surface-Signal Router & Role/Surface Brief Compiler (`workbook/learning_style.py`)

**Files:**
- Modify: `workbook/learning_style.py`
- Test: `workbook/tests/test_learning_style.py`

**Interfaces:**
- Consumes: `load_registry`, `has_registry`, `STYLE_PATH` from Task 1; real cards from Task 2.
- Produces in `workbook/learning_style.py`:
  - `class ProblemStyleRoute(TypedDict)`: `signals: list[str]`, `card_ids: list[str]`, `active_rule_ids: list[str]`, `auto_not_applicable: dict[str, str]`
  - `extract_problem_signals(meta: dict, sections: list[tuple[str, str]]) -> set[str]`
  - `route_problem_style(repo: Path, meta: dict, sections: list[tuple[str, str]]) -> ProblemStyleRoute`
  - `compile_problem_brief(repo: Path, route: ProblemStyleRoute, *, role: Literal['author', 'reviewer'] = 'author', problem_label: str = '') -> str`
  - `compile_pack_reviewer_brief(repo: Path, routes: dict[str, ProblemStyleRoute]) -> str`
  - `compile_surface_brief(repo: Path, surface: Literal['note', 'svg']) -> str` (falls back to `(repo / STYLE_PATH).read_text('utf-8')` if `not has_registry(repo)`)
  - CLI subcommand: `learning_style.py compile-surface --repo <PATH> --surface <note|svg> --out <OUT>`

- [ ] **Step 1: Write failing router & brief-slicing tests covering Review Focus #1 and #3**

Append to `workbook/tests/test_learning_style.py`:

```python
from learning_style import (
    compile_problem_brief,
    compile_surface_brief,
    extract_problem_signals,
    route_problem_style,
)


def test_router_excludes_freq_on_dc_cascode_and_keeps_core_rules():
    meta = {'id': 'P9.14', 'kind': '장말문제', 'number': '9.14', 'section': '9.1.1 전류원으로서의 캐스코드'}
    sections = [
        ('조건', '- $I_D = 0.5\\ \\text{mA}$, $\\mu_n C_{ox} = 100\\ \\mu\\text{A/V}^2$'),
        ('구할 것', '- 출력 저항 $R_{out}$을 구하라.'),
        ('회로', '```spice\nM1 out g1 x 0 nmos\nM2 x g2 0 0 nmos\n```'),
    ]
    route = route_problem_style(REPO_ROOT, meta, sections)
    assert 'mos' in route['signals'] and 'numeric' in route['signals']
    assert 'freq' not in route['signals']
    assert set(route['auto_not_applicable']) == {'FREQ-01', 'FREQ-02'}
    brief = compile_problem_brief(REPO_ROOT, route, role='author', problem_label='p1 (P9.14)')
    assert 'freq-01' not in brief and 'freq-02' not in brief
    assert len(brief.encode('utf-8')) < 20_000


def test_router_includes_freq_on_multichapter_exam_or_capacitor_symbol():
    # Review Focus #1: exam without `section`, mixing ch10 & ch11, Miller cap only in subpart (2)
    meta = {'id': '2023-1_중간-Q1', 'kind': '기출', 'textbook_chapters': [10, 11]}
    sections = [
        ('조건', '- 대칭 차동 증폭기 회로이다.'),
        ('구할 것', '- (1) 공통 모드 제거 원리를 설명하라.\n- (2) 입력 Miller 커패시턴스를 설명하라.'),
        ('회로 — 없음 (서술형)', ''),
    ]
    route = route_problem_style(REPO_ROOT, meta, sections)
    assert {'freq', 'diff_mirror', 'mos', 'bjt'} <= set(route['signals'])
    assert 'FREQ-01' not in route['auto_not_applicable']
    assert 'FREQ-02' not in route['auto_not_applicable']


def test_numeric_signal_ignores_subscript_digits_but_catches_real_values():
    # Review Focus #3: $M_1$, $Q_2$, $r_{o1}$ subscripts must NOT trigger numeric
    qual_meta = {'id': 'P9.01', 'kind': '장말문제', 'section': '9.1 Cascode'}
    qual_sections = [
        ('조건', '- 트랜지스터 $M_1$, $M_2$가 포화 영역에서 동작하고 $r_{o1}, r_{o2}$는 유한하다.'),
        ('구할 것', '- 소신호 출력 저항 $R_{out}$의 기호식을 유도하라.'),
        ('회로', '```spice\nM1 out g1 s1 0 nmos\n```'),
    ]
    qual_route = route_problem_style(REPO_ROOT, qual_meta, qual_sections)
    assert 'numeric' not in qual_route['signals']
    assert {'UNIT-01', 'CALC-02'} <= set(qual_route['auto_not_applicable'])

    num_sections = [('조건', '- $I_{D1} = 1\\ \\text{mA}$'), ('구할 것', '- $g_{m1}$을 구하라.')]
    num_route = route_problem_style(REPO_ROOT, qual_meta, num_sections)
    assert 'numeric' in num_route['signals']
    assert 'UNIT-01' not in num_route['auto_not_applicable']


def test_surface_brief_svg_contains_only_svg_cards():
    svg_brief = compile_surface_brief(REPO_ROOT, 'svg')
    assert 'notation-01-svg-font' in svg_brief
    assert 'circuit-02-svg-port' in svg_brief
    assert 'freq-01' not in svg_brief
    assert len(svg_brief.encode('utf-8')) < 8_000
```

- [ ] **Step 2: Run pytest to verify the router tests fail**

Run: `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -k "router or numeric_signal or surface_brief" -v`
Expected: FAIL with `ImportError: cannot import name 'compile_problem_brief'`.

- [ ] **Step 3: Implement `extract_problem_signals`, `route_problem_style`, and brief compilers in `workbook/learning_style.py`**

Key signal rules (stdlib `re` only):
- Extract chapter numbers from `meta.get('textbook_chapters', ())` and leading integer of `str(meta.get('section', ''))` (`r'^(\d+)\.'`).
- Separate `spice_text` (fenced ```` ```spice ```` block inside `회로` section, if any) from prose/math text (`원문`, `조건`, `구할 것`, and `meta.get('selection', {})`).
- `numeric`: check `조건` + `구할 것` + `원문` ONLY (never `book_page`/`pdf_page`/SPICE node numbers!). Strip subscript/superscript tokens `_[A-Za-z0-9]+`, `_\{[^{}]*\}`, `\^[A-Za-z0-9]+`, and identifier suffixes `[A-Za-z]\d+` (`M1`, `Q2`, `R1`) before matching `r'=|%|\\approx|≈|(?<![A-Za-z\\])\d'`.
- `mos` / `bjt`: detect from `spice_text` (`(?m)^\s*M\S+|\b(?:nmos|pmos)\b` vs `(?m)^\s*Q\S+|\b(?:npn|pnp)\b`) and prose/math (`MOS|NMOS|PMOS|V_\{?(?:GS|TH|ov|DS)|W/L|\\mu_[np]|\bM_?\d` vs `BJT|바이폴라|\\beta|V_\{?(?:BE|CB|CE|A)|r_\\pi|\bQ_?\d`). If NEITHER `mos` nor `bjt` matches, add BOTH `'mos'` and `'bjt'` (conservative fallback).
- `freq`, `feedback`, `diff_mirror`: match exact chapter numbers and regexes from Spec §2.
- Always include `'always'`, `'circuit'`, `'svg'` in problem routes so SVG rules are available whenever an author draws a circuit.
- `compile_problem_brief(..., role)`: includes `00-preamble.md` (for `'author'` and `'reviewer'`) + matching `explain` surface cards whose `signals` intersect `route['signals']`.
- `compile_surface_brief(repo, surface)`: for `'svg'`, includes ONLY cards with `'svg'` in `surfaces` (no preamble bloat); for `'note'`, includes `00-preamble.md` + all cards with `'note'` in `surfaces`. If `not has_registry(repo)`, returns `(repo / STYLE_PATH).read_text(encoding='utf-8')`.

- [ ] **Step 4: Run `workbook/tests/test_learning_style.py` and `tests/test_host_portability.py` to verify PASS**

Run: `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py tests/test_host_portability.py -q`
Expected: PASS.

- [ ] **Step 5: Commit Task 3**

```powershell
git add workbook/learning_style.py workbook/tests/test_learning_style.py
git commit -m "feat(style): add conservative surface-signal router and brief compiler"
```

---

### Task 4: Wire Sliced Problem Briefs & Conservative Auto-`not_applicable` into `ec2-problem-explain`

**Files:**
- Modify: `.claude/skills/ec2-problem-explain/scripts/epe_shared.py:45-48`
- Modify: `.claude/skills/ec2-problem-explain/scripts/epe_source.py:246-287`
- Modify: `.claude/skills/ec2-problem-explain/scripts/epe_contract.py:114-128`
- Modify: `.claude/skills/ec2-problem-explain/scripts/epe_cli.py:45-58, 146-150`
- Modify: `.claude/skills/ec2-problem-explain/SKILL.md`, `references/authoring.md`, `references/verification.md`
- Test: `.claude/skills/ec2-problem-explain/tests/test_personalized_pipeline.py`, `test_learning_style_flow.py`, `test_skill_files.py`, `test_sync.py`

**Interfaces:**
- Consumes: `has_registry`, `route_problem_style`, `compile_problem_brief`, `compile_pack_reviewer_brief` from `workbook/learning_style.py` (Task 3).
- Produces:
  - `epe_source.write_style_bundle(repo: Path, pack: SourcePack, folder: Path) -> dict | None`: when `has_registry(repo)` is `True`, loads each `md_path(repo, p.workbook_id)` via `load_problem`, writes `folder / 'style-routing.json'`, `folder / 'style-briefs' / f'{p.id}.md'`, and `folder / 'style-briefs' / 'reviewer.md'`, returning the routing dict; when `has_registry(repo)` is `False`, writes nothing and returns `None`.
  - `epe_contract.initial_reviews(pack, fragments, *, routing: dict | None = None) -> dict`: pre-fills `disposition: 'not_applicable'` and `evidence: f'[auto-router] {reason}'` for `routing['problems'][p.id]['auto_not_applicable']` while keeping `item['status'] = 'not_run'` and `item['reviewer'] = ''`.

- [ ] **Step 1: Write failing integration tests in `.claude/skills/ec2-problem-explain/tests/test_personalized_pipeline.py` (including Review Focus #4 & historical rerender)**

Append tests to `.claude/skills/ec2-problem-explain/tests/test_personalized_pipeline.py` using a helper that copies `.claude/skills/ec2-review-pack/references/solution-style` alongside `solution-style.md` into `make_repo(...)`:

```python
def make_registry_repo(tmp_path, *, ids=('E9.05',)):
    import shutil
    from _util import make_repo, REPO
    repo = make_repo(tmp_path / 'repo', ids=ids)
    src_dir = REPO / '.claude/skills/ec2-review-pack/references/solution-style'
    dst_dir = repo / '.claude/skills/ec2-review-pack/references/solution-style'
    shutil.copytree(src_dir, dst_dir)
    return repo


def test_extract_with_registry_writes_sliced_briefs_and_prefills_only_auto_na(tmp_path):
    from epe_cli import extract, load_run, build, load_fragments
    from _util import concise_fragment
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    folder = item['folder']
    routing = json.loads((folder / 'style-routing.json').read_text(encoding='utf-8'))
    assert set(routing['problems']['p1']['auto_not_applicable']) == {'FREQ-01', 'FREQ-02'}
    p1_brief = (folder / 'style-briefs/p1.md').read_text(encoding='utf-8')
    assert 'freq-01' not in p1_brief and 'unit-01' in p1_brief
    assert (folder / 'style-briefs/reviewer.md').is_file()

    p = item['pack'].problems[0]
    (folder / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    build(item, load_fragments(item))
    review = json.loads((folder / 'review.json').read_text(encoding='utf-8'))
    audit_item = review['learning_style_audit']['items'][f'p1:{p.subparts[0]}']
    assert audit_item['status'] == 'not_run' and audit_item['reviewer'] == ''
    assert audit_item['rules']['FREQ-01']['disposition'] == 'not_applicable'
    assert audit_item['rules']['FREQ-01']['evidence'].startswith('[auto-router]')
    assert audit_item['rules']['UNIT-01']['evidence'] == ''


def test_prefilled_audit_still_blocks_publish_until_reviewer_completes_active_rules(tmp_path):
    # Review Focus #4
    from epe_cli import extract, load_run, build, load_fragments, load_artifacts
    from epe_publish import publish_explanation
    from epe_types import ExplainError
    from _util import concise_fragment
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    p = item['pack'].problems[0]
    (item['folder'] / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    fragments = load_fragments(item)
    build(item, fragments)
    artifacts = load_artifacts(item)
    review = json.loads((item['folder'] / 'review.json').read_text(encoding='utf-8'))
    for kind in ('source_visual', 'browser', 'content', 'independent'):
        review[kind]['status'] = 'pass'
        review[kind]['reviewer'] = 'qa'
        review[kind]['evidence'] = 'checked'
        for sub in review[kind].get('items', {}).values():
            sub.update(status='pass', reviewer='qa', evidence='checked', method='sympy', conclusion='match')
    with pytest.raises(ExplainError, match='개인화'):
        publish_explanation(item['pack'], artifacts, fragments, review, item['pack'].folder, tmp_path / 'bak', repo)


def test_rerender_after_card_edit_resets_approval_without_crash(tmp_path):
    import shutil
    from epe_cli import extract, load_run, build, load_fragments, load_artifacts, rerender
    from _util import approved, concise_fragment
    from learning_style import write_compiled_style
    repo = make_registry_repo(tmp_path, ids=('P10.02',))
    run1 = tmp_path / 'run1'
    assert extract(repo, '1007', run1) == 0
    item = load_run(run1)[0]
    for p in item['pack'].problems:
        (item['folder'] / 'explanations' / f'{p.id}.html').write_text(concise_fragment(p), encoding='utf-8')
    fragments = load_fragments(item)
    build(item, fragments)
    artifacts = load_artifacts(item)
    reviews = approved(item['pack'], fragments, artifacts)
    shutil.copytree(artifacts.html.parent, item['pack'].folder, dirs_exist_ok=True)
    data = item['pack'].folder / artifacts.manifest.relative_to(artifacts.html.parent).parent
    (data / 'validation.json').write_text(json.dumps(reviews), encoding='utf-8')

    # Edit a rule card and rebuild solution-style.md, then rerender the older published pack
    card = repo / '.claude/skills/ec2-review-pack/references/solution-style/cards/unit-01.md'
    card.write_text(card.read_text(encoding='utf-8').replace('공학 단위', '공학 단위 개정'), encoding='utf-8', newline='\n')
    write_compiled_style(repo)
    run2 = tmp_path / 'run2'
    assert rerender(repo, '1007', run2) == 0
    rebuilt = json.loads((load_run(run2)[0]['folder'] / 'review.json').read_text(encoding='utf-8'))
    assert rebuilt['content']['status'] == 'not_run'
```

- [ ] **Step 2: Run pytest to verify the new EPE tests fail**

Run: `python -B -m pytest -p no:cacheprovider .claude/skills/ec2-problem-explain/tests/test_personalized_pipeline.py -k "extract_with_registry or prefilled_audit" -v`
Expected: FAIL (`style-routing.json` does not exist).

- [ ] **Step 3: Implement `write_style_bundle` in `epe_source.py`, wire into `epe_cli.py` and `epe_contract.py`, and deduplicate `ec2-problem-explain` docs**

1. Re-export `has_registry`, `route_problem_style`, `compile_problem_brief`, `compile_pack_reviewer_brief` in `epe_shared.py`.
2. Add `write_style_bundle(repo: Path, pack: SourcePack, folder: Path) -> dict | None` in `epe_source.py` and call it in `epe_cli.py` `extract()` right after `dump(folder / 'source.json', ...)`.
3. Update `initial_reviews(pack, fragments, *, routing=None)` in `epe_contract.py` and pass `routing` from `epe_cli.py` `build()`.
4. Update `.claude/skills/ec2-problem-explain/SKILL.md` (`L16-23`, `L55`, `L98`, `L129`), `references/authoring.md`, and `references/verification.md`: replace duplicated rule prose in `SKILL.md:18-23` with concise instructions to read `BUCKET/style-briefs/pN.md` (author) and `BUCKET/style-briefs/reviewer.md` (reviewer) while preserving every required contract substring tested in `.claude/skills/ec2-problem-explain/tests/test_skill_files.py:76-86` (`"<REPO>/.claude/skills/ec2-review-pack/references/solution-style.md"`, `"learning_style"`, `"data-answer-step"`, `"learning_style_audit"`, `"answer-overlay.json"`, etc.).

- [ ] **Step 4: Run all `ec2-problem-explain` tests and `tests/test_host_portability.py` to verify PASS**

Run:
```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
python -B -m pytest -p no:cacheprovider .claude/skills/ec2-problem-explain/tests -q
python -B -m pytest -p no:cacheprovider tests/test_host_portability.py -q
```
Expected: All `ec2-problem-explain` test files (`test_core.py`, `test_learning_style_flow.py`, `test_personalized_pipeline.py`, `test_skill_files.py`, `test_source.py`, `test_sync.py`, `test_util.py`) and host portability tests PASS.

- [ ] **Step 5: Commit Task 4**

```powershell
git add .claude/skills/ec2-problem-explain
git commit -m "feat(problem-explain): generate per-problem style briefs and prefill conservative auto-na rules"
```

---

### Task 5: Wire Role Slicing & Per-Problem Briefs into `ec2-review-pack` + Update `ec2-update-solution-style`

**Files:**
- Modify: `.claude/skills/ec2-review-pack/scripts/pack_flow.py:359-390, 755`
- Modify: `.claude/skills/ec2-review-pack/scripts/pack_parallel.py:105-120, 195-235, 905-954`
- Modify: `.claude/skills/ec2-review-pack/references/worker-prompt.md`, `references/content-rules.md`, `references/review-prompt.md`
- Modify: `.claude/skills/ec2-update-solution-style/SKILL.md`
- Test: `.claude/skills/ec2-review-pack/tests/test_parallel_pack_integration.py`, `test_pack_graph.py`, `test_skill_files.py`

**Interfaces:**
- Consumes: `learning_style.py compile-surface --repo <REPO> --surface <note|svg> --out <OUT>` (Task 3) and `extracted / bucket / 'style-briefs'` from `epe_cli.py extract` (Task 4).
- Produces:
  - `pack_flow.STYLE_BRIEF_EXEMPT: tuple[str, ...] = ('source-prep', 'stt', 'scope-draft', 'selection', 'scope-final', 'browser-qa', 'pdf-qa', 'concept-review', 'child-coordinator')`
  - `state['style_brief_contract'] = 1` in `init_run(..., workflow='parallel')`
  - `RUN / 'style-brief-note.md'` and `RUN / 'style-brief-svg.md'` generated during `init_run`
  - `stage-problem-index` copies extracted `style-briefs/` to `root / 'style-briefs'` (**outside** `root / 'sealed'`)
  - Parallel worker briefs under `approval_contract` + `style_brief_contract`:
    - `role in STYLE_BRIEF_EXEMPT` or `role == 'explain-blind'`: omit `profile`, `profile_read`, `style_brief`, `snapshot`, and do NOT freeze `solution-style.md` in worker `inputs` (예외: `child-coordinator`는 자식 receipt가 부모 snapshot을 묶으므로 `learning-style.json`만 inputs에 고정하고 profile은 읽지 않는다)
    - `role in ('author', 'style-audit', 'content-review')`: `style_brief = str(RUN / 'style-brief-note.md')`, `profile = str(repo / snapshot['path'])`, `profile_read = 'style_brief 필수'`
    - `role == 'standalone-svg-qa'`: `style_brief = str(RUN / 'style-brief-svg.md')`, `profile = str(repo / snapshot['path'])`, `profile_read = 'style_brief 필수'`
    - `role == 'explain-author'`: `style_brief = str(style_brief_path)` (when present), `profile = str(repo / snapshot['path'])`, `profile_read = 'style_brief 필수'`

- [ ] **Step 1: Write failing tests in `test_parallel_pack_integration.py` (including Review Focus #5)**

Update `Trial.__init__` (`test_parallel_pack_integration.py:53-55`) to also `shutil.copytree(REPO / '.claude/skills/ec2-review-pack/references/solution-style', self.repo / '.claude/skills/ec2-review-pack/references/solution-style')`, update line 507 (`assert brief['profile_read'] == 'style_brief 필수'`), and append:

```python
def test_style_brief_contract_slices_workers_without_polluting_blind_sealed_dir(tmp_path):
    # Review Focus #5: blind sealed dir stays untouched; scope-draft is exempt; explain-author gets p1 brief
    trial = Trial(tmp_path, problem=True, ids=('P10.01',))
    trial.action('candidate-index')
    trial.action('source-prep')
    trial.worker('stt-0909')
    scope_brief = read(trial.cli('task', 'claim', '--task', 'scope-draft')['next']['brief'])
    assert 'profile' not in scope_brief and 'style_brief' not in scope_brief
    assert not any(p.endswith('solution-style.md') for p in scope_brief['input_paths'])
    trial.worker('scope-draft', claimed=scope_brief)
    trial.worker('selection')
    trial.action('stage-problem-index')

    author_brief = read(trial.cli('task', 'claim', '--task', 'explain-author-p1')['next']['brief'])
    blind_brief = read(trial.cli('task', 'claim', '--task', 'explain-blind-p1')['next']['brief'])
    assert author_brief['profile_read'] == 'style_brief 필수'
    assert Path(author_brief['style_brief']).name == 'p1.md'
    assert Path(author_brief['profile']).name == 'solution-style.md'
    assert 'style_brief' not in blind_brief and 'profile' not in blind_brief
    sealed_files = {p.name for p in Path(blind_brief['questions']).parent.iterdir()}
    assert 'p1.md' not in sealed_files and 'style-brief.md' not in sealed_files
```

- [ ] **Step 2: Run pytest to verify the new test fails**

Run: `python -B -m pytest -p no:cacheprovider .claude/skills/ec2-review-pack/tests/test_parallel_pack_integration.py -k "style_brief_contract or author_brief_lists" -v`
Expected: FAIL (`'profile' in scope_brief` and `author_brief['profile_read'] == '전체 필수'`).

- [ ] **Step 3: Implement `style_brief_contract` in `pack_flow.py` & `pack_parallel.py`, and update skill docs (`ec2-review-pack` + `ec2-update-solution-style`)**

1. In `pack_flow.py` `init_run`: invoke `workbook/learning_style.py compile-surface` (with `sys.executable`) to write `run / 'style-brief-note.md'` and `run / 'style-brief-svg.md'`, include both in `state['hashes']`, and set `state['style_brief_contract'] = 1` under `if workflow == 'parallel':`.
2. In `pack_parallel.py`:
   - Add `def _uses_style_brief_contract(state): return bool(state.get('approval_contract') and state.get('style_brief_contract'))`.
   - Update `_frozen_inputs` (`pack_parallel.py:105-120`), `claim` brief construction (`L204-231`), and `stage_problem_index` (`L905-954`) per Interfaces above. Ensure `stage_problem_index` copies `extracted / bucket / 'style-briefs'` to `root / 'style-briefs'` (sibling of `root / 'sealed'`, never inside `sealed/`), and includes the corresponding `style-briefs/pN.md` in `explain-author-pN` frozen `inputs`.
3. Update `.claude/skills/ec2-review-pack/references/worker-prompt.md` (`L7`, `L36`): instruct workers that if `style_brief` is in the brief, read `style_brief` as the required style specification (referring to `profile` only if cross-checking an unlisted edge case); otherwise if `profile` is present, read `profile`. Keep required strings in `content-rules.md` and `review-prompt.md` (`test_skill_files.py:160-166`).
4. Update `.claude/skills/ec2-update-solution-style/SKILL.md`: document editing `.claude/skills/ec2-review-pack/references/solution-style/registry.json` + `cards/*.md` (35-line cap, 4 slots, archiving observations to `docs/learning/solution-style-updates/`), then running `python workbook/learning_style.py build --repo <REPO>` and `python workbook/learning_style.py lint --repo <REPO>` plus `workbook/tests/test_learning_style.py`.

- [ ] **Step 4: Run the full verification suite across `workbook`, `ec2-problem-explain`, `ec2-review-pack`, and repo-level portability tests**

Run:
```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
python workbook/learning_style.py lint --repo .
python -B -m pytest -p no:cacheprovider workbook/tests -q
python -B -m pytest -p no:cacheprovider .claude/skills/ec2-problem-explain/tests -q
python -B -m pytest -p no:cacheprovider .claude/skills/ec2-review-pack/tests -q
python -B -m pytest -p no:cacheprovider tests/test_host_portability.py -q
```
Expected: `style lint PASS` and all 4 pytest runs exit `0`.

- [ ] **Step 5: Commit Task 5**

```powershell
git add .claude/skills/ec2-review-pack .claude/skills/ec2-update-solution-style
git commit -m "feat(review-pack): wire role-sliced style briefs and update solution-style skill workflow"
```
