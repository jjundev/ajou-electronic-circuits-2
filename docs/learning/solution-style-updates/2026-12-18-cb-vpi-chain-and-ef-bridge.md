# CB($R_B\ne0$) $|v_\pi|$ 체인룰 및 EF $1/g_m \to r_\pi/(\beta+1)$ 통분 브리지 반영

기록일은 2026-12-18(Asia/Seoul)이다. 반영 규칙은 [개인 풀이 명세의 GAIN-01](../../../.claude/skills/ec2-review-pack/references/solution-style.md) 하위 서브카드 `gain-01-cb-block`, `gain-01-ef-block`에 둔다.

## 입력과 배경

- **명시적 요청**: [기말고사대비 v2 Q2](../../../기말고사대비/v2/.assets/md/Q2.md) 풀이 논의 중 확정된 두 가지 선호를 개인 풀이 명세와 Q2 해설 HTML 본문(`fig-q2-open` SVG 포함)에 반영한다.
  1. 베이스 저항 $R_B$가 달린 BJT 공통 베이스(CB) 단의 전압 이득 $v_{out}/v_E$를 전압비 연쇄 곱으로 풀 때, $|v_\pi|$를 중간 다리로 두어 $\frac{|v_\pi|}{v_E}\cdot\frac{v_{out}}{|v_\pi|}=\frac{r_\pi}{r_\pi+R_B}\cdot(g_m R_{out})=\frac{\beta R_{out}}{r_\pi+R_B}$로 전개한다(기존 출력 단락 $G_m=-1/(1/g_m+R_B/\beta)$ 경로와 역할 분리 병기).
  2. 이미터 폴로어(EF) 전압 이득에서 유한 $\beta$ 정확식이나 $R_E$ 분모 $(\beta+1)$ 통분이 필요할 때도 먼저 익숙한 $\frac{R_E}{1/g_m+R_E}$를 적은 뒤 $1/g_m \to \frac{r_\pi}{\beta+1}$로 바꿔 $\frac{(\beta+1)R_E}{r_\pi+(\beta+1)R_E}$로 정리한다.
- **참고 필기**: 사용자 Q2 풀이 이미지(대화 첨부, 저장소 미복사)에서 $v_{out}/v_E=g_m R_{out}$ 누락 및 $v_B$와 $|v_\pi|$ 혼동 가능성을 확인함(수학적 오류는 선호로 채택하지 않고 방어 규칙으로 반영).
- 변경 전 명세(`solution-style.md`) SHA-256: `667a00b3ee9ecdd328803f3d8a72f1904174c8ebafc9e5f3b769b02ec42846e7`
- 변경 전 `registry.json` SHA-256: `f8eea7251218dde1f3e3188635a1f9f2a000cfd8bd532cb1173f46a19a7e2a37`

## 확정된 적용 범위와 규칙

| 항목 | 확정 내용 |
|---|---|
| `gain-01-cb-block` | 기존 단락 $G_m=-1/(1/g_m+R_B/\beta)$ 경로 유지 + 전압비 연쇄 곱 경로에 $\frac{v_{out}}{v_E}=\frac{|v_\pi|}{v_E}\cdot\frac{v_{out}}{|v_\pi|}=\frac{r_\pi}{r_\pi+R_B}\cdot(g_m R_{out})=\frac{\beta R_{out}}{r_\pi+R_B}$ 병기($v_B$와 $|v_\pi|$ 혼동 금지) |
| `gain-01-ef-block` | 유한 $\beta$ 정확식·$(\beta+1)$ 통분 시에도 $\frac{R_E}{1/g_m+R_E}$에서 출발해 $1/g_m\to\frac{r_\pi}{\beta+1}$ 치환으로 $\frac{(\beta+1)R_E}{r_\pi+(\beta+1)R_E}$ 연결 |
| 동시 반영 산출물 | `기말고사대비/v2/.assets/fragments/p2.html`($A_{OL}$ 3단 체인룰 + `fig-q2-open` SVG $|v_{\pi 2}|$ 표기), `기말고사대비/v2/문제해설_기말고사대비_v2.html` |

## 검증

- 변경 후 명세(`solution-style.md`) SHA-256: `7d2ca474f4f1e3c55d4d8caf08db8aa3245fa08c7913fa98723d17966ec8010f` (크기 `51,543 B < 52,000 B`)
- `python workbook/learning_style.py build --repo .` 및 `lint --repo .`: `style lint PASS`
- `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -q`: `80 passed`
- `python 기말고사대비/v2/build_explain_html.py`: `문제해설_기말고사대비_v2.html` 재생성 성공 (`210,296 bytes`, SVG XML·스타일 검증 통과)
- `python 기말고사대비/v2/.assets/evidence/Q2-sympy.py`: `ALL Q2 ASSERTIONS PASSED`
