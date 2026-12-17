#### gain-01-ef-block: 이미터 팔로워(CC) 전압 이득 블록
- **조건:** 저주파 활성 영역 BJT에서 컬렉터가 AC 접지이고 베이스 입력($v_X$)→이미터 출력($v_{out}$) 전압 이득을 구하는 이미터 팔로워(CC) 단.
- **규칙:** 이미터 쪽 분압 직관이 보이도록 $\beta\gg1$ 조건과 근사 기호 `≈`를 밝히고 $v_{out}/v_X\approx\frac{R_E}{1/g_m+R_E}$로 쓴다.
  - $V_A<\infty$이면 컬렉터가 AC 접지이므로 $r_o$ 양단이 이미터–AC 접지에 걸려 외부 이미터 부하와 정확히 병렬이 된다. 먼저 $R_E=r_o\parallel R_{E,\mathrm{ext}}$로 묶어 대입한다.
  - 앞단 로딩용 베이스 입력 저항은 표준형 $R_{in}=r_\pi+(\beta+1)R_E$를 유지한다. 유한 $\beta$ 정확식이 필요하거나 $R_E$ 분모에 $(\beta+1)$이 있어 통분이 유리할 때도 먼저 $\frac{R_E}{1/g_m+R_E}$에서 출발해 $1/g_m\to\frac{r_\pi}{\beta+1}$로 바꿔 $\frac{(\beta+1)R_E}{r_\pi+(\beta+1)R_E}$로 정리한다.
- **패턴:**
  - ❌ $\frac{v_{out}}{v_X}=\frac{(\beta+1)R_E}{r_\pi+(\beta+1)R_E}$ ($1/g_m$ 분압 구조가 숨음)
  - ✅ $\frac{v_{out}}{v_X}\approx\frac{R_E}{1/g_m+R_E}$ ($\beta\gg1$, $R_E=r_o\parallel R_{E,\mathrm{ext}}$)
- **검수:** $V_A<\infty$에서 $r_o$를 $R_E$에 병렬 포함했고, $\beta\gg1$ 조건·`≈`와 함께 $1/g_m$이 독립 항으로 보이는가?
