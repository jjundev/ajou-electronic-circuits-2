# Solution-Style Cards — Follow-up Minor Fixes Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking. **모든 서브에이전트는 opus 모델로 실행한다(사용자 지시).**

**Goal:** 끝난 [solution-style 원자 카드 계획](2026-12-01-solution-style-cards.md)의 최종 리뷰에서 "배포해도 됨"으로 남긴 개선점 27건을 정리한다. 처리 대상은 레지스트리 린트 강화, 라우터 정규식 경계, problem-explain 브리프 무결성, review-pack 면제 로직 통합, 아카이브에만 남은 6개 조항의 카드 복원, 문서 정합이다. 다음을 모두 만족하면 완료다. 기준 통과 수가 줄지 않고 새 테스트만큼 늘어난다. `learning_style.py lint --repo .`가 PASS다. 세 가지 브리프 크기 예산을 지킨다.

**Architecture:** 새 서브시스템은 없다. 기존 흐름 네 곳을 다듬는다. (1) `workbook/learning_style.py`의 `lint`/`build`, (2) 같은 파일의 문항 라우터, (3) `ec2-problem-explain`의 `extract`/`build`, (4) `ec2-review-pack`의 `worker_inputs`/`claim_worker`/`seal_questions`. 카드 내용은 `ec2-update-solution-style` 절차로만 바꾼다. 카드를 수정한 뒤 `build`로 컴파일하고, `solution-style.md`는 손으로 고치지 않는다.

**Tech Stack:** Python 3.10+ 표준 라이브러리, `pytest`.

**Design:** 이 계획은 2026-12-01 grill-yourself 설계 세션의 결정을 따른다. 사용자가 확정한 값은 다음과 같다.
- #13 → 빠진 조항 6개 모두 복원
- #16 → 현행 예산 유지, 스펙 목표 문구만 실측에 맞게 정정
- #11 → `circuit-01-series-thevenin` 신호 변경 없음

## Global Constraints

- 브랜치: `ccr-0aad82d8-h2gluo`. HEAD가 `0454f00`이라 핸드오프의 `claude/magical-newton-jfn3gg`와 같은 커밋이다. 이 브랜치에만 푸시하고, PR은 사용자가 요청할 때만 만든다.
- 테스트 실행(bash): `PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider <경로>`. 필요한 pip 패키지는 `pymupdf`, `playwright==1.63.0`, `fonttools`, `brotli`다. 브라우저는 `/opt/pw-browsers`에 설치되어 있다.
- `ec2-review-pack/tests`와 `ec2-problem-explain/tests`는 **pytest를 따로 실행한다.** 두 폴더의 `test_skill_files.py` 모듈 이름이 충돌한다.
- 기준 통과 수: review-pack 755 통과/6 건너뜀(약 8분), problem-explain 257, workbook 264(+기존 실패 2), host_portability 4. 기존 실패 `test_assemble.py::TestSelections::test_all_selections`, `test_build.py::TestJsonOnly::test_all`은 범위 밖이다.
- `workbook/learning_style.py`는 표준 라이브러리만 쓴다. 비-테스트 `.py`의 텍스트 쓰기는 `encoding='utf-8', newline='\n'`, 서브프로세스는 `sys.executable`로 한다(`tests/test_host_portability.py`).
- 라우터 원칙: **미탐 0 우선**(`learning_style.py:42`). 정규식을 좁힐 때는 신호를 끄는 방향(미탐)을 만들지 않는다. 오탐은 브리프 크기만 늘리므로 허용한다.
- 브리프 크기 예산(`workbook/tests/test_learning_style.py:310-312`): PROFILE < 48,000 B, MOS DC 캐스코드 author < 20,000 B, svg 브리프 < 8,000 B. 예산 숫자는 올리지 않는다.
- 커밋 메시지 끝에 세션의 attribution trailer를 붙인다. 모델 식별자는 넣지 않는다.

## Review Focus

1. **린트 강화가 실제 레지스트리를 깨뜨리지 않는가:** 모르는 키 거부, `auto_na_signal` 키 필수, base 신호 불변식을 추가한 뒤에도 `lint --repo .`가 PASS여야 한다. 실제 키 집합은 최상위 `{schema_version, version_date, max_card_lines, preamble, rules}`, rule `{id, title, auto_na_signal, cards}`, card `{card_id, file, surfaces, signals, history_refs}`다. → Task 1 `test_real_repo_registry_passes_lint_and_preserves_fourteen_rule_ids`(기존).
2. **라우터 수정이 미탐을 만들지 않는가:** `식` 왼쪽 경계는 "방정식 2개"의 `2`를 지우지 않아야 한다(numeric 유지). `FIGURE_FILE`은 `M1:fig.png`의 `M1`을 지우지 않아야 한다(mos 유지). P15.25–27의 신호 집합은 바뀌지 않아야 한다. → Task 2.
3. **브리프 변조 거부:** `BUCKET/style-briefs/p1.md` 한 바이트를 바꾸면 `build`가 "extract부터 다시"로 멈춰야 한다. → Task 3.
4. **`reviewer.md`만 있는 pack:** 계약이 켜진 RUN에서 `pN.md`가 빠지면 `seal_questions`가 `FlowError`로 멈춰야 하고, 전체 PROFILE로 조용히 폴백하면 안 된다. → Task 4.
5. **복원 조항 뒤 예산:** 6개 조항을 넣은 뒤 svg 브리프가 8,000 B를 넘지 않는가(현재 7,271 B). → Task 5.

---

## File Structure

- **Modified:**
  - `workbook/learning_style.py` — 스키마 강화, `_lint` 공용화, 고아 카드·base 불변식, 읽기 실패 처리, 거부 문구, 라우터 정규식, 교차 참조 주석.
  - `workbook/problem.py` — `_states_value`/`NUMBER_IN_MATH_RE` 곁에 교차 참조 주석만 추가.
  - `workbook/tests/test_learning_style.py` — 린트·CLI·라우터 테스트와 죽은 분기 수정.
  - `.claude/skills/ec2-problem-explain/scripts/epe_source.py`, `epe_cli.py` — `style_bundle` 분리, 브리프 무결성 검사, extract 실패 시 버킷 정리.
  - `.claude/skills/ec2-problem-explain/tests/test_personalized_pipeline.py` — check/publish 동기화, Focus #4 강화, 변조·고아 폴더 테스트.
  - `.claude/skills/ec2-review-pack/scripts/pack_parallel.py` — `_style_exempt` 헬퍼, `seal_questions` 검사, `reviewer.md` 미복사.
  - `.claude/skills/ec2-review-pack/tests/test_parallel_pack_integration.py`, `tests/test_skill_files.py` — 테스트 공백 보강, 문서 테스트 강화.
  - `.claude/skills/ec2-review-pack/references/solution-style/cards/{unit-01,circuit-01-mos-blocks,circuit-02-diff-mirror,circuit-02-measure-first,circuit-02-svg-port,gain-01-chain-gm-rout,circuit-02-feedback-ports,gain-01-feedback-loop}.md`, `registry.json`(`version_date`만), `references/solution-style.md`(build 산출물).
  - `.claude/skills/ec2-update-solution-style/SKILL.md` — 병합 충돌 절차.
  - `.claude/skills/ec2-review-pack/SKILL.md:13`, `.claude/skills/ec2-problem-explain/SKILL.md:96`, `.claude/skills/ec2-problem-explain/references/verification.md:56-58`.
  - `docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md` — 상대 링크와 출처 커밋.
  - `docs/superpowers/specs/2026-12-01-solution-style-cards-design.md` — 3~6KB 목표를 실측으로 정정.
  - `docs/superpowers/plans/2026-12-01-solution-style-cards.md:555` — child-coordinator 예외.

작업 순서: Task 1 → 2 → 3 → 4 → 5 → 6. Task 5는 Task 1의 더 엄격한 린트를 통과해야 하고, Task 6의 문서 테스트는 Task 4의 코드에 맞춘다.

---

### Task 1: 레지스트리 린트·빌드 강화 (#1–#5, #27)

**Files:**
- Modify: `workbook/learning_style.py:24-40, 237-301, 353-411, 609-631`
- Modify: `.claude/skills/ec2-update-solution-style/SKILL.md:57`
- Test: `workbook/tests/test_learning_style.py`

**Interfaces:**
- Produces in `workbook/learning_style.py`:
  - `REGISTRY_KEYS = frozenset({'schema_version', 'version_date', 'max_card_lines', 'preamble', 'rules'})`
  - `RULE_KEYS = frozenset({'id', 'title', 'auto_na_signal', 'cards'})`
  - `CARD_KEYS = frozenset({'card_id', 'file', 'surfaces', 'signals', 'history_refs'})`
  - `_lint(repo: Path, *, check_compiled: bool) -> tuple[list[str], str | None]`: `(errors, built_text)`. 카드 단계 에러가 있으면 `built_text`는 `None`이다.
  - `lint_style(...)`는 `_lint(...)[0]`을 반환하고 시그니처는 그대로다.
  - `write_compiled_style(...)`은 `_lint(repo, check_compiled=False)`의 `built_text`를 그대로 쓴다. 빌드는 한 번만 한다.

- [ ] **Step 1: 실패 테스트 작성** — `workbook/tests/test_learning_style.py` 끝에 추가한다. 기존 헬퍼 `write_registry_repo`(`:190`)와 상수 `CARD`, `COMPILED`를 재사용한다.

```python
REG = REGISTRY_PATH


def _edit_registry(repo, mutate):
    path = repo / REG
    data = json.loads(path.read_text(encoding='utf-8'))
    mutate(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


@pytest.mark.parametrize('mutate, needle', [
    (lambda d: d['rules'][0].pop('auto_na_signal'), 'auto_na_signal'),
    (lambda d: d.update(extra=1), "모르는 키"),
    (lambda d: d['rules'][0].update(note='x'), "모르는 키"),
    (lambda d: d['rules'][0]['cards'][0].update(weight=1), "모르는 키"),
    (lambda d: d.update(version_date='2026-02-30'), 'version_date'),
    (lambda d: d.update(max_card_lines=35.0), 'max_card_lines'),
    (lambda d: d.update(max_card_lines=True), 'max_card_lines'),
])
def test_registry_schema_is_strict(tmp_path, mutate, needle):
    repo = write_registry_repo(tmp_path)
    write_compiled_style(repo)
    _edit_registry(repo, mutate)
    assert any(needle in e for e in lint_style(repo))


def test_lint_rejects_orphan_card_file(tmp_path):
    repo = write_registry_repo(tmp_path)
    write_compiled_style(repo)
    (repo / CARD).with_name('ghost-01.md').write_text('#### ghost-01: x\n', encoding='utf-8', newline='\n')
    assert any('ghost-01.md' in e and '레지스트리에 없는' in e for e in lint_style(repo))


def test_lint_requires_base_signal_card_for_always_on_rule(tmp_path):
    repo = write_registry_repo(tmp_path)
    write_compiled_style(repo)
    _edit_registry(repo, lambda d: d['rules'][0].update(auto_na_signal=None))  # only card has ['numeric']
    assert any('UNIT-01' in e and 'base 신호' in e for e in lint_style(repo))


def test_lint_reports_byte_drift_symlink_missing_and_unreadable(tmp_path, monkeypatch):
    repo = write_registry_repo(tmp_path)
    out = write_compiled_style(repo)
    assert lint_style(repo) == []
    out.write_bytes(out.read_bytes() + b'x')
    assert any('직접 고쳤' in e for e in lint_style(repo))
    out.unlink()
    assert any('컴파일된 명세 없음' in e for e in lint_style(repo))
    target = tmp_path / 'elsewhere.md'
    target.write_text(build_style_markdown(repo), encoding='utf-8', newline='\n')
    out.symlink_to(target)
    assert any('심볼릭 링크' in e for e in lint_style(repo))
    out.unlink()
    out.write_text(build_style_markdown(repo), encoding='utf-8', newline='\n')
    real_read_bytes = Path.read_bytes
    def failing_read_bytes(self):  # the container runs as root, so chmod 000 would not block reads
        if self == out:
            raise PermissionError('denied')
        return real_read_bytes(self)
    monkeypatch.setattr(Path, 'read_bytes', failing_read_bytes)
    errors = lint_style(repo)  # must not raise OSError
    assert any('읽을 수 없' in e for e in errors)


def test_lint_reports_malformed_registry_json(tmp_path):
    repo = write_registry_repo(tmp_path)
    (repo / REG).write_text('{not json', encoding='utf-8', newline='\n')
    errors = lint_style(repo)
    assert len(errors) == 1 and '규칙 레지스트리를 읽을 수 없어요' in errors[0]


@pytest.mark.parametrize('command', ['lint', 'build'])
def test_cli_lint_and_build_exit_codes(tmp_path, command):
    repo = write_registry_repo(tmp_path)
    script = Path(__file__).resolve().parents[1] / 'learning_style.py'
    run = lambda: subprocess.run([sys.executable, str(script), command, '--repo', str(repo)],
                                 capture_output=True, text=True, encoding='utf-8')
    if command == 'lint':
        write_compiled_style(repo)
    assert run().returncode == 0
    (repo / REG).write_text('{not json', encoding='utf-8', newline='\n')
    failed = run()
    assert failed.returncode == 1 and 'Traceback' not in failed.stderr


def test_build_refusal_mentions_merge_conflict_resolution(tmp_path):
    repo = write_registry_repo(tmp_path)
    out = write_compiled_style(repo)
    out.write_text(out.read_text(encoding='utf-8') + '병합 잔재\n', encoding='utf-8', newline='\n')
    with pytest.raises(LearningStyleError, match='병합 충돌') as excinfo:
        write_compiled_style(repo)
    assert '--force' in str(excinfo.value)


def test_write_compiled_style_builds_once(tmp_path, monkeypatch):
    import learning_style
    repo = write_registry_repo(tmp_path)
    calls = []
    real = learning_style.build_style_markdown
    monkeypatch.setattr(learning_style, 'build_style_markdown', lambda r: calls.append(r) or real(r))
    write_compiled_style(repo)
    assert len(calls) == 1
```

- [ ] **Step 2: 실패 확인** — `PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -k "strict or orphan or base_signal or drift_symlink or malformed or exit_codes or merge_conflict or builds_once"`를 실행하면 FAIL이어야 한다.

- [ ] **Step 3: 구현**
  - `_registry_errors`:
    - 최상위, rule, card마다 `set(obj) - KEYS`가 비어 있지 않으면 `f'{where}: 모르는 키 {sorted(extra)}'` 에러를 낸다.
    - `'auto_na_signal' not in rule`이면 `f'{where}: auto_na_signal 키가 필요해요(null 허용)'` 에러를 낸다.
    - `version_date`는 정규식 검사를 통과한 뒤 `datetime.date.fromisoformat` 예외를 잡아 같은 에러 문구를 낸다.
    - `max_card_lines`는 `type(value) is not int or value != MAX_CARD_LINES`로 검사한다.
  - base 불변식(`_registry_errors` 안): `rule.get('auto_na_signal') is None`이고 어떤 카드의 `signals`도 `PROBLEM_BASE_SIGNALS`와 겹치지 않으면 `f'{where}: 상시 규칙에는 base 신호(always/circuit/svg) 카드가 하나 이상 필요해요'` 에러를 낸다. `PROBLEM_BASE_SIGNALS` 정의가 `_registry_errors`보다 위에 있는지 확인한다(현재 `:47`).
  - 고아 카드(`_lint`의 카드 검사 루프 뒤): `STYLE_DIR/cards/*.md`에서 레지스트리 `file` 집합과 `preamble`을 뺀 나머지마다 `f'{rel}: 레지스트리에 없는 카드 파일'` 에러를 낸다.
  - `_lint`: 기존 `lint_style` 본문을 옮기고, 카드 단계 에러가 있으면 `(errors, None)`을 반환한다. 컴파일 비교 부분의 `out.read_bytes()`는 `try/except OSError as exc: errors.append(f'{STYLE_PATH}: 읽을 수 없어요: {exc}')`로 감싼다. 끝에서 `(errors, built)`를 반환한다.
  - `write_compiled_style`: `errors, text = _lint(repo, check_compiled=False)`로 바꾸고 `build_style_markdown` 호출을 없앤다.
  - 거부 문구(`write_compiled_style`)와 `EDITED_ERROR`에 다음 뜻을 넣는다: "solution-style.md를 직접 고쳤거나 병합 충돌을 해결했어요(머리말 해시 불일치). 카드 쪽 병합·이전이 끝났다면 build --force". 기존 테스트가 찾는 `'직접 고쳤'`, `'--force'`, `'동기화 불일치'` 부분 문자열은 유지한다.
- [ ] **Step 4: 문서** — `.claude/skills/ec2-update-solution-style/SKILL.md:57` 뒤에 한 문단을 추가한다. "두 브랜치가 카드를 동시에 고쳐 `solution-style.md` 첫 줄(해시)이 충돌하면, 이 파일의 충돌은 아무 쪽이나 고르고 **카드 파일의 충돌만 제대로 푼 뒤** `build --repo <REPO> --force` → `lint --repo <REPO>`를 실행한다. 컴파일 파일은 카드에서 다시 만들어지므로 버려도 된다."
- [ ] **Step 5: 통과 확인** — workbook 전체 스위트를 실행해 264+새 테스트 통과(기존 실패 2)를 확인하고, `python3 workbook/learning_style.py lint --repo .`가 PASS인지 본다.
- [ ] **Step 6: 커밋** — `fix(style): tighten registry schema, catch orphan cards and base-signal gaps, build once`

---

### Task 2: 라우터 정규식 경계 (#6–#10)

**Files:**
- Modify: `workbook/learning_style.py:58-83`, `workbook/problem.py:28,95`
- Test: `workbook/tests/test_learning_style.py`(`:446` 포함)

- [ ] **Step 1: 실패 테스트** — `extract_problem_signals(meta, sections)`를 직접 부르는 기존 테스트 형식(`:366`, `:477` 참고)을 따른다.

```python
def _signals(**sections):
    meta = {'id': 'P9.99', 'section': '9.1'}
    return extract_problem_signals(meta, list(sections.items()))


def test_markdown_link_in_math_is_kept_but_path_links_are_stripped():
    # 경로·URL 링크 텍스트만 남기고 대상은 지운다. 수식 [..](..)는 건드리지 않는다.
    assert learning_style._strip_figure_markup('[그림](figs/Q5.png)') == '그림'
    kept = learning_style._strip_figure_markup(r'$[g_m](r_o\parallel R_D)$')
    assert kept == r'$[g_m](r_o\parallel R_D)$'
    assert learning_style._strip_figure_markup('[보기](https://x.y/M1)') == '보기'


def test_figure_file_does_not_swallow_attached_device_label():
    assert 'mos' in _signals(**{'원문': 'M1:fig-a.png 를 보라'})
    stripped = learning_style._strip_figure_markup('M1:fig-a.png')
    assert 'M1' in stripped and 'png' not in stripped


def test_device_labels_inside_subscripts_and_controlled_sources():
    assert 'mos' in _signals(**{'원문': r'$g_{mM_1}$ 을 구하라'})
    assert 'bjt' in _signals(**{'원문': r'$g_{mQ_2}$ 을 구하라'})
    hits = learning_style._surface_hits({'numeric': [], 'prose': [], 'circuit': [],
                                         'spice': ['E1 out 0 in 0 10', 'F1 a b Vsense 5']})
    assert 'numeric' in hits


def test_equation_reference_needs_left_boundary():
    assert 'numeric' in _signals(**{'조건': '방정식 2개를 세운다'})
    assert 'numeric' not in _signals(**{'조건': '식 (9.23)을 이용하라'})


def test_p15_25_to_27_signals_unchanged():
    # 수정 전 신호 집합을 Step 2에서 기록해 상수로 고정한다.
    for pid, expected in P15_SIGNALS.items():
        path = next(Path(__file__).resolve().parents[2].glob(f'교과서/**/{pid}.md'))
        problem = load_problem(path)
        assert sorted(extract_problem_signals(problem.meta, problem.sections)) == expected
```

  - 파일 상단에 `import learning_style`과 `from problem import load_problem`이 없으면 추가한다.
  - `P15_SIGNALS`는 Step 2에서 **수정 전 코드로** 출력한 값을 테스트 파일 상수로 박는다.
- [ ] **Step 2: 기준값 기록** — 코드를 고치기 전에 P15.25, P15.26, P15.27의 `sorted(extract_problem_signals(...))`를 출력해 `P15_SIGNALS`에 넣는다. 그런 다음 새 테스트가 FAIL인지 확인한다(P15 테스트는 PASS).
- [ ] **Step 3: 구현**
  - `MARKDOWN_LINK`: 대상이 URL(`[a-z]+://`)이거나, `/`를 포함하거나, 파일 확장자(`md|html?|png|jpe?g|gif|svg|pdf`)로 끝나고, 공백·`\`·`{`·`}`·`$`를 포함하지 않을 때만 지운다. 예: `r'\[([^\]\n]*)\]\((?:[a-z]+://[^)\s]*|[^)\s\\{}$]*(?:/|\.(?:md|html?|png|jpe?g|gif|svg|pdf))[^)\s\\{}$]*)\)'`
  - `FIGURE_FILE`: `r'[\w./-]+\.(?:png|jpe?g|gif|svg|pdf)\b'`. 앞부분 문자 집합에서 `:`, 괄호, 따옴표를 제외한다.
  - `MOS_TEXT`의 `\bM_?\d`를 `(?<![A-Z])M_?\{?\d`로, `BJT_TEXT`의 `\bQ_?\d`를 `(?<![A-Z])Q_?\{?\d`로 바꾼다.
  - `SPICE_VALUE`: `r'(?im)^[ \t]*(?:[RCLVI]\S*(?:[ \t]+\S+){2}[ \t]+(?:(?:dc|ac)[ \t]+)?|[EG]\S*(?:[ \t]+\S+){4}[ \t]+|[FH]\S*(?:[ \t]+\S+){3}[ \t]+)[-+]?\.?\d'`
  - `NUMERIC_REFERENCE`의 `식` 앞에 `(?<![가-힣A-Za-z])`를 붙인다.
  - `#7`의 Q-참조 오탐(`selection.classification_note`의 "Q4"): 고치지 않는다. `SELECTION_METADATA_KEYS` 위에 주석을 단다: "classification_note의 다른 문항 참조(Q4 등)는 bjt를 켤 수 있다. 미탐 0 우선 원칙상 허용한 오탐이다."
  - `#9`: `NUMERIC_STRIP` 위에 "`workbook/problem.py`의 `_states_value`/`NUMBER_IN_MATH_RE`와 같은 일(식 안 실제 수치 판정)을 한다. 한쪽을 바꾸면 다른 쪽도 검토"라는 주석을 단다. `problem.py:28` 위에도 `learning_style.NUMERIC_STRIP`/`_has_numeric_value`를 가리키는 주석을 단다.
  - `#10`: `test_learning_style.py:446`을 `assert note.startswith('> **note 표면 브리프**') and '# 전자회로2 개인 풀이 방식' in note`로 바꾼다.
- [ ] **Step 4: 통과 확인** — workbook 전체 스위트를 실행한다. 기존 라우터 테스트(`:334-552`)가 모두 PASS여야 한다. 하나라도 깨지면 정규식을 좁힌 쪽이 미탐을 만든 것이니 다시 검토한다.
- [ ] **Step 5: 커밋** — `fix(style): narrow router figure/link stripping and catch subscripted devices and E/F/G/H sources`

---

### Task 3: problem-explain 브리프 무결성·정리 (#17, #18, #20)

**Files:**
- Modify: `.claude/skills/ec2-problem-explain/scripts/epe_source.py:317-337`, `scripts/epe_cli.py:30-67, 119-124`
- Test: `.claude/skills/ec2-problem-explain/tests/test_personalized_pipeline.py`

**Interfaces:**
- `epe_source.style_bundle(repo, pack) -> tuple[dict, dict[str, str]] | None`: 순수 함수로 `(routing, {'p1.md': text, ..., 'reviewer.md': text})`를 반환한다. 레지스트리가 없으면 `None`이다.
- `epe_source.write_style_bundle(repo, pack, folder)`: `style_bundle` 결과를 쓰고, 시그니처와 반환값(routing 또는 None)은 그대로다.
- `epe_cli.load_style_routing(item)`: routing 비교에 더해, `folder/style-briefs`의 파일 이름 집합과 각 바이트가 `style_bundle`이 다시 컴파일한 결과와 같아야 한다. 다르면 `ExplainError('style-briefs 변경 또는 원본 불일치: extract부터 다시 실행하세요')`를 낸다.

- [ ] **Step 1: 실패 테스트**(`make_registry_repo`는 `:138`의 헬퍼를 재사용)
  - `test_build_rejects_tampered_style_brief`: extract 뒤 `style-briefs/p1.md`에 한 줄을 덧붙이면 `build(item, fragments)`가 `ExplainError(match='style-briefs')`를 낸다. `reviewer.md`를 지워도 같은 에러가 나야 한다.
  - `test_extract_failure_leaves_no_half_bucket`: 기존 `test_extract_fails_closed_when_cards_and_compiled_style_drift`(`:231`)를 확장한다. 실패 후 `run`에 `review-*` 폴더가 없어야 한다(`list(run.glob('review-*')) == []`).
  - `test_check_and_publish_fail_closed_on_style_drift`: `@pytest.mark.parametrize('stage', ['check', 'publish'])`. extract → build까지 마친 뒤 카드를 고쳐 drift를 만든다. `stage == 'check'`이면 `make_overlay(...)` 또는 CLI `main(['check', ...])`, `'publish'`이면 `publish_explanation(...)`을 부른다. 둘 다 `ExplainError`이고 메시지에 `'동기화 불일치'`가 있어야 한다. CLI 인자 형식은 `epe_cli.main`(`:167`)을 읽고 맞춘다.
  - Focus #4 강화(`:198`의 `match='개인화'`를 대체하는 새 테스트): review의 `learning_style_audit.items[pid].rules`에서 활성 규칙을 모두 `disposition='applied', evidence='checked'`로 채운다. auto-router 선채움 규칙은 그대로 둔다. item의 `status`는 `'not_run'`, `reviewer`는 `''`로 둔다. `publish_explanation`이 `ExplainError`를 내고, 메시지에 `'실제 pass 검토 필요'`와 `'reviewer 누락'`이 모두 있으며 `'규칙 감사 누락'`은 **없어야** 한다. 감사 구조는 extract/build가 만든 `review.json`을 읽어 맞춘다.
- [ ] **Step 2: 실패 확인** — `cd .claude/skills/ec2-problem-explain && PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider tests/test_personalized_pipeline.py`
- [ ] **Step 3: 구현**
  - `style_bundle`을 분리하고 `write_style_bundle`은 이를 쓰게 한다.
  - `load_style_routing`에 브리프 검사를 추가한다. 레지스트리가 있고 routing이 있을 때만 검사하고, `inside(path, item['run'])` 경로 규칙을 지킨다.
  - `extract` 루프에서 `folder.mkdir()` 직후 `created = folder`를 기록한다. `except ExplainError`에서 `created`가 있으면 `shutil.rmtree(created)` 하고 루프마다 `created = None`으로 초기화한다.
- [ ] **Step 4: 통과 확인** — problem-explain 전체 스위트가 257+새 테스트 통과인지 본다.
- [ ] **Step 5: 커밋** — `fix(problem-explain): verify extracted style briefs and drop half-made buckets on extract failure`

---

### Task 4: review-pack 면제 통합·seal 검사·테스트 공백 (#21–#23, #26)

**Files:**
- Modify: `.claude/skills/ec2-review-pack/scripts/pack_parallel.py:106-155, 270-276, 970-1014, 1344-1346`
- Test: `.claude/skills/ec2-review-pack/tests/test_parallel_pack_integration.py`

**Interfaces:**
- `pack_parallel._style_exempt(state, role) -> bool`:
  ```python
  def _style_exempt(state, role):
      """Roles that neither read nor freeze the profile or any style slice."""
      if _uses_style_brief_contract(state):
          return role in f.STYLE_BRIEF_EXEMPT
      return bool(state.get('approval_contract')) and role in f.PROFILE_EXEMPT
  ```

- [ ] **Step 1: 실패 테스트**(기존 `Trial` 픽스처 사용, `:492-560` 참고)
  - `test_seal_rejects_reviewer_only_style_briefs`: `seal_questions`가 쓰는 추출 결과에서 `pN.md`를 지우고 `reviewer.md`만 남긴다. `monkeypatch`로 `subprocess.run` 결과 폴더를 조작하거나, extract 뒤 파일을 지우는 래퍼를 쓴다. `stage-problem-index` 액션이 `'extracted style briefs differ'` FlowError로 실패해야 한다.
  - `test_pack_style_briefs_hold_only_problem_briefs`: 계약이 켜진 정상 실행에서 `stage-problem-index` 뒤 pack의 `style-briefs/`에 `reviewer.md`가 없고 `p1.md`만 있어야 한다.
  - `test_pack_init_fails_on_card_drift`: `Trial`이 만드는 repo에 레지스트리가 있는지 먼저 확인한다. 없으면 problem-explain의 `make_registry_repo` 방식으로 카드·레지스트리를 넣는 픽스처 옵션을 추가한다. 카드를 고친 뒤 `init`이 `'동기화 불일치'`를 담은 실패로 끝나야 한다.
  - `test_contract_exempt_roles_get_no_style_inputs`: 계약이 켜진 상태에서 `source-prep`, `concept-review`, `child-coordinator` 브리프를 확인한다. `profile`, `style_brief`가 없어야 하고, `input_paths`에 `solution-style.md`나 `style-brief-*.md`가 없어야 한다. child-coordinator만 `learning-style.json`(snapshot)이 `input_paths`에 있어야 한다. 해당 단계까지 진행하는 방법은 기존 coordinator 테스트(`coordinator_trial`, `:329`)를 재사용한다.
  - `test_legacy_run_without_style_brief_contract_reads_full_profile`: `state.pop('style_brief_contract')` 뒤 `author-*` 브리프가 `profile_read == '전체 필수'`이고 `style_brief`가 없어야 한다. `stt-*`는 `PROFILE_EXEMPT` 규칙대로 profile이 없어야 한다.
- [ ] **Step 2: 실패 확인** — `cd .claude/skills/ec2-review-pack && PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider tests/test_parallel_pack_integration.py -k "seal_rejects or only_problem_briefs or init_fails or exempt_roles_get or legacy_run"`
- [ ] **Step 3: 구현**
  - `worker_inputs`의 style 분기를 다음처럼 바꾼다.
    ```python
    if _uses_style_brief_contract(state) and role == 'child-coordinator':
        paths = {snapshot}  # the child receipt binds the parent snapshot; the profile itself is not read
    elif _style_exempt(state, role):
        paths = set()
    else:
        brief = style_brief_path(state, role, spec.id)
        paths = {snapshot, profile, *([brief] if brief else [])}
    ```
  - `claim_worker:272-275`는 `exempt = _style_exempt(state, role)`로 바꾼다.
  - `seal_questions`: copytree 전에 `extracted = _uses_style_brief_contract(state) and extracted_briefs.is_dir()`를 계산한다. 복사는 `ignore=lambda _d, names: [n for n in names if not re.fullmatch(r'p[1-9][0-9]*\.md', n)]`로 `pN.md`만 한다. 검사는 `if extracted and sorted(style_briefs) != sorted(item['id'] for item in problems)`로 바꾼다(빈 dict도 거부).
  - `:1345` 주석은 "Every copied per-problem brief (pN.md) is verified and read-only like the sealed files."로 바꾼다.
- [ ] **Step 4: 통과 확인** — review-pack 전체 스위트(약 8분)가 755+새 테스트 통과/6 건너뜀인지 본다.
- [ ] **Step 5: 커밋** — `refactor(review-pack): share the style-exempt check, require per-problem briefs at seal, stop copying reviewer.md`

---

### Task 5: 카드 내용 (#11–#14, #16) — `ec2-update-solution-style` 절차

**Files:**
- Modify: `.claude/skills/ec2-review-pack/references/solution-style/cards/*.md`(아래 8장), `registry.json`의 `version_date`
- Regenerate: `.claude/skills/ec2-review-pack/references/solution-style.md`(build)
- Modify: `docs/superpowers/specs/2026-12-01-solution-style-cards-design.md`(3~6KB 문구)

카드는 35줄 이하, 4칸 형식, ❌/✅ 포함을 지킨다. 아래 문장은 초안이다. 카드의 기존 어조에 맞춰 다듬되 의미는 바꾸지 않는다. 근거는 아카이브의 줄 번호다.

- [ ] **Step 1: #13 복원(6개)**
  - ① `unit-01` 규칙의 "mA×kΩ=V, mS×kΩ=1"을 "mA×kΩ=V, mS×kΩ=1, mS×kΩ²=kΩ"로 바꾼다(아카이브 :147-148).
  - ② `circuit-02-diff-mirror` 규칙 첫 하위 불릿 앞에 추가한다: "원문에 그림이 없는 차동쌍·전류 거울 문항도 회로를 직접 그리고 가지 전류($\frac12I_{SS}\downarrow$, $I_1,I_2,I_3\downarrow$)와 핵심 노드 전압($V_P,V_D,V_x$)을 표시한다." (:265)
  - ③ `circuit-02-measure-first`의 "$G_m$은 단락선·$v_{out}=0$을"을 "$G_m$은 단락선·$v_{out}=0$·출력 전류의 양의 방향을"로 바꾼다(:342-343, :400).
  - ④ `gain-01-chain-gm-rout` 마지막 규칙 불릿 끝에 추가한다: "상단 소자의 $G_m$ 영향이 항상 0이라는 일반 법칙으로 확대하지 않는다." (:408)
  - ⑤ `circuit-02-svg-port`의 노드 색 불릿(`:9`) 괄호 안에 추가한다: "가까운 전압 라벨끼리 가능한 한 다른 색, 모든 인접 노드를 반대색으로 칠하는 그래프 채색은 강제하지 않음". (:386)
  - ⑥ `circuit-02-measure-first` ✅의 "(큰 β, $r_{o1}\ll\beta r_{o2}$)"를 "(큰 β, $g_{m2}r_{o2}\gg1$, $r_{o1}\ll\beta r_{o2}$ — 큰 β만으로 $g_{m2}r_{o2}\gg1$이 보장되지는 않음)"로 바꾼다(:356, :698-711).
- [ ] **Step 2: #12 중복 정리** — `circuit-02-feedback-ports`와 `gain-01-feedback-loop`에서 직렬 합 판정·노턴→테브난($V_{\mathrm{Th}}=I_{in}R_p$) 설명을 찾는다. 같은 내용이면 "부하 양단 직렬 합·노턴→테브난은 `circuit-01-series-thevenin`을 따른다."라는 한 줄로 줄인다. 두 카드에만 있는 조건(부호, 레이저 $R_L$ 등)은 남긴다. 세 카드 모두 `feedback` 신호라 항상 함께 실린다.
- [ ] **Step 3: #14** — `circuit-01-mos-blocks` 조건 칸 끝에 ", 다이오드 결선 경로에 $R_P$가 있는 경우"를 덧붙인다.
- [ ] **Step 4: #11** — 변경 없음(사용자 확정).
- [ ] **Step 5: 빌드·검증**
  - `registry.json`의 `version_date`를 작업일로 갱신한다.
  - `python3 workbook/learning_style.py build --repo .` 다음 `lint --repo .`를 실행한다.
  - 예산 테스트를 실행한다: `pytest workbook/tests/test_learning_style.py -k "budget or real_repo"`
  - svg 브리프 크기를 출력해 기록한다(예상 약 7,420 B < 8,000 B). 넘치면 `circuit-02-svg-port`의 다른 문장을 줄이고 예산은 올리지 않는다.
- [ ] **Step 6: #16 스펙 정정** — `docs/superpowers/specs/2026-12-01-solution-style-cards-design.md:4`와 `:29`의 "3~6KB"를 다음 뜻으로 고친다. "문항·역할별 슬라이스 브리프(실측 2026-12-01: 문항 author 18~39KB, 중간 26KB. 모든 문항에 always·circuit·svg 신호가 켜져 기본만 약 15KB다. 크기 회귀는 대표 문항 예산 테스트—PROFILE 48,000 / MOS DC 캐스코드 author 20,000 / svg 8,000 B—로 막는다)". 같은 문서 다른 곳의 3~6KB도 `grep`으로 찾아 맞춘다.
- [ ] **Step 7: 통과 확인** — workbook 전체 스위트와 problem-explain 전체 스위트를 실행한다. 카드 바이트가 바뀌면 브리프 관련 기대값이 흔들릴 수 있다.
- [ ] **Step 8: 커밋** — `feat(style): restore six archive-only clauses to cards and dedupe feedback cards`

---

### Task 6: 문서 정합 (#15, #19, #24, #25)

**Files:**
- Modify: `docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md`
- Modify: `.claude/skills/ec2-problem-explain/SKILL.md:96`, `references/verification.md:56-58`
- Modify: `.claude/skills/ec2-review-pack/SKILL.md:13`, `tests/test_skill_files.py:179-186`
- Modify: `docs/superpowers/plans/2026-12-01-solution-style-cards.md:555`

- [ ] **Step 1: #24 테스트 강화(먼저 실패하게)** — `test_role_docs_follow_profile_read`에 줄 단위 검사를 추가한다.
  ```python
  for line in text.splitlines():
      if 'PROFILE 전체' in line or '명세 전체' in line:
          self.assertTrue('style_brief' in line or '없으면' in line, f'{rel}: {line}')
  ```
  기존 파일 목록 6개에 적용하고, 실패하는 줄이 있으면 그 줄을 고친다.
- [ ] **Step 2: `review-pack/SKILL.md:13` 재작성** — "작업자는 생성 브리프의 참조 절·고정 입력·허용 출력을 직접 읽는다. 브리프에 `style_brief`나 `profile`이 있는 역할만 풀이 명세를 읽고, 방식은 `profile_read`를 따른다: …(기존 문장 유지)". 면제 역할(STT 요약자 등)은 명세를 읽지 않는다는 뜻이 드러나게 한다.
- [ ] **Step 3: #19** — `ec2-problem-explain/SKILL.md:96`의 "PROFILE `CIRCUIT-02`"를 "`style-briefs/pN.md`의 `CIRCUIT-02` 카드(레지스트리가 없으면 PROFILE)"로 바꾼다. `references/verification.md:56-58`은 각 문장의 조항이 `gain-01-*`, `notation-01-feedback`, `circuit-01-series-thevenin`, `circuit-02-feedback-ports` 카드에 있는지 줄마다 대조한다. 카드에 있는 조항만 "카드 기준으로 확인하고 GAIN-01·NOTATION-01에 기록한다"로 줄이고, 카드에 없는 검사 항목(예: 시험점 루프 이득의 분모 대조)은 남긴다.
- [ ] **Step 4: #15 아카이브**
  - 링크 32개를 모두 새 위치 기준으로 고친다. `](../../../../docs/learning/solution-style-updates/X.md)`는 같은 폴더이므로 `](X.md)`로 바꾼다. 그 밖의 대상은 `docs/learning/solution-style-updates/`에서 저장소 루트까지 `../../../`로 다시 계산한다.
  - 검증 스크립트: 아카이브의 모든 `](…)` 대상(앵커 제거)이 `Path(archive).parent / target`로 존재하는지 확인하는 한 줄 Python을 실행한다. 결과는 커밋 메시지에 "32/32 resolve"로 남긴다.
  - 헤더의 출처를 `git log --format='%h %ad %s' --date=short f3fcd63^ -- .claude/skills/ec2-review-pack/references/solution-style.md` 결과의 커밋 목록(해시·날짜)으로 바꾼다. 마지막 원본 커밋이 c73a93d인지 확인한다.
- [ ] **Step 5: #25** — 계획 문서 `:555`의 "`role in STYLE_BRIEF_EXEMPT` or `role == 'explain-blind'`: omit … `snapshot` …" 뒤에 예외를 덧붙인다: "(예외: `child-coordinator`는 자식 receipt가 부모 snapshot을 묶으므로 `learning-style.json`만 inputs에 고정하고 profile은 읽지 않는다)".
- [ ] **Step 6: 통과 확인** — review-pack의 `tests/test_skill_files.py`와 problem-explain의 `tests/test_skill_files.py`를 **각각 따로** 실행한다.
- [ ] **Step 7: 커밋** — `docs(style): fix archive links and provenance, align role docs with style_brief reads`

---

### Final: 전체 검증·리뷰·푸시

- [ ] 4개 스위트를 따로 실행해 기준 대비 통과 수를 표로 기록한다: workbook, problem-explain, review-pack, `tests/test_host_portability.py`.
- [ ] `python3 workbook/learning_style.py lint --repo .`가 PASS인지 본다.
- [ ] `/code-review`(medium)로 `0454f00..HEAD` diff를 점검하고, 확인된 지적만 고친다.
- [ ] `git push -u origin ccr-0aad82d8-h2gluo`(네트워크 오류 시 지수 백오프로 최대 4회 재시도).
- [ ] 사용자에게 결과(통과 수, 예산 실측, 처리하지 않은 항목 #7 Q-참조와 #11)를 보고한다. PR은 요청이 있을 때만 만든다.
