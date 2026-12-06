# 전자회로2 복습 1030 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 다이오드 부하 CG 단의 극점](#p1)
  - [P2. 세 가지 부하의 CG 단 전달함수](#p2)
  - [P3. 10 GHz 대역폭 CB 단의 최대 R_C와 이득 설계](#p3)
  - [P4. 전류원 부하 팔로워의 입력 커패시턴스](#p4)
  - [P5. 다이오드 부하 팔로워의 입력 커패시턴스](#p5)
  - [P6. 입력 커패시턴스 제한을 만족하는 이미터 폴로어 설계](#p6)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 다이오드 부하 CG 단의 극점

E11.19 · 예제 11.19 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\lambda = 0$
- 소자 값은 주어지지 않음 (답은 기호로)

#### 구할 것

- 회로의 극점 계산

![그림 E11.19](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/2046c31ebf68d939-fig11-38-a.png)

<details><summary>원문 보기</summary>

그림 11.38(a)의 회로의 극점을 계산하라. $\lambda = 0$으로 가정한다.

</details>

![다이오드 접속 PMOS M2 부하를 둔 공통 게이트 NMOS M1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 입력 v in이 R S를 거쳐 M1 소스 노드 X로 들어가고, X에서 접지로 C SB1, X에서 M1 게이트 V b로 C GS1이 연결된다. 드레인 출력 노드 Y에는 V b로 향하는 C GD1, V DD로 향하는 M2의 C GS2, 접지로 향하는 C DB1+C DB2가 연결된다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p1-fig-p1-1.svg)

*다이오드 접속 PMOS 부하 CG 원 회로에 내부 기생 커패시터를 직접 덧그린 그림이에요.*

전원 $V_{DD}$, 바이어스 $V_b$, 두 소자의 벌크는 모두 교류 접지(0)예요. 다이오드 접속 $M_2$의 $C_{GD2}$는 게이트와 드레인이 $Y$로 묶여 있고 $C_{SB2}$는 소스와 벌크가 모두 $V_{DD}$라 양단 전압이 0이 되어 빠져요.

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | 0–X | Y–0 |
| $C_{GD}$ | 0–Y | Y–Y |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | X–0 | 0–0 |

㉠ 입력원 $v_{in}=0$으로 두면 $\lambda=0$이고 몸체 효과를 생략할 때 $X$에서 $R_S$와 $M_1$ 소스로 본 $1/g_{m1}$이 병렬이에요.

$$
R_X = R_S \parallel \frac{1}{g_{m1}}
$$

표에서 $X$에 붙는 기생 커패시턴스는 $C_{GS1}$($0$–$X$)과 $C_{SB1}$($X$–$0$)이에요.

$$
C_X = C_{GS1} + C_{SB1}
$$

$$
|\omega_{p,X}| = \frac{1}{R_X C_X} = \frac{1}{\left(R_S \parallel \dfrac{1}{g_{m1}}\right)(C_{GS1} + C_{SB1})}
$$

교재 식 (11.101)에 인쇄된 $C_{GD1}$은 $V_b$–$Y$ 사이 용량이라 $X$에 붙지 않으므로 그림 11.38(b)와 식 (11.99)대로 $C_{GS1}$의 오식이에요.

㉡ $\lambda=0$이라 $M_1$ 드레인 쪽 저항은 무한대이고, $Y$에서는 다이오드 접속 $M_2$의 소신호 저항만 보여요. ($M_2$ 소스가 $V_{DD}$ 교류 접지라 몸체 효과가 없어요.)

$$
R_Y = \frac{1}{g_{m2}}
$$

$Y$와 교류 접지 사이에 걸리는 용량은 $M_1$의 $C_{GD1}$·$C_{DB1}$과 $M_2$의 $C_{GS2}$·$C_{DB2}$예요. ($C_{GD2}$와 $C_{SB2}$는 단락 소거되어 빠져요.)

$$
C_Y = C_{DB1} + C_{GD1} + C_{GS2} + C_{DB2}
$$

$$
|\omega_{p,Y}| = \frac{1}{R_Y C_Y} = \frac{g_{m2}}{C_{DB1} + C_{GD1} + C_{GS2} + C_{DB2}}
$$

$$
|\omega_{p,X}| = \frac{1}{\left(R_S \parallel \dfrac{1}{g_{m1}}\right)(C_{GS1} + C_{SB1})}
$$

$$
|\omega_{p,Y}| = \frac{g_{m2}}{C_{DB1} + C_{GD1} + C_{GS2} + C_{DB2}}
$$

두 실수 극점은 $p_X=-|\omega_{p,X}|$, $p_Y=-|\omega_{p,Y}|$로 음수이며, $\lambda=0$·몸체 효과 생략 조건에서 성립해요.

**페이지 요약**

CG 단의 두 극점은 입력 X와 출력 Y 각각의 접지 저항과 용량 곱의 역수예요.

*핵심 식*

$$
|\omega_{p,X}| = \frac{1}{(R_S \parallel 1/g_{m1})(C_{GS1} + C_{SB1})}
$$

$$
|\omega_{p,Y}| = \frac{g_{m2}}{C_{DB1} + C_{GD1} + C_{GS2} + C_{DB2}}
$$

교재 식 (11.101)의 $C_{GD1}$은 $C_{GS1}$의 오식이에요.

$\lambda=0$, 몸체 효과 생략 조건에서 성립해요.

---

<a id="p2"></a>

### P2. 세 가지 부하의 CG 단 전달함수

P11.46 · 장말문제 11.46 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $M_1$에 대해 $\lambda = 0$으로 가정

#### 구할 것

- (a), (b), (c) 각 회로의 전달 함수 $V_{out}/V_{in}$

![그림 P11.46](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/f67fe8bc75ae39f3-fig11-88.png)

<details><summary>원문 보기</summary>

Determine the transfer function of the circuits shown in Fig. 11.88. Assume $\lambda = 0$ for $M_1$.

</details>

![(a) 게이트와 드레인이 V DD에 연결된 NMOS M2 부하를 둔 공통 게이트 M1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 입력 v in이 R S를 거쳐 X로 들어가고, X에 C SB1과 C GS1이 붙는다. 출력 Y에는 C GD1과 M2의 C GS2, 그리고 접지로 C DB1+C SB2가 연결된다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p2-fig-p2-a.svg)

*(a) 게이트가 $V_{DD}$에 묶인 NMOS $M_2$ 부하 CG 원 회로와 기생 커패시터예요.*

![(b) 게이트가 V b에 연결된 PMOS M2 전류원 부하를 둔 공통 게이트 M1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 출력 Y에는 C GD1, C GD2, 그리고 접지로 향하는 C DB1+C DB2가 연결된다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p2-svg2-fig-p2-b.svg)

*(b) PMOS 전류원 부하 $M_2$를 둔 CG 원 회로와 기생 커패시터예요.*

![(c) 상단 이상적 전류원 I1과 출력에서 접지로 향하는 다이오드 접속 NMOS M2를 부하로 둔 공통 게이트 M1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 출력 Y에는 C GD1과 접지로 향하는 C DB1+C GS2+C DB2가 연결된다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p2-svg3-fig-p2-c.svg)

*(c) 전류원 $I_1$과 다이오드 접속 $M_2$ 부하 CG 원 회로와 기생 커패시터예요.*

전원 $V_{DD}$, 바이어스 $V_b$, 두 소자의 벌크는 모두 교류 접지(0)예요.

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | 0–X | 0–Y |
| $C_{GD}$ | 0–Y | 0–0 |
| $C_{DB}$ | Y–0 | 0–0 |
| $C_{SB}$ | X–0 | Y–0 |

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | 0–X | 0–0 |
| $C_{GD}$ | 0–Y | 0–Y |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | X–0 | 0–0 |

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | 0–X | Y–0 |
| $C_{GD}$ | 0–Y | Y–Y |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | X–0 | 0–0 |

㉠ $M_1$의 $\lambda=0$($r_{o1}\to\infty$)이고 게이트가 교류 접지라 $Y$의 부하가 $X$로 되먹임되지 않아요. 몸체 효과는 생략해요.

$$
H_k(s) = \frac{v_X}{v_{in}} \cdot \frac{v_Y}{v_X}
$$

$X$에서 교류 접지로 붙은 커패시터는 $C_{GS1}$과 $C_{SB1}$이에요.

$$
C_X = C_{GS1} + C_{SB1}
$$

$X$ 노드에서 나가는 전류의 KCL은 $\dfrac{v_X - v_{in}}{R_S} + g_{m1}v_X + sC_X v_X = 0$이므로 $R_X = R_S \parallel (1/g_{m1})$이라 두면 다음과 같아요.

$$
\frac{v_X}{v_{in}} = \frac{1}{1 + g_{m1}R_S + sR_S C_X}
$$

$$
\frac{v_X}{v_{in}} = \frac{1}{1 + g_{m1}R_S} \cdot \frac{1}{1 + sR_X C_X}
$$

㉡ $Y$에서는 $M_1$의 드레인 전류 $g_{m1}v_X$가 출력 부하 $R_{L,k} \parallel \dfrac{1}{sC_{Y,k}}$로 흘러요. $M_2$에는 유한 $r_{o2}$를 유지해요.

$$
\frac{v_Y}{v_X} = \frac{g_{m1}R_{L,k}}{1 + sR_{L,k}C_{Y,k}}
$$

(a) $M_2$의 게이트·드레인이 모두 $V_{DD}$(교류 접지)라 $C_{GD2}$·$C_{DB2}$는 단락되어 빠져요. 소스에서 위로 본 저항과 남은 용량은 다음과 같아요.

$$
R_{L,a} = \frac{1}{g_{m2}} \parallel r_{o2}
$$

$$
C_{Y,a} = C_{GD1} + C_{DB1} + C_{GS2} + C_{SB2}
$$

(b) $M_2$의 게이트($V_b$)와 소스가 모두 교류 접지라 $C_{GS2}$·$C_{SB2}$는 단락되어 빠져요. 드레인에서 위로 본 저항은 전류원 저항 $r_{o2}$예요.

$$
R_{L,b} = r_{o2}
$$

$$
C_{Y,b} = C_{GD1} + C_{DB1} + C_{GD2} + C_{DB2}
$$

(c) 이상적 전류원 $I_1$은 소신호 개방이고, 다이오드 접속 $M_2$의 게이트·드레인이 $Y$로 묶여 $C_{GD2}$가, 소스·벌크가 접지라 $C_{SB2}$가 단락되어 빠져요.

$$
R_{L,c} = \frac{1}{g_{m2}} \parallel r_{o2}
$$

$$
C_{Y,c} = C_{GD1} + C_{DB1} + C_{GS2} + C_{DB2}
$$

$$
H_k(s) = \frac{g_{m1}R_{L,k}}{1 + g_{m1}R_S} \cdot \frac{1}{(1 + sR_X C_X)(1 + sR_{L,k}C_{Y,k})}
$$

$$
R_X = R_S \parallel \frac{1}{g_{m1}}
$$

$$
C_X = C_{GS1} + C_{SB1}
$$

$$
R_{L,a} = \frac{1}{g_{m2}} \parallel r_{o2}
$$

$$
C_{Y,a} = C_{GD1} + C_{DB1} + C_{GS2} + C_{SB2}
$$

$$
R_{L,b} = r_{o2}
$$

$$
C_{Y,b} = C_{GD1} + C_{DB1} + C_{GD2} + C_{DB2}
$$

$$
R_{L,c} = \frac{1}{g_{m2}} \parallel r_{o2}
$$

$$
C_{Y,c} = C_{GD1} + C_{DB1} + C_{GS2} + C_{DB2}
$$

$M_1$의 $\lambda=0$과 몸체 효과 생략 조건에서 $k=a,b,c$ 각각에 대해 성립해요.

**페이지 요약**

입력 극점은 세 회로가 같고, 출력 저항과 용량은 부하 $M_2$의 단자 접속으로 정해져요.

*핵심 식*

$$
H_k(s) = \frac{A_{0,k}}{(1 + sR_X C_X)(1 + sR_{L,k}C_{Y,k})}
$$

여기서 $A_{0,k} = \frac{g_{m1}R_{L,k}}{1 + g_{m1}R_S}$, $R_X = R_S \parallel \frac{1}{g_{m1}}$, $C_X = C_{GS1} + C_{SB1}$이에요.

(a)는 $R_{L,a} = \frac{1}{g_{m2}} \parallel r_{o2}$, $C_{Y,a} = C_{GD1} + C_{DB1} + C_{GS2} + C_{SB2}$예요.

(b)는 $R_{L,b} = r_{o2}$, $C_{Y,b} = C_{GD1} + C_{DB1} + C_{GD2} + C_{DB2}$예요.

(c)는 $R_{L,c} = \frac{1}{g_{m2}} \parallel r_{o2}$, $C_{Y,c} = C_{GD1} + C_{DB1} + C_{GS2} + C_{DB2}$예요.

$M_1$ $\lambda=0$·몸체 효과 생략 조건에서 양단 전압이 0인 커패시턴스는 출력 용량에서 제외해요.

---

<a id="p3"></a>

### P3. 10 GHz 대역폭 CB 단의 최대 R_C와 이득 설계

P11.55 · 장말문제 11.55 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 설계 대상: Fig 11.95의 공통 베이스 단
- −3 dB 대역폭 $10\ \text{GHz}$
- $I_C = 1\ \text{mA}$, $V_A = \infty$, $R_S = 50\ \Omega$, $C_\pi = 20\ \text{fF}$, $C_\mu = 5\ \text{fF}$, $C_{CS} = 20\ \text{fF}$
- 입력 극점과 출력 극점이 모두 대역폭에 영향을 줄 수 있음

#### 구할 것

- 허용되는 $R_C$의 최댓값
- 그에 따른 최대 달성 가능 이득

![그림 P11.55](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/f83d70d96dbcba0b-fig11-95.png)

<details><summary>원문 보기</summary>

We wish to design the common-base stage of Fig. 11.95 for a −3 dB bandwidth of $10\ \text{GHz}$. Assume $I_C = 1\ \text{mA}$, $V_A = \infty$, $R_S = 50\ \Omega$, $C_\pi = 20\ \text{fF}$, $C_\mu = 5\ \text{fF}$, and $C_{CS} = 20\ \text{fF}$. Determine the maximum allowable value of $R_C$ and hence the maximum achievable gain. (Note that the input and output poles may affect the bandwidth.)

</details>

![공통 베이스 NPN 트랜지스터 Q1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 입력 v in이 R S를 거쳐 이미터 노드 X로 들어가고 X에서 베이스 V b로 C 파이 가 연결된다. 컬렉터 출력 노드 Y에는 V CC로 향하는 R C, V b로 향하는 C 뮤, 접지로 향하는 C CS가 연결된다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p3-fig-p3-1.svg)

*공통 베이스 BJT 원 회로에 내부 기생 커패시터 $C_\pi, C_\mu, C_{CS}$를 직접 덧그린 그림이에요.*

전원 $V_{CC}$, 바이어스 $V_b$, 기판은 교류 접지(0)예요. 베이스가 교류 접지라 입력 $X$와 출력 $Y$를 직접 잇는 커패시터가 없어 밀러 효과가 발생하지 않고, 두 극점이 분리돼요.

| 기생 용량 | $Q_1$ |
|---|---|
| $C_\pi$ | 0–X |
| $C_\mu$ | 0–Y |
| $C_{CS}$ | Y–0 |

$\beta$가 주어지지 않았으므로 $r_\pi$는 무한대($\alpha\approx1$)로 두고 $V_T=26\ \mathrm{mV}$를 써요.

$$
g_m = \frac{I_C}{V_T} = \frac{1\ \mathrm{mA}}{26\ \mathrm{mV}} = \frac{1}{26}\ \mathrm{S} \approx 38.46\ \mathrm{mS}
$$

$$
\frac{1}{g_m} = 26\ \Omega
$$

㉠ 입력원 $v_{in}=0$에서 $X$의 저항은 $R_S$와 $1/g_m$의 병렬이고, 커패시턴스는 $C_X=C_\pi=20\ \mathrm{fF}$예요.

$$
R_X = R_S \parallel \frac{1}{g_m} = 50 \parallel 26\ \Omega = \frac{325}{19}\ \Omega \approx 17.11\ \Omega
$$

$$
f_{p,in} = \frac{1}{2\pi R_X C_\pi} = \frac{1}{2\pi \left(\dfrac{325}{19}\ \Omega\right)(20\ \mathrm{fF})} \approx 465.22\ \mathrm{GHz}
$$

㉡ $V_A=\infty$($r_o\to\infty$)이므로 $Y$의 저항은 $R_C$, 커패시턴스는 $C_Y=C_\mu+C_{CS}=25\ \mathrm{fF}$예요.

$$
f_{p,out} = \frac{1}{2\pi R_C (C_\mu + C_{CS})}
$$

두 실수 극점 저역통과 전달함수의 크기가 $f=10\ \mathrm{GHz}$에서 $-3\ \mathrm{dB}$($1/\sqrt{2}$)가 되는 조건을 세워요.

$$
\left[1 + \left(\frac{f}{f_{p,in}}\right)^2\right]\left[1 + \left(\frac{f}{f_{p,out}}\right)^2\right] = 2
$$

유한한 입력 극점의 기여 $(f/f_{p,in})^2$는 0.05% 미만으로 매우 작지만, 반올림 전의 $f_{p,in}$으로 $f_{p,out}$을 풀고 그 정밀값으로 최대 $R_C$를 구해요.

$$
\left(\frac{f}{f_{p,in}}\right)^2 = (2\pi f R_X C_\pi)^2 \approx 4.62 \times 10^{-4}
$$

$$
f_{p,out} = \frac{f}{\sqrt{\dfrac{2}{1 + (f/f_{p,in})^2} - 1}} \approx 10.00\ \mathrm{GHz}
$$

$$
R_{C,\max} = \frac{1}{2\pi f_{p,out}(C_\mu + C_{CS})} \approx 636.33\ \Omega
$$

저주파 이득은 $X$의 분압 $v_X/v_{in}=(1/g_m)/(R_S+1/g_m)$과 CB 단 이득 $v_{out}/v_X=+g_m R_C$의 곱이에요.

$$
A_v = \frac{v_X}{v_{in}} \cdot \frac{v_{out}}{v_X} = \frac{1/g_m}{R_S + 1/g_m} \cdot g_m R_C = \frac{R_C}{R_S + 1/g_m}
$$

반올림 전의 $R_{C,\max}$를 기호식에 연결하면 CB 단의 동상(+) 최대 이득을 얻어요.

$$
A_{v,\max} = \frac{R_{C,\max}}{R_S + 1/g_m} \approx +8.37\ [\mathrm{V/V}]
$$

$$
R_{C,\max} \approx 636.33\ \Omega
$$

$$
A_{v,\max} = |A_v| \approx +8.37\ [\mathrm{V/V}]
$$

큰 $\beta$($r_\pi$ 무시)와 $V_T=26\ \mathrm{mV}$, $V_A=\infty$ 조건에서 성립해요.

**페이지 요약**

CB 단은 입력 극점이 $f_{p,in}\approx 465.22\ \mathrm{GHz}$로 매우 높아 $-3\ \mathrm{dB}$ 대역폭을 출력 극점이 거의 결정해요.

*핵심 식*

$f_{-3\mathrm{dB}}=10\ \mathrm{GHz}\implies f_{p,out}\approx 10.00\ \mathrm{GHz}$이고 $C_Y = C_\mu + C_{CS}$, $1/g_m = 26\ \Omega$이에요.

$$
R_{C,\max} = \frac{1}{2\pi f_{p,out} C_Y} \approx 636.33\ \Omega
$$

$$
A_{v,\max} = \frac{R_{C,\max}}{R_S + 1/g_m} \approx +8.37\ [\mathrm{V/V}]
$$

$\beta\gg1$, $V_T=26\ \mathrm{mV}$, $V_A=\infty$ 조건에서 성립해요.

---

<a id="p4"></a>

### P4. 전류원 부하 팔로워의 입력 커패시턴스

E11.23 · 예제 11.23 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\lambda \neq 0$
- 소자 값은 주어지지 않음 (답은 기호로)

#### 구할 것

- 폴로어의 입력 커패시턴스

![그림 E11.23](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/0698e985053ddeb7-fig11-45.png)

<details><summary>원문 보기</summary>

그림 11.45에 있는 폴로어의 입력 커패시턴스를 계산하라. $\lambda \neq 0$을 가정한다.

</details>

![① 변환 전: 전류원 NMOS M2로 바이어스된 소스 팔로워 M1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 입력 노드 X에는 V DD로 향하는 C GD1과 출력 노드 Y로 향하는 브리지 C GS1이 연결되고, 출력 Y에는 접지로 향하는 C SB1+C GD2+C DB2가 연결된다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p4-fig-p4-before.svg)

*① 변환 전: 게이트 $X$와 소스 $Y$ 사이에 브리지 $C_{GS1}$이 연결된 원 회로예요.*

![② 변환 후: 같은 소스 팔로워 원 회로에서 브리지 C GS1을 제거하고 입력 노드 X에 밀러 등가 용량 C in,M을 접지로 분리한 회로.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p4-svg2-fig-p4-after.svg)

*② 변환 후: 브리지 $C_{GS1}$을 입력 등가 용량 $C_{in,M}=(1-A_v)C_{GS1}$로 분리한 그림이에요 ($C_{in}$만 구하므로 출력 측 분리는 생략해요).*

전원 $V_{DD}$, 바이어스 $V_b$, 두 벌크는 모두 교류 접지(0)예요. $M_1$의 드레인이 $V_{DD}$이고 $M_2$의 게이트와 소스가 교류 접지이므로 양단이 0–0인 $C_{DB1}$, $C_{GS2}$, $C_{SB2}$는 단락되어 빠져요.

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | X–Y | 0–0 |
| $C_{GD}$ | X–0 | 0–Y |
| $C_{DB}$ | 0–0 | Y–0 |
| $C_{SB}$ | Y–0 | 0–0 |

㉡ 저주파 이득을 구하기 위해 커패시터를 개방하고 입력 $v_X=0$으로 두면, $M_1$ 드레인이 $V_{DD}$(교류 접지)라 $r_{o1}$도 $Y$에서 접지로 보여 $r_{o2}$와 병렬이에요. 몸체 효과는 생략해요.

$$
R_Y = \frac{1}{g_{m1}} \parallel r_{o1} \parallel r_{o2}
$$

소스 쪽 부하 저항을 $R_L = r_{o1} \parallel r_{o2}$로 두면 $R_Y = (1/g_{m1}) \parallel R_L$이고, $v_X$가 오르면 $v_Y$도 따라 올라가므로

$$
A_v = \frac{v_Y}{v_X} = +g_{m1}R_Y = \frac{g_{m1}(r_{o1} \parallel r_{o2})}{1 + g_{m1}(r_{o1} \parallel r_{o2})}
$$

㉠ 표에서 $X$에 닿는 두 용량 중 $C_{GD1}$($X$–$0$)은 $v_X$가 그대로 걸리고, $C_{GS1}$($X$–$Y$)에는 $v_X - v_Y = (1 - A_v)v_X$가 걸려요.

$$
C_{in,M} = (1 - A_v)C_{GS1} = \frac{C_{GS1}}{1 + g_{m1}(r_{o1} \parallel r_{o2})}
$$

$$
C_{in} \approx C_{GD1} + C_{in,M}
$$

예컨대 $g_{m1}(r_{o1}\parallel r_{o2})=10$이면 $1-A_v = \frac{1}{11} \approx 0.09$로 $C_{GS1}$의 약 $9\%$만 입력에 보여요.

$$
C_{in} \approx C_{GD1} + \frac{1}{1 + g_{m1}(r_{o1} \parallel r_{o2})}C_{GS1}
$$

$\lambda\neq0$, 몸체 효과 생략 및 저주파 이득을 사용한 밀러 근사 조건에서 성립해요.

**페이지 요약**

X–0 용량 $C_{GD1}$은 그대로 더하고, X–Y 용량 $C_{GS1}$에는 소스가 따라간 만큼을 뺀 $1-A_v$를 곱해요.

*핵심 식*

$$
R_Y = \frac{1}{g_{m1}} \parallel r_{o1} \parallel r_{o2}
$$

$$
C_{in} \approx C_{GD1} + (1 - g_{m1}R_Y)C_{GS1}
$$

$\lambda\neq0$, 몸체 효과 생략, 저주파 밀러 근사 조건에서 성립해요.

---

<a id="p5"></a>

### P5. 다이오드 부하 팔로워의 입력 커패시턴스

P11.47 · 장말문제 11.47 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 커패시턴스는 $C_{GS1}$만 고려
- $\lambda \neq 0$으로 가정

#### 구할 것

- 회로의 입력 커패시턴스 $C_{in}$

![그림 P11.47](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/35483282c4896f77-fig11-89.png)

<details><summary>원문 보기</summary>

Consider the source follower shown in Fig. 11.89, where the current source is mistakenly replaced with a diode-connected device. Taking into account only $C_{GS1}$, compute the input capacitance of the circuit. Assume $\lambda \neq 0$.

</details>

![① 변환 전: 다이오드 접속 NMOS M2 부하를 둔 소스 팔로워 M1 원 회로에 고려 대상인 C GS1만 직접 덧그린 회로. 입력 X에서 출력 Y 사이에 브리지 C GS1이 연결되고, 왼쪽에는 입력을 바라보는 C in 화살표가 있다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p5-fig-p5-before.svg)

*① 변환 전: 다이오드 접속 $M_2$ 부하 소스 팔로워에 $C_{GS1}$만 덧그린 원 회로예요.*

![② 변환 후: 같은 다이오드 부하 소스 팔로워 원 회로에서 브리지 C GS1을 제거하고 입력 노드 X에 밀러 등가 용량 C in,M을 접지로 분리한 회로.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p5-svg2-fig-p5-after.svg)

*② 변환 후: 브리지 $C_{GS1}$을 입력 등가 용량 $C_{in,M}=(1-A_v)C_{GS1}$로 분리한 그림이에요 ($C_{GS1}$만 고려해요).*

전원 $V_{DD}$와 두 벌크는 교류 접지(0)예요. 문제 조건에 따라 X–Y 사이의 $C_{GS1}$만 고려하고 나머지 기생 커패시턴스는 무시해요.

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | X–Y | Y–0 (무시) |
| $C_{GD}$ | X–0 (무시) | Y–Y (무시) |
| $C_{DB}$ | 0–0 (무시) | Y–0 (무시) |
| $C_{SB}$ | Y–0 (무시) | 0–0 (무시) |

㉡ $C_{GS1}$을 개방하고 입력 $v_X=0$으로 두면, $Y$에서 위로 $M_1$의 $(1/g_{m1})\parallel r_{o1}$(드레인이 $V_{DD}$ 교류 접지)이, 아래로 다이오드 접속 $M_2$의 $(1/g_{m2})\parallel r_{o2}$가 보여요. 몸체 효과는 생략해요.

$$
R_L = \frac{1}{g_{m2}} \parallel r_{o1} \parallel r_{o2}
$$

$$
R_Y = \frac{1}{g_{m1}} \parallel R_L = \frac{R_L}{1 + g_{m1}R_L}
$$

입력을 다시 인가하면 소스가 게이트를 따라가므로 저주파 이득은 양수예요.

$$
A_v = \frac{v_Y}{v_X} = +g_{m1}R_Y = \frac{g_{m1}R_L}{1 + g_{m1}R_L}
$$

㉠ $C_{GS1}$ 양단 전압 차는 $v_X - v_Y = (1 - A_v)v_X$이므로 $C_{GS1}$만 고려할 때 입력 커패시턴스는 다음과 같아요.

$$
C_{in} \approx C_{in,M} = (1 - A_v)C_{GS1} = \frac{C_{GS1}}{1 + g_{m1}R_L}
$$

전류원 부하와 달리 다이오드 연결 $M_2$ 때문에 $R_L \approx 1/g_{m2}$로 작아져 $C_{in} \approx \frac{C_{GS1}}{1 + g_{m1}/g_{m2}}$ 수준까지 커져요.

$$
C_{in} \approx (1 - A_v)C_{GS1} = \frac{C_{GS1}}{1 + g_{m1}\left(\dfrac{1}{g_{m2}} \parallel r_{o1} \parallel r_{o2}\right)}
$$

$C_{GS1}$만 고려, $\lambda\neq0$, 몸체 효과 생략 및 저주파 밀러 근사 조건에서 성립해요.

**페이지 요약**

다이오드 부하 $M_2$의 낮은 저항 $1/g_{m2}$가 팔로워 이득을 낮춰 입력 커패시턴스를 키우게 돼요.

*핵심 식*

$$
R_L = \frac{1}{g_{m2}} \parallel r_{o1} \parallel r_{o2}
$$

$$
C_{in} \approx \frac{C_{GS1}}{1 + g_{m1}R_L}
$$

$C_{GS1}$만 고려(나머지 기생 용량 무시)하고 $\lambda\neq0$, 몸체 효과 생략, 저주파 밀러 근사 조건에서 성립해요.

---

<a id="p6"></a>

### P6. 입력 커패시턴스 제한을 만족하는 이미터 폴로어 설계

P11.56 · 장말문제 11.56 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 설계 대상: Fig 11.96의 이미터 폴로어, 입력 커패시턴스가 $50\ \text{fF}$보다 작아야 함
- $C_\mu = 10\ \text{fF}$, $C_\pi = 100\ \text{fF}$, $V_A = \infty$, $I_C = 1\ \text{mA}$

#### 구할 것

- 허용 가능한 $R_L$의 최솟값

![그림 P11.56](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/3d22cc6ef5e44e3b-fig11-96.png)

<details><summary>원문 보기</summary>

The emitter follower of Fig. 11.96 must be designed for an input capacitance of less than $50\ \text{fF}$. If $C_\mu = 10\ \text{fF}$, $C_\pi = 100\ \text{fF}$, $V_A = \infty$, and $I_C = 1\ \text{mA}$, what is the minimum tolerable value of $R_L$?

</details>

![① 변환 전: 부하 저항 R L을 둔 이미터 팔로워 NPN Q1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 입력 베이스 X에서 V CC로 C 뮤가 연결되고, X에서 출력 이미터 Y로 브리지 C 파이가 연결된다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p6-fig-p6-before.svg)

*① 변환 전: 베이스 $X$와 이미터 $Y$ 사이에 브리지 $C_\pi$가 연결된 원 회로예요.*

![② 변환 후: 같은 이미터 팔로워 원 회로에서 브리지 C 파이를 제거하고 입력 노드 X에 밀러 등가 용량 C in,M을 접지로 분리한 회로.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p6-svg2-fig-p6-after.svg)

*② 변환 후: 브리지 $C_\pi$를 입력 등가 용량 $C_{in,M}=(1-A_v)C_\pi$로 분리한 그림이에요 ($C_{in}$만 구하므로 출력 측 분리는 생략해요).*

컬렉터 전원 $V_{CC}$와 기판은 교류 접지(0)이므로 $C_{CS}$는 양단이 0–0으로 단락되어 빠져요.

| 기생 용량 | $Q_1$ |
|---|---|
| $C_\pi$ | X–Y |
| $C_\mu$ | X–0 |
| $C_{CS}$ | 0–0 |

$\beta$가 주어지지 않았으므로 $r_\pi$ 전류를 무시($\beta\gg1$)하고 $V_T=26\ \mathrm{mV}$를 써요.

$$
g_m = \frac{I_C}{V_T} = \frac{1\ \mathrm{mA}}{26\ \mathrm{mV}} = \frac{1}{26}\ \mathrm{S} \approx 38.46\ \mathrm{mS}
$$

$$
\frac{1}{g_m} = 26\ \Omega
$$

㉡ $V_A=\infty$($r_o\to\infty$)이고 커패시터를 개방해 입력 $v_X=0$으로 두면 $Y$의 저항은 $R_Y=(1/g_m)\parallel R_L$이에요. 따라서 이미터 팔로워의 저주파 이득은

$$
A_v = \frac{v_Y}{v_X} = +g_m R_Y = \frac{g_m R_L}{1 + g_m R_L}
$$

㉠ $C_\mu$($X$–$0$)는 그대로 입력에 더해지고, $C_\pi$($X$–$Y$)에는 $v_X - v_Y = (1 - A_v)v_X$가 걸려요.

$$
C_{in} \approx C_\mu + (1 - A_v)C_\pi = C_\mu + \frac{C_\pi}{1 + g_m R_L}
$$

제약 조건 $C_{in} < 50\ \mathrm{fF}$에 $C_\mu = 10\ \mathrm{fF}$, $C_\pi = 100\ \mathrm{fF}$을 대입해 역산해요.

$$
10\ \mathrm{fF} + \frac{100\ \mathrm{fF}}{1 + g_m R_L} < 50\ \mathrm{fF}
$$

$$
\frac{100\ \mathrm{fF}}{1 + g_m R_L} < 40\ \mathrm{fF}
$$

$$
1 + g_m R_L > 2.5
$$

$$
R_L > \frac{1.5}{g_m} = 1.5 \times 26\ \Omega = 39\ \Omega
$$

경계값 $R_L = 39\ \Omega$을 재대입하면 $g_m R_L = 1.5$, $A_v = 0.6$, $C_{in} = 10 + 100/2.5 = 50\ \mathrm{fF}$이므로 $R_L > 39\ \Omega$일 때 $C_{in} < 50\ \mathrm{fF}$를 만족해요.

$$
R_{L,\min} = 39\ \Omega\quad (R_L > 39\ \Omega)
$$

큰 $\beta$($r_\pi$ 무시), $V_T=26\ \mathrm{mV}$, $V_A=\infty$ 및 저주파 밀러 근사 조건에서 성립해요.

**페이지 요약**

이미터 팔로워의 입력 커패시턴스를 줄이려면 $R_L$을 키워 이득 $A_v$를 1에 가깝게 높여야 해요.

*핵심 식*

$$
C_{in} \approx C_\mu + \frac{C_\pi}{1 + g_m R_L} < 50\ \mathrm{fF}
$$

$$
R_L > \frac{1.5}{g_m} = 39\ \Omega
$$

$\beta\gg1$, $V_T=26\ \mathrm{mV}$, $V_A=\infty$, 저주파 밀러 근사 조건에서 성립해요.

---

원 문제·정리노트·PDF는 보존해요.
