# 전자회로2 복습 1125 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. CG와 소스 팔로워로 레이저 전류를 조절하는 C-V 귀환 (2021-1 기말 4)](#p1)
  - [P2. 차동쌍과 PMOS 출력단으로 레이저를 구동하는 C-V 귀환 (2023-1 기말 3)](#p2)
  - [P3. 귀환 저항과 감지 저항이 유한한 C-C 레이저 구동 회로](#p3)
  - [P4. 같은 회로의 출력을 전압으로 볼 때의 V-C 귀환](#p4)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. CG와 소스 팔로워로 레이저 전류를 조절하는 C-V 귀환 (2021-1 기말 4)

2021-1_기말-Q4 · 기출 4 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1125_Analog_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_M$은 작지 않다고 가정
- laser diode의 임피던스는 $R_L$
- $\lambda = 0$으로 가정
- 소자 값($R_D$, $R_M$, $R_L$, $V_{DD}$, 트랜지스터 크기)은 주어지지 않음

#### 구할 것

- (1) Loop gain과 closed-loop gain을 각각 구함
- (2) Closed-loop input impedance와 closed-loop output impedance를 각각 구함

![그림 2021-1_기말-Q4](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1125_Analog_Filters/13483faa977884a6-fig-Q4.png)

<details><summary>원문 보기</summary>

다음 회로에서 $R_M$은 작지 않다고 가정하며, laser diode의 임피던스는 $R_L$이다. $\lambda = 0$으로 가정한다.

(1) Loop gain과 closed-loop gain을 각각 구하시오.

(2) Closed-loop input impedance와 closed-loop output impedance를 각각 구하시오.

</details>

![개루프 회로. V_DD에서 R_D를 거쳐 노드 X, X는 M1 드레인과 M2 게이트에 연결. M1 소스는 왼쪽 입력 V_in, M1 게이트는 귀환망 복제 R_M을 거쳐 접지되며 오른쪽이 개방 단자. M2 드레인은 V_DD, M2 소스 V_S에서 I_out이 레이저 R_L을 지나 노드 V_F로 흐르고, V_F에서 R_M을 거쳐 접지되며 오른쪽이 개방 단자.](figures_문제설명_1125_Analog_Filters/p1-fig-p1-open.svg)

*반송 쪽 게이트는 교류 접지이고 감지 저항은 레이저와 직렬인 개루프*

#### (1) 루프 이득과 폐루프 이득

$\lambda=0$이고 몸체 효과($g_{mb}$)는 무시하며 $R_M$은 작지 않으므로 개루프에 그대로 남겨요. ㉠ 입력 복제 $R_M$과 출력 복제 $R_M$을 모두 개방하면 $M_1$ 게이트 전류가 0이므로 복제 $R_M$에 전압 강하가 없어 $M_1$ 게이트는 교류 접지예요. 따라서 공통 게이트(CG) 단의 전압 이득은 다음과 같아요.

$$
\frac{V_X}{V_{in}}=g_{m1}R_D
$$

㉡ 둘째 단 $M_2$는 소스 팔로워이고, 소스 $V_S$에서 접지까지 레이저 $R_L$과 출력 쪽 복제 $R_M$이 직렬로 연결돼요. 총 소스 부하 저항 $R_{\mathrm{source}}=R_L+R_M$을 소스 팔로워 공식에 대입하면 $V_S$의 전압 이득이 나와요.

$$
R_{\mathrm{source}}=R_L+R_M
$$

$$
\frac{V_S}{V_X}=\frac{R_{\mathrm{source}}}{1/g_{m2}+R_{\mathrm{source}}}=\frac{R_L+R_M}{1/g_{m2}+R_L+R_M}
$$

부하 가지 $R_L+R_M$ 양단에 전압 $V_S$가 걸리므로 출력 전류 $I_{out}$은 다음과 같아요.

$$
I_{out}=\frac{V_S}{R_L+R_M}
$$

양변을 $V_X$로 나누고 $V_S/V_X$를 대입하면 $R_L+R_M$이 약분돼요.

$$
\begin{aligned}\frac{I_{out}}{V_X}&=\frac{V_S/V_X}{R_L+R_M}\\&=\frac{1}{1/g_{m2}+R_L+R_M}\end{aligned}
$$

두 단을 노드 $X$에서 연쇄로 곱하면 개루프 트랜스컨덕턴스 이득 $A_{\mathrm{open}}$을 얻어요.

$$
\begin{aligned}A_{\mathrm{open}}&=\frac{I_{out}}{V_{in}}=\frac{V_X}{V_{in}}\frac{I_{out}}{V_X}\\&=\frac{g_{m1}R_D}{1/g_{m2}+R_L+R_M}\ [\mathrm{A/V}]\end{aligned}
$$

$M_1$ 게이트 전류가 0이므로 $I_{out}$ 전체가 $R_M$을 지나 반송 전압 $V_F=I_{out}R_M$을 만들고, $v_{GS1}=V_F-V_{in}$으로 입력에서 빼므로 음의 귀환이에요. 반송 포트를 개방한 귀환 계수 $K$는 다음과 같아요.

$$
K=\frac{V_F}{I_{out}}=R_M\ [\Omega]
$$

$\lambda=0$, 몸체 효과 무시 조건에서 루프 이득 $T$와 폐루프 이득 $A_{\mathrm{closed}}$는 다음과 같아요.

$$
T=KA_{\mathrm{open}}=\frac{g_{m1}R_DR_M}{1/g_{m2}+R_L+R_M}
$$

$$
\begin{aligned}&A_{\mathrm{closed}}=\left.\frac{I_{out}}{V_{in}}\right|_{\mathrm{closed}}\\&=\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\ [\mathrm{A/V}]\end{aligned}
$$

$$
A_{\mathrm{closed}}=\frac{g_{m1}R_D}{1/g_{m2}+R_L+R_M(1+g_{m1}R_D)}
$$

![입력 V_in을 접지하고 레이저를 뗀 개루프 출력 임피던스 측정 회로. M1 소스는 접지, X는 교류 접지되어 M2 게이트도 교류 접지. 오른쪽 끝에 M2 소스 V_S(+) 시험 단자와 R_M 위 V_F(-) 단자가 놓이고, V_S 끝점 왼쪽에 왼쪽 방향 시험전류 i_t 화살표가 있다.](figures_문제설명_1125_Analog_Filters/p1-svg2-fig-p1-rout.svg)

*입력을 0으로 두고 레이저를 뗀 개루프 출력 두 단자*

#### (2) 폐루프 입력·출력 임피던스

입력은 게이트가 교류 접지인 공통 게이트 $M_1$의 소스를 보므로($\lambda=0$, 몸체 효과 무시) 개루프 입력 임피던스는 다음과 같아요.

$$
R_{\mathrm{in,open}}=\frac{1}{g_{m1}}
$$

출력 임피던스는 $V_{in}=0$으로 두고 레이저 $R_L$을 뗀 두 단자($V_S$와 $V_F$) 사이에서 재요. 이때 $V_X=0$이므로 $M_2$ 게이트도 교류 접지예요. ㉢ 위 단자 $V_S$에서 교류 접지까지 $1/g_{m2}$가 보이고, ㉣ 아래 단자 $V_F$에서 교류 접지까지 $R_M$이 보여요. 두 접지는 같은 교류 접지이므로 레이저 두 단자 사이에서는 두 저항이 직렬로 합쳐져요.

$$
R_{\mathrm{out,open}}=\frac{1}{g_{m2}}+R_M
$$

직렬 전압 반송과 직렬 전류 감지이므로 두 포트 임피던스 모두 레이저를 연결한 $KA_{\mathrm{open}}$으로 $1+KA_{\mathrm{open}}$배 커지고, 출력은 $R_{\mathrm{out,open}}+R_L$에서 $R_L$을 빼서 구해요($\lambda=0$, 몸체 효과 무시).

$$
\begin{aligned}R_{\mathrm{in,closed}}&=R_{\mathrm{in,open}}(1+KA_{\mathrm{open}})\\&=\frac{1+KA_{\mathrm{open}}}{g_{m1}}\end{aligned}
$$

$$
R_{\mathrm{in,closed}}=\frac{1}{g_{m1}}\left(1+\frac{g_{m1}R_DR_M}{1/g_{m2}+R_L+R_M}\right)
$$

$$
\begin{aligned}R_{\mathrm{out,closed}}&=(R_{\mathrm{out,open}}+R_L)\\&\quad\cdot(1+KA_{\mathrm{open}})-R_L\\&=\frac{1}{g_{m2}}+R_M(1+g_{m1}R_D)\end{aligned}
$$

**페이지 요약**

$\lambda=0$과 몸체 효과 무시 조건에서 양쪽 복제를 개방한 C–V 귀환의 이득과 임피던스를 구해요.

*핵심 식*

- 루프 이득

  $$
  T=KA_{\mathrm{open}}=\frac{g_{m1}R_DR_M}{1/g_{m2}+R_L+R_M}
  $$
- 폐루프 이득 [A/V]

  $$
  A_{\mathrm{closed}}=\frac{g_{m1}R_D}{1/g_{m2}+R_L+R_M(1+g_{m1}R_D)}
  $$
- 폐루프 입력·출력 임피던스

  $$
  R_{\mathrm{in,closed}}=\frac{1+KA_{\mathrm{open}}}{g_{m1}}
  $$

  $$
  R_{\mathrm{out,closed}}=\frac{1}{g_{m2}}+R_M(1+g_{m1}R_D)
  $$

*성립 조건과 기호*

모든 트랜지스터는 $\lambda=0$이고 몸체 효과($g_{mb}$)를 무시하며 감지 저항 $R_M$은 작지 않아요.

$g_{m1}, g_{m2}$는 $M_1, M_2$의 트랜스컨덕턴스, $R_D$는 드레인 저항, $R_L$은 레이저 저항, $V_F=I_{out}R_M$은 반송 전압이에요.

입력과 출력 복제를 모두 개방하므로 $R_M$은 $M_1$ 게이트에 영향이 없고 $R_L$과 직렬로만 더해져요.

출력 임피던스는 $R_{\mathrm{out,open}}=1/g_{m2}+R_M$에 $R_L$을 더해 $1+KA_{\mathrm{open}}$배를 곱한 뒤 $R_L$을 빼서 구해요.

---

<a id="p2"></a>

### P2. 차동쌍과 PMOS 출력단으로 레이저를 구동하는 C-V 귀환 (2023-1 기말 3)

2023-1_기말-Q3 · 기출 3 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1125_Analog_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_M$은 작지 않다고 가정
- laser diode의 임피던스는 $R_L$
- $\lambda > 0$으로 가정
- 소자 값($R_M$, $R_L$, $I_{SS}$, $V_{DD}$, 트랜지스터 크기)은 주어지지 않음

#### 구할 것

- (1) Open-loop gain과 open-loop 입력 임피던스, open-loop 출력 임피던스를 각각 구함
- (2) Loop gain, closed-loop gain, closed-loop 출력 임피던스를 각각 구함

![그림 2023-1_기말-Q3](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1125_Analog_Filters/bfd5b190ccf70f42-fig-Q3.png)

<details><summary>원문 보기</summary>

다음 회로에서 $R_M$은 작지 않다고 가정하며, laser diode의 임피던스는 $R_L$이다. 또한, $\lambda > 0$으로 가정한다.

(1) Open-loop gain과 open-loop 입력 및 출력 임피던스를 각각 구하시오.

(2) Loop gain, closed-loop gain, closed-loop 출력 임피던스를 각각 구하시오.

</details>

![개루프 회로. V_DD 레일에 PMOS M5, M6 전류 거울 부하와 PMOS M1 소스가 연결된다. NMOS 차동쌍 M3, M4의 소스 공통 노드는 테일 전류원 I_SS를 거쳐 접지된다. M3 게이트는 입력 V_in, M4 게이트는 귀환망 복제 R_M을 거쳐 접지되며 오른쪽이 개방 단자다. M5와 M3의 드레인이 만나는 노드 X가 M1 게이트로 이어지고, M1 드레인 V_D에서 I_out이 레이저 R_L을 지나 노드 V_F로 흐르며 V_F에서 R_M을 거쳐 접지되고 오른쪽이 개방 단자다.](figures_문제설명_1125_Analog_Filters/p2-fig-p2-open.svg)

*반송 쪽 $M_4$ 게이트는 개방 복제 $R_M$으로 교류 접지, 감지 저항 $R_M$은 레이저와 직렬인 개루프 ($V_{DD}$는 교류 접지, 이상적 $I_{SS}$는 소신호 개방)*

#### (1) 개루프 이득과 입력·출력 임피던스

$R_M$이 $I_{out}$을 전압 $V_F=I_{out}R_M$으로 감지해 $M_4$ 게이트로 되돌리는 전류–전압(C–V) 귀환이에요. $M_4$ 게이트에서 루프를 끊고 양쪽 복제 $R_M$을 개방하면, $M_4$ 게이트에는 전류가 흐르지 않아 교류 접지(0)가 되고 출력 경로에는 $R_M$이 레이저 $R_L$과 직렬로 남아요.

㉠ 대칭 차동쌍($g_{m3}=g_{m4}$), 1:1 전류 거울 부하($g_{m5}=g_{m6}$), 이상적 테일 전류원 $I_{SS}$, $g_mr_o\gg1$, 몸체 효과 무시, $\lambda>0$ 조건에서 $M_4$ 게이트가 교류 접지일 때 차동단 단일 출력 이득은 다음과 같아요.

$$
\frac{V_X}{V_{in}}\approx -g_{m3}(r_{O3}\parallel r_{O5})
$$

㉡ 둘째 단 PMOS $M_1$ 공통 소스 단에서 드레인 $V_D$부터 교류 접지까지 $r_{O1}$과 직렬 가지 $R_L+R_M$이 병렬이므로 드레인 전압 이득은 아래와 같아요.

$$
\frac{V_D}{V_X}=-g_{m1}\bigl[r_{O1}\parallel(R_L+R_M)\bigr]
$$

직렬 가지 $R_L+R_M$ 양단에 전압 $V_D$가 걸리므로 출력 전류 $I_{out}$은 다음과 같아요.

$$
I_{out}=\frac{V_D}{R_L+R_M}
$$

양변을 $V_X$로 나누고 $V_D/V_X$를 대입해 병렬저항을 풀면 둘째 단 전달비를 얻어요.

$$
\begin{aligned}\frac{I_{out}}{V_X}&=\frac{V_D/V_X}{R_L+R_M}\\&=-g_{m1}\frac{r_{O1}\parallel(R_L+R_M)}{R_L+R_M}\\&=-\frac{g_{m1}r_{O1}}{r_{O1}+R_L+R_M}\end{aligned}
$$

두 단을 노드 $X$에서 연쇄로 곱하면 개루프 트랜스컨덕턴스 이득 $A_{\mathrm{open}}$이 나와요.

$$
\begin{aligned}A_{\mathrm{open}}&=\frac{I_{out}}{V_{in}}=\frac{V_X}{V_{in}}\frac{I_{out}}{V_X}\\&\approx g_{m1}g_{m3}(r_{O3}\parallel r_{O5})\\&\cdot\frac{r_{O1}\parallel(R_L+R_M)}{R_L+R_M}\ [\mathrm{A/V}]\end{aligned}
$$

입력은 $M_3$ 게이트에 연결돼 소신호 입력 전류가 흐르지 않으므로 개루프 입력 임피던스는 무한대예요.

$$
R_{\mathrm{in,open}}\to\infty
$$

![입력 V_in을 0으로 두고 레이저를 뗀 개루프 출력 임피던스 측정 회로. V_X가 0이 되어 M1 게이트와 소스가 모두 교류 접지이며, 드레인 V_D에서 r_O1이 교류 접지로 내려간다. 오른쪽 맨 끝에 위 단자 V_t(+)와 아래 단자 (-)가 있고, 왼쪽을 향한 시험전류 i_t가 위 단자 점 왼쪽에 놓이며, 아래 단자는 R_M을 거쳐 교류 접지로 이어진다.](figures_문제설명_1125_Analog_Filters/p2-svg2-fig-p2-rout.svg)

*입력을 0으로 두고 레이저를 뗀 개루프 출력 두 단자*

레이저를 떼고 $V_{in}=0$으로 두면 대칭 차동쌍에서 $V_X=0$이 돼 $M_1$ 게이트와 소스($V_{DD}$)가 모두 교류 접지예요. 위 단자 $V_D$에서 교류 접지까지 $r_{O1}$이 보이고 아래 단자 $V_F$에서 교류 접지까지 $R_M$이 보이며, 두 접지가 같은 교류 접지이므로 레이저 두 단자 사이에서는 직렬로 합쳐져요.

$$
R_{\mathrm{out,open}}=r_{O1}+R_M
$$

대칭 차동쌍($g_{m3}=g_{m4}$), 1:1 전류 거울, 이상적 $I_{SS}$, $g_mr_o\gg1$, 몸체 효과 무시, $\lambda>0$ 조건에서 개루프 이득과 입출력 임피던스는 다음과 같아요.

$$
\frac{r_{O1}\parallel(R_L+R_M)}{R_L+R_M}=\frac{r_{O1}}{r_{O1}+R_L+R_M}
$$

$$
\begin{aligned}A_{\mathrm{open}}&\approx g_{m1}g_{m3}(r_{O3}\parallel r_{O5})\\&\cdot\frac{r_{O1}\parallel(R_L+R_M)}{R_L+R_M}\end{aligned}
$$

$$
A_{\mathrm{open}}\approx\frac{g_{m1}g_{m3}(r_{O3}\parallel r_{O5})r_{O1}}{r_{O1}+R_L+R_M}\ [\mathrm{A/V}]
$$

$$
R_{\mathrm{in,open}}\to\infty
$$

$$
R_{\mathrm{out,open}}=r_{O1}+R_M
$$

#### (2) 루프 이득과 폐루프 이득·출력 임피던스

출력 전류가 늘면 $V_F=I_{out}R_M$이 올라 비반전 입력 쪽 $M_4$ 게이트를 통해 $V_X$가 오르고, PMOS $M_1$의 $V_{SG1}$과 $I_{out}$이 줄어드므로 음의 귀환이에요. 반송 포트를 개방한 귀환 계수 $K$는 다음과 같아요.

$$
K=\frac{V_F}{I_{out}}=R_M\ [\Omega]
$$

직렬 전류 감지이므로 레이저 $R_L$이 연결된 상태의 $A_{\mathrm{open}}$과 총 직렬 저항 $(R_{\mathrm{out,open}}+R_L)$에 귀환 배율 $(1+KA_{\mathrm{open}})$을 곱한 뒤 $R_L$을 빼요(이는 $R_L=0$ 단락 조건의 루프 이득 $\left.KA_{\mathrm{open}}\right|_{R_L=0}$을 $r_{O1}+R_M$에 곱한 것과 같아요).

$$
\begin{aligned}R_{\mathrm{out,closed}}&=(R_{\mathrm{out,open}}+R_L)\\&\quad\cdot(1+KA_{\mathrm{open}})-R_L\\&=(r_{O1}+R_M)\\&\quad\cdot\bigl(1+\left.KA_{\mathrm{open}}\right|_{R_L=0}\bigr)\end{aligned}
$$

여기서 $r_{O1}+R_L+R_M$이 분모와 약분되어 $R_L$이 상쇄돼요.

$$
KA_{\mathrm{open}}\approx\frac{g_{m1}g_{m3}(r_{O3}\parallel r_{O5})r_{O1}R_M}{r_{O1}+R_L+R_M}
$$

$$
\begin{aligned}&R_{\mathrm{out,closed}}\approx(r_{O1}+R_M+R_L)\\&\cdot(1+KA_{\mathrm{open}})-R_L\\&\approx r_{O1}+R_M+R_L\\&+(r_{O1}+R_L+R_M)KA_{\mathrm{open}}-R_L\\&\approx r_{O1}+R_M\\&+g_{m1}g_{m3}(r_{O3}\parallel r_{O5})\\&\cdot r_{O1}R_M\end{aligned}
$$

위와 같은 소신호 조건($g_mr_o\gg1$, 대칭 차동쌍, 이상적 $I_{SS}$, 몸체 효과 무시, $\lambda>0$)에서 루프 이득 $T$와 폐루프 이득·출력 임피던스는 다음과 같아요.

$$
\begin{aligned}T&=KA_{\mathrm{open}}=R_MA_{\mathrm{open}}\\&\approx\frac{g_{m1}g_{m3}(r_{O3}\parallel r_{O5})r_{O1}R_M}{r_{O1}+R_L+R_M}\end{aligned}
$$

$$
\begin{aligned}A_{\mathrm{closed}}&=\left.\frac{I_{out}}{V_{in}}\right|_{\mathrm{closed}}=\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\\&=\frac{A_{\mathrm{open}}}{1+R_MA_{\mathrm{open}}}\ [\mathrm{A/V}]\end{aligned}
$$

$$
\begin{aligned}&R_{\mathrm{out,closed}}\approx r_{O1}+R_M\\&+g_{m1}g_{m3}(r_{O3}\parallel r_{O5})\\&\cdot r_{O1}R_M\end{aligned}
$$

**페이지 요약**

차동쌍과 PMOS 출력단 모두 반전해 개루프 이득 $A_{\mathrm{open}}$이 양수이고, $R_M$을 통한 C–V 음귀환으로 폐루프 특성을 구해요.

*핵심 식*

- 개루프 이득 [A/V]

  $$
  A_{\mathrm{open}}\approx\frac{g_{m1}g_{m3}(r_{O3}\parallel r_{O5})r_{O1}}{r_{O1}+R_L+R_M}
  $$
- 개루프 임피던스

  $$
  R_{\mathrm{in,open}}\to\infty
  $$

  $$
  R_{\mathrm{out,open}}=r_{O1}+R_M
  $$
- 루프 이득과 폐루프 이득

  $$
  T=R_MA_{\mathrm{open}}
  $$

  $$
  A_{\mathrm{closed}}=\frac{A_{\mathrm{open}}}{1+R_MA_{\mathrm{open}}}
  $$
- 폐루프 출력 임피던스

  $$
  \begin{aligned}&R_{\mathrm{out,closed}}\approx r_{O1}+R_M\\&+g_{m1}g_{m3}(r_{O3}\parallel r_{O5})\\&\cdot r_{O1}R_M\end{aligned}
  $$

*성립 조건과 기호*

대칭 차동쌍($g_{m3}=g_{m4}$), 1:1 전류 거울 부하($g_{m5}=g_{m6}$), 이상적 테일 전류원 $I_{SS}$, $g_mr_o\gg1$, 몸체 효과 무시, $\lambda>0$에서 성립해요.

$g_{m1}, g_{m3}$는 $M_1, M_3$의 트랜스컨덕턴스이고 $r_{O1}, r_{O3}, r_{O5}$는 각 소자의 출력 저항이에요.

$R_L$은 레이저 다이오드 저항, $R_M$은 $I_{out}$을 전압 $V_F=I_{out}R_M$으로 감지해 $M_4$ 게이트로 되돌리는 비무시 저항이에요.

직렬 전류 감지이므로 $R_{\mathrm{out,closed}}$는 $(R_{\mathrm{out,open}}+R_L)(1+KA_{\mathrm{open}})-R_L$로 계산해 $R_L$에 무관한 값을 얻어요.

---

<a id="p3"></a>

### P3. 귀환 저항과 감지 저항이 유한한 C-C 레이저 구동 회로

E12.32 · 예제 12.32 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1125_Analog_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_F$가 크지 않음, $R_M$이 작지 않음
- 레이저 다이오드는 저항 $R_L$로 모델링
- $M_2$의 출력 저항 유한: $r_{O2} < \infty$
- 소자 값은 주어지지 않음 (답은 소신호 파라미터 기호로)
- 본문의 해석 순서: 순방향 증폭기와 귀환 회로망을 확인하고, 종지 법칙(Fig 12.53)에 따라 루프를 끊어 개루프 변수를 구한 뒤, Fig 12.54의 법칙으로 귀환율을 구하고 폐루프 변수를 계산
- 전류-전류 귀환의 종지 법칙 (본문 Fig 12.53(c)): 감지 복제의 출력 포트는 단락, 반송 복제의 입력 포트는 개방
- 전류-전류 귀환의 귀환율 (본문 Fig 12.54(c)): 귀환 회로망 입력에 전류 $I_1$을 흘리고 단락된 출력 포트의 전류 $I_2$를 재어 $K = I_2/I_1$

#### 구할 것

- 회로 해석: 개루프 전류 이득 $A_{I,open} = I_{out}/I_{in}$, 개루프 입력·출력 임피던스, 귀환율 $K$, 폐루프 이득과 폐루프 입력·출력 임피던스

![그림 E12.32](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1125_Analog_Filters/1be4114edb619bd3-fig12-61-a.png)

<details><summary>원문 보기</summary>

$R_F$가 크지 않고, $R_M$이 작지 않으며, 레이저 다이오드가 저항 $R_L$에 의해 모델링될 때 그림 12.61(a)의 회로를 해석하라. 역시 $r_{O2} < \infty$라고 가정하라.

</details>

![C-C 개루프 회로. V_DD에서 R_D를 거쳐 노드 X, M1 드레인 X, 게이트는 교류 접지 바이어스 V_b (0), 소스는 입력 노드 N. 왼쪽 I_in이 접지에서 N으로 흐르고 N에는 입력 복제 R_F와 R_M이 직렬로 접지까지 이어진다. X는 PMOS M2 게이트, M2 소스 V_DD, 드레인 D에서 r_O2가 접지로 가고 I_out이 레이저 R_L을 지나 노드 P로 흐르며 P에서 R_M과 R_F가 각각 접지로 병렬 연결된다.](figures_문제설명_1125_Analog_Filters/p3-fig-p3-open.svg)

*C–C 개루프 회로예요. 입력에는 직렬 복제 $R_F+R_M$, 출력에는 $r_{O2}$와 병렬 복제 $R_F\parallel R_M$이 달려요.*

![귀환율 측정용 귀환망. 반송 포트 N을 접지에 단락하고 N에서 R_F를 거쳐 노드 P로 연결, P에서 R_M이 접지로 가며, 시험 전류 I_out을 접지에서 P로 주입한다. 양의 I_F는 N에서 P로 향한다.](figures_문제설명_1125_Analog_Filters/p3-svg2-fig-p3-fb.svg)

*반송 포트 $N$을 단락하고 $P$에 시험 전류 $I_{out}$을 주입한 귀환망이에요.*

#### 루프를 끊는 위치

![원 회로의 귀환망. 입력 노드 N은 위로 M1 소스에 연결되고 왼쪽 I_in이 접지에서 N으로 흐른다. N에서 R_F가 오른쪽 노드 P로 가고, P 위에는 레이저 R_L을 거쳐 M2 드레인에서 I_out이 내려온다. P에서 R_M이 접지로 간다. R_F와 R_M을 점선 상자로 묶었고, N 쪽 왼쪽 경계가 반송 포트, 레이저 쪽 위 경계가 감지 포트다.](figures_문제설명_1125_Analog_Filters/p3-svg3-fig-p3-loop-ports.svg)

*점선 안의 $R_F$와 $R_M$이 귀환망이에요. 반송 포트($N$–접지)는 $I_{in}$과 병렬, 감지 포트($P$–접지)는 레이저와 직렬이에요.*

$R_M$은 $I_{out}$을 감지하고 $R_F$는 감지한 신호를 $N$으로 되돌리므로 두 저항 모두 귀환망이에요. 둘은 접지를 공통 단자로 쓰는 두 포트 블록이고, 어느 저항도 증폭기 쪽에 나눠 넣지 않아요.

이 블록을 입력 쪽과 출력 쪽에 하나씩 복제해요. 복제본에서 쓰지 않는 포트는 원 회로에서 직렬이면 개방하고 병렬이면 단락해요. 레이저와 직렬인 감지 포트는 입력 복제에서 열고, $I_{in}$과 병렬인 반송 포트는 출력 복제에서 단락해요.

![귀환망의 두 복제. 왼쪽 입력 복제는 N에서 R_F를 거쳐 P로 가고 P에서 R_M이 접지로 간다. P에서 레이저 쪽으로 올라가는 감지 포트 도선은 끝이 열려 있다. 오른쪽 출력 복제는 P에서 R_F를 거쳐 왼쪽 N으로 가고 N은 도선으로 접지에 단락돼 있으며, P에서 R_M이 접지로 간다.](figures_문제설명_1125_Analog_Filters/p3-svg4-fig-p3-loop-copies.svg)

*왼쪽 입력 복제는 감지 포트를 열어 $N$에서 $R_F+R_M$이 보여요. 오른쪽 출력 복제는 반송 포트 $N$을 단락해 $P$에서 $R_F\parallel R_M$이 보여요.*

- 출력 쪽에 원래의 $R_M$을 $R_F\parallel R_M$과 따로 더하지 않아요.
- 입력 복제에서 $P$를 접지에 붙이면 $R_F$만 남아요. 감지 포트는 직렬이라 열어야 해요.
- 출력 복제에서 $N$을 열어 두면 $R_F$에 전류가 흐르지 않아 $R_M$만 남아요. 반송 포트는 병렬이라 단락해야 해요.

#### 레이저를 연결한 개루프 이득

㉠ 입력 $N$에서 전류를 병렬로 합치고 출력에서 레이저 전류를 직렬로 감지하는 C–C 귀환이에요. 입력 쪽 복제의 감지 포트를 열면 $N$에서 접지까지 $R_F+R_M$이 남아요. $r_{O1}\to\infty$로 두고 몸체 효과를 무시하면 게이트가 교류 접지 $V_b$인 $M_1$ 소스 쪽 저항은 $1/g_{m1}$이에요.

$g_{m1}R_Dg_{m2}r_{O2}\gg R_M/(R_F+R_M)$ 조건에서 $R_F$를 통한 직접 순방향 전달을 생략해요. $N$의 노턴 입력 $I_{in}\parallel(R_F+R_M)$을 테브난 전압 $V_{\mathrm{Th}}=I_{in}(R_F+R_M)$과 직렬 저항 $R_F+R_M$으로 바꿔요. 첫 인자는 $V_{\mathrm{Th}}/I_{in}=R_F+R_M$이고, 테브난 전압에서 $X$까지의 이득에는 $R_F+R_M$과 $1/g_{m1}$의 분압이 들어가요. 여기서 $A_{\mathrm{open}}$은 교과서 기호 $A_{I,\mathrm{open}}$과 같아요.

$$
\begin{aligned}A_{\mathrm{open}}&=\frac{I_{out}}{I_{in}}=\left(\frac{V_{\mathrm{Th}}}{I_{in}}\right)\frac{V_X}{V_{\mathrm{Th}}}\frac{I_{out}}{V_X}\\&=(R_F+R_M)\frac{V_X}{V_{\mathrm{Th}}}\frac{I_{out}}{V_X}\ [\mathrm{A/A}]\end{aligned}
$$

$$
\frac{V_X}{V_{\mathrm{Th}}}=\frac{R_D}{R_F+R_M+1/g_{m1}}
$$

㉡ 반송 포트를 단락한 출력 복제에서 $P$와 교류 접지 사이에 $R_F\parallel R_M$이 남아요. $M_2$의 드레인 $D$부터 교류 접지까지 레이저 가지의 저항은 $R_L+(R_F\parallel R_M)$이고 이 가지와 $r_{O2}$가 병렬이므로 공통 소스 단의 전압 이득은 다음과 같아요.

$$
\frac{V_D}{V_X}=-g_{m2}\bigl[r_{O2}\parallel\bigl(R_L+(R_F\parallel R_M)\bigr)\bigr]
$$

레이저 가지 $R_L+(R_F\parallel R_M)$ 양단에 드레인 전압 $V_D$가 걸리므로 옴의 법칙으로 출력 전류는 다음과 같아요.

$$
I_{out}=\frac{V_D}{R_L+(R_F\parallel R_M)}
$$

양변을 $V_X$로 나누고 $V_D/V_X$를 대입하면 둘째 단 전달비를 얻어요.

$$
\begin{aligned}&\frac{I_{out}}{V_X}=\frac{V_D/V_X}{R_L+(R_F\parallel R_M)}\\&=\frac{-g_{m2}[r_{O2}\parallel(R_L+R_F\parallel R_M)]}{R_L+(R_F\parallel R_M)}\\&=\frac{-g_{m2}r_{O2}}{r_{O2}+R_L+(R_F\parallel R_M)}\end{aligned}
$$

두 단을 곱하고 테브난 변환의 첫 인자 $R_F+R_M$을 합치면 개루프 전류 이득이 나와요.

$$
\begin{aligned}&A_{\mathrm{open}}=\frac{(R_F+R_M)R_D}{R_F+R_M+1/g_{m1}}\\&\cdot\frac{-g_{m2}r_{O2}}{r_{O2}+R_L+(R_F\parallel R_M)}\ [\mathrm{A/A}]\end{aligned}
$$

#### 개루프 입력·출력 임피던스

입력에서는 $M_1$ 소스 쪽 저항 $1/g_{m1}$($r_{O1}\to\infty$, 몸체 효과 무시)과 반송 복제의 $R_F+R_M$이 병렬이에요.

$$
R_{\mathrm{in,open}}=\frac{1}{g_{m1}}\parallel(R_F+R_M)
$$

㉢ 출력 임피던스는 레이저 $R_L$을 떼고 입력 전류원 $I_{in}$을 개방해 구해요. $I_{in}=0$이면 $V_X=0$이므로 $M_2$ 제어 전류원은 0이고, 레이저 두 단자($D$와 $P$) 사이에서는 드레인 쪽의 $r_{O2}$와 감지 쪽의 $R_F\parallel R_M$이 같은 교류 접지를 거쳐 직렬로 보여요.

$$
R_{\mathrm{out,open}}=r_{O2}+(R_F\parallel R_M)
$$

㉣ 귀환망만 떼어 반송 포트 $N$을 접지에 단락하고 $P$에 시험전류 $I_{out}$을 주입하면, $I_{out}$의 일부가 $R_F$를 지나 $P$에서 $N$으로 흘러요. 원 회로에서 $I_F$의 양의 방향은 $N$에서 $P$로 향하므로 귀환율 $K$는 음수예요.

$$
K=\frac{I_F}{I_{out}}=-\frac{R_M}{R_M+R_F}\ [\mathrm{A/A}]
$$

$K<0$이고 $A_{\mathrm{open}}<0$이므로 루프 이득 $KA_{\mathrm{open}}$은 양수인 음귀환이에요.

$$
KA_{\mathrm{open}}=\left(-\frac{R_M}{R_M+R_F}\right)A_{\mathrm{open}}>0
$$

#### 폐루프 이득과 임피던스

$r_{O1}\to\infty$, 몸체 효과 무시, $r_{O2}<\infty$, 순방향 전달 무시($g_{m1}R_Dg_{m2}r_{O2}\gg R_M/(R_F+R_M)$) 조건에서 폐루프 이득($A_{\mathrm{closed}}=A_{I,\mathrm{closed}}$)과 임피던스는 다음과 같아요.

$$
\begin{aligned}A_{\mathrm{closed}}&=\left.\frac{I_{out}}{I_{in}}\right|_{\mathrm{closed}}\approx\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\\&\approx\frac{A_{\mathrm{open}}}{1-\frac{R_M}{R_M+R_F}A_{\mathrm{open}}}\ [\mathrm{A/A}]\end{aligned}
$$

입력은 병렬 합산이므로 개루프 입력 저항이 $1+KA_{\mathrm{open}}$배 작아져요.

$$
\begin{aligned}R_{\mathrm{in,closed}}&\approx\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}\\&\approx\frac{\frac{1}{g_{m1}}\parallel(R_F+R_M)}{1-\frac{R_M}{R_M+R_F}A_{\mathrm{open}}}\end{aligned}
$$

출력은 레이저 전류의 직렬 감지이므로 레이저 $R_L$을 연결한 $A_{\mathrm{open}}$을 써서 $(R_{\mathrm{out,open}}+R_L)(1+KA_{\mathrm{open}})$을 구한 뒤 $R_L$을 빼요(이는 $R_L=0$ 단락 조건의 $\left.KA_{\mathrm{open}}\right|_{R_L=0}$를 $R_{\mathrm{out,open}}$에 적용한 것과 같아요).

$$
\begin{aligned}R_{\mathrm{out,closed}}&\approx(R_{\mathrm{out,open}}+R_L)\\&\quad\cdot(1+KA_{\mathrm{open}})-R_L\\&\approx r_{O2}+(R_F\parallel R_M)\\&\quad+\frac{R_MR_Dg_{m2}r_{O2}}{R_F+R_M+1/g_{m1}}\end{aligned}
$$

**페이지 요약**

유한한 $R_F$, $R_M$, $r_{O2}$를 모두 유지한 채 복제를 개방·단락해 C–C 귀환의 개루프·폐루프 특성을 구해요.

*핵심 식*

- 개루프 이득 [A/A]

  $$
  \begin{aligned}A_{\mathrm{open}}&=\frac{(R_F+R_M)R_D}{R_F+R_M+1/g_{m1}}\\&\cdot\frac{-g_{m2}r_{O2}}{r_{O2}+R_L+(R_F\parallel R_M)}\end{aligned}
  $$
- 개루프 임피던스와 귀환율

  $$
  R_{\mathrm{in,open}}=\frac{1}{g_{m1}}\parallel(R_F+R_M)
  $$

  $$
  R_{\mathrm{out,open}}=r_{O2}+(R_F\parallel R_M)
  $$

  $$
  K=-\frac{R_M}{R_M+R_F}
  $$
- 폐루프 이득과 입출력 임피던스

  $$
  A_{\mathrm{closed}}\approx\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}
  $$

  $$
  R_{\mathrm{in,closed}}\approx\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}
  $$

  $$
  R_{\mathrm{out,closed}}\approx(R_{\mathrm{out,open}}+R_L)(1+KA_{\mathrm{open}})-R_L
  $$

*성립 조건과 기호*

$r_{O1}\to\infty$, 몸체 효과 무시, $r_{O2}<\infty$, 순방향 전달 무시($g_{m1}R_Dg_{m2}r_{O2}\gg R_M/(R_F+R_M)$) 조건에서 성립해요.

$g_{m1}, g_{m2}$는 $M_1, M_2$의 트랜스컨덕턴스, $R_D$는 드레인 저항, $R_L$은 레이저 저항, $V_b$는 $M_1$ 게이트 교류 접지 바이어스예요.

입력 복제는 감지 포트를 개방해 $R_F+R_M$이 남고 출력 복제는 반송 포트 $N$을 단락해 $R_F\parallel R_M$이 남아요.

$I_F$의 양의 방향을 $N\to P$로 잡아 $K<0$이지만 $A_{\mathrm{open}}<0$이라 루프 이득 $KA_{\mathrm{open}}>0$인 음귀환이에요.

폐루프 출력 임피던스는 $(R_{\mathrm{out,open}}+R_L)(1+KA_{\mathrm{open}})-R_L$에서 $R_L$이 상쇄돼 $R_{\mathrm{out,open}}(1+\left.KA_{\mathrm{open}}\right|_{R_L=0})$과 같아요.

---

<a id="p4"></a>

### P4. 같은 회로의 출력을 전압으로 볼 때의 V-C 귀환

E12.33 · 예제 12.33 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1125_Analog_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 관심 있는 출력은 전압 $V_{out}$ (그림 12.61(a)에서는 레이저 전류 $I_{out}$)
- 그림 12.61(a)와의 차이: 레이저(상자)가 없고 $M_2$ 드레인이 바로 $R_M$, $R_F$가 만나는 노드
- 참고 회로 (본문 Fig 12.61(a), 예제 12.32): $V_{DD}$–$R_D$–$X$, $M_1$: D = $X$, G = $V_b$, S = 입력 노드, 입력 노드에 $I_{in}$(접지 → 노드), PMOS $M_2$: G = $X$, S = $V_{DD}$, D → 레이저 상자 → 노드 $P$, $P$–$R_M$–접지, 입력 노드–$R_F$–$P$
- 예제 12.32의 결과 (그림 12.61(a), 전류-전류 귀환): $R_{in,open} = \dfrac{1}{g_{m1}} \parallel (R_F + R_M)$, $R_{out,open} = r_{O2} + R_F \parallel R_M$, $K = -\dfrac{R_M}{R_M + R_F}$, $R_{out,closed} = (r_{O2} + R_F \parallel R_M)\left(1 - \dfrac{R_M}{R_M + R_F} A_{I,open}\right)$
- 소자 값은 주어지지 않음 (답은 소신호 파라미터 기호로)
- 전압-전류 귀환의 종지 법칙 (본문 Fig 12.53(b)): 감지 복제의 출력 포트와 반송 복제의 입력 포트를 모두 단락
- 전압-전류 귀환의 귀환율 (본문 Fig 12.54(b)): 귀환 회로망 입력에 전압 $V_1$을 걸고 단락된 출력 포트의 전류 $I_2$를 재어 $K = I_2/V_1$

#### 구할 것

- 증폭기 해석: 개루프 이득 $R_O = V_{out}/I_{in}$, 개루프 입력·출력 임피던스, 귀환율 $K$, 폐루프 변수
- 그림 12.61(a)의 회로(예제 12.32)와 이 회로의 차이

![그림 E12.33](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1125_Analog_Filters/665fd9502b423385-fig12-62-a.png)

<details><summary>원문 보기</summary>

그림 12.62(a)는 그림 12.61(a)와 비슷한 회로를 묘사하지만 여기서 관심 있는 출력은 $V_{out}$이다. 증폭기를 해석하고 두 회로 사이의 차이를 공부하라.

</details>

![V-C 개루프 회로. V_DD에서 R_D를 거쳐 노드 X, M1 드레인 X, 게이트는 교류 접지 바이어스 V_b (0), 소스는 입력 노드 N. 왼쪽 I_in이 접지에서 N으로 흐르고 N에는 입력 복제 R_F 하나만 접지로 간다. X는 PMOS M2 게이트, M2 소스 V_DD, 드레인이 바로 4갈래 접속점 P로 내려오고 P에서 왼쪽으로 출력 복제 R_F가 접지로, 아래로 R_M이 접지로, 오른쪽으로 V_out 단자가 이어진다.](figures_문제설명_1125_Analog_Filters/p4-fig-p4-open.svg)

*원 회로에 두 복제를 단 V–C 개루프 회로예요. 입력에는 $R_F$, 출력에는 $R_M\parallel R_F$가 달려요.*

![귀환율 측정용 귀환망. 반송 포트 N을 접지하고 N에서 R_F를 거쳐 노드 P로 연결하며, P에 시험 전압 V_out을 건다. 양의 I_F는 N에서 P로 향한다.](figures_문제설명_1125_Analog_Filters/p4-svg2-fig-p4-fb.svg)

*반송 포트 $N$을 접지하고 $P$에 시험 전압 $V_{out}$을 건 귀환망이에요.*

#### 루프를 끊는 위치

![원 회로의 귀환망. 입력 노드 N은 위로 M1 소스에 연결되고 왼쪽 I_in이 접지에서 N으로 흐른다. N에서 R_F가 오른쪽 노드 P로 가고, P는 위로 M2 드레인에 바로 연결되며 오른쪽 끝이 V_out 단자, 아래로 R_M이 접지로 간다. R_F와 R_M을 점선 상자로 묶었고, N 쪽 왼쪽 경계가 반송 포트, P 쪽 오른쪽 경계가 감지 포트다.](figures_문제설명_1125_Analog_Filters/p4-svg3-fig-p4-loop-ports.svg)

*점선 안의 $R_F$와 $R_M$을 한 블록으로 묶어 복제해요. 반송 포트($N$–접지)는 $I_{in}$과 병렬, 감지 포트($P$–접지)는 출력 $V_{out}$과 병렬이에요.*

$R_F$는 출력 전압을 감지해 $N$으로 전류를 되돌리는 귀환망이에요. 교과서는 $R_M$을 순방향 증폭기에 넣어요. $R_M$ 없이는 $M_2$가 출력 전압을 만들 수 없기 때문이에요. 그래도 $R_M$까지 한 블록으로 묶어 복제하면 결과가 같아요. 입력 복제에서는 $R_M$의 양단이 모두 접지가 되어 사라지고, 출력 복제에서는 원래 $R_M$ 자리에 그대로 남기 때문이에요. 이렇게 묶으면 원 회로의 $R_F$와 $R_M$을 지우고 아래 두 복제로 바꾸면 돼요.

두 포트가 모두 원 회로에서 병렬이라, 복제본에서 쓰지 않는 포트는 둘 다 단락해요. 입력 복제는 감지 포트 $P$를, 출력 복제는 반송 포트 $N$을 접지에 붙여요.

![귀환망의 두 복제. 왼쪽 입력 복제는 N에서 R_F를 거쳐 P로 가고 P는 오른쪽 도선으로 접지에 단락돼 있다. P에서 접지로 가는 R_M은 양단이 모두 접지라 붉은 점선과 가위표로 지워져 있다. 오른쪽 출력 복제는 P에서 R_F를 거쳐 왼쪽 N으로 가고 N은 도선으로 접지에 단락돼 있으며, P에서 R_M이 접지로 간다.](figures_문제설명_1125_Analog_Filters/p4-svg4-fig-p4-loop-copies.svg)

*왼쪽 입력 복제는 $P$를 단락해 $R_M$의 양단이 모두 접지가 되므로 지우고, $N$에 $R_F$만 남아요. 오른쪽 출력 복제는 $N$을 단락해 $P$에서 $R_F\parallel R_M$이 보여요.*

- 원래의 $R_M$을 출력 복제의 $R_F\parallel R_M$과 따로 더하지 않아요.
- 입력 쪽 첫 인자에 출력 복제의 $R_F\parallel R_M$을 쓰지 않아요. 입력 복제에서 $N$에 걸린 저항은 $R_F$뿐이에요.
- P3(E12.32)는 감지 포트가 레이저와 직렬이라 입력 복제에서 열어 $R_F+R_M$이 남아요. 여기는 병렬이라 단락해 $R_F$만 남아요.

#### 개루프 저항과 이득

㉠ 입력 $N$에서는 게이트가 교류 접지 $V_b$인 $M_1$ 소스 쪽 저항($r_{O1}\to\infty$, 몸체 효과 무시로 $1/g_{m1}$)과 입력 복제의 $R_F$가 병렬이에요. ㉡ 출력 $P$에서는 입력을 개방($I_{in}=0$, $V_X=0$)하면 $M_2$의 $g_{m2}V_X=0$이고 $r_{O2}$와 출력 복제의 $R_M$, $R_F$가 모두 교류 접지에 병렬로 붙어요(교과서의 $r_{O2}\to\infty$ 모델에서는 $R_M\parallel R_F$만 남아요).

$$
R_{\mathrm{in,open}}=\frac{1}{g_{m1}}\parallel R_F
$$

$$
R_{\mathrm{out,open}}=r_{O2}\parallel R_M\parallel R_F
$$

$g_{m1}R_Dg_{m2}R_F\gg1$ 조건에서 $R_F$를 통한 직접 순방향 전달을 생략해요. $N$의 노턴 입력 $I_{in}\parallel R_F$를 테브난 전압 $V_{\mathrm{Th}}=I_{in}R_F$와 직렬 $R_F$로 바꿔요. 첫 인자는 $V_{\mathrm{Th}}/I_{in}=R_F$이고, 테브난 전압에서 $X$까지의 이득에는 $R_F$와 $1/g_{m1}$의 분압이 들어가요. 여기서 $A_{\mathrm{open}}$은 교과서 기호 $R_O$와 같아요.

$$
A_{\mathrm{open}}=\frac{V_{out}}{I_{in}}=\left(\frac{V_{\mathrm{Th}}}{I_{in}}\right)\frac{V_X}{V_{\mathrm{Th}}}\frac{V_{out}}{V_X}=R_F\frac{V_X}{V_{\mathrm{Th}}}\frac{V_{out}}{V_X}\ [\mathrm{V/A}]
$$

$$
\frac{V_X}{V_{\mathrm{Th}}}=\frac{R_D}{R_F+1/g_{m1}}
$$

검산: 앞의 두 인자를 곱하면 $R_{\mathrm{in,open}}$에 공통 게이트 이득 $g_{m1}R_D$를 곱한 값과 같아요.

$$
R_F\frac{R_D}{R_F+1/g_{m1}}=\Bigl(\frac{1}{g_{m1}}\parallel R_F\Bigr)g_{m1}R_D
$$

$M_2$는 공통 소스 단이고 드레인 $P$에서 보이는 총 부하 저항이 앞서 구한 $R_{\mathrm{out,open}}$이므로 전압 이득은 다음과 같아요.

$$
\frac{V_{out}}{V_X}=-g_{m2}R_{\mathrm{out,open}}=-g_{m2}(r_{O2}\parallel R_M\parallel R_F)
$$

두 단을 곱해 개루프 전달 저항을 구해요($r_{O2}\to\infty$일 때는 교과서 식 $R_O=\frac{R_FR_D}{R_F+1/g_{m1}}[-g_{m2}(R_F\parallel R_M)]$와 같아요).

$$
A_{\mathrm{open}}=\frac{R_FR_D}{R_F+1/g_{m1}}\bigl(-g_{m2}R_{\mathrm{out,open}}\bigr)\ [\mathrm{V/A}]
$$

㉢ 귀환망만 떼어 반송 포트 $N$을 접지하고 출력 $P$에 시험 전압 $V_{out}$을 걸어요. 원 회로에서 $I_F$의 양의 방향은 $N$에서 $P$로 향하므로 옴의 법칙은 다음과 같아요.

$$
V_{out}=-R_FI_F
$$

$$
K=\frac{I_F}{V_{out}}=-\frac{1}{R_F}\ [\mathrm{A/V}]
$$

$K<0$이고 $A_{\mathrm{open}}<0$이므로 루프 이득 $KA_{\mathrm{open}}$은 양수인 음귀환이에요(교과서 기호로는 $-R_O/R_F$).

$$
KA_{\mathrm{open}}=\left(-\frac{1}{R_F}\right)A_{\mathrm{open}}=\frac{g_{m2}R_DR_{\mathrm{out,open}}}{R_F+1/g_{m1}}>0
$$

#### 폐루프 이득과 임피던스

$r_{O1}\to\infty$, 몸체 효과 무시, $g_{m1}R_Dg_{m2}R_F\gg1$ 조건에서 병렬 입력·병렬 감지이므로 폐루프 이득과 두 포트 저항이 모두 $1+KA_{\mathrm{open}}=1-A_{\mathrm{open}}/R_F$로 나뉘어요($r_{O2}\to\infty$면 $R_{\mathrm{out,open}}=R_M\parallel R_F$, $A_{\mathrm{open}}=R_O$).

$$
\begin{aligned}A_{\mathrm{closed}}&=\left.\frac{V_{out}}{I_{in}}\right|_{\mathrm{closed}}\approx\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\\&\approx\frac{A_{\mathrm{open}}}{1-A_{\mathrm{open}}/R_F}\ [\mathrm{V/A}]\end{aligned}
$$

$$
\begin{aligned}R_{\mathrm{in,closed}}&\approx\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}\\&\approx\frac{(1/g_{m1})\parallel R_F}{1-A_{\mathrm{open}}/R_F}\end{aligned}
$$

$$
\begin{aligned}R_{\mathrm{out,closed}}&\approx\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}\\&\approx\frac{r_{O2}\parallel R_M\parallel R_F}{1-A_{\mathrm{open}}/R_F}\end{aligned}
$$

회로 토폴로지가 같더라도 P3(E12.32)는 레이저 자리 두 단자에서 전류를 직렬 감지하므로 폐루프 출력 임피던스가 커지는 반면, P4(E12.33)는 노드 $P$–접지 사이에서 전압을 병렬 감지하므로 출력 임피던스가 $1+KA_{\mathrm{open}}$배만큼 작아져요(원문의 "매우 어렵게"는 출력 임피던스를 측정하는 포트와 방식이 다름을 뜻해요).

| 비교 항목 | P3 (E12.32, C–C) | P4 (E12.33, V–C) |
|---|---|---|
| 감지와 귀환망 역할 | $R_M$이 레이저와 직렬로 전류 감지 | $R_F$가 $P$에서 병렬로 전압 감지 ($R_M$은 순방향 부하) |
| 입력 복제의 감지 포트 | 개방 ($R_F+R_M$ 남음) | 단락 ($R_F$만 남음) |
| 첫 인자 $V_{\mathrm{Th}}/I_{in}$ | $R_F+R_M$ | $R_F$ |
| 출력 복제와 위치 | $R_F\parallel R_M$, 레이저와 직렬 | $R_F\parallel R_M$, $r_{O2}$와 병렬 |
| 귀환율 $K$ | $-R_M/(R_M+R_F)\ [\mathrm{A/A}]$ | $-1/R_F\ [\mathrm{A/V}]$ |
| 폐루프 출력 임피던스 | 커짐 (직렬 전류 감지) | 작아짐 (병렬 전압 감지) |

**페이지 요약**

출력 전압 $V_{out}$을 병렬로 감지하는 V–C 귀환은 두 복제의 반대 포트를 모두 단락하고 폐루프 출력 임피던스가 작아져요.

*핵심 식*

- 개루프 임피던스

  $$
  R_{\mathrm{in,open}}=\frac{1}{g_{m1}}\parallel R_F
  $$

  $$
  R_{\mathrm{out,open}}=r_{O2}\parallel R_M\parallel R_F
  $$
- 개루프 이득 [V/A]과 귀환율 [A/V]

  $$
  A_{\mathrm{open}}=\frac{R_FR_D}{R_F+1/g_{m1}}\bigl(-g_{m2}R_{\mathrm{out,open}}\bigr)
  $$

  $$
  K=-\frac{1}{R_F}
  $$
- 폐루프 특성

  $$
  A_{\mathrm{closed}}\approx\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}
  $$

  $$
  R_{\mathrm{in,closed}}\approx\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}
  $$

  $$
  R_{\mathrm{out,closed}}\approx\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}
  $$

*성립 조건과 비교*

$r_{O1}\to\infty$, 몸체 효과 무시, 순방향 전달 무시($g_{m1}R_Dg_{m2}R_F\gg1$) 조건에서 성립하며 교과서 기본식은 $r_{O2}\to\infty$로 $R_{\mathrm{out,open}}=R_M\parallel R_F$만 남겨요.

$g_{m1}, g_{m2}$는 $M_1, M_2$의 트랜스컨덕턴스이고 $R_D$는 드레인 저항, $R_M$은 $M_2$ 출력 전압을 만드는 부하 저항, $V_b$는 $M_1$ 게이트 교류 접지 바이어스예요.

입력 복제에서 감지 포트 $P$를 단락해 $R_M$의 양단이 접지되므로 입력 쪽 첫 인자는 $R_F$만 남아요.

$I_F$ 양의 방향을 $N\to P$로 잡아 $K=-1/R_F<0$이고 $A_{\mathrm{open}}<0$이므로 $KA_{\mathrm{open}}>0$인 음귀환이에요.

P3(E12.32)는 전류를 직렬 감지해 폐루프 출력 임피던스가 커지지만 P4(E12.33)는 전압을 병렬 감지해 출력 임피던스가 $1+KA_{\mathrm{open}}$배로 작아져요.

---

원 문제·정리노트·PDF는 보존해요.
