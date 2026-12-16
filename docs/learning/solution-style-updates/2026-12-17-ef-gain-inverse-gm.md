# 이미터 팔로워(CC) 전압 이득 $R_E/(1/g_m+R_E)$ 블록 추가

기록일은 2026-12-17(Asia/Seoul)이다. 반영 규칙은 [개인 풀이 명세의 GAIN-01](../../../.claude/skills/ec2-review-pack/references/solution-style.md) 하위 서브카드 `gain-01-ef-block`에 둔다.

## 입력과 배경

- **명시적 요청**: [기말고사대비 v1 Q2](../../../기말고사대비/v1/.assets/md/Q2.md) 해설의 이미터 팔로워 전압 이득 $\frac{(\beta_2+1)R_{E2}}{r_{\pi2}+(\beta_2+1)R_{E2}}$ 대신, 이미터 쪽 분압 직관이 드러나는 $\frac{R_{E2}}{1/g_{m2}+R_{E2}}$ ($\beta_2\gg1$) 형태로 개인 풀이 명세와 Q2 해설을 함께 업데이트하도록 확정했다.
- 새 손풀이 첨부는 없었다.
- 변경 전 명세(`solution-style.md`) SHA-256: `867397109f190e091bc7397ce91a4f9e3433a5e30d3299c1046979b866c51845`
- 변경 전 `registry.json` SHA-256: `6c12f7f3fef24b97c65318d60e5f76be2cdb32fb5ae188afafd3f5eea31b1f22`

## 확정된 적용 범위와 규칙

| 항목 | 확정 내용 |
|---|---|
| 배치 위치 | `GAIN-01` 하위 새 서브카드 `gain-01-ef-block` (`signals: ["bjt"]`, `surfaces: ["explain", "note", "pdf"]`) |
| 적용 대상 | 컬렉터가 AC 접지인 BJT 이미터 팔로워(CC) 단의 전압 이득 $v_{out}/v_X$ |
| 표기 규칙 | $\beta\gg1$ 조건과 근사 기호 `≈`를 밝히고 $\frac{R_E}{1/g_m+R_E}$로 표기($V_A<\infty$ 시 $R_E=r_o\parallel R_{E,\mathrm{ext}}$ 포함). 앞단 로딩용 $R_{in}=r_\pi+(\beta+1)R_E$는 유지. |
| 동시 반영 산출물 | `기말고사대비/v1/.assets/fragments/p2.html`, `기말고사대비/v1/문제해설_기말고사대비_v1.html`, `기말고사대비/v1/.assets/evidence/Q2-sympy.py` |

## 검증

- `python workbook/learning_style.py build --repo .` 및 `lint --repo .` 실행: `style lint PASS` 확인
- `python 기말고사대비/v1/.assets/evidence/Q2-sympy.py`: $\beta_2=100$ 기준 $v_{out}/v_X$ 근사 오차 0.0132% 확인
