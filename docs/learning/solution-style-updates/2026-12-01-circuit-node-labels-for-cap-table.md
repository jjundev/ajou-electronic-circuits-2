# 2026-12-01 기생 용량 표 노드 기호의 회로도 직접 표기 및 캡션 간소화

## 변경 배경
- 1104 P3(`P11.48`) 기생 용량 표의 `<caption>`("출력 시험 · X는 베이스, Y는 이미터 시험 전압 단자, 0은 교류 접지")이 `.claude/skills/ec2-problem-explain/assets/note-template.html`의 `table { display:block; }` 규칙과 2열짜리 좁은 표 폭이 겹쳐 세로 4줄로 뭉치는 문제가 발생했다.
- 또한 회로도 SVG의 전압 라벨(`v_b`, `v_t(+)`, `V_G`, `V_X(+)`)과 표의 노드 기호(`X`, `Y`, `G₃`, `0`)가 분리되어 있어 독자가 표 캡션 번역문을 거쳐 회로도와 매핑해야 하는 불편이 있었다.

## 확정 사항 (`/grill-yourself`, 모두 추천안 `A` 확정)
- **CSS 수정:** `.claude/skills/ec2-problem-explain/assets/note-template.html`에서 `.table-wrap > table { display:table; width:100%; overflow-x:visible; }` 복원 및 `.table-wrap > table caption` 좌측 정렬·여백 추가.
- **`#5=A` (1104 적용 범위):** `p1~p5` 전체 5문항 일괄 적용.
- **`#6=A` (회로도 노드 라벨):** 표 기호와 전압 기호 병기(예: `X (v_b)`, `Y (v_t)(+)`, `G₃ (V_G)`, `Y (V_X)(+)`). 기존 노드 점의 `data-node-color`(파랑/빨강)를 공유해 풀이 단계 핀(`㉠, ㉡`)과 구분.
- **`#7=A` (교류 접지 `0` 표기 밀도):** DC 전원(`V_CC`, `V_DD`)·고정 바이어스(`V_b`)처럼 비자명한 AC 접지 단자 옆에만 중립색(`fig-muted`)으로 `(0)` 표기. 일반 GND 기호 옆에는 중복 표기하지 않음.
- **표 `<caption>`:** 긴 노드 범례를 제거하고 `"출력 시험 기생 용량"`, `"캐스코드 기생 용량"` 등 1줄 제목만 유지.

## 명세 해시
- 변경 전 SHA-256: `12e8c1c65b2457371ae4ad752150fedce5a965eb8d0d5073df250bc07d119de3`
- 변경 후 SHA-256: `12edc644f5f4ada46f829c1992eb245d5445309a9ecbe088dffaf6bfa98ac6ba`
- 규칙 ID 수: 14개 유지 (`FREQ-02` 본문 확장)
- 검증: `python -m pytest workbook/tests/test_learning_style.py -q` → 29 passed.
