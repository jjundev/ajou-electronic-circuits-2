# 이미터 팔로워 출력 저항의 $1/g_m + R_X/\beta$ 표기 확장

기록일은 2026-12-17(Asia/Seoul)이다. 반영 규칙은 [개인 풀이 명세의 CIRCUIT-01](../../../.claude/skills/ec2-review-pack/references/solution-style.md) 하위 서브카드 `circuit-01-bjt-rp-block`에 둔다.

## 입력과 배경

- **명시적 요청**: [기말고사대비 v1 Q2](../../../기말고사대비/v1/.assets/md/Q2.md) 해설의 이미터 팔로워 출력 저항 표기 $\frac{r_{\pi2}+(R_C\parallel r_{O1})}{\beta_2+1}$에서 $1/g_{m2}$ 항이 $r_{\pi2}$ 속에 숨어 직관이 떨어지는 문제를 확인한 뒤, 현실적인 $\beta\gg1$ 근사와 기존 `circuit-01-bjt-rp-block` 표기에 통일해 $\left(\frac{1}{g_m}+\frac{R_X}{\beta}\right)\parallel r_o$ 형태로 표기하도록 확정했다.
- 새 손풀이 첨부는 없었다.
- 변경 전 명세(`solution-style.md`) SHA-256: `e97e5216527c72b51e679f545bd147430034f8a36e18e021c1b7505aca4b227d`
- 변경 전 `registry.json` SHA-256: `e078aa4f5b9c21c37d6f4f2e06f1c7263964b2b81e229447e0c629291f59cf2f`

## 확정된 적용 범위와 규칙

| 항목 | 확정 내용 |
|---|---|
| 배치 위치 | `CIRCUIT-01` 하위 기존 서브카드 `circuit-01-bjt-rp-block` 확장 (`signals: ["bjt"]`, `surfaces: ["explain", "note", "pdf"]`) |
| 적용 대상 | 컬렉터가 AC 접지이고 베이스에 직렬 저항 $R_X$가 연결된 이미터 팔로워의 이미터 출력 저항 |
| 표기 규칙 | $\beta\gg1$ 조건과 근사 기호 `≈`를 밝히고 $R_{out,\mathrm{EF}}\approx\left(\frac{1}{g_m}+\frac{R_X}{\beta}\right)\parallel r_o$처럼 $1/g_m$을 독립 항으로 표기 |
| 동시 반영 산출물 | `기말고사대비/v1/.assets/fragments/p2.html`, `기말고사대비/v1/문제해설_기말고사대비_v1.html`, `기말고사대비/v1/.assets/evidence/Q2-sympy.py` |

## 검증

- `python workbook/learning_style.py build --repo .` 및 `lint --repo .` 실행: `style lint PASS` 확인
- `python 기말고사대비/v1/.assets/evidence/Q2-sympy.py`: $\beta_2=100$ 기준 $R_{e2}$ 상대 오차 1.000%, $R_{out,\mathrm{open}}$ 상대 오차 0.964% 확인
