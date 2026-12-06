# 2026-12-06 KHN 합산단 계수 치환($a, b, c$) 풀이법 확장

## 변경 배경 및 입력
- 1204 P6(KHN 대역 통과 전달 함수와 $R_5$·$R_6$ 설계, `2021-1_기말-Q5`) 손풀이 과정에서 $V_Y=1$ 역방향 적분기 대입 이후 합산단의 복잡한 저항 분수 계수를 매 줄 전개하지 않고 간결하게 정리하는 해법으로 **합산단 계수 치환($a, b, c$) + $aV_{in}$ 정규화 + $R_1R_2C_1C_2$ 일괄 나눗셈 표준형 + 설계 연쇄 역산($c \to b$)**을 채택했다.
- 입력 손풀이 이미지: `media_1796542669222_3e8a39f4.jpg` (SHA-256: `e88a6837748e443b0dd82b4d1a5829f637ff93bb7f44b05d8abe8b4e1268f50f`, 1쪽 — 1204 P6).
- 관찰 내용:
  - 비반전 분압 $V_p = \frac{R_5 V_{in} + R_4 V_X}{R_4 + R_5}$, 반전 분압 $V_p = \frac{R_3 V_{out} + R_6 V_Y}{R_3 + R_6}$에서 $V_{out} = (1+R_6/R_3)V_p - (R_6/R_3)V_Y$를 세우고, $V_Y=1 \Rightarrow V_X=-sR_2C_2,\ V_{out}=s^2R_1R_2C_1C_2$까지 도출함.
  - 이어지는 대입에서 저항 분수 3개를 $a, b, c$로 치환($V_{out} = aV_{in} + bV_X - cV_Y$)해 $aV_{in} = s^2R_1R_2C_1C_2 + bsR_2C_2 + c$로 1줄 정리하고, $\frac{V_X}{V_{in}} = \frac{aV_X}{aV_{in}}$의 분자·분모를 $R_1R_2C_1C_2$로 한 번에 나눠 표준 2차형을 얻은 뒤 마지막에만 $a, b, c$를 복원하는 방식을 채택함.
  - (참고) 손풀이 중간 KCL 식의 우변 부호 오타($\frac{V_{in}-V_p}{R_4}=\frac{V_X-V_p}{R_5}$)는 수학적 오류로 선호에 채택하지 않음(바로 아래 ①번 분압식은 정확).

## 확정 사항 (`/grill-yourself`, 모두 추천안 확정)
- **규칙 배치:** 기존 `CALC-01` 하위 `calc-01-unit-node-kcl.md`에 통합 확장 (`surfaces: ["explain", "note", "pdf"]`, `signals: ["freq"]`).
- **적용 범위(`#5` 확정):** KHN 2문항(`1204` P6·P7).
- **MD 동기화(`#6` 확정):** `복습노트/1204/문제설명_1204_Biquad_Filters.html`과 `.assets/문제설명_1204_Biquad_Filters.md` 함께 동기화.
- **설계 표기(`#7` 확정):** `1204` P6 (1)·(2) 모두 $a, b, c$ 연쇄 역산($\omega_n^2 \to c \to b = \frac{1+c}{1+R_5/R_4}$)으로 일관 연결.

## 명세 해시 및 검증
- 변경 전 `solution-style.md` SHA-256: `4fc4e84b9ad9f7447d05bd243f272fba8ee727a76390ce71100c46f867728911` (45,462 B)
- 변경 전 `registry.json` SHA-256: `91183adce07f0e7b317c8102e81597b906cfc2098f6226e8ddf55e4e7f199904` (15,205 B)
- 변경 후 `solution-style.md` SHA-256: `71a6525a6c5d1b512039311ded73c710f5c18b2d29ed724ddb00c94e6ea6d5b4` (46,641 B, 예산 52,000 B 미만)
- 규칙 ID 수: 14개 유지 (`CALC-01` 하위 `calc-01-unit-node-kcl.md` 확장)
- 검증: `python workbook/learning_style.py lint --repo .` (`style lint PASS`), `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -q` (80 passed), SymPy 기호·수치 검산 및 `1204` P6·P7 HTML 수식 구분자·마크업 검증 통과.
