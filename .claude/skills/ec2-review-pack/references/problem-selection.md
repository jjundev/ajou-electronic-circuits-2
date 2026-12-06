# 복습문제 선별 규칙 (선발자 · 메인 · 리뷰어 공통)

복습문제는 **workbook에 이미 있는 문항 전체를 고르기만** 한다. 자작·변형·일부 소문항 절취는 하지 않는다. 실전 시험 대비를 위해 **① 미사용 기출 최우선, ② 기출 기준 비출제 유형 전면 배제, ③ 기출과 동일한 출제 문법·난이도(풀이 호흡)를 가진 교과서 문항만 최대 20문항 이내로 선발**한다. 기초 개념 점검은 `ec2-concept-check`(확인문제 HTML)가 담당하므로 복습문제에 워밍업·기초 확인 문항을 넣지 않는다. 다른 회차에서 사용한 문항은 선행 문제·핵심 기출에도 예외 없이 항상 제외하며, 같은 회차 재생성만 자기 이력에서 제외한다. 참고 풀이 유무와 무관하게 선발하되 원문·그림이 판독 불가이거나 독립 검산이 끝나지 않은 문항은 최종 발행하지 않는다.

새 실행은 manifest에 `"selection_policy": "exam-first-v3"`를 선언한다. 기존 `exam-first-v2` 및 과거 정책 없는 발행 팩은 읽기 호환을 유지하지만, 새 생성에서 구 정책을 쓰거나 생략해 검증을 우회하지 않는다. 아래는 공통 선발 명세이며 해설 저작·독립 검산·발행은 `ec2-problem-explain`의 기존 게이트를 따른다.

## 1. 후보 목록
병렬 RUN의 선발자는 이 명령을 실행하지 않고 브리프 `candidates`를 읽는다. 아래는 레거시 RUN의 예시이며 `<작업 폴더>`는 브리프 `allowed_output_roots[0]`이다.
```bash
<python> <SKILL>/scripts/problem_index.py --repo <REPO> --used <REPO>/복습노트 --exclude-range <range> --chapters <이번 범위 장, 예: 9,10> --format json --catalog-out <작업 폴더>/exam-catalog > <작업 폴더>/candidates.json
```
- JSON schema v2의 `problems`에는 교과서의 절/난이도 정보와 기출의 `selection`(주제·필요 개념·학습 목표·분류 근거/상태), `subparts`, `depends_on`, `detail_path`가 있고, 최상위 `catalog_exam_ids`에 전체 기출 카탈로그 ID 목록이 들어 있다. 기출의 `detail_path`는 `catalog_root` 기준이다. `reference_solution`은 `none | answer_only | solution`, `used_in_ranges`는 이번 회차를 제외한 사용 회차 목록이다. 풀이 보유 여부는 우선순위나 범위·정답 승인 근거가 아니다.
- 상세 JSON은 원본 MD 전체·구획별 본문·exam.yaml·원본/다시 그린 그림 경로를 보존한다. 그림 경로와 `md_path`는 REPO 기준이다.
- 기본 TSV 인터페이스도 유지한다(`--format`을 생략). 새 복습팩은 JSON을 사용한다.
- `--exclude-range <range>`: 이번 range를 다시 돌릴 때 자기 자신의 이전 `.assets/problems.txt`가 USED로 잡혀 같은 문제를 다시 못 고르는 일을 막는다.
- 종료 코드 1이면 stderr의 `ERROR` md는 후보에서 빠진 것이다. 보고서 "미해결"에 적는다(md는 고치지 않는다).
- `used: true`인 id는 이전 팩(이번 range 제외)에서 썼으므로 고르지 않는다. 전제 문항도 사용 이력과 범위를 확인한다.
- `## 풀이`가 없는 기출·교과서 문항도 후보에 포함한다. 원문을 직접 읽고 풀며, 문제은행 원본에 임시 풀이를 써넣지 않는다. 카탈로그 `eligible`은 원문 파싱/그림 확인을 통과했다는 뜻이며 수업 적합성·정답 검증을 뜻하지 않는다.
- 저장된 `from_the_past/json`은 전체 기출 보관본이며 매 실행에 신뢰하지 않는다. 후보 명령은 최신 MD로 RUN 카탈로그를 생성한다. 파싱·그림·중복 ID·의존성 오류가 있으면 보고하고 기출 선별을 중단한다. 복습팩 실행 중 저장소 원본이나 저장 JSON을 갱신하지 않는다.

## 2. 범위 맞추기
- 요약의 `## 교과서 절 대조`에서 "다룸"인 절 번호 집합과 그날 연습할 학습 목표를 만든다(예: `{9.1.1, 9.1.2}`, 반회로 구성·출력저항 계산). **잠깐 한 줄 언급한 한계/배경과 실제로 풀이 절차를 배운 내용을 엄격히 구분한다.**
- 교과서 문제: `secnum`이 그 집합의 절이거나 하위 절(`9.1.2` → `9.1.2.x`)인 것만 후보다. `secnum`이 `10.2`처럼 상위 절이거나 `Design Problems`이면 제목과 원문을 읽고 다룬 내용만으로 풀리는지 확인한다.
- 기출: 관련 장 → 전역 `selection.required_concepts`와 소문항별 필요 개념 → 의존성·사용 이력 순으로 좁힌다. 소문항 태그는 비망라적이므로 전역 개념과 함께 읽는다. 그 뒤 상세 JSON의 **원문·조건·구할 것·회로 설명·실제 그림·참고 풀이(있으면)**를 읽고 모든 소문항이 배운 내용만으로 풀리는지 확인한다. 풀이가 없으면 직접 풀어 요구 개념을 판단한다.
- `selection.status`(`unclassified | draft | reviewed | stale`)는 초기 탐색 힌트일 뿐 범위 일치나 정답 검산 승인이 아니다. 분류가 없다는 이유만으로 좋은 문제를 누락시키지 않는다.
- 수업에서 아직 안 다룬 개념(예: 다음 시간 예고된 사양 설계, 아직 안 배운 주파수 응답·귀환 로딩)이 소문항 하나라도 필요하면 문항 전체를 `deferred`로 보류하고 `missing_concepts`를 기록한다. 이후 회차 생성 시 이전 팩의 `.pack/selection-review.json` 보류 목록을 다시 확인하되 이미 다른 회차에 수록됐다면 항상 제외한다.
- `forbidden_outside_preview` 용어가 핵심인 문제는 제외한다.

## 3. 3단계 기출 기준 선별 (기출 우선 → 비출제 배제 → 기출형 교과서 보완)

**최대 20문항(선행 문항 포함), 최소 문항 수·종류별 할당량 없음.** 억지로 개수를 채우지 않는다. 도입부·개념 수업이라 실전 시험형 후보가 0개면 `problems: []`, PDF 없음과 이유를 보고한다. 이번 range가 전부 전자회로1 복습(Lec1–2)이어도 0개가 정상이다.

### 3.1 1단계 — 미사용 기출 최우선 채택
- 범위 내 미사용 기출(`from_the_past`) 전체를 먼저 검토한다. 원문 조건이 완결되고 판독 가능한 범위 내 미사용 기출은 연도·영문 여부와 무관하게 우선 선발한다(원문 수치 누락·`[판독 불가]`로 독립 풀이가 불가능한 문항만 `ambiguous_source`로 제외).
- 기출 간 우선순위는 **최근 확정 기출(`2019`·`2021`·`2023`)을 `priority: "core"` 최우선**으로 두고, 같은 유형을 반복하는 과거 기출(`2013`–`2018`)은 `extra`로 배치하거나 완전히 동일한 질문이면 대표 문항을 남긴다. 근거 없이 빈출/예상 적중이라고 부르지 않는다.
- 기출만으로 이번 수업의 시험 출제 가능 목표가 충분히 덮이면 교과서 문제를 0개 넣어도 좋다.

### 3.2 2단계 — 기출에 비추어 시험에 출제되지 않을 문제 전면 배제
최근 기출(`2019`·`2021`·`2023`)의 실제 출제 유형은 다음 **3가지(`archetype`)뿐**이다:
1. `circuit_analysis`: 구체적 회로도가 주어지고 DC 동작점/전류 복사·반회로·소신호 모델($g_m, r_\pi, r_o, G_m, R_{out}$ 및 $g_m r_o \gg 1$ 근사)·노드 KCL·밀러 정리·귀환 루프 절단(로딩 포함)으로 **이득·임피던스·CMRR·극점·전달함수 $H(s)$**를 2~4단계로 도출하는 문항.
2. `parameter_design`: 회로 토폴로지가 고정된 상태에서 목표 전류비·이득·출력저항·$(\omega_n, Q)$ 사양으로부터 **미지 소자 1~2개 값을 방정식/계수 비교로 유일하게 역산**하는 문항.
3. `concept_essay`: 시험 1번 서술형(20점) 또는 기말 정의식 유도형처럼 **핵심 회로의 도입 동기·장단점·물리적 한계 요인**(예: 전압 바이어스 한계와 전류 거울, 캐스코드 장점, 차동쌍 CM 제거와 유한 테일/불일치 한계, 밀러 효과와 대역폭 감소) 또는 **핵심 정의식($f_T \to \omega_T = g_m/C_{GS}$ 등) 유도**를 묻는 문항.

위 3가지에 해당하지 않는 아래 **5대 비출제 유형은 수업에서 개념을 언급했더라도 절대 선발하지 않는다**:
- **작도·스케치·특성 그래프 판독 전용 (`non_exam_style`)**: 복소평면 극점 궤적(root locus) 그리기, 보드선도/시간 파형 작도, 회로 없는 특성 곡선 판독(`## 회로 — 없음 (특성 그래프 문제…)`).
- **블록도 변환·순수 대수 증명·반례/비평 (`non_exam_style`)**: 전달함수를 미분기/적분기 블록도로 옮기기, 회로 해석 없는 부등식·극값 대수 증명, 근사식이 깨지는 병리적 반례, 잘못된 시험원 배치 비평.
- **다수 회로 단순 나열 판별 및 1단계 기초 확인 (`non_exam_style` / `difficulty_mismatch`)**: 8~16개 회로의 극성·감지/반송 형태만 나열식으로 묻는 드릴, $\omega \to 0/\infty$ 극한이나 소자 개방/단락 결과를 한 줄 말로 답하는 문항, 공식 하나에 숫자만 대입하거나 설계 가능 여부(Yes/No)만 한 줄로 판정하는 1~2분짜리 단순 문항.
- **자유도 열린 개방형 설계 및 시뮬레이션 (`non_exam_style`)**: 토폴로지·바이어스 자유도가 열려 해가 하나로 정해지지 않는 `"회로를 설계하라"`류 `Design Problems` 및 SPICE 시뮬레이션 문항(고정 회로의 유일 역산인 `parameter_design`만 허용).
- **기출 미출제·수업 비강조 지엽 주제 (`low_exam_probability`)**: Wilson/Regulated Cascode 정량 계산, 대신호 비선형 $\Delta I_D$ 곡선, $\Delta V_{TH}$ 오프셋, 개방 회로 시정수법(OCT), 1 dB 피킹 크기 식 등 기출 전례가 없고 수업에서도 핵심 풀이 절차로 다루지 않은 세부 주제.

### 3.3 3단계 — 기출과 유사한 느낌·난이도의 교과서 문항만 선별 보완
- 교과서 문제(`예제`, `장말문제`, 예외적 독립 `연습문제`)는 미사용 기출이 덮지 못한 **시험 출제 가능 핵심 목표**가 있을 때만 넣는다.
- **기출 원전 쌍둥이 중복 배제 (`duplicate_of_exam`)**: 이번 회차 또는 이전 회차 기출과 동일 회로·동일 질문인 교과서 원전(예: `2021-1_기말-Q6`이 있을 때 `E15.16`, `2023-1_기말-Q4`가 있을 때 `P15.22`, `2021-1_기말-Q5(2)`가 있을 때 `P15.25`)은 기출만 남기고 제외한다. 반면 기출이 아직 안 다룬 수업 핵심 변형(예: 같은 장 기출이 BJT만 냈을 때 대응 MOS 회로, C-C 귀환 `E12.32`, 기출 원전 문제의 미출제 다른 회로 패널)은 우선 채택한다.
- **난이도·풀이 호흡 일치**: 장말문제 `difficulty` 별표(`0/1/2`) 숫자로 기계적 컷오프를 하지 않는다(실제 기출 원전인 `P9.25`·`P9.34`는 `difficulty: 2`, `P9.49`·`P15.25`는 `0`, `E12.29`는 `"-"`). 대신 **실제 시험 한 문항 또는 10~20점 소문항 묶음(2~4단계 회로 해석, 예상 약 5~25분)**과 같은 호흡인지 확인한다.
- **`연습문제(X)` 원칙적 배제**: 예제 바로 뒤의 1단계 수치 변경·가능 여부 확인용 `연습문제(X)`는 원칙적으로 `difficulty_mismatch`로 제외한다. 단독으로 2단계 이상의 시험 소문항급 회로 해석·역산을 요구하는 드문 경우에만 선행 `E`와 함께 허용한다.
- **교과서 서술형(`concept_essay`) 제한**: 이번 회차에 서술형 기출이 1개라도 선발되면 교과서 서술형은 추가 선발하지 않는다(검증기 강제). 미사용 서술형 기출이 없을 때만 기출 1번 스타일에 정확히 부합하는 교과서 문항을 **팩당 최대 1개** 허용하며, 지엽적 상황 가정("노턴 등가로 바꾸면 왜 안 바뀌나"류)은 제외한다.
- **기출 표본이 0개인 단원(예: 13장 발진기)**: 해당 장 태그 기출이 없더라도 `catalog_exam_ids`(전체 61문항) 중 구조·풀이 호흡이 대응하는 최근 기출(예: 노드 KCL 전달함수·계수 비교 기출 또는 루프 이득 기출)을 `exam_anchors`로 지목해 같은 출제 문법을 만족하는 교과서 문항만 고른다.
- **`priority: "extra"` 우회 금지**: `core`와 `extra` 모두 위 3.2·3.3 기준과 `exam_fit` 검증을 **동일하게** 통과해야 한다. 비출제형·기초 연습 문항을 `"추가 연습(extra)"`이라는 이름으로 끼워 넣지 않는다.
- **순서 및 전제**: 출력 순서는 수업 개념 흐름과 전제 관계(`depends_on`)를 따른다(기출을 억지로 맨 앞에 몰지 않는다). 앞 문제를 전제로 하는 문항은 전제와 함께 넣거나 둘 다 빼며, 전제가 다른 회차에서 이미 사용됐다면 둘 다 제외한다. `core` 문항의 전제 문항도 `core`여야 한다.

### 흔한 합리화와 금지 판단
| 잘못된 합리화 (금지) | 실제 규칙 |
|---|---|
| `"워밍업/디딤돌로 쉬운 예제·연습문제(X)를 넣자"` | 기초 점검은 `확인문제` HTML 몫이다. 복습문제는 실전 시험급만 넣는다. |
| `"핵심은 아니지만 수업에서 언급했으니 priority: extra로 넣자"` | `extra`도 실전 시험 출제 가능 문항에만 쓴다. 비출제 유형이면 미선발하고 `coverage.gap_reason`에 적는다. |
| `"선행 E를 뽑았으니 숫자/가능 여부를 확인하는 X도 세트로 묶자"` | 1단계 대입·Yes/No 판정용 `X`는 시험에 안 나온다. `E`만 남기고 `X`는 `difficulty_mismatch`로 뺀다. |
| `"출제형 문제가 없으니 극점 궤적/블록도/직관 설명 문제라도 넣자"` | `coverage`에서 `problem_ids: []`와 비출제 배제 사유(`gap_reason`)를 적는 것이 정답이다. |

## 4. manifest 및 selection-review.json 기록 (`exam-first-v3`)
각 문제를 `{id, kind, anchor, date, why, priority, learning_goals, estimated_minutes}`로 적는다(`references/manifest-guide.md`). `why`는 무엇을 연습하며 왜 기출 또는 기출급 보완 문항으로 선택했는지 한 줄로 적는다.

`RUN/selection-review.json`을 먼저 작성한다. `policy: "exam-first-v3"`, 현재 `catalog_sha256`, 다음 필드를 갖는다:
- `candidates`: **선택 문항 전체**, **범위 밖 포함 미사용 기출 전체**, 그리고 **검토 후 탈락시킨 범위 내 주요 교과서 후보**의 판정 배열.
  - 공통 필드: `{id, disposition: "selected"|"excluded"|"deferred", scope: "in_scope"|"out_of_scope"|"unclear", reason}`
  - `disposition == "deferred"`일 때: `scope: "out_of_scope"` 및 `missing_concepts: ["미학습 개념"]` 필수.
  - `disposition == "selected"`일 때(`core`·`extra` 모두 필수): `scope: "in_scope"` 및 아래 `exam_fit` 객체 필수:
    ```json
    "exam_fit": {
      "archetype": "circuit_analysis | parameter_design | concept_essay",
      "exam_anchors": ["2021-1_기말-Q6"],
      "difficulty_note": "가상 단락과 2노드 KCL에서 Q·발진 경계를 유도하는 2단계 호흡으로 기출 Q6과 동급"
    }
    ```
    (`exam_anchors`는 `catalog_exam_ids`에 실제 존재하는 기출 ID 1개 이상. 선발된 기출 자체는 자기 ID 또는 최신 쌍둥이 기출 ID를 적고, 교과서 문항은 느낌·난이도 기준이 된 최근 기출 ID를 적는다.)
  - `disposition == "excluded"`이고 `scope == "in_scope"`일 때: `exclude_code` 필수. 허용값:
    - `"duplicate_of_exam"`: 선발/기사용 기출과 동일 회로·동일 요구 중복
    - `"non_exam_style"`: 스케치·블록도·순수 대수 증명·다수 회로 단순 판별·개방형 자유 설계·SPICE 등 비출제 형식
    - `"difficulty_mismatch"`: 1단계 단순 대입/극한 단답/Yes-No 확인(`X` 등)으로 너무 쉽거나, 다중 기교 퍼즐로 시험 호흡 초과
    - `"low_exam_probability"`: 기출 전례 없고 수업에서도 핵심 풀이로 다루지 않은 지엽 주제
    - `"ambiguous_source"`: 원문 조건 결손·판독 불가
    - `"redundant_variant"`: 이미 선발한 문항과 숫자만 다른 반복
- `coverage`: `{goal, problem_ids: [선발 ID], gap_reason?: 이유}`. 문항 `learning_goals`와 정확히 연결한다. 출제형 후보가 없어 문제를 뽑지 않은 목표(`problem_ids: []`)나 `extra`만 있는 목표에는 `gap_reason`(예: `"기출 기준 비출제 유형(극점 궤적 작도·1줄 직관 설명)만 존재해 미선발"`)을 기록한다.
- `cross_pack_review`: `{missing_types: [...], repeated_types: [...], deferred_ids: [...]}`. 다른 팩의 목록/선발 검토를 읽고 전체 시험 범위 빈틈·유형 반복·보류 기출 회수 여부를 기록한다.

문제가 1개 이상이면 확정 뒤 **처음 후보와 같은 `--chapters`, `--used`, `--exclude-range`**로 실행해 선택 근거·카탈로그/내용 해시·전체 소문항·의존성·`exam_fit`을 기록한다. 문제 0개이면 생략한다.
```bash
<python> <SKILL>/scripts/problem_index.py --repo <REPO> --used <REPO>/복습노트 --exclude-range <range> --chapters <장> --format json --catalog-out <작업 폴더>/exam-catalog --candidates-input <브리프 candidates> --selection-manifest <작업 폴더>/manifest.json --selection-review <작업 폴더>/selection-review.json --selection-out <작업 폴더>/selection.json > <작업 폴더>/selection-candidates.json
```
- 원본·후보·사용 이력이 달라지면 기록을 거부한다. 입력 `candidates.json`에 stdout을 덮어쓰지 않는다.
- 후보 외/USED/중복 ID, 일부 소문항 선택, 전제 누락·역순, `exam_fit`/`exclude_code` 누락, 교과서 `concept_essay` 초과를 거부한다.
- PDF 빌드 전 manifest와 `selection.json`의 ID·순서를 대조한다. 선별을 바꾸면 기록도 다시 만든다.
- 조립기는 `RUN/selection.json`을 `.assets/selection.json`에, 검토 기록을 `.pack/selection-review.json`에 보존한다. 문제지 빌드에 `--selection <팩>/.assets/selection.json`을 전달한다. 해설 HTML·동반 MD에는 학습량 행을 출력하지 않으며 PDF 표시는 기존 PDF 정책을 따른다.

## 4.1 참고 풀이 없는 문항의 검증
- 후보 자격과 최종 발행 자격을 구분한다. 작성자는 원문에서 직접 풀고 독립 검토자는 작성자의 결과를 보기 전에 원문/그림에서 따로 푼다. 회로 연결·극성·출력 정의·근사 조건 및 식·수치·단위·극한 조건을 대조한다.
- 답이 일치하지 않으면 원인을 해결하고 재검토한다. 무해설 자체가 disputed는 아니다. 원문 모호/해결 불가/검증 미완료면 withheld로 보고한다. 필요하면 같은 목표의 차순위 출제형 후보를 선발하고 목록·원본 snapshot·해설 검토를 정상 절차로 새로 수행한다.
- 참고 풀이 있는 문항도 동일하게 검산한다. SymPy나 같은 식의 수치 재대입만으로 독립 풀이를 대신하지 않는다. 원문 MD에 임시 풀이를 추가하거나 기존 발행 승인 값을 재사용하지 않는다.

## 5. 문제지 먼저 만들기 (4단계 조립에서)
```bash
<python> <REPO>/workbook/build_workbook.py --ids <id1,id2,…(manifest 순서)> --name 복습문제_<range>_<slug> \
  --mode problems --layout video-16x9 --pdf-dir <REPO>/복습노트/<range> --build-dir <RUN>/workbook-build
```
- 초기 결과는 `복습노트/<range>/복습문제_<range>_<slug>-문제.pdf` 하나다. 답안은 자식의 새 핵심 풀이·네 검토·개인화 감사·publish 후 발행된 overlay에서 부모가 만든다. [부모 통합 계약](problem-explain-integration.md)의 답안 제작·렌더 검토·원자적 교체 순서를 따른다. 원본 MD의 참고 풀이로 답안을 선행 제작하지 않는다.
- stderr 줄로 원인을 구분한다.
  - `ERROR <md 경로>: …`(문제 md 자체 오류, 종료 코드 2): 그 id를 후보에서 같은 절의 다른 출제형 문제로 바꿔 manifest를 고치고 한 번만 다시 만든다. 또 실패하면 그 id를 빼고 "미해결"로 보고한다.
  - `ERROR <name>: …`(렌더링·Chrome·네트워크 오류, 종료 코드 1): md 문제가 아니므로 id를 바꾸지 않는다. "미해결"로 보고한다.
  - `OVERFLOW <파일>: <id>`(종료 코드 1): PDF는 남는다. 그 문제 쪽이 넘친 것이므로 id를 바꾸지 않고 "미해결"로 보고한다(workbook md 수정은 이 스킬의 일이 아니다).
- 인터넷이 필요하다(Pretendard, KaTeX CDN).
