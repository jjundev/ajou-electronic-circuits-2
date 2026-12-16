# 공통 이미터 베이스 직렬저항(RB) 이득 블록 추가

기록일은 2026-12-17(Asia/Seoul)이다. 반영 규칙은 [개인 풀이 명세의 GAIN-01](../../../.claude/skills/ec2-review-pack/references/solution-style.md) 하위 서브카드 `gain-01-ce-rb-block`에 둔다.

## 입력과 배경

- **명시적 요청**: [기말고사대비 v1 Q1(2)](../../../기말고사대비/v1/.assets/md/Q1.md) 풀이를 확인하는 과정에서, 기존 `gain-01-cb-block`(공통 베이스 전용)과 마찬가지로 **공통 이미터(CE) 베이스에 직렬 저항 $R_B$가 연결된 경우**에도 저주파 전압 이득의 첫 식으로 $A_{v0}=-\frac{R_{out}}{1/g_m+R_B/\beta}$ 형태를 우선 쓰도록 규칙 추가를 요청하고 확정했다.
- 새 손풀이 첨부는 없었다.
- 변경 전 명세(`solution-style.md`) SHA-256: `71a6525a6c5d1b512039311ded73c710f5c18b2d29ed724ddb00c94e6ea6d5b4`
- 변경 전 `registry.json` SHA-256: `044a5581df974745b6cafa05265bdbc2c46ab41a3de83fdcad5cd82b8865ce42`

## 확정된 적용 범위와 규칙

| 항목 | 확정 내용 |
|---|---|
| 배치 위치 | `GAIN-01` 하위 새 서브카드 `gain-01-ce-rb-block` (`signals: ["bjt"]`, `surfaces: ["explain", "note", "pdf"]`) |
| 1차 적용 범위 | 이미터가 AC 접지(차동 반회로 가상 접지 포함)이고 베이스에 직렬 $R_B$가 있는 CE 단. $r_o$는 $R_{out}$ 병렬에만 들어가므로 $V_A<\infty$에서도 정확히 $A_{v0}=-\frac{R_{out}}{1/g_m+R_B/\beta}$ 성립. |
| 이미터 축퇴 $R_E$ 경계 | $R_E$가 함께 있는 경우는 $V_A=\infty$, $\beta\gg1$ 조건에서만 $A_{v0}\approx-\frac{R_{out}}{1/g_m+R_E+R_B/\beta}$로 확장하고, 유한 $r_o$나 다른 경로가 개입하면 확대 금지. |
| 원문에 $r_\pi$만 주어진 경우 | $-\frac{R_{out}}{1/g_m+R_B/\beta}$를 먼저 세운 뒤 $\beta=g_mr_\pi$ 관계를 밝혀 동치형 $-\frac{r_\pi}{R_B+r_\pi}g_mR_{out}$을 함께(또는 최종 치환으로) 표기. |
| 고주파 밀러 가드레일 | $C_\mu$는 내부 베이스–컬렉터 사이에 걸리므로 밀러 배수 $(1-A_v)$에는 $R_B/\beta$가 빠진 내부 이득 $A_{v,BC}=-g_mR_{out}$만 사용. |

## 검증

- 변경 후 명세(`solution-style.md`) SHA-256: `e97e5216527c72b51e679f545bd147430034f8a36e18e021c1b7505aca4b227d` (`48,674 B`, 예산 52,000 B 미만)
- 검증 결과: `style lint PASS`, `pytest` 통과
