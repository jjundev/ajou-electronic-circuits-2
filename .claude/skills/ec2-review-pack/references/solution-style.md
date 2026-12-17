<!-- AUTO-GENERATED FROM .claude/skills/ec2-review-pack/references/solution-style/registry.json — DO NOT EDIT DIRECTLY — sha256:e5a6c313681d1b665a636eb7b92ac83e23cf36f80b5116718f22cd9ec0a9d76f -->
# 전자회로2 개인 풀이 방식

버전 기준일: 2026-12-01. `solution-style/cards/*.md`에서 `learning_style.py build`로 컴파일한 명세다(직접 수정 금지). 관찰·이력은 `docs/learning/solution-style-updates/`에 둔다.

## 산출물 경계

- 원문 조건·회로·문항 ID·소문항·정답의 정확성이 표기 취향보다 우선한다.
- 해설은 판단 → 첫 식 → 중간식 → 소문항별 답을 한 번씩, 이유는 식 곁에 짧게 쓰고 기본 개념·문제 패널 내용은 반복하지 않는다([문제설명 저작 규칙](../../ec2-problem-explain/references/authoring.md)).
- 답안 PDF는 같은 경로를 압축하고 video-16x9·하단 180px 자막 여백을 유지한다. workbook `## 풀이`는 요청 시에만 동기화하고 원본 PDF·그림·손풀이는 고치지 않는다.

## 수업 기본 근사

$g_mr_o\gg1$, $g_mR_e\gg1$이 기본이다($R_e$는 외부 축퇴 저항, 내부 $r_e=1/g_m$ 제외). 유한 $r_\pi$면 $R_e^*=R_e\parallel r_\pi$로 $R_{out}\approx g_mR_e^*r_o$, 캐스코드는 해당 소자의 $g_mr_o$를 첨자와 함께 곱한다. 원문이 정확식·반대 조건을 명시할 때만 예외이며 유한 $\beta$·$r_\pi$만으로는 근사를 취소하지 않는다.

## 간결한 풀이의 우선순위

1. 원 회로에서 알려진 블록으로 직접 합성하고 펼친 등가회로는 부족할 때만 그린다.
2. $R_{out}$은 독립원 영점화 뒤 먼 부분부터 합성하고 위·아래 가지는 마지막에 병렬.
3. 약분·병렬·배율 정리 뒤 수치를 마지막에 넣는다.
4. 익숙한 블록은 조건 확인 뒤 바로 치환한다.
5. 대칭 차동은 반회로부터, 설계는 제약 → 범위 → 선택 → 역산 → 검산.
6. 연립방정식보다 연쇄 이득 곱·로딩 치환·노턴→테브난·접지 연결 직렬 판정.

## 한 행에 하나의 식

독립 계산 대상 하나당 display 블록(PDF는 줄) 하나다. $g_m$, $r_\pi$, $r_o$를 쉼표·\quad로 묶지 않는다. 같은 양의 `식 = 대입 = 결과`와 같은 값 소자의 등식 묶음은 허용하고 넘치면 세로로 나눈다.

## 적용 감사

규칙마다 문항별 적용 위치나 `not_applicable` 이유를 기록하고 실제 검토 없이 `pass`를 채우지 않는다. 명세는 이 파일 SHA-256으로 고정되며 형식 검사는 검산·원문 대조·화면 검토를 대체하지 않는다.

## 적용 규칙

### UNIT-01: 공학 단위와 환산

#### unit-01: 공학 단위와 환산
- **조건:** 수치·단위를 대입하는 문항(정성 문항에 수치를 억지로 넣지 않음).
- **규칙:** MOS는 V·mA·kΩ·mS로 쓰고 첫 사용에서 환산한다($100\ \mu\mathrm{A/V^2}=0.1\ \mathrm{mA/V^2}$). mA×kΩ=V, mS×kΩ=1, mS×kΩ²=kΩ를 유지하고 인자·답에 $[\mathrm{V/V}]$ 등 단위를 적는다. BJT $g_m=1/26\ \mathrm{S}$도 되지만 kΩ과 곱하면 $10^3$을 분자에 적는다.
- **패턴:**
  - ❌ $A_v=-\frac{1}{50}\cdot5=-0.1$
  - ✅ $A_v=-\frac{1000}{50}\ \mathrm{mS}\cdot5\ \mathrm{k\Omega}=-100\ [\mathrm{V/V}]$
- **검수:** 환산·차원이 맞고 S·kΩ 곱에 $10^3$이 있는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)

### CALC-01: 중간값과 역산

#### calc-01-design-inverse: 중간값 분리와 설계 역산
- **조건:** 소자별 중간값을 조립하거나 목표값·설계 제약에서 역산하는 문항.
- **규칙:** 목표 식 → 중간값(한 행씩, 같은 소자는 등식으로 묶음) → 대입 → 답. 목표 $R_{out}$ → $g_m$ → $W/L$ 역산 뒤 재대입한다. 설계는 제약 부등식 → 허용 범위 → 선택 이유 → 역산 → 모든 제약 검산이며 경계값·미제시 값을 유일한 답처럼 쓰지 않는다. 다른 소자·전류를 편의상 같다고 두지 않는다.
- **패턴:**
  - ❌ 근거 없이 $R_D=1\ \mathrm{k\Omega}$를 골라 $W/L$ 계산
  - ✅ $R_D\le2(V_{DD}-1.6\ \mathrm{V})/I_{SS}$ → 선택 이유 → $W/L$ → 제약 재대입
- **검수:** 역산값을 목표 식과 모든 제약에 대입했는가?

#### calc-01-mirror-ratio-error: 거울 축퇴 저항과 복사 오차
- **조건:** 축퇴 저항 $R_P$로 복사 전류비를 정하거나 $\lambda\ne0$·유한 $\beta$의 복사 오차를 묻는 전류 거울.
- **규칙:** 전류비 식과 공통 게이트/베이스 루프 전압을 연립해 $R_P$를 구한다.
  - 전류비: $\frac{I_{REF}}{I_1}=\frac{(V_{GS,REF}-V_{TH})^2}{(V_{GS1}-V_{TH})^2}$ 또는 $\exp\left(\frac{V_{BE,REF}-V_{BE1}}{V_T}\right)$
  - 루프: $V_{GS1}=V_{GS,REF}-I_1R_P$, $V_{BE1}-V_{BE,REF}=I_{REF}R_P$ 등
  - 오차: 먼저 $\frac{I_{copy}}{I_{nom}}$(단위 복사면 $\frac{I_{copy}}{I_{REF}}$)를 구하고 $\varepsilon=\frac{I_{copy}-I_{nom}}{I_{nom}}$.
- **패턴:**
  - ❌ 비 없이 $\varepsilon=\frac{I_{nom}-I_{copy}}{I_{copy}}$
  - ✅ $\frac{I_{copy}}{I_{REF}}=\frac{1+\lambda V_{DS,copy}}{1+\lambda V_{DS,REF}}$ → $\varepsilon=\frac{I_{copy}}{I_{REF}}-1$
- **검수:** 전류비와 루프 전압을 함께 세웠고 $\varepsilon$의 부호·분모가 맞는가?

#### calc-01-unit-node-kcl: 기준 노드 1 정규화 역방향 KCL과 합산단 계수 치환
- **조건:** 2차 이상 능동 필터(Sallen-Key, Tow-Thomas, KHN 등)처럼 다중 노드·귀환 연립으로 전달함수 $V_{out}/V_{in}$을 구하는 선형 회로 문항. 단순 1단 분압·반전이나 퇴화 회로는 기존 짧은 식을 유지한다.
- **규칙:** 선형 회로의 비율을 구하므로 출력 쪽 기준 노드($V_X=1$ 또는 $V_Y=1$)를 $1$로 정규화해 $V_{in}$을 분모 다항식으로 직접 뽑아낸다.
  - 비반전 증폭기 이득 $K=1+R_3/R_4$ 같은 단별 상수는 중간에 전개하지 않고 마지막 줄에서만 대입한다.
  - KHN처럼 합산단에 복잡한 저항 분수 계수가 여럿 붙으면 $V_{out}=aV_{in}+bV_X-cV_Y$처럼 계수를 $a,b,c$로 치환해 $aV_{in}=V_{out}-bV_X+cV_Y$로 모은 뒤 $V_Y=1$ 역방향 결과를 대입한다.
  - 목표 전달함수는 $\dfrac{V_{\text{target}}}{V_{in}}=\dfrac{aV_{\text{target}}}{aV_{in}}$로 세워 분자·분모를 최고차항 계수($R_1R_2C_1C_2$)로 한 번에 나눠 표준 2차형($s^2+\frac{b}{R_1C_1}s+\frac{c}{R_1R_2C_1C_2}$)을 만들고, 마지막 줄에서만 $a,b,c$를 원래 저항식으로 되돌린다.
  - 설계 문항에서는 표준형에서 $\omega_n^2\to c$(예: $R_6$)를 먼저 정한 뒤 $b=\frac{1+c}{1+R_5/R_4}$ 형태로 남은 저항($R_5$)을 연쇄 역산한다.
  - 오른쪽(출력 쪽) 노드 KCL·적분기 식부터 왼쪽(입력 쪽) 노드 KCL로 거꾸로 올라가며, 앞 단계에서 구한 전류와 노드 전압을 그대로 대입해 분수 중첩($1/(sRC)$ 등)을 없앤다.
  - 노드 $Y$ KCL은 들어오는 전류와 나가는 전류 방향을 일관되게 쓰되, $I_1=I_2+I_3$처럼 유출 방향($V_Y-V_{out}$)으로 묶어 이항 시 부호 실수를 줄인다.
- **패턴:**
  - ❌ $V_X$를 매 항에 달고 $1/(sRC)$ 분수식을 대입하거나, 합산단의 $\left(1+\frac{R_6}{R_3}\right)\frac{R_4}{R_4+R_5}$ 같은 저항 분수를 매 줄 통째로 전개
  - ✅ Sallen-Key: $V_X=1$, $V_{out}=K$로 두고 X KCL($V_Y=1+sR_2C_2$) → Y KCL로 $V_{in}$ 정리 뒤 $H(s)=K/V_{in}$
  - ✅ KHN 합산단: $V_{out}=aV_{in}+bV_X-cV_Y$로 묶고 $V_Y=1$($V_X=-sR_2C_2$, $V_{out}=s^2R_1R_2C_1C_2$) 대입 → $aV_{in}=s^2R_1R_2C_1C_2+bsR_2C_2+c$ → $H_{BP}=\frac{aV_X}{aV_{in}}$를 $R_1R_2C_1C_2$로 나눈 뒤 마지막에만 $a,b,c$ 복원
- **검수:** 기준 노드 $=1$ 정규화와 단별 상수($K$ 또는 $a,b,c$) 정의를 명시하고, 역방향 대입에 분수 중첩이나 저항 분수 중복 전개가 없으며, $s=0$(DC) 또는 $s\to\infty$ 극한 검산과 일치하는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-clean-circuit-solving.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-0918-0923-handwritten.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-06-unit-node-kcl.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-06-khn-coeff-substitution.md)

### CALC-02: 분수와 반올림

#### calc-02-rounding: 식 정리 후 대입과 반올림
- **조건:** 수치 대입·반올림이 있는 문항.
- **규칙:** 약분·병렬·공통 인자 소거를 기호식에서 끝내고 수치는 마지막에 넣는다. 중간량은 기호·분수·근호로 두고($5/4$, $1/40$은 다음 계산에 사용) 거대 대입식은 피한다. 표시는 소수 둘째 자리 반올림과 $\approx$, 내부 계산은 반올림 전 값이다. 불필요한 0·말줄임표 금지, 원문 정밀도 요구가 우선한다.
- **패턴:**
  - ❌ 표시한 $I_D=0.83\ \mathrm{mA}$를 $W/L$에 재대입
  - ✅ $I_{SS}=\frac53\ \mathrm{mA}\approx1.67\ \mathrm{mA}$, $W/L$에는 $\frac53$ → $\approx133.33$
- **검수:** 반올림 값 재사용으로 답이 바뀌지 않았고 동치와 근사를 구별했는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-clean-circuit-solving.md)

### CIRCUIT-01: 역할과 바라보는 방향

#### circuit-01-look-direction: 역할과 바라보는 방향의 연쇄 합성
- **조건:** $R_{out}$·구동점 저항이나 다단·다중 가지 회로의 식을 세우는 문항.
- **규칙:** 측정 조건을 적용한 원 회로에서 관찰 단자를 정하고 먼 가지부터 합성한다: $R_s^*$/$R_e^*$(범위 먼저 정의, BJT는 $r_\pi$ 포함) → 캐스코드 $g_mr_o$ 증대 → 출력 가지. 위·아래와 부하가 같은 두 노드에 붙는지 확인해 마지막에 병렬로 묶는다. 원문 소자 번호와 역할로 설명하고, 저항을 보는 화살표와 전류 방향을 구별해 기존 그림에 표시한다. 다중 가지는 가지 전류($\frac12I_{SS}\downarrow$)와 노드 전압($V_P$)을 먼저 정의하고 위쪽 소자의 역할을 고정 가정하지 않는다.
- **패턴:**
  - ❌ 출력 노드 KCL로 정확식부터 전개
  - ✅ $R_s^*=r_{o1}$ → $R_{on}\approx g_{m2}r_{o2}r_{o1}$ → $R_{out}=R_{on}\parallel R_{op}$
- **검수:** 화살표의 단자·방향·범위가 명확하고 병렬 저항이 실제로 같은 두 노드에 있는가?

#### circuit-01-mos-blocks: 다이오드 접속 MOS와 소스 쪽 저항
- **조건:** 다이오드 접속 MOS(결선 경로에 $R_P$가 있는 경우 포함)나 게이트가 AC 접지인 소스 쪽 저항(CG 입력 등)이 있는 저주파 문항.
- **규칙:** 다이오드 접속(몸체효과 무시)은 결선 확인 뒤 $(1/g_m)\parallel r_o\approx1/g_m$이고 반대 단자가 AC 접지면 양쪽에서 같다. 몸체효과 포함 시 $[1/(g_m+g_{mb})]\parallel r_o$, 반대 단자가 움직이거나 일반 MOS·BJT 컬렉터면 확대하지 않는다.
  - 소스 쪽 저항(수업 규칙): $\lambda=0$이면 $1/g_m$, $\lambda\gt0$이면 $(1/g_m)\parallel r_o$. 전류원 부하·$R_D\sim r_o$면 일반식 $(R_D+r_o)/(1+g_mr_o)$를 한 줄 언급 후 수업 규칙으로 진행한다. 같은 값을 $R_{in,\mathrm{open}}$과 테브난 분압에 재사용한다.
  - 결선 경로의 $R_P$: 게이트 경로면 전압 강하가 없어 $(1/g_m)\parallel r_o$, 드레인 경로면 게이트 전류 0과 무관하게 $R_P/r_o$를 확인한다.
- **패턴:**
  - ❌ $\lambda\gt0$인데 $R_{in,\mathrm{open}}=1/g_{m1}$, 분압엔 다른 값
  - ✅ $R_{S1}=(1/g_{m1})\parallel r_{O1}$을 $R_{in,\mathrm{open}}$과 $\frac{R_{D1}}{R_A+R_{S1}}$에 사용
- **검수:** 결선·몸체효과·반대 단자를 확인했고 소스 쪽 저항이 $\lambda$에 맞으며 두 곳에서 같은가?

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

#### circuit-01-series-thevenin: 부하 양단 직렬 판정과 노턴→테브난
- **조건:** 두 노드 사이에 부하(예: 레이저 $R_L$)가 놓인 출력 포트, 또는 입력 전류원 $I_{in}$과 병렬 저항 $R_p$가 익숙한 전압 입력 단을 구동하는 회로(주로 귀환 개루프).
- **규칙:** 시험원 노드 방정식을 길게 세우지 않는다.
  - 부하 양단에서 위·아래로 보이는 교류 접지까지의 저항(예: $1/g_{m2}$와 $R_M$, $r_{O2}$와 $R_F\parallel R_M$)이 같은 교류 접지로 이어짐을 확인해 곧바로 직렬 합으로 판정한다.
  - $I_{in}\parallel R_p$는 $V_{\mathrm{Th}}=I_{in}R_p$와 직렬 $R_p$로 바꿔 $\frac{V_X}{I_{in}}=R_p\cdot\frac{V_X}{V_{\mathrm{Th}}}$로 계산한다. $R_p$는 노턴 전류원과 짝인 입력 쪽 병렬 저항이다.
  - CG는 소스 쪽 저항($\lambda$ 규칙), 이미터가 교류 접지인 CE는 $r_\pi$와의 분압을 테브난 이득에 한 번 포함하고 $R_{in,\mathrm{open}}$과 같은 값·기호를 쓴다. 실제 입력 노드 전압은 테브난 전압과 다른 기호로 쓴다.
  - $R_{in,\mathrm{open}}$은 증폭기 입력 가지까지 연결한 저항으로 따로 읽어 폐루프 입력저항에 재사용한다. 입력 쪽을 독립 가지로 분리하기 어렵거나 원문이 방법을 지정하면 그 모델을 따른다.
- **패턴:**
  - ❌ $V_{S2}, V_F, V_X$ 노드 연립으로 레이저 양단 개루프 저항 전개
  - ✅ 위 $1/g_{m2}$, 아래 $R_M$이 같은 교류 접지로 이어짐 → $R_{\mathrm{out,open}}=\frac1{g_{m2}}+R_M$; $\frac{V_X}{I_{in}}=R_p\frac{V_X}{V_{\mathrm{Th}}}$
- **검수:** 직렬로 더한 두 저항이 실제로 같은 교류 접지로 이어지는가? 분압의 소스 쪽 저항이 $R_{in,\mathrm{open}}$과 같은 값인가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-clean-circuit-solving.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-27-lambda-source-resistance.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-diode-connected-resistor.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-explicit-inverse-gm.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-17-ef-rout-inverse-gm.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-26-block-chain-solving.md)

### CIRCUIT-02: 측정 조건을 적용한 회로에서 식으로

#### circuit-02-measure-first: 측정 조건을 적용한 회로에서 첫 식으로
- **조건:** $G_m$·$R_{out}$·이득을 구하거나 풀이 그림을 고르는 소신호 문항(순수 DC에는 시험 조건을 넣지 않음).
- **규칙:** 원 회로에 측정 조건만 적용해 블록으로 합성하고 등가회로는 결합 제어 전압·귀환·원문 요구가 있을 때만 그 부분을 펼친다(예: P9.23).
  - DC 전압원·바이어스는 AC 접지, 이상 전류원은 개방, $r_o$·종속원은 유지. $G_m$은 입력 유지·출력 단락, $R_{out}$은 입력 영점에서 본다(부하 포함 정의 확인).
  - 그림은 측정 조건 → 단순화 근거 → 노드 관계 → 첫 식. $G_m$은 단락선·$v_{out}=0$·출력 전류의 양의 방향을, 시험원 $R_{out}$은 입력 영점·$v_x/i_x$를 보이고 생략 가지는 caption에 쓴다. 유한 β·$r_o$가 답에 필요하면 그 모델을 유지하고 측정 단계별 모델을 구별한다.
  - $R_{out}$은 학습 표면에서 근사식으로 시작하고 정확식·수치 대조는 내부 검산에만 둔다(원문 요구 시 예외).
- **패턴:**
  - ❌ $v_e=i_{out}r_{o1}$ (생략 근사를 등호로 포장)
  - ✅ $r_{o2}$ 가지 생략(큰 β와 별개 조건 $g_{m2}r_{o2}\gg1$, $r_{o1}\ll\beta r_{o2}$): $v_e\approx i_{out}r_{o1}$, $i_{out}\approx g_{m2}(v_{in}-i_{out}r_{o1})$
- **검수:** 불필요한 그림이 없고 필요한 그림엔 측정 조건이 보이며 근사·첫 식이 한 모델 안에서 맞는가?

#### circuit-02-svg-port: 회로 SVG의 단자 배치·점·라벨·노드 색
- **조건:** 풀이·정리노트·MD·답안 PDF의 모든 생성 회로 SVG(하나씩 열거).
- **규칙:** 입력은 왼쪽, 출력 단자·라벨·시험원/단락 접속은 맨 오른쪽이다(같은 노드라도 왼쪽·중앙 금지).
  - 병렬 쌍은 제어 전류원 왼쪽 → $r_o$/합성 저항 오른쪽 → 출력, 축퇴 저항은 노드 아래다. $r_o$ 생략 모델에 저항을 넣지 않는다. 소자 번호·접속·극성은 유지하고 전기적 등가성만으로 위치 불일치를 승인하지 않는다.
  - 시험전류는 오른쪽→왼쪽. 시험전압 점은 출력 도선의 맨 끝(오른쪽 도선 없음)이고 $V_t(+)$는 그 위, 왼쪽을 향하는 $i_t$ 화살표·라벨은 점 왼쪽에 꼬리 간격을 두고 둔다($v_x/i_x$도 같음).
  - 점은 입력·출력·시험 단자, 이름 붙인 노드, 실제 분기점에만. 접지 기호에 닿는 점, 접지만 표시하는 비분기 단자, 도선 중간 장식 점, 연결 없는 교차에는 찍지 않는다.
  - 라벨의 첨자·극성 포함 글리프 경계는 도선에서 최소 0.6em(약 8px), 가능하면 0.6–1em이며 전압 이름은 노드 바로 곁(더 벌리면 이유 기록). 필요하면 viewBox 여백을 늘린다.
  - 라벨과 소자 기호: 자기 소자와 0.3em 이상(화살표 라벨은 0.15em), 다른 소자와 0.6em 이상 띄우고 겹치지 않는다. 어느 소자의 라벨인지 애매하면 `data-label-for`로 소자 id를 적는다. 측정과 판정은 structural-precheck가 한다.
  - SVG 안에는 소자 이름·값·제어원 라벨·노드 이름·극성·방향만 둔다. $G_m$ 제목·측정 조건·유도는 figcaption/수식으로 옮기고 `Rout` 같은 제목은 지우되 단락·입력 영점 연결은 그림에 남긴다.
  - 노드 점과 그 전압 이름·극성만 같은 파랑/빨강으로 묶어 신호 경로를 따라 교대한다(같은 노드는 같은 색, 가까운 전압 라벨은 가급적 다른 색, 인접 노드 전부 반대색 채색은 강제 안 함, 도선·소자 라벨·전류·수식은 그대로). SVG에 노드 식별자·색을 적고 PDF `--kind` 색으로 대신하지 않으며 색 없이도 구분되게 한다.
  - 위치 표시 예외: 정리노트·간략 문제설명의 `figure.circuit`에는 본문이 짚는 ㉠㉡㉢㉣(`fig-loc`)을 도선과 0.25em 이상 띄워 둘 수 있다(다른 라벨은 0.6em). 문제설명은 같은 표지 곁에서 그 위치가 첫 식에 주는 영향을 설명하며 답안 PDF 정책은 그대로다.
- **패턴:**
  - ❌ 점 오른쪽으로 도선이 이어지고 $i_t$ 화살표가 점을 덮음
  - ✅ 도선 맨 끝 점 위 $V_t(+)$, 점 왼쪽에 간격을 둔 ←$i_t$
- **검수:** 라이트·다크 HTML과 실제 PDF에서 모든 SVG의 좌→우 배치, $V_t$·$i_t$, 점, 간격·겹침, 계산된 노드 색을 확인했는가?

#### circuit-02-diff-mirror: 차동 반회로·공통 모드 2R_SS·유한 β 거울 KCL
- **조건:** 대칭 차동쌍의 차동/공통 모드, 부하 불일치·전류 거울 결합 차동 증폭기, 베이스 전류를 고려하는 BJT 전류 거울.
- **규칙:** 차동 모드는 소자·바이어스·부하 대칭과 순수 $\pm v_{id}/2$ 입력에서 대칭면 소신호 전압 0을 먼저 판단하고 반회로를 쓴다. 대응 노드 사이 저항 $R$은 $R/2$. 반회로 $G_m$ → 부하 포함 $R_{out}$ → 부호 있는 이득이며, $v_{od}$의 차 순서와 $v_{id}/2$·$v_{od}/2$, 단일 출력의 1/2를 구별한다.
  - 원문에 그림이 없는 차동쌍·전류 거울 문항도 회로를 직접 그리고 가지 전류($\frac12I_{SS}\downarrow$, $I_1,I_2,I_3\downarrow$)와 핵심 노드 전압($V_P,V_D,V_x$)을 표시한다.
  - 공통 모드: 성립 조건 → $2R_{SS}$ 반회로($v_P=(2i)R_{SS}$, 대칭선은 가상 접지 아님) → 출력 단락 $G_m$ → 입력 영점 $R_{out}$ → $A_v=-G_mR_{out}$. 테일 $R_{SS}$는 유효 블록값을 먼저 정의하고 시험 회로·긴 유도는 필요할 때만 반회로 본풀이 뒤 보충으로 둔다. BJT 유한 $\beta$는 컬렉터·이미터 전류 관계를 보존한다.
  - 부하 불일치는 두 가지 전류가 같음을 먼저 확인하고 각 출력과 차를 구한다. 전류 귀환·유한 입력 $r_o$로 전제가 깨지거나 능동 부하·거울 결합이면 실제 연결로 반회로 가능 여부를 다시 판단하고 독립 반회로를 강제하지 않는다. 원문 지정 증명·정확식이 있으면 그것이 본풀이, 반회로는 보조.
  - 유한 $\beta$ BJT 거울: 공식 대입 전에 기준 노드에서 $I_{C0}$와 베이스 전류 $I_{C,k}/\beta$의 분기를 도식에 표시하고 $I_{REF}=I_{C0}+\sum_kI_{C,k}/\beta$를 세운 뒤 면적비로 $I_{copy}$로 치환해 $\varepsilon$을 구한다.
- **패턴:**
  - ❌ CM에서 대칭선을 가상 접지로 두거나 차동 반회로에 대응 노드 사이 $R_{DD}$를 그대로 사용
  - ✅ $G_{m,CM}=\frac{g_m}{1+2g_mR_{SS}}\approx\frac1{2R_{SS}}$, $A_{CM,SE}\approx-\frac{R_L}{2R_{SS}}$; 차동은 $R_{DD}\to R_{DD}/2$
- **검수:** 차동 $R/2$와 CM $2R_{SS}$, 차동/단일 출력 계수·극성을 구별했는가? 결합·불일치에서 반회로 근거를 확인했는가? 유한 β 거울은 분기 표시와 KCL을 먼저 세웠는가?

#### circuit-02-feedback-ports: 비이상 귀환 회로의 첫 판단
- **조건:** 귀환망 로딩을 포함한 개루프로 푸는 비이상 귀환 회로.
- **규칙:** 출력에서 감지하는 양과 입력에 반송하는 양을 원 회로 위치에서 짚고, 그에 맞춰 각 복제의 반대 포트를 종단한다. 단락하는 복제 포트와 증폭기의 실제 입출력 임피던스를 구별한다.
  - 로딩이 정해진 뒤 측정 조건·연결에서 직접 읽히고 후속 식에 쓰이는 개루프 임피던스를 이득 계산 앞에 둔다. 원문 지정 순서나 임피던스에 필요한 판단이 앞서면 그 의존 관계를 따른다.
  - 부하 양단 직렬 합·노턴→테브난은 `circuit-01-series-thevenin`을 따른다.
- **패턴:**
  - ❌ 개루프 이득을 먼저 전개하고 그 안에서 $R_{D2}\parallel R_F$를 뒤늦게 유도
  - ✅ 1120 P7($\lambda=0$, 몸체효과 생략): 출력 $R_{D2}\parallel R_F$ → 입력 $(1/g_{m1})\parallel R_F$ → $A_{\mathrm{open}}$
- **검수:** 감지·반송 포트와 복제 종단이 원 회로 위치와 맞고 후속 식에 쓰는 개루프 임피던스가 이득 앞에 있는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-clean-circuit-solving.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-25-note-circuit-location-marks.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-0918-0923-handwritten.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-26-feedback-solution-order.md)

### GAIN-01: 단별 이득의 연쇄 곱과 Gm·Rout 분리

#### gain-01-chain-gm-rout: 단별 이득 연쇄 곱과 Gm·Rout 경로
- **조건:** 새로 쓰거나 고치는 이득 풀이(원문 지정 방법 우선, 미수정 문항을 이 규칙만으로 재작성하지 않음).
- **규칙:** 중간 노드 $X$를 차례로 거치고 로딩 포함 단 이득이 구해지면 $A_v=(v_X/v_{in})(v_{out}/v_X)$처럼 먼저 분해해 부호 있는 전압비를 채운다. 병렬저항은 $\parallel$로 두고 알려진 CS·팔로워 항은 $G_m$을 다시 세우지 않는다. 우회·역결합이 있으면 실제 경로를 유지한다.
  - 전류 출력은 $I_D=g_m(V_G-V_S)$ 연립 대신 전압비 곱·$1/R_L$·로딩 치환($R_L\to R_L+R_M$)·전류 분배를 쓰고, 부하 전류는 부하를 단 전압 이득을 같은 부하 저항으로 나눈다.
  - 이득과 다른 회로 상태가 필요한 임피던스는 이득 뒤에 측정 조건과 함께 둔다.
  - 연쇄가 안 되면 출력 단락 $G_m$ → 입력 영점 $R_{out}$(부하 병렬) → $A_v=-G_mR_{out}$이며 세 중간량을 생략하지 않는다. 거울 전류 합성을 독립 반회로로 바꾸지 않는다. 상단 소자 $G_m$ 영향 0을 일반 법칙으로 확대하지 않는다.
- **패턴:**
  - ❌ 단별 곱으로 충분한 2단 CS를 출력 단락 $G_m$ KCL로 전개
  - ✅ $A_v=(-g_{m1}R_{D1})\cdot\left(-g_{m2}\left[R_{D2}\parallel(R_1+R_2)\right]\right)$
- **검수:** 경로 선택 근거와 단별 부호·곱(또는 $G_m$→$R_{out}$→이득)을 확인했는가?

#### gain-01-feedback-loop: 귀환 개루프 전달비·시험점 루프 이득·레이저 출력저항
- **조건:** 귀환 회로의 개루프·폐루프 전달비, 루프 이득, 귀환 후 포트 저항을 구하는 문항.
- **규칙:** 개루프 계산은 루프를 끊은 뒤 남는 양쪽 종단을 포함한다.
  - 전류 입력은 노턴→테브난(`circuit-01-series-thevenin`)으로 $A_{\mathrm{open}}=R_F(v_X/v_{\mathrm{Th}})(v_{out}/v_X)\ [\mathrm{V/A}]$처럼 시작하고, 앞에서 구한 $R_{\mathrm{out,open}}$을 둘째 단 $-g_{m2}R_{\mathrm{out,open}}$에 그대로 쓴다. 감지 복제는 해당 단 출력에 병렬로 붙인다(1120 P5: $R_1+R_2$).
  - 시험점 루프 이득: 끊어도 로딩이 유지되고 단별로 전달되면 독립 입력을 0으로 두고 주입점 $M$·귀환점 $N$을 표시해 $-V_N/V_{\mathrm{test}}$를 노드 전압비의 곱으로 구한다. 단별 부호는 전압비 안에, 앞의 마이너스는 정의에서 한 번만. 우회·역결합이 있으면 실제 경로와 종단으로 구한다.
  - 폐루프: 분자 $A_{\mathrm{open}}$은 귀환을 끊은 상태의 실제 입력→실제 출력, 분모는 부호 있는 루프 곱을 $1+\cdots$에 그대로 넣는다. 포트 감지·합산 방식에 따라 $1+KA_{\mathrm{open}}$을 곱하거나 나눈다.
  - 직렬 전류 감지(레이저): 레이저 $D_1(R_L)$은 구동 부하이므로 개루프 출력 저항 $R_{\mathrm{out,open}}$은 $R_L$을 뗀 두 단자 사이에서 직렬 합($R_{\mathrm{up}}+R_{\mathrm{dn}}$)으로 구하고, 앞 단 이득에 쓴 출력 노드–접지 병렬 저항($R_L$ 포함, 예: $r_{O1}\parallel(R_L+R_M)$)과 다르다는 점(측정 단자·$R_L$ 배제·병렬 대 직렬 경로)을 1~2줄과 좌·우 2패널 대비 SVG로 밝힌다. 폐루프는 레이저를 단 $A_{\mathrm{open}}$으로 $R_{\mathrm{out,closed}}=(R_{\mathrm{out,open}}+R_L)(1+KA_{\mathrm{open}})-R_L$(근사 모델이면 $\approx$)을 쓰고, 노턴 단락 전류가 필요하면 전달비 전체에 $\left.\cdots\right|_{R_L=0}$을 표시한다.
- **패턴:**
  - ❌ 반전 입력인데 $A_{\mathrm{closed}}=\frac{A_1}{1+g_mR_DA_1R_2/(R_1+R_2)}$ / 레이저 $R_{\mathrm{out,open}}$과 출력 노드 병렬 저항을 구분 없이 표기
  - ✅ 1106 P7(b)·P8(b): $-(v_{g3}/V_{\mathrm{test}})(v_{d3}/v_{g3})(V_N/v_{d3})=\frac{g_mR_DA_1R_2}{R_1+R_2}$, $A_{\mathrm{closed}}=\frac{-A_1}{1+g_mR_DA_1R_2/(R_1+R_2)}$ / C–V·C–C 레이저: 노드–접지 $r_{O1}\parallel(R_L+R_M)$($R_L$ 포함) vs $R_L$ 제거 두 단자 $R_{\mathrm{out,open}}=r_{O1}+R_M$ 대비 SVG 병기
- **검수:** 루프 곱 부호를 전압비와 정의의 마이너스로 한 번씩만 반영했는가? 직렬 전류 감지에서 노드–접지 병렬 저항($R_L$ 포함)과 $R_L$ 제거 직렬 $R_{\mathrm{out,open}}$을 대비 SVG·설명하고 폐루프 마지막에 $R_L$을 뺐는가?

#### gain-01-cb-block: 공통 베이스의 알려진 저항 블록과 $|v_\pi|$ 체인룰
- **조건:** 저주파 활성 영역, $r_o$ 생략 가능, 베이스가 $R_B$를 거쳐 교류 접지로 이어지는 이미터 입력 단.
- **규칙:** 단락 $G_m$ 경로에서는 $1/g_m+R_B/\beta$부터 읽는다($R_B$는 그 측정 조건에서 베이스가 보는 외부 저항, 출력 단락 컬렉터 유입 양일 때 $G_m=-1/(1/g_m+R_B/\beta)$, $R_B=0$이면 $-g_m$).
  - 전압비 연쇄 곱으로 $v_{out}/v_E$를 구할 때는 $|v_\pi|$를 중간 다리로 두어 $\frac{v_{out}}{v_E}=\frac{|v_\pi|}{v_E}\cdot\frac{v_{out}}{|v_\pi|}=\frac{r_\pi}{r_\pi+R_B}\cdot(g_m R_{out})=\frac{\beta R_{out}}{r_\pi+R_B}$로 전개한다($v_B$는 $R_B$ 양단 노드 전압, $|v_\pi|$는 $r_\pi$ 양단 전압이므로 혼동하지 않는다).
  - 첫 식에는 두 항(또는 $|v_\pi|$ 분압비와 $g_m R_{out}$)을 직접 보이고 후속 식에는 이미 구한 $R_{\mathrm{in,open}}$·$A_{\mathrm{open}}$ 같은 회로량을 쓴다. 유한 $r_o$나 다른 입력·귀환 경로가 영향을 주면 그 모델에서 다시 판단한다.
- **패턴:**
  - ❌ $R_B\ne0$인데 $G_m=-g_m$, 또는 $v_{out}/v_E=g_m R_{out}$(분압 누락) / $v_B$를 $|v_\pi|$로 혼동
  - ✅ 단락 경로 $G_m=-\frac{1}{1/g_m+R_B/\beta}$, 전압비 경로 $\frac{v_{out}}{v_E}=\frac{r_\pi}{r_\pi+R_B}\cdot g_m R_{out}=\frac{\beta R_{out}}{r_\pi+R_B}$
- **검수:** 단락 경로는 $1/g_m+R_B/\beta$가, 전압비 경로는 $|v_\pi|$ 분압비 $\frac{r_\pi}{r_\pi+R_B}$와 $g_m R_{out}$이 명확히 보이는가?

#### gain-01-ce-rb-block: 공통 이미터 베이스 직렬저항(RB) 이득 블록
- **조건:** 저주파 활성 영역에서 이미터가 AC 접지(차동 반회로 가상 접지 포함)이고, 베이스에 직렬 저항 $R_B$가 연결된 BJT 공통 이미터(CE) 단(유한 $r_o$ 포함).
- **규칙:** 입력 분압 $\frac{r_\pi}{R_B+r_\pi}$을 따로 쪼개기보다 베이스 저항을 이미터로 반사한 $A_{v0}=-\frac{R_{out}}{1/g_m+R_B/\beta}$를 먼저 세운다($r_o$는 $R_{out}$ 병렬에 포함되므로 $V_A<\infty$에서도 정확히 성립하며, 음수 부호 `-`를 빠뜨리지 않는다).
  - 원문에 $\beta$ 없이 $r_\pi$만 주어진 경우에도 위 식을 먼저 세운 뒤 $\beta=g_mr_\pi$ 관계를 밝혀 동치형 $-\frac{r_\pi}{R_B+r_\pi}g_mR_{out}$을 함께(또는 최종 치환으로) 표기한다.
  - 이미터 축퇴 저항 $R_E$가 함께 있으면 $V_A=\infty$, $\beta\gg1$ 조건에서만 $A_{v0}\approx-\frac{R_{out}}{1/g_m+R_E+R_B/\beta}$로 확장하고, 유한 $r_o$나 다른 귀환·분압 경로가 개입하면 확대하지 않는다(병렬 바이어스 저항은 테브난 $R_{\mathrm{Th}}$로 환원 가능할 때만 $R_B=R_{\mathrm{Th}}$ 적용).
  - 고주파 밀러 정리 문항에서 $C_\mu$는 내부 베이스–컬렉터 사이에 걸리므로, 밀러 배수 $(1-A_v)$에는 $R_B/\beta$를 뺀 내부 이득 $A_{v,BC}=-g_mR_{out}$만 쓴다.
- **패턴:**
  - ❌ $C_\mu$ 밀러 배수에 $R_B/\beta$가 들어간 $A_{v0}$를 넣거나, CE 반전 이득의 음수 부호 `-`를 누락
  - ✅ $A_{v0}=-\frac{R_{out}}{1/g_{m1}+R_B/\beta_1}=-\frac{r_{\pi1}}{R_B+r_{\pi1}}g_{m1}R_{out}$ ($\beta_1=g_{m1}r_{\pi1}$), 밀러 이득은 $A_{v,B1}=-g_{m1}R_{out}$
- **검수:** 첫 식에 `-` 부호와 $1/g_m+R_B/\beta$가 보이고, $r_\pi$ 단독 원문이면 $\beta=g_mr_\pi$ 동치형을 연결했는가? 고주파 밀러 배수에 $R_B/\beta$가 섞이지 않았는가?

#### gain-01-ef-block: 이미터 팔로워(CC) 전압 이득 블록
- **조건:** 저주파 활성 영역 BJT에서 컬렉터가 AC 접지이고 베이스 입력($v_X$)→이미터 출력($v_{out}$) 전압 이득을 구하는 이미터 팔로워(CC) 단.
- **규칙:** 이미터 쪽 분압 직관이 보이도록 $\beta\gg1$ 조건과 근사 기호 `≈`를 밝히고 $v_{out}/v_X\approx\frac{R_E}{1/g_m+R_E}$로 쓴다.
  - $V_A<\infty$이면 컬렉터가 AC 접지이므로 $r_o$ 양단이 이미터–AC 접지에 걸려 외부 이미터 부하와 정확히 병렬이 된다. 먼저 $R_E=r_o\parallel R_{E,\mathrm{ext}}$로 묶어 대입한다.
  - 앞단 로딩용 베이스 입력 저항은 표준형 $R_{in}=r_\pi+(\beta+1)R_E$를 유지한다. 유한 $\beta$ 정확식이 필요하거나 $R_E$ 분모에 $(\beta+1)$이 있어 통분이 유리할 때도 먼저 $\frac{R_E}{1/g_m+R_E}$에서 출발해 $1/g_m\to\frac{r_\pi}{\beta+1}$로 바꿔 $\frac{(\beta+1)R_E}{r_\pi+(\beta+1)R_E}$로 정리한다.
- **패턴:**
  - ❌ $\frac{v_{out}}{v_X}=\frac{(\beta+1)R_E}{r_\pi+(\beta+1)R_E}$ ($1/g_m$ 분압 구조가 숨음)
  - ✅ $\frac{v_{out}}{v_X}\approx\frac{R_E}{1/g_m+R_E}$ ($\beta\gg1$, $R_E=r_o\parallel R_{E,\mathrm{ext}}$)
- **검수:** $V_A<\infty$에서 $r_o$를 $R_E$에 병렬 포함했고, $\beta\gg1$ 조건·`≈`와 함께 $1/g_m$이 독립 항으로 보이는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-26-block-chain-solving.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-27-voltage-gain-to-load-current.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-27-stage-gain-and-port-impedance-order.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-26-feedback-solution-order.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-27-feedback-gain-notation.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-28-loop-return-voltage-ratios.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-18-current-output-rout-contrast.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-26-common-base-gm-block.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-18-cb-vpi-chain-and-ef-bridge.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-17-ce-rb-gain-block.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-17-ef-gain-inverse-gm.md)

### DEGEN-01: 제어 전압과 저항 합 형태

#### degen-01: 제어 전압과 저항 합 형태
- **조건:** 축퇴로 제어 전압이 줄어드는 단에서 블록 분해가 안 되거나 축퇴 원리를 보여야 하는 문항.
- **규칙:** 입력 → 소스/이미터 전압 상승 → 남는 제어 전압 → 전류를 잇고 $g_m/(1+g_mR)$을 $1/(1/g_m+R)$로 바꿔 지배항을 설명한다. 무시한 베이스 전류·$r_o$의 조건(큰 β·$g_mr_o$)을 밝힌다. GAIN-01 블록으로 바로 풀리면 그 경로가 우선이다.
- **패턴:**
  - ❌ $i_{out}=\frac{g_{m2}v_{in}}{1+g_{m2}r_{o1}}$만 쓰고 조건 없음
  - ✅ $G_m\approx\frac{1}{1/g_{m2}+r_{o1}}\approx\frac1{r_{o1}}$ ($g_{m2}r_{o1}\gg1$)
- **검수:** 전류를 같게 둔 근거와 생략 항의 영향을 확인했는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-26-block-chain-solving.md)

### SCALE-01: 고정 인자와 비율

#### scale-01: 고정 인자·배율·변화량과 거울 비례식
- **조건:** 소자·바이어스 변경의 배율·변화량이나 이상적 복사비 전류 거울을 묻는 문항.
- **규칙:** $I_D$·$L$·$\lambda$의 고정 여부 → 변하는 인자 → 각 배율 → 최종 배율이며 수치 재계산으로 대체하지 않는다. 변화 후는 $X^*$, 변화량은 부호 있는 $\Delta X=X^*-X$와 상승/하강. 거울은 비례식($3:2:5$), 다단 거울은 통분 연립비($15:10:6$)로 정리하고 유한 $\beta$·$\lambda$·$R_P$ 보정은 CALC-01·CIRCUIT-02를 쓴다.
- **패턴:**
  - ❌ $W\to NW$ 후 전체 재대입
  - ✅ P9.30 캐스코드 $A_v\approx-g_{m1}g_{m2}r_{o1}r_{o2}$: $g_m\propto\sqrt{(W/L)I_D}$ → 각 $\sqrt N$배, $r_o$ 그대로 → $A'_v/A_v\approx\sqrt N\cdot\sqrt N=N$
- **검수:** 고정 조건·배율 합성·$\Delta X$ 부호가 맞는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-0918-0923-handwritten.md)

### BIAS-01: 노드 전압과 경계 부등식

#### bias-01: 노드 전압과 경계 부등식
- **조건:** 포화·활성 경계, 최대 부하, 입력 CM 범위 등 동작 영역 문항.
- **규칙:** 노드 전압을 먼저 구하고 단자 전압으로 경계를 쓰며 상한·하한을 등식으로 뭉개지 않는다. NMOS는 포화 선언과 $V_{GD}=V_G-V_D\le V_{TH}$에서 출발해 $V_D=V_{DD}-I_DR_D$를 대입한다($V_{ov}$가 주어지면 $V_{DS}\ge V_{ov}$ 가능). PMOS는 $V_{SG},V_{SD}$ 극성, npn은 $V_{CB}\ge0$. 미제시 $V_{TH}$에 수치를 넣지 않는다.
- **패턴:**
  - ❌ $V_X=I_{SS}R_D$, 임의 $V_{TH}$ 대입
  - ✅ $V_{in1}-V_X\le V_{TH}$, $V_X=V_{DD}-I_{SS}R_D$
- **검수:** 단자 차 순서·부등호 방향·대입이 맞고 다른 소자 조건도 만족하는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-0918-0923-handwritten.md)

### NOTATION-01: 기호와 시각적 대응

#### notation-01-svg-font: 회로 SVG 라벨의 글꼴과 실제 첨자
- **조건:** 생성 SVG의 모든 라벨(HTML, MD가 참조하는 독립 SVG, 답안 PDF).
- **규칙:** 라벨은 Pretendard 600(SemiBold) 정체로 통일한다(변수도 정체, 본문 LaTeX는 그대로).
  - 첨자는 native `<text class="fig-text fig-math">`와 `<tspan baseline-shift="sub" font-size="78%">`(위첨자 `super`)로 쓰고 겹치면 크기·좌표·viewBox를 조정한다.
  - Times New Roman·세리프·italic 지정, `vCM`·`gm`·`R_D` 같은 평문, 가짜 첨자(`ₘ`, `₃`), `<text>` 안 `$...$`·`foreignObject` KaTeX를 쓰지 않는다. Ω·π처럼 600 face에 있는 기호만 쓰고 ∥·⋅ 대신 ‖·중점(·)을 쓴다. 복잡한 분수는 회로 밖 수식으로 두고 원본 그림·원문 인용은 보존한다.
  - HTML은 600 face를 로드하고, 독립 SVG는 vendored WOFF2를 data URL `@font-face`로 라이선스와 함께 넣으며, PDF는 렌더 전 face 로드를 확인한다. 합성 굵기·family 선언만으로 성공이라 하지 않는다.
- **패턴:**
  - ❌ `<text font-style="italic">gm·vCM</text>`
  - ✅ `<text class="fig-text fig-math">g<tspan baseline-shift="sub" font-size="78%">m</tspan></text>`
- **검수:** 모든 SVG의 HTML·독립 SVG·PDF에서 computed weight 600·정체·첨자·겹침을 라이트/다크로 확인했는가?

#### notation-01-symbols: 기호·첨자·답 강조
- **조건:** 풀이의 모든 수식과 문장.
- **규칙:** 표준 LaTeX로 회로·식·문장의 소자 번호와 기호를 맞춘다($G_m/g_m$, $r_{o1}$, $R_{on}/R_{op}$, $R_s^*$, $X^*$, $\Delta X$, $\varepsilon$, ∴·∝·[단위]). 답은 색 없이도 보이게 강조한다. 원문 기호가 다르면 원문을 따르고 대응을 정의하며 손글씨 모양은 흉내 내지 않는다.
- **패턴:**
  - ❌ 전체 트랜스컨덕턴스를 $g_m$으로 써서 $A_v=-g_mR_{out}$
  - ✅ $G_m\approx g_{m1}$ 조건 → $A_v=-G_mR_{out}$
- **검수:** 대소문자·첨자가 역할에 맞고 답이 색 없이 구별되는가?

#### notation-01-feedback: 귀환 전달비·루프 이득·귀환 계수 기호
- **조건:** 개루프·폐루프 전달비와 귀환 계수 $K$를 쓰는 귀환 문항.
- **규칙:** 전체 전달비는 $A_{\mathrm{open}}$, $A_{\mathrm{closed}}$로 쓰고 첫 개루프 정의식 옆에 $[\mathrm{V/V}]$, $[\mathrm{A/V}]$, $[\mathrm{V/A}]$, $[\mathrm{A/A}]$ 중 단위를 적는다.
  - $K$와 $A_{\mathrm{open}}$을 따로 구하면 부호 있는 $KA_{\mathrm{open}}$을, 시험전압으로 구하면 $-V_N/V_{\mathrm{test}}$ 곱을 폐루프 분모에 그대로 넣고 별칭 없이 부호를 유지한다. $R_{\mathrm{out,open}}$ 등 포트 저항과 단별 $G_m$은 별개의 회로량이며 원문 기호는 인용에서 유지한다.
  - $K$ 유도는 감지·반송량을 $I_{out}$, $V_F$처럼 같은 기호로 잇고, 시험원·반송 포트 종단(개방/단락)·반송량 방향을 담은 귀환망 시험 회로 SVG를 함께 둔다. 반송 단자–접지(또는 단락 경로) 전압·전류를 결정하는 소자와 부호($\pm$) 근거, 직렬 부하 등 무관 소자 배제 이유를 1~2줄로 밝히며, 인쇄 화살표가 반대면 대응을 적는다.
- **패턴:**
  - ❌ 시험 회로·방향 없이 $K=-R_L$ 또는 $\beta_F=1/R_F$만 제시
  - ✅ C–V($I_{out}\to R_L$–$F$–$R_M$): $V_F$ 개방($I_F=0$) 시험 회로 → $I_{out}$ 전량 $R_M$ 하향($R_L$ 무관) → $K=+R_M$ / 1120 P7: 반송단 단락 → $v_{out}=-R_FI_F \implies K=-1/R_F$
- **검수:** 시험 회로 SVG, 단위·부호·양의 방향, 무관 소자 배제 근거가 첫 $K$ 정의에서 보이고 폐루프 식까지 같은 기호로 이어지는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-22-0918-0923-handwritten.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-26-feedback-solution-order.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-27-feedback-gain-notation.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-18-feedback-k-test-circuit.md)

### EXPLAIN-01: 짧은 판단과 식 연결

#### explain-01: 짧은 판단과 식 연결
- **조건:** 모든 문항 해설(순수 개념 토픽에 억지 계산 금지).
- **규칙:** 판단 한 문장 → 대응 식 → 대입 → 결과. 회로 위치 표지의 판단·첫 식·핵심 중간식·소문항 답을 한 번씩 두고, 답을 바꾸는 조건은 그 단계 곁에 쓴다. 짧게 쓰려고 핵심 논증을 빼지 않는다.
- **패턴:**
  - ❌ 개념 문단 뒤에 식만 나열
  - ✅ “$V_{ov}$ 고정이므로 $I_D\propto W/L$” → 대입 → 결과
- **검수:** 표시 위치에서 첫 식이 나오고 본문·MD·답안의 단위·부호·답이 같은가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)

### CORRECT-01: 필기의 생략과 정확성 보완

#### correct-01: 필기 생략·오기의 보완
- **조건:** 손풀이·필기를 근거로 쓰는 문항.
- **규칙:** 단위 생략, 양수 설계 이득, “PMOS off”, 미완성 계산, 산술·모델 오기는 선호로 채택하지 않고 복원·교정한다. 주항 식은 조건과 $\approx$, $|A_v|=200$과 $A_v\approx-200$ 구별, 모든 소문항 완성, 빠진 $V_{DD}$·제곱·부호·부등호 교정, 인쇄 조건 보존. “PMOS off”는 소신호 측정 조건에서 가지 기여가 사라진다고 설명한다. 사례 11건은 근거 기록에 있다.
- **패턴:**
  - ❌ 평형에서 $V_{ov}=\sqrt{2I_{SS}/(\mu_nC_{ox}W/L)}$
  - ✅ $I_D=I_{SS}/2$ → $V_{ov}=\sqrt{I_{SS}/(\mu_nC_{ox}W/L)}$
- **검수:** 생략·오기를 복원했고 주항 근사를 정확식으로 쓰지 않았는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-10-21-initial-observations-archive.md)

### FREQ-01: 고주파 구동점 임피던스 — 1차 극한·시정수 공식과 DC 공식의 가지 임피던스 치환

#### freq-01-impedance: 구동점 임피던스의 극한·시정수 공식과 가지 임피던스 치환
- **조건:** 고주파 구동점 임피던스 $Z(s)$($Z_{out}(s)$, $Z_{in}(s)$)를 구하는 문항. 전달함수 $H(s)$에는 확대하지 않고, 교차 결합·귀환 회로나 원문이 KCL 유도를 지정하면 KCL로 푼다.
- **규칙:** KCL 연립을 길게 전개하지 않는다.
  - 경로 A(독립 커패시터 1개, $Z(0)$·$Z(\infty)$ 모두 유한·비영): $C$ 개방으로 $Z(0)$(이미터 팔로워는 $1/g_m+R_S/(\beta+1)$처럼 $1/g_m$을 보임) → $C$ 단락으로 $Z(\infty)$(예: 소스 팔로워의 $C_{GS}$ 단락 시 $v_{gs}=0$이라 $R_G$, 유한 $r_o$면 $r_o\parallel R_G$) → 포트 단락($v_X=0$)에서 $C$ 양단 저항으로 $\tau_z=R_{C,\mathrm{short}}C$(또는 포트 개방에서 $\tau_p=R_{C,\mathrm{open}}C$) → 비율식 $\tau_p=\tau_z\frac{Z(0)}{Z(\infty)}$ → $Z(s)=Z(0)\frac{1+s\tau_z}{1+s\tau_p}$. 출력 단자의 단순 병렬 $r_o$(1104 P2)도 그대로 적용하고 $r_o\parallel\cdots$ 동치형을 덧붙일 수 있다.
  - $r_o$를 무시하고 게이트/베이스 쪽이 $R_S$ 하나인 팔로워는 $(R_SCs+B)/(Cs+A)$($A$: 출력 총 컨덕턴스, $B=A\cdot Z_{out}(0)$)와 동치이며 검산에 쓴다. $Z(\infty)>Z(0)$이면 유도성이라는 판단을 붙일 수 있다.
  - 경로 B(커패시터 2개 이상 또는 $Z(\infty)=0$ 등 퇴화 극한, 예: 1104 P3): DC 출력저항 공식에서 출발한다. 이미터 팔로워($V_A=\infty$)는 베이스 쪽 저항이 $1/(\beta+1)$배로 보인다는 판단으로 $R_{out}\approx\frac1{g_m}+\frac{R_B}{\beta+1}$을 먼저 쓰고 $\frac1{g_m}=\frac{r_\pi}{\beta}$, $\beta=g_mr_\pi$로 $R_{out}=\frac{r_\pi+R_B}{1+g_mr_\pi}$로 정리한다.
  - 치환 임피던스는 노드에서 본 전체가 아니라 두 노드 사이에 병렬로 걸린 소자만 묶은 가지임을 본문에 밝힌다: $Z_B$는 트랜지스터 쪽을 뺀 베이스(X)–AC 접지 사이($Z_B=R_B\parallel\frac1{sC_\mu}=\frac{R_B}{1+sR_BC_\mu}$), $Z_\pi$는 베이스(X)–이미터(Y) 사이($Z_\pi=r_\pi\parallel\frac1{sC_\pi}=\frac{r_\pi}{1+sr_\pi C_\pi}$).
  - $R_B\to Z_B$, $r_\pi\to Z_\pi$와 함께 분모의 $\beta$도 상수로 두지 않고 $g_mZ_\pi$로 치환해 $Z_{out}(s)=\frac{Z_\pi+Z_B}{1+g_mZ_\pi}$를 세운 뒤 번분수를 통분해 유리함수·영점·극점으로 정리한다. $Z(0)$·$Z(\infty)$ 극한은 검산에 쓴다.
- **패턴:**
  - ❌ $C_\pi$, $C_\mu$가 모두 있는 팔로워에 경로 A를 쓰거나, $\beta$를 상수로 둔 채 $r_\pi$만 치환
  - ✅ $Z_{out}(s)=\frac{Z_\pi+Z_B}{1+g_mZ_\pi}$ (경로 B), 1차 회로는 $Z(s)=Z(0)\frac{1+s\tau_z}{1+s\tau_p}$ (경로 A)
- **검수:** 1차·유한 극한이면 경로 A($Z(0)\to Z(\infty)\to\tau\to$ 비율식 $\to$ 1차 공식), 2차 이상·퇴화 극한이면 경로 B(DC 공식 → 가지 의미 명시 → $R_B\to Z_B$, $r_\pi\to Z_\pi$, $\beta\to g_mZ_\pi$ → 통분)를 KCL 연립 없이 썼는가? $Z_B$·$Z_\pi$가 어느 두 노드 사이 가지인지 본문에서 구별되는가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-04-follower-impedance-form.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-30-first-order-impedance-formula.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-30-impedance-substitution-and-bjt-cap-table.md)

### FREQ-02: MOS·BJT 기생 커패시터의 단자 표와 노드 저항

#### freq-02-cap-table: 기생 커패시터 단자 표·노드 직접 표기·밀러 분리
- **조건:** 회로도에 생략된 MOS·BJT 기생 커패시터를 찾거나 입력 용량·밀러 효과를 다루는 고주파 문항.
- **규칙:** 먼저 단자 표를 만든다. MOS는 행 $C_{GS}, C_{GD}, C_{DB}, C_{SB}$, BJT는 행 $C_\pi, C_\mu, C_{CS}$, 열은 회로의 소자($M_1, M_2,\ldots$ / $Q_1, Q_2,\ldots$).
  - 각 칸에 원 회로 노드명으로 단자 순서대로 양 끝 노드를 적는다. DC 전원·고정 바이어스는 `0`(AC 접지), 벌크·기판은 실제 접속을 따른다. 같은 노드 사이 항은 양단 전압 0을 취소선(~~0–0~~)으로, 문제에서 무시하라고 한 항은 그 조건을 표시한다.
  - 표의 노드 기호(`X`, `Y`, `G₃`)는 `<caption>`의 긴 범례 대신 원 회로 SVG의 노드 점 곁에 전압 기호와 병기한다(`X (v_b)`, `Y (v_t)(+)`, `G₃ (V_G)`). 노드 점의 `data-node-color`(파랑/빨강)를 공유해 풀이 핀(㉠, ㉡)과 구분하고, 자명하지 않은 AC 접지 단자($V_{CC}$, $V_{DD}$, $V_b$) 곁에만 중립색(`fig-muted`) `(0)`을 붙인다(일반 GND 기호 옆 중복 금지). `<caption>`은 `출력 시험 기생 용량`처럼 1줄 제목만 둔다.
  - 기생 캡은 $g_mv_{gs}$·$g_mv_\pi$로 펼친 등가회로가 아니라 원 회로의 MOS/BJT 단자 사이에 직접 덧그린다. 밀러 분리는 변환 전(브리지 캡)과 변환 후($C_{in,M}$, $C_{out,M}$ 접지)를 각각 독립된 단일 회로 SVG로 나눠 같은 자리에서 탭 전환으로 비교한다(다중 부하는 회로 선택 + 전/후 2단 토글). BJT $r_\pi$는 회로에 펼치지 않고 식의 $R_S\parallel r_\pi$로 처리한다.
  - MOS 팔로워(X 입력 게이트, Y 출력 소스, 몸체효과 생략, 드레인 AC 접지): 커패시터 개방·입력 영점에서 Y의 저항 $R_Y$를 가지별로 한 번에 병렬 합성하고 $A_{YX}=v_Y/v_X=+g_{m1}R_Y$. X–Y 용량은 입력에서 $(1-A_{YX})C_{XY}$, 출력 쪽 분리가 필요한 문항에서만 $(1-1/A_{YX})C_{XY}$. 다른 회로는 그 회로의 부호 있는 전압비와 문제의 주파수 모델을 따른다.
  - Y–0에만 붙는 용량은 Y의 부하, 입력 용량은 X 직결 항 + X–Y 브리지 기여. 다이오드 접속 부하는 묶인 두 단자를 표에 반영하고 그 소신호 저항으로 $R_Y$를 다시 구한다. BJT 표의 결과도 원 회로 저주파 모델과 대조한다.
- **패턴:**
  - ❌ $C_{in}=C_{GD1}+(1+g_{m1}R_Y)C_{GS1}$, caption에 “X는 …, Y는 …, 0은 교류 접지” 범례
  - ✅ 1030 P3 $M_1$ 열: $C_{GS}$ X–Y, $C_{GD}$ X–0, $C_{DB}$ ~~0–0~~, $C_{SB}$ Y–0 → $R_Y=(1/g_{m1})\parallel r_{o1}\parallel r_{o2}$, $C_{in}\approx C_{GD1}+(1-g_{m1}R_Y)C_{GS1}$
- **검수:** 표의 각 칸을 원 회로와 대조했는가? 표의 노드 기호와 비자명 `(0)`이 원 회로 SVG에 직접 표기되고 `<caption>`이 긴 범례 없는 1줄 제목인가? 밀러 전/후가 별도 SVG 탭인가?

- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-30-mos-cap-node-table.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-11-30-impedance-substitution-and-bjt-cap-table.md)
- [근거 기록](../../../../docs/learning/solution-style-updates/2026-12-01-circuit-node-labels-for-cap-table.md)
