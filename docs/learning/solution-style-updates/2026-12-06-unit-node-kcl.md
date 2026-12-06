# 2026-12-06 기준 노드 1 정규화 역방향 KCL 풀이법 추가

## 변경 배경 및 입력
- 1204 P1(이득 $K$를 갖는 Sallen-Key 전달함수, `2021-1_기말-Q6`) 손풀이 과정에서 다중 노드 연립방정식을 가장 쉽고 실수 없이 정리하는 해법으로 **기준 노드 $= 1$ 정규화 + 역방향 KCL 대입**을 채택했다.
- 입력 손풀이 이미지: `media_1796535962145_47a31b9d.jpg` (SHA-256: `80e84f08b0ba1f722852ac239f26e2cd91f2fb46bbe96aa4074019898312f7d5`, 1쪽 — 1204 P1).
- 관찰 내용:
  - 목표비를 $\dfrac{V_{out}}{V_{in}}=\dfrac{V_X}{V_{in}}\cdot\dfrac{V_{out}}{V_X}$로 분해하고 $V_X=1$, $V_{out}=K$로 기준을 고정함.
  - 노드 $X$ KCL($I_2=sC_2=(V_Y-1)/R_2 \Rightarrow V_Y=1+sR_2C_2$)을 먼저 구해 노드 $Y$ KCL에 그대로 대입함으로써 분수 중첩을 피함.
  - 비반전 증폭기 이득 $K=1+R_3/R_4$는 끝까지 기호로 유지한 뒤 마지막에만 대입함.

## 확정 사항 (`/grill-yourself`, 모두 추천안 확정)
- **규칙 배치:** 기존 `CALC-01`(중간값과 역산) 아래 새 서브카드 `calc-01-unit-node-kcl.md` 추가 (`surfaces: ["explain", "note", "pdf"]`, `signals: ["freq"]`).
- **적용 범위(`#6` 확정):** 순수 KCL 5문항(`1202` P11, `1204` P1·P4·P8·P9) + KHN 2문항(`1204` P6·P7) 총 7문항.
- **MD 동기화(`#7` 확정):** 대상 `문제설명_*.html`과 대응하는 `.assets/문제설명_*.md`를 함께 동기화.

## 명세 해시 및 검증
- 변경 전 `solution-style.md` SHA-256: `0417ae4f52eba1e25e82056d0228e11142f931f75375328c0b43ee2e8bfe577e`
- 변경 전 `registry.json` SHA-256: `56b177554c83c1a124b87008d87ab7cbc69b71d7decb13daed2d585eaa2bdb42`
- 변경 후 `solution-style.md` SHA-256: `4fc4e84b9ad9f7447d05bd243f272fba8ee727a76390ce71100c46f867728911` (45,462 B, 예산 52,000 B 미만)
- 규칙 ID 수: 14개 유지 (`CALC-01` 하위 서브카드 1개 추가)
- 검증: `python workbook/learning_style.py lint --repo .` (`style lint PASS`), `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -q` (80 passed).
