#### gain-01-cb-block: 공통 베이스의 알려진 저항 블록과 $|v_\pi|$ 체인룰
- **조건:** 저주파 활성 영역, $r_o$ 생략 가능, 베이스가 $R_B$를 거쳐 교류 접지로 이어지는 이미터 입력 단.
- **규칙:** 단락 $G_m$ 경로에서는 $1/g_m+R_B/\beta$부터 읽는다($R_B$는 그 측정 조건에서 베이스가 보는 외부 저항, 출력 단락 컬렉터 유입 양일 때 $G_m=-1/(1/g_m+R_B/\beta)$, $R_B=0$이면 $-g_m$).
  - 전압비 연쇄 곱으로 $v_{out}/v_E$를 구할 때는 $|v_\pi|$를 중간 다리로 두어 $\frac{v_{out}}{v_E}=\frac{|v_\pi|}{v_E}\cdot\frac{v_{out}}{|v_\pi|}=\frac{r_\pi}{r_\pi+R_B}\cdot(g_m R_{out})=\frac{\beta R_{out}}{r_\pi+R_B}$로 전개한다($v_B$는 $R_B$ 양단 노드 전압, $|v_\pi|$는 $r_\pi$ 양단 전압이므로 혼동하지 않는다).
  - 첫 식에는 두 항(또는 $|v_\pi|$ 분압비와 $g_m R_{out}$)을 직접 보이고 후속 식에는 이미 구한 $R_{\mathrm{in,open}}$·$A_{\mathrm{open}}$ 같은 회로량을 쓴다. 유한 $r_o$나 다른 입력·귀환 경로가 영향을 주면 그 모델에서 다시 판단한다.
- **패턴:**
  - ❌ $R_B\ne0$인데 $G_m=-g_m$, 또는 $v_{out}/v_E=g_m R_{out}$(분압 누락) / $v_B$를 $|v_\pi|$로 혼동
  - ✅ 단락 경로 $G_m=-\frac{1}{1/g_m+R_B/\beta}$, 전압비 경로 $\frac{v_{out}}{v_E}=\frac{r_\pi}{r_\pi+R_B}\cdot g_m R_{out}=\frac{\beta R_{out}}{r_\pi+R_B}$
- **검수:** 단락 경로는 $1/g_m+R_B/\beta$가, 전압비 경로는 $|v_\pi|$ 분압비 $\frac{r_\pi}{r_\pi+R_B}$와 $g_m R_{out}$이 명확히 보이는가?
