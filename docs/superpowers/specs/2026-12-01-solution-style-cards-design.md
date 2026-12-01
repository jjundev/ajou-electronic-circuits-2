# 개인 풀이 명세(`solution-style`) 원자 카드 레지스트리 및 브리프 슬라이싱 개편 설계

## 의도
109KB(825줄) 단일 산문으로 비대해진 `.claude/skills/ec2-review-pack/references/solution-style.md`를 **표준 라이브러리 전용 `registry.json` + 35줄 이하 고정 4칸 원자 서브카드(`cards/*.md`)** 체계로 분리하여, 새 풀이 규칙을 추가·개정하는 작성자(사용자 및 `ec2-update-solution-style`)에게는 스키마 린터로 통제되는 깔끔한 규격을 제공하고, `ec2-review-pack`·`ec2-problem-explain` 서브에이전트들에게는 문항의 물리적 표면 흔적과 워커 역할에 맞는 **문항·역할별 맞춤형 슬라이스 브리프**만 전달한다(실측 2026-12-01: 문항 author 18~39KB, 중간 26KB. 모든 문항에 always·circuit·svg 신호가 켜져 기본만 약 17KB다. 크기 회귀는 대표 문항 예산 테스트—PROFILE 52,000 / MOS DC 캐스코드 author 24,000 / svg 9,000 B, 2026-12-01 사용자 승인으로 상향—로 막는다). 동시에 `workbook/learning_style.py`가 원본 카드들로부터 기존 경로의 `solution-style.md`를 결정론적으로 컴파일 생성하고 상위 14개 규칙 ID를 유지함으로써, 기존 12개 스크립트·20개 테스트·기발행 21개 복습팩 호환성을 깨뜨리지 않고 모든 회귀 테스트와 신규 카드 린터를 통과하면 완료다.

분류: 아키텍처 (architectural) — 단일 마크다운 파일 파서에 규칙 레지스트리·컴파일러·표면 신호 라우터 하위 시스템을 도입하고 두 스킬의 워커 브리프 주입 계약을 개편함.

## 완료 시 동작
- **규칙 관리 및 추가 (`ec2-update-solution-style` 및 수동 편집)**:
  - 사람과 업데이터는 `.claude/skills/ec2-review-pack/references/solution-style/registry.json`과 `cards/<card-id>.md`만 편집하고, 과거 손풀이 관찰록·변경 이력은 `docs/learning/solution-style-updates/`에만 기록한다.
  - `python workbook/learning_style.py build --repo .`를 실행하면 `.claude/skills/ec2-review-pack/references/solution-style.md`가 정규 파일(`newline='\n'`)로 결정론적 재생성된다.
  - `python workbook/learning_style.py lint --repo .`는 ① 카드당 최대 35줄 초과, ② 필수 4칸(`조건`·`규칙`·`패턴`·`검수`) 누락, ③ 닫히지 않은 코드 펜스 또는 금지된 고고학 섹션(`관찰:`·`확신도:`·`변경 이력`) 혼입, ④ `history_refs` 링크 깨짐, ⑤ 원본 카드와 컴파일된 `solution-style.md` 사이의 바이트 불일치를 즉시 에러(종료 코드 1)로 차단한다.
- **서브에이전트 브리프 주입 (`ec2-problem-explain`, `ec2-review-pack`)**:
  - `epe_cli.py extract`가 문항별 원본 MD·SPICE 넷리스트의 표면 기호를 스캔해 `BUCKET/style-briefs/pN.md`(문항 맞춤형 브리프), `BUCKET/style-briefs/reviewer.md`, `BUCKET/style-routing.json`을 생성한다.
  - 병렬 복습팩(`style_brief_contract = 1`)의 `explain-author-pN`은 `style-briefs/pN.md`만 필수로 읽고(`sealed/pN/` 바깥에 두어 `explain-blind-pN`의 무오염 봉인을 유지), 노트 `author`·`style-audit`·`content-review`는 `RUN/style-brief-note.md`를, `standalone-svg-qa`는 SVG 전용 슬라이스(`RUN/style-brief-svg.md`)만 읽으며, 비회로 워커(`source-prep`, `stt`, `scope-draft`, `selection`, `scope-final`, `browser-qa`, `pdf-qa`, `concept-review`, `child-coordinator`)는 프로필 열람 및 해시 고정에서 면제된다.
- **개인화 감사(`learning_style_audit`) 및 실패 처리**:
  - `initial_reviews()`가 `style-routing.json`에서 물리적 신호가 0개인 명백한 비적용 규칙(`FREQ-01`·`FREQ-02` 고주파 신호 0개, `UNIT-01`·`CALC-02` 수치 신호 0개 순수 정성 문항)만 `disposition: 'not_applicable'`, `evidence: '[auto-router] <사유>'`로 선채움한다(단, `item['status']`는 `'not_run'`을 유지해 리뷰어가 나머지 활성 규칙을 검토·승인하기 전에는 발행을 차단).
  - 카드 원본만 수정하고 `build`를 안 돌려 `solution-style.md`와 동기화가 깨진 상태로 `extract`·`check`·`publish`·`pack_cli.py init`을 실행하면 `LearningStyleError`로 즉시 실패(fail-closed)한다.

## 이번 범위에서 제외
- **기발행 `복습노트/0902`~`1127` 산출물 소급 재작성** — CI가 기발행 팩에 live 해시 대조를 하지 않으며 과거 승인 보존 원칙상 건드리지 않음.
- **교과서 737문항·기출 61문항 MD 및 정리노트 `manifest.json`에 수동 태그 필드 추가** — 표면 기호 보수적 스캐너로 누락 없이 해결되므로 798개 원본 MD 수정을 배제함.
- **`workbook-solution` 스킬(`references/rules.md`) 통합** — 문제집 내장 답안지 전용 별도 규격(1300자 제한 등)이므로 분리 유지함.
- **자연어 표기 규칙 전체의 신규 AST/DOM 린터 코드화** — 기존 기계 검사는 유지하되 새 DOM 파서 대량 작성은 별도 작업으로 분리함.

## 접근 방식 비교
| 옵션 | 접근 방식 | 장점 | 단점 | 선택 |
|---|---|---|---|---|
| A | **컨테이너 외피 컴파일 (`registry.json` + `cards/*.md` → `solution-style.md` 자동 빌드 + 워커 슬라이스 브리프)** | Python 3.10+ 표준 라이브러리만 사용; 기존 12개 스크립트·20개 테스트·심볼릭 링크 금지가 무수정 호환되면서 워커 입력만 문항·역할별 슬라이스로 경량화(실측 author 18~39KB, 중간 26KB; 예산 테스트로 회귀 방지) | 카드 수정 후 `learning_style.py build` 단계 1회 필요 (`lint`/`check_style`로 자동 강제) | ✔ |
| B | **`solution-style.md` 폐지 + 다중 파일 스냅샷 스키마 전면 교체** | 빌드 산출물 파일이 남지 않음 | `manifest.py`, `answer_overlay.py`, `epe_*`, `pack_*` 12개 스크립트와 20개 테스트 픽스처를 전부 재작성해야 하며 구버전 `rerender` 호환 위험 큼 | — |
| C | **단일 `solution-style.json` 직접 관리** | 파일 1개로 스키마 강제 가능 | LaTeX 수식 백슬래시 이중 이스케이프(`\\frac`, `\\parallel`)로 편집 가독성 붕괴, 단일 거대 파일 문제 미해결 | — |

## 구현 명세

### 1. 디렉터리 구조 및 스키마
원본은 `.claude/skills/ec2-review-pack/references/solution-style/` 아래에 배치한다:
- `registry.json`: `schema_version: 2`, `version_date`, `max_card_lines: 35`, `preamble: "cards/00-preamble.md"`, `rules: [...]` (기존 14개 상위 ID `UNIT-01`..`FREQ-02` 순서 고정).
- 각 `rules[i]` 항목: `{"id": "UNIT-01", "title": "공학 단위와 환산", "auto_na_signal": "numeric" | "freq" | null, "cards": [...]}`.
- 각 서브카드 메타데이터: `{"card_id": "unit-01", "file": "cards/unit-01.md", "surfaces": ["explain", "note", "pdf"], "signals": ["numeric"], "history_refs": ["docs/learning/solution-style-updates/..."]}`.
- 각 서브카드(`cards/<card_id>.md`, `00-preamble.md` 제외) 본문 규격(최대 35줄, 닫히지 않은 코드 펜스 금지):
  - 첫 줄: `#### <card_id>: <소제목>`
  - 필수 4칸 불릿: `- **조건:**`, `- **규칙:**`, `- **패턴:**` (`❌` 및 `✅` 포함), `- **검수:**`
  - 금지 문자열: `- **관찰:**`, `- **확신도:**`, `## 변경 이력`, `## 내부 리뷰어 부록`
- 고고학 아카이브: 기존 `solution-style.md`의 초기 관찰 표, 적용 예시 6개, 내부 리뷰어 부록, `CORRECT-01` 문항별 오기 사례 11건, 변경 이력 전문은 `docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md`에 보존한다.

### 2. 보수적 표면 신호 라우터 (`workbook/learning_style.py`)
- 입력: 문제 `meta: dict` 및 `sections: list[tuple[str, str]]` (`## 회로`, `## 조건`, `## 구할 것`, 원문).
- 신호 집합:
  - `always`: 항상 활성.
  - `circuit`: `## 회로 — 없음`이 아니거나 본문에 저항/전원/트랜지스터/임피던스 기호가 있으면 활성(기본 활성).
  - `numeric`: `## 조건` + `## 구할 것`에서 수식 첨자 숫자(`M_1`, `Q_2`, `r_{o1}`)를 제외한 실제 수치, `=`, `%`, `\approx`, `≈`가 하나라도 있으면 활성. 0개면 `UNIT-01`, `CALC-02`를 `auto_not_applicable`(`"수치·단위 대입이나 반올림이 없는 순수 정성·기호 문항"`)로 판정.
  - `mos` / `bjt`: SPICE `M...`/`nmos`/`pmos` 또는 본문 `MOS|NMOS|PMOS|V_\{?(GS|TH|ov|DS)|W/L|\\mu_[np]|M_\d` → `mos`; SPICE `Q...`/`npn`/`pnp` 또는 본문 `BJT|바이폴라|\\beta|V_\{?(BE|CB|CE|A)|r_\\pi|Q_\d` → `bjt`. 둘 다 미검출 시 보수적으로 `mos`와 `bjt` 모두 활성.
  - `diff_mirror`: `ch10` 포함, `section`이 `9.2`~`9.5`로 시작, 또는 `차동|differential|CMRR|V_\{?(CM|id|od)|I_\{?(SS|EE|REF|copy)|거울|mirror` 검출 시 활성.
  - `feedback`: `ch12` 포함 또는 `귀환|feedback|loop|루프|A_\{?\\mathrm\{?(open|closed)|R_F|레이저` 검출 시 활성.
  - `freq`: `ch11`·`ch15` 포함, SPICE 커패시터 라인(`(?m)^\s*C\S+`), 또는 `C_\{?(\\pi|\\mu|GS|GD|DB|SB|CS|in|out|L|F|M|[0-9])|커패시터|용량|주파수|극점|영점|pole|zero|\\omega|\\tau|H\(s\)|Z\(s\)|Z_\{?(out|in)\}\(s\)|Bode|필터|filter` 검출 시 활성. 0개면 `FREQ-01`, `FREQ-02`를 `auto_not_applicable`(`"커패시터·주파수 응답 성분이 없는 저주파·DC 문항"`)로 판정.
  - `svg`: `explain-author`, `note`, `standalone-svg-qa`에서 활성.

### 3. 통합 경계
- `workbook/learning_style.py`: `REGISTRY_PATH = '.claude/skills/ec2-review-pack/references/solution-style/registry.json'`. `(repo / REGISTRY_PATH).is_file()`일 때 `read_style(repo)` 및 `check_style(repo, expected)`가 `build_style_markdown(repo)`와 `(repo / STYLE_PATH).read_bytes()`의 바이트 일치를 검증한다. `registry.json`이 없는 임시 테스트 저장소(`tmp_path`)에서는 단일 파일 `solution-style.md`만 읽는 기존 동작을 그대로 유지한다.
- `ec2-problem-explain`: `extract`가 `registry.json` 존재 시 `BUCKET/style-routing.json`, `BUCKET/style-briefs/<pN>.md`, `BUCKET/style-briefs/reviewer.md`를 생성하고 `build`의 `initial_reviews`가 `auto_not_applicable`만 선채움한다.
- `ec2-review-pack`: `init_run(..., workflow='parallel')`에 `style_brief_contract = 1`을 추가하고 `RUN/style-brief-note.md` 및 `RUN/style-brief-svg.md`를 생성한다. `stage-problem-index`는 추출된 문항별 브리프를 `root / 'style-briefs' / '<pN>.md'`(`sealed/` 외부)에 저장해 `explain-author-pN`에만 전달한다.

## 설계 결정
### 확신 결정 (Confident)
| # | 결정 항목 | 채택안 | 근거 |
|---|---|---|---|
| 1 | 메타데이터 파서 포맷 | 표준 라이브러리 `json` (`registry.json`) 사용 | `manifest.py:3`, `check_html.py:3` stdlib 계약 및 Python 3.10+ 준수 |
| 2 | `references/solution-style.md` 처리 | 결정론적 컴파일 정규 파일로 유지 | `epe_source.py:47-50` 심볼릭 링크 금지 및 12개 스크립트·20개 테스트 호환 |
| 3 | 규칙 카드 폴더 위치 | `references/solution-style/cards/*.md` 하위 배치 | `ec2-review-pack/tests/test_skill_files.py:84-85` 링크 도달성 충돌 방지 |
| 4 | 상위 감사 규칙 ID 체계 | 기존 14개 상위 ID(`UNIT-01`~`FREQ-02`) 유지 + 25개 서브카드 분할 | `learning_style.py:19` 정규식 및 저장소 내 31곳 참조 보호 |
| 5 | 문항 라우팅 입력원 | 원본 MD 수정 없이 `meta` + SPICE + 본문 기호 보수적 스캔 | 기출 61문항 `section` 부재 및 34.4% 다중 장 혼합 상태에서 미탐 0% 보장 |
| 6 | 정리노트 슬라이싱 단위 | 역할별(`style-brief-note.md` / `style-brief-svg.md`) 슬라이싱 | 정리노트 `manifest.json` 토픽에 단원·소자 태그 없음 |
| 7 | 비회로 워커 프로필 주입 | `style_brief_contract=1`에서 `scope-draft`·`browser-qa`·`pdf-qa`·`concept-review`·`child-coordinator` 면제 | `pack_parallel.py:226-231` 불필요한 열람 및 해시 고정 제거 |
| 8 | 합성 테스트 픽스처 호환 | `registry.json`이 존재하는 저장소에서만 카드↔`solution-style.md` 동기화 검증 | `test_learning_style.py`, `_util.py` 등 임시 저장소 테스트 20개 무수정 호환 |
| 9 | 파일 쓰기 개행 및 실행기 | 모든 `.py` 텍스트 쓰기에 `encoding='utf-8', newline='\n'` 및 `sys.executable` 사용 | `tests/test_host_portability.py:44-61` AST 검사 통과 |
| 10 | 필수 호환 문구 보존 | `circuit-02-svg-port.md`에 `"위치 표시 예외"` 문구 보존 | `ec2-review-pack/tests/test_skill_files.py:133` 통과 보장 |

### 확정된 사용자 결정 (Confirmed)
| # | 결정 항목 | 확정값 | 상태 |
|---|---|---|---|
| 11 | 서브카드 최대 줄 수 상한 (`max_card_lines`) | `35줄` | **[confirmed by default]** |
| 12 | `CORRECT-01` 문항별 오기 사례 11건 위치 | 아카이브(`docs/learning/solution-style-updates/`)로 이관하고 카드에는 일반 원칙만 유지 | **[confirmed by default]** |
| 13 | 감사 `[auto-router]` 자동 비적용 선채움 범위 | `FREQ-01`·`FREQ-02`(고주파 신호 0개) 및 `UNIT-01`·`CALC-02`(순수 정성 문항)만 선채움 | **[confirmed by default]** |
