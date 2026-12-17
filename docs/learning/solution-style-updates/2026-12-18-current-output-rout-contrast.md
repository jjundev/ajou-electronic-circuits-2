# 직렬 전류 감지 $R_{out,\mathrm{open}}$ vs 출력 노드 병렬 저항 대비 설명·SVG 규칙 반영

기록일은 2026-12-18(Asia/Seoul)이다. 반영 규칙은 [개인 풀이 명세의 GAIN-01](../../../.agents/skills/ec2-review-pack/references/solution-style.md) 하위 서브카드 `gain-01-feedback-loop`에 둔다.

## 입력과 배경

- **명시적 요청**: [기말고사대비 v2 Q3](../../../기말고사대비/v2/.assets/md/Q3.md) 개루프 출력 저항 $R_{out,OL}$ 풀이 논의 중 확정된 선호를 개인 풀이 명세와 영향받는 모든 해설(`v1~v3` Q3) 및 `파이널정리노트.html`에 반영한다.
  - 직렬 전류 감지(C–V, C–C) 레이저 구동 회로에서 레이저 $D_1(R_L)$은 구동 부하이므로 $R_{out,\mathrm{open}}$은 $R_L$을 뗀 두 단자 사이에서 직렬 합($R_{\mathrm{up}}+R_{\mathrm{dn}}$)으로 구하고, 앞 단 이득 계산에 쓴 출력 노드–접지 병렬 저항($R_L$ 포함)과 측정 단자·$R_L$ 배제·병렬 대 직렬 경로가 다르다는 점을 1~2줄 설명과 좌·우 2패널 대비 SVG로 함께 밝힌다.
  - 컴파일 명세 예산(`COMPILED_BUDGET`)을 `52,000 B`에서 `56,000 B`로 상향해 기존 규칙 압축 없이 여유 있게 서술한다.
- 변경 전 명세(`solution-style.md`) SHA-256: `3dd6a79985508d973c277f154ed7ced6a89bae734375a605674867600c3df76b`
- 변경 전 `registry.json` SHA-256: `92f371c423244d64ff5d5edecc3a6bdcb52241324936768fa0ab95c716459024`

## 확정된 적용 범위와 규칙

| 항목 | 확정 내용 |
|---|---|
| `gain-01-feedback-loop` | 직렬 전류 감지 출력에서 노드–접지 병렬 저항($R_L$ 포함) vs $R_L$ 제거 두 단자 직렬 $R_{out,\mathrm{open}}$ 대비 설명(1~2줄) 및 좌·우 2패널 대비 SVG 병기 |
| 예산 정책 | `workbook/tests/test_learning_style.py`의 `COMPILED_BUDGET = 56_000` 상향 |
| 동시 반영 산출물 | `기말고사대비/v1/.assets/fragments/p3.html`, `v2/.assets/fragments/p3.html`, `v3/.assets/fragments/p3.html`, 각 `문제해설_기말고사대비_v{1,2,3}.html`, `기말고사대비/.final-note-src/fragments/s05.html`, `기말고사대비/파이널정리노트.html` |

## 검증

- 변경 후 명세(`solution-style.md`) SHA-256: `e1713355e7c63fa861089355e08167f17e1dad5aed097dd4b1680bf4fcac2b3e` (크기 `52,820 B < 56,000 B`)
- `python workbook/learning_style.py build --repo .` 및 `lint --repo .`: `style lint PASS`
- `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -q`: `80 passed`
- `v1/v2/v3` `build_explain_html.py` 및 `.final-note-src/build_final_note.py`: 4종 HTML 재생성 성공, 인라인 SVG 전체 XML 파싱 통과 (`v1: 220,123 B`, `v2: 222,908 B`, `v3: 248,042 B`, `파이널정리노트: 164,384 B`)
