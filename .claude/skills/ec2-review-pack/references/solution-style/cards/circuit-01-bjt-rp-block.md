#### circuit-01-bjt-rp-block: 저항을 포함한 다이오드 접속형·이미터 팔로워 BJT 블록
- **조건:** 저주파 활성 영역 BJT에서 (1) 외부 연결이 위 단자 $x$와 이미터 $e$뿐이고 반대 단자가 AC 접지인 구동점 저항(베이스·컬렉터 경로에 $R_P$), 또는 (2) 컬렉터가 AC 접지이고 베이스에 직렬 저항 $R_X$가 연결된 이미터 팔로워의 이미터 출력 저항.
- **규칙:** 알려진 블록으로 보고 연결 확인 → 적용 조건 한 줄 → 근사식으로 쓰며 등가회로·시험원 그림을 추가하지 않는다. $R_P$만으로 미지의 귀환 구조라고 분류하지 않는다.
  - 베이스 경로($x=C$, $x\to R_P\to B$)·이미터 팔로워 출력(컬렉터 AC 접지, 베이스 저항 $R_X$): $\beta\gg1$에서 $R_{xe}\approx\left(\frac1{g_m}+\frac{R_P}{\beta}\right)\parallel r_o$, $R_{out,\mathrm{EF}}\approx\left(\frac1{g_m}+\frac{R_X}{\beta}\right)\parallel r_o$처럼 쓴다. $1/g_m$을 지우거나 $r_\pi$ 속에 숨기지 않으며 근사 기호 `≈`와 $\beta\gg1$ 조건을 밝힌다. 정확식이 필요한 예외도 $\left[\frac{\beta}{\beta+1}\left(\frac1{g_m}+\frac{R_P}{\beta}\right)\right]\parallel r_o$처럼 $1/g_m$을 보이며, 유한 $\beta$만으로 보정 유도를 덧붙이지 않는다(보정 전체식은 내부 검산).
  - 컬렉터 경로($x=B$, $x\to R_P\to C$): $R_P\ll r_o$, $\beta\gg1$이면 $R_{xe}\approx\frac1{g_m}\parallel r_o$(유한 베이스 전류면 $\parallel r_\pi$ 추가). $R_P\gtrsim r_o$면 $R_{xe}\approx r_\pi\parallel\frac{1+R_P/r_o}{g_m}$로 $R_P$를 남긴다. $g_mr_o\gg1$만으로 $R_P/r_o$가 작아지지 않는다.
  - 제3 연결·몸체효과·고주파 기생·바이어스 변화가 있으면 확대하지 않고, $R_P$가 동작점을 바꾸면 새 $g_m,r_o,r_\pi$를 쓴다.
- **패턴:**
  - ❌ $R_{xe}\approx\frac{r_\pi+R_P}{\beta+1}$, $R_{out,\mathrm{EF}}=\frac{r_\pi+R_X}{\beta+1}\parallel r_o$ ($1/g_m$ 항이 $r_\pi$ 속에 숨음)
  - ✅ $R_{xe}\approx\left(\frac1{g_m}+\frac{R_P}{\beta}\right)\parallel r_o$, $R_{out,\mathrm{EF}}\approx\left(\frac1{g_m}+\frac{R_X}{\beta}\right)\parallel r_o$ ($\beta\gg1$)
- **검수:** 베이스/컬렉터 경로·팔로워 구조를 구별하고 $\beta\gg1$·$R_P/\beta$·$R_P/r_o$ 조건을 확인했는가? 기본식과 정확식 예외 모두 $1/g_m$이 독립 항으로 보이는가?
