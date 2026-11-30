#### circuit-01-mos-blocks: 다이오드 접속 MOS와 소스 쪽 저항
- **조건:** 다이오드 접속 MOS나 게이트가 AC 접지인 소스 쪽 저항(CG 입력 등)이 있는 저주파 문항.
- **규칙:** 다이오드 접속(몸체효과 무시)은 결선 확인 뒤 $(1/g_m)\parallel r_o\approx1/g_m$이고 반대 단자가 AC 접지면 양쪽에서 같다. 몸체효과 포함 시 $[1/(g_m+g_{mb})]\parallel r_o$, 반대 단자가 움직이거나 일반 MOS·BJT 컬렉터면 확대하지 않는다.
  - 소스 쪽 저항(수업 규칙): $\lambda=0$이면 $1/g_m$, $\lambda\gt0$이면 $(1/g_m)\parallel r_o$. 전류원 부하·$R_D\sim r_o$면 일반식 $(R_D+r_o)/(1+g_mr_o)$를 한 줄 언급 후 수업 규칙으로 진행한다. 같은 값을 $R_{in,\mathrm{open}}$과 테브난 분압에 재사용한다.
  - 결선 경로의 $R_P$: 게이트 경로면 전압 강하가 없어 $(1/g_m)\parallel r_o$, 드레인 경로면 게이트 전류 0과 무관하게 $R_P/r_o$를 확인한다.
- **패턴:**
  - ❌ $\lambda\gt0$인데 $R_{in,\mathrm{open}}=1/g_{m1}$, 분압엔 다른 값
  - ✅ $R_{S1}=(1/g_{m1})\parallel r_{O1}$을 $R_{in,\mathrm{open}}$과 $\frac{R_{D1}}{R_A+R_{S1}}$에 사용
- **검수:** 결선·몸체효과·반대 단자를 확인했고 소스 쪽 저항이 $\lambda$에 맞으며 두 곳에서 같은가?
