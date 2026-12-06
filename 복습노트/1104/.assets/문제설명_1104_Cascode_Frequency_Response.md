# 전자회로2 복습 1104 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 공통 소스 뒤에 붙은 소스 팔로워의 출력 임피던스](#p1)
  - [P2. 베이스–컬렉터 커패시턴스가 있는 이미터 팔로워](#p2)
  - [P3. 중간 노드에 기생 저항이 생긴 MOS 캐스코드](#p3)
  - [P4. 입력과 출력 극 사양을 맞추는 MOS 캐스코드 설계](#p4)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 공통 소스 뒤에 붙은 소스 팔로워의 출력 임피던스

E11.24 · 예제 11.24 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1104_Cascode_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $M_1$과 $M_2$: $\lambda \neq 0$
- $M_3$: $\lambda = 0$
- $C_{GS3}$를 제외한 모든 커패시턴스 무시
- 소자 값은 주어지지 않음 (답은 기호로)

#### 구할 것

- 증폭기의 출력 임피던스

![그림 E11.24](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1104_Cascode_Frequency_Response/987fa03d89679685-fig11-49-a.png)

<details><summary>원문 보기</summary>

그림 11.49는 CS 회로와 소스 폴로어로 구성된 이단 증폭기를 나타낸다. $M_1$과 $M_2$에 대하여 $\lambda \neq 0$이고, 그러나 $M_3$의 $\lambda = 0$이라 가정하고, $C_{GS3}$를 제외한 모든 커패시턴스를 무시하면서, 증폭기의 출력 임피던스를 계산하라.

</details>

![입력 영점에서 전단 등가저항 R G가 접지와 M3 게이트 노드 G3(V G)를 잇고, 원 회로 NMOS M3(드레인 V DD 교류 접지 0)의 게이트와 소스 사이에 내부 기생 커패시터 C GS3를 직접 덧붙인 출력 임피던스 시험 회로. 오른쪽 끝 소스 단자 Y(V X)(+)로 시험전류 I X가 왼쪽 방향으로 들어온다.](figures_문제설명_1104_Cascode_Frequency_Response/p1-fig-p1-1.svg)

*입력을 0으로 두고 이상적 바이어스 전류원을 개방한 소스 팔로워 원 회로($M_3$)에 $C_{GS3}$를 직접 덧붙인 출력 시험 회로예요.*

입력을 영점($V_{in}=0$)으로 두고 바이어스($V_b$, $V_{DD}$)와 벌크를 교류 접지(0)로 보아요. $M_1$·$M_2$의 게이트–소스·소스–벌크와 $M_3$의 드레인–벌크는 양단이 교류 접지라 단락되어 빠지고, 문제 조건에 따라 $G_3$–$Y$ 사이의 $C_{GS3}$만 유지해요.

| 기생 용량 | M₁ | M₂ | M₃ |
|---|---|---|---|
| C<sub>GS</sub> | 0–0 | 0–0 | G₃–Y |
| C<sub>GD</sub> | 0–G₃ (무시) | 0–G₃ (무시) | G₃–0 (무시) |
| C<sub>DB</sub> | G₃–0 (무시) | G₃–0 (무시) | 0–0 |
| C<sub>SB</sub> | 0–0 | 0–0 | Y–0 (무시) |

㉠ 입력을 0으로 두면 $M_1,M_2$의 제어 전류가 사라져 게이트 $G_3$에는 두 출력저항만 병렬로 남아요.

$$
R_G=r_{O1}\parallel r_{O2}
$$

유지하는 커패시터가 $C_{GS3}$ 하나뿐이고 $M_3$의 $\lambda=0$인(몸체 효과 무시, 바이어스 전류원 개방) 1차 회로예요. $C_{GS3}$를 개방($s\to0$)하면 $V_G=0$이고, 단락($s\to\infty$)하면 $V_{GS3}=0$이 되어 제어 전류가 사라져요.

$$
Z_{out}(0)=\frac{1}{g_{m3}}
$$

$$
Z_{out}(\infty)=R_G
$$

출력을 접지로 단락($V_X=0$)하면 $C_{GS3}$ 양단에서 본 저항은 $R_G$이므로 영점 시정수는

$$
\tau_z=R_GC_{GS3}
$$

1차 임피던스 비율식으로 극점 시정수를 구해요.

$$
\tau_p=\tau_z\cdot\frac{Z_{out}(0)}{Z_{out}(\infty)}=\frac{C_{GS3}}{g_{m3}}
$$

검산: 커패시터를 뺀 출력 총 컨덕턴스 $A=g_{m3}$와 $B=A\cdot Z_{out}(0)=1$로 $(R_GC_{GS3}s+B)/(C_{GS3}s+A)$를 세워도 같아요.

$$
\begin{aligned} Z_{out}(s) &= Z_{out}(0)\frac{1+s\tau_z}{1+s\tau_p} \\ &= \frac{1}{g_{m3}}\frac{1+sR_GC_{GS3}}{1+sC_{GS3}/g_{m3}} \\ &= \frac{(r_{O1}\parallel r_{O2})C_{GS3}s+1}{C_{GS3}s+g_{m3}} \end{aligned}
$$

저주파에서는 $1/g_{m3}$, 고주파에서는 $r_{O1}\parallel r_{O2}$로 수렴하며, 보통 $r_{O1}\parallel r_{O2}>1/g_{m3}$이므로 주파수가 오르면 크기가 커져 유도성으로 보여요.

**페이지 요약**

커패시터가 하나인 1차 회로이므로 저주파·고주파 극한과 영점 시정수로 출력 임피던스를 조립해요.

$$
Z_{out}(s)=\frac{(r_{O1}\parallel r_{O2})C_{GS3}s+1}{C_{GS3}s+g_{m3}}
$$

보통 $r_{O1}\parallel r_{O2}>1/g_{m3}$여서 고주파에서 임피던스가 커지며 유도성으로 보여요.

---

<a id="p2"></a>

### P2. 베이스–컬렉터 커패시턴스가 있는 이미터 팔로워

P11.48 · 장말문제 11.48 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1104_Cascode_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $C_\mu$를 포함해서 계산
- $V_A = \infty$로 가정

#### 구할 것

- 이미터 폴로어의 출력 임피던스 $Z_{out}$
- 주파수에 따른 $|Z_{out}|$의 개형 스케치

![그림 P11.48](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1104_Cascode_Frequency_Response/3a88ef570d579101-fig11-90.png)

<details><summary>원문 보기</summary>

Determine the output impedance of the emitter follower depicted in Fig. 11.90, including $C_\mu$. Sketch $|Z_{out}|$ as a function of frequency. Assume $V_A = \infty$.

</details>

![입력 영점에서 R B가 접지와 Q1 베이스 노드 X(v b)를 잇고, 컬렉터가 V CC(교류 접지 0)에 연결된 원 회로 NPN Q1 이미터 팔로워. 내부 기생 커패시터 C 뮤는 베이스와 컬렉터(교류 접지) 사이, C 파이는 베이스와 이미터 사이에 직접 연결된다. 오른쪽 끝 이미터 단자 Y(v t)(+)로 시험전류 i t가 왼쪽 방향으로 들어온다.](figures_문제설명_1104_Cascode_Frequency_Response/p2-fig-p2-1.svg)

*입력을 0으로 두고 이상적 바이어스 전류원을 개방한 이미터 팔로워 원 회로($Q_1$)에 $C_\mu, C_\pi$를 직접 덧붙인 출력 시험 회로예요.*

입력을 0으로 두고 컬렉터($V_{CC}$)와 기판을 교류 접지(0)로 보아요. $C_\pi$는 베이스–이미터($X$–$Y$), $C_\mu$는 베이스–교류 접지($X$–0)에 걸리고, $C_{CS}$는 컬렉터와 기판이 모두 교류 접지라 단락되어 빠져요.

| 기생 용량 | Q₁ |
|---|---|
| C<sub>π</sub> | X–Y |
| C<sub>μ</sub> | X–0 |
| C<sub>CS</sub> | 0–0 |

독립 커패시터가 2개이고 고주파($s\to\infty$)에서는 $C_\pi$와 $C_\mu$가 출력 $Y$를 접지로 단락해 $Z_{out}(\infty)=0$이 돼요. 따라서 1차 극한 공식 대신 저주파 출력저항 공식에 가지 임피던스를 치환해요.

㉠ $V_A=\infty$이고 커패시터가 없을 때(저주파) 베이스 쪽 저항 $R_B$는 이미터에서 $1/(\beta+1)$배로 작게 보여요. $\frac{1}{g_m}=\frac{r_\pi}{\beta}$, $\beta=g_mr_\pi$로 정리해요.

$$
R_{out}\approx\frac{1}{g_m}+\frac{R_B}{\beta+1}
$$

$$
R_{out}=\frac{r_\pi+R_B}{\beta+1}=\frac{r_\pi+R_B}{1+g_mr_\pi}
$$

두 가지 임피던스는 특정 노드에서 본 전체 임피던스가 아니라 두 노드 사이에 병렬로 걸린 소자만 묶은 값이에요. $Z_B$는 트랜지스터 쪽을 빼고 **베이스(X)–교류 접지(0) 사이**에 걸린 $R_B$와 $C_\mu$의 병렬 가지예요.

$$
Z_B=R_B\parallel\frac{1}{sC_\mu}=\frac{R_B}{1+sR_BC_\mu}
$$

$Z_\pi$는 **베이스(X)–이미터(Y) 사이**에 걸린 $r_\pi$와 $C_\pi$의 병렬 가지예요.

$$
Z_\pi=r_\pi\parallel\frac{1}{sC_\pi}=\frac{r_\pi}{1+sr_\pi C_\pi}
$$

㉡ 저주파 출력저항 공식에서 $R_B\to Z_B$, $r_\pi\to Z_\pi$로 치환해요. 이때 분모의 $\beta=g_mr_\pi$도 상수로 두지 않고 $g_mZ_\pi$로 함께 바꿔요.

$$
\begin{aligned} Z_{out}(s) &= \frac{Z_\pi+Z_B}{1+g_mZ_\pi} \\ &= \frac{\dfrac{r_\pi}{1+sr_\pi C_\pi}+\dfrac{R_B}{1+sR_BC_\mu}}{1+g_m\dfrac{r_\pi}{1+sr_\pi C_\pi}} \end{aligned}
$$

분자·분모에 $(1+sR_BC_\mu)(1+sr_\pi C_\pi)$를 곱해 통분하고 $\beta=g_mr_\pi$를 대입하면 2차 유리함수 꼴이 돼요.

$$
Z_{out}(s)=\frac{r_\pi+R_B+sr_\pi R_B(C_\pi+C_\mu)}{(1+sR_BC_\mu)(\beta+1+sr_\pi C_\pi)}
$$

극한 검산: $s\to0$이면 $Z_{out}(0)=\frac{r_\pi+R_B}{\beta+1}$이고, $s\to\infty$이면 $Z_{out}(s)\to\frac{C_\pi+C_\mu}{sC_\pi C_\mu}=\frac{1}{sC_s}$($C_s=\frac{C_\pi C_\mu}{C_\pi+C_\mu}$, 두 커패시터의 직렬 합)로 수렴해요.

분자와 분모의 1차 인자에서 영점과 두 극점의 각주파수 크기를 읽어요.

$$
\omega_z=\frac{1}{(R_B\parallel r_\pi)(C_\pi+C_\mu)}
$$

$$
\omega_B=\frac{1}{R_BC_\mu}
$$

$$
\omega_\pi=\frac{\beta+1}{r_\pi C_\pi}
$$

$$
Z_{out}(s)=\frac{r_\pi+R_B+sr_\pi R_B(C_\pi+C_\mu)}{(1+sR_BC_\mu)(\beta+1+sr_\pi C_\pi)}
$$

![영점이 두 극점보다 낮을 때 보드 크기 선도는 저주파 평탄, 영점 이후 상승, 첫 극점 이후 평탄, 둘째 극점 이후 하강합니다.](figures_문제설명_1104_Cascode_Frequency_Response/p2-svg2-fig-p2-2.svg)

*보통($1/g_m<R_B<r_\pi,\;C_\mu\ll C_\pi$)처럼 $\omega_z$가 두 극점 $\omega_B,\omega_\pi$보다 낮을 때 $(r_\pi+R_B)/(\beta+1)$ 평탄 $\to\omega_z$부터 $+20\;\mathrm{dB/dec}$ 상승 $\to$ 두 극점 사이 평탄 $\to$ 둘째 극점 이후 $1/(\omega C_s)$로 $-20\;\mathrm{dB/dec}$ 감소해요. 첫 극점이 영점보다 낮고 영점이 둘째 극점보다 낮으면 기울기는 $0,-20,0,-20\;\mathrm{dB/dec}$예요.*

**페이지 요약**

저주파 출력저항 공식에 베이스–접지($Z_B$)와 베이스–이미터($Z_\pi$) 가지 임피던스를 치환해 두 극점을 구해요.

$$
Z_{out}(s)=\frac{r_\pi+R_B+sr_\pi R_B(C_\pi+C_\mu)}{(1+sR_BC_\mu)(\beta+1+sr_\pi C_\pi)}
$$

영점이 가장 낮으면 평탄 $\to$ 상승 $\to$ 두 극점 사이 평탄 $\to$ $1/(\omega C_s)$ 감소로 꺾여요.

---

<a id="p3"></a>

### P3. 중간 노드에 기생 저항이 생긴 MOS 캐스코드

P11.50 · 장말문제 11.50 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1104_Cascode_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\lambda = 0$으로 가정
- 밀러 이론을 이용

#### 구할 것

- 회로의 극점

![그림 P11.50](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1104_Cascode_Frequency_Response/fc4f843f03f7f36c-fig11-92.png)

<details><summary>원문 보기</summary>

Due to manufacturing error, a parasitic resistor $R_p$ has appeared in the cascode stage of Fig. 11.92. Assuming $\lambda = 0$ and using Miller's theorem, determine the poles of the circuit.

</details>

![① 변환 전: NMOS 캐스코드 M1, M2 원 회로(V DD 교류 접지 0, M2 게이트 V b 교류 접지 0, 부하 R D, 중간 노드 Y에 기생 저항 R p) 위에 내부 기생 커패시터를 직접 덧그린 회로. 입력 X(v X)에 C GS1(접지), X와 Y(v Y) 사이에 브리지 C GD1, Y에 C Y0(접지), 출력 v out에 C GD2와 C DB2(접지)가 연결된다.](figures_문제설명_1104_Cascode_Frequency_Response/p3-fig-p3-miller-before.svg)

*① 변환 전: 브리지 $C_{GD1}$을 유지한 캐스코드 원 회로예요($C_{Y0}=C_{DB1}+C_{GS2}+C_{SB2}$, 원 그림 Fig. 11.92 표기는 $R_P$).*

![② 변환 후: 같은 NMOS 캐스코드 원 회로에서 브리지 C GD1을 제거하고 입력 X에 밀러 커패시터 C in,M(접지), 중간 노드 Y에 C Y,M(접지)를 분리한 회로.](figures_문제설명_1104_Cascode_Frequency_Response/p3-svg2-fig-p3-miller-after.svg)

*② 변환 후: 브리지 $C_{GD1}$을 $C_{in,M}=(1-A_{XY})C_{GD1}$과 $C_{Y,M}=(1-1/A_{XY})C_{GD1}$로 분리한 회로예요.*

$V_{DD}$, $V_b$와 두 벌크는 교류 접지(0)예요. $M_1$의 소스와 벌크가 모두 접지이므로 $C_{SB1}$은 단락되어 빠지고, $X$–$Y$ 사이의 $C_{GD1}$만 두 신호 노드를 이어 밀러 정리를 적용해요.

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| C<sub>GS</sub> | X–0 | 0–Y |
| C<sub>GD</sub> | X–Y | 0–출력 |
| C<sub>DB</sub> | Y–0 | 출력–0 |
| C<sub>SB</sub> | 0–0 | Y–0 |

㉠ $\lambda=0$이고 몸체 효과를 무시하면 중간 노드 $Y$에서 $M_2$ 소스를 본 저항 $1/g_{m2}$와 기생 저항 $R_p$가 병렬로 걸려요.

$$
R_Y=R_p\parallel\frac{1}{g_{m2}}=\frac{R_p}{1+g_{m2}R_p}
$$

$M_1$이 이 부하 $R_Y$를 구동하는 공통 소스 단이므로 $X$에서 $Y$까지의 저주파 국소 이득은

$$
A_{XY}=\frac{v_Y}{v_X}=-g_{m1}R_Y
$$

기생 저항 $R_p$ 때문에 표준 캐스코드의 $-g_{m1}/g_{m2}$보다 이득 크기가 작아져요.

브리지 $C_{GD1}$을 국소 이득 $A_{XY}$로 분리해 $X$와 $Y$에 각각 접지 가지 $C_{in,M}=(1-A_{XY})C_{GD1}$과 $C_{Y,M}=(1-1/A_{XY})C_{GD1}$을 연결해요. $Y$에서는 $M_2$ 게이트($V_b$)와 벌크가 교류 접지라 $C_{DB1}, C_{GS2}, C_{SB2}$가 밀러 배수 없이 $Y$–접지($C_{Y0}$)로 남아요.

$$
\begin{aligned} C_X &\approx C_{GS1}+(1-A_{XY})C_{GD1} \\ &= C_{GS1}+(1+g_{m1}R_Y)C_{GD1} \end{aligned}
$$

$$
\begin{aligned} C_Y &\approx C_{DB1}+C_{GS2}+C_{SB2} \\ &\quad+\left(1+\frac{1}{g_{m1}R_Y}\right)C_{GD1} \end{aligned}
$$

㉡ $M_2$의 게이트($V_b$)와 벌크가 교류 접지이므로 출력 노드에는 $C_{GD2}$와 $C_{DB2}$가 병렬로 붙고, $\lambda=0$이라 출력 저항은 $R_D$예요.

$$
C_{out}=C_{GD2}+C_{DB2}
$$

입력 독립 전압원을 0으로 두면 각 노드의 저항은 $R_S$, $R_Y$, $R_D$이므로 세 극점 각주파수 크기는 다음과 같아요 (복소평면 극은 $s_{p,k}=-\omega_{p,k}$).

$$
\omega_{p,in}\approx\frac{1}{R_S\left[C_{GS1}+(1+g_{m1}R_Y)C_{GD1}\right]}
$$

$$
\begin{aligned} \omega_{p,Y} &\approx \frac{1}{R_YC_Y} \\ C_Y &= C_{DB1}+C_{GS2}+C_{SB2} \\ &\quad +\left(1+\frac{1}{g_{m1}R_Y}\right)C_{GD1} \end{aligned}
$$

$$
\omega_{p,out}=\frac{1}{R_D(C_{DB2}+C_{GD2})}
$$

$$
R_Y=\frac{R_p}{1+g_{m2}R_p}
$$

**페이지 요약**

기생 저항 $R_p$가 중간 노드의 저항 $R_Y=R_p\parallel(1/g_{m2})$와 밀러 이득 $-g_{m1}R_Y$를 함께 낮춰요.

입력·$Y$ 극점은 $R_Y$를 반영한 밀러 커패시턴스로 정해지고, $\lambda=0$에서 출력 극점 $\omega_{p,out}=1/[R_D(C_{DB2}+C_{GD2})]$는 $R_p$와 무관해요.

---

<a id="p4"></a>

### P4. 입력과 출력 극 사양을 맞추는 MOS 캐스코드 설계

P11.58 · 장말문제 11.58 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1104_Cascode_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 설계 대상: Fig 11.97의 MOS 캐스코드
- 입력 극점 $5\ \text{GHz}$, 출력 극점 $10\ \text{GHz}$
- $M_1$과 $M_2$는 동일, $I_D = 0.5\ \text{mA}$
- $C_{GS} = (2/3) W L C_{ox}$, $C_{ox} = 12\ \text{fF}/\mu\text{m}^2$, $\mu_n C_{ox} = 100\ \mu\text{A/V}^2$, $\lambda = 0$, $L = 0.18\ \mu\text{m}$
- $C_{GD} = C_0 W$, $C_0 = 0.2\ \text{fF}/\mu\text{m}$ (단위 폭당 게이트–드레인 커패시턴스)
- $C_{GD1}$에는 밀러 근사를 사용
- 각 트랜지스터의 과구동 전압 $200\ \text{mV}$

#### 구할 것

- 허용되는 $R_G$, $R_D$의 최댓값
- 전압 이득

![그림 P11.58](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1104_Cascode_Frequency_Response/e2e839b0311d0f9d-fig11-97.png)

<details><summary>원문 보기</summary>

We wish to design the MOS cascode of Fig. 11.97 for an input pole of $5\ \text{GHz}$ and an output pole of $10\ \text{GHz}$. Assume $M_1$ and $M_2$ are identical, $I_D = 0.5\ \text{mA}$, $C_{GS} = (2/3) W L C_{ox}$, $C_{ox} = 12\ \text{fF}/\mu\text{m}^2$, $\mu_n C_{ox} = 100\ \mu\text{A/V}^2$, $\lambda = 0$, $L = 0.18\ \mu\text{m}$ and $C_{GD} = C_0 W$, where $C_0 = 0.2\ \text{fF}/\mu\text{m}$ denotes the gate-drain capacitance per unit width. Determine the maximum allowable values of $R_G$, $R_D$, and the voltage gain. Use Miller's approximation for $C_{GD1}$. Assume an overdrive voltage of $200\ \text{mV}$ for each transistor.

</details>

![① 변환 전: NMOS 캐스코드 M1, M2 원 회로(V DD 교류 접지 0, M2 게이트 V b 교류 접지 0, 부하 R D) 위에 값이 주어진 기생 커패시터를 직접 덧그린 회로. 입력 X(v X)에 C GS1(접지), X와 Y(v Y) 사이에 브리지 C GD1, Y에 C GS2(접지), 출력 v out에 C GD2(접지)가 연결된다.](figures_문제설명_1104_Cascode_Frequency_Response/p4-fig-p4-miller-before.svg)

*① 변환 전: 브리지 $C_{GD1}$을 유지한 캐스코드 원 회로예요($C_{DB},C_{SB}$는 미제시로 생략).*

![② 변환 후: 같은 NMOS 캐스코드 원 회로에서 브리지 C GD1을 제거하고 입력 X에 밀러 커패시터 C in,M(접지), 중간 노드 Y에 C Y,M(접지)를 분리한 회로.](figures_문제설명_1104_Cascode_Frequency_Response/p4-svg2-fig-p4-miller-after.svg)

*② 변환 후: 브리지 $C_{GD1}$을 $C_{in,M}=2C_{GD1}$과 $C_{Y,M}=2C_{GD1}$로 분리한 회로예요.*

$V_{DD}$, $V_b$와 두 벌크는 교류 접지(0)예요. $M_1$의 소스와 벌크가 모두 접지여서 $C_{SB1}$은 단락되어 빠지고, 값이 주어지지 않은 $C_{DB},C_{SB}$는 0으로 두어 $C_{GS},C_{GD}$만 사용해요.

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| C<sub>GS</sub> | X–0 | 0–Y |
| C<sub>GD</sub> | X–Y | 0–출력 |
| C<sub>DB</sub> | Y–0 (미제시·무시) | 출력–0 (미제시·무시) |
| C<sub>SB</sub> | 0–0 | Y–0 (미제시·무시) |

MOS 공정·바이어스 값을 기본 단위($\mathrm{V, mA, k\Omega, mS}$)로 맞춰요. $\mu_n C_{ox}=100\,\mu\mathrm{A/V^2}=0.1\,\mathrm{mA/V^2}$, $V_{ov}=200\,\mathrm{mV}=0.2\,\mathrm{V}$예요.

$$
\frac{W}{L}=\frac{2I_D}{\mu_n C_{ox}V_{ov}^2}=\frac{2(0.5\,\mathrm{mA})}{(0.1\,\mathrm{mA/V^2})(0.2\,\mathrm{V})^2}=250
$$

$$
W=\left(\frac{W}{L}\right)L=250\times0.18\,\mu\mathrm{m}=45\,\mu\mathrm{m}
$$

$$
g_{m1}=g_{m2}=\frac{2I_D}{V_{ov}}=\frac{2(0.5\,\mathrm{mA})}{0.2\,\mathrm{V}}=5\,\mathrm{mS}
$$

$$
\begin{gathered} C_{GS1} = C_{GS2} = \frac{2}{3}WLC_{ox} \\ = \frac{2}{3}(45\,\mu\mathrm{m})(0.18\,\mu\mathrm{m})(12\,\mathrm{fF/\mu m^2}) \\ = 64.8\,\mathrm{fF} \end{gathered}
$$

$$
C_{GD1}=C_{GD2}=C_0W=(0.2\,\mathrm{fF/\mu m})(45\,\mu\mathrm{m})=9\,\mathrm{fF}
$$

㉠ $\lambda=0$이고 몸체 효과를 무시하면 노드 $Y$에서 $M_2$ 소스를 본 저항은 $R_Y=1/g_{m2}$이고, 두 소자가 같아 $X$–$Y$ 국소 이득은

$$
A_{XY}=\frac{v_Y}{v_X}=-\frac{g_{m1}}{g_{m2}}=-1
$$

브리지 $C_{GD1}$을 밀러 분리하면 입력 쪽 접지 등가 용량은 $C_{in,M}=(1-A_{XY})C_{GD1}=2C_{GD1}$이므로

$$
C_X\approx C_{GS1}+2C_{GD1}=64.8\,\mathrm{fF}+2(9\,\mathrm{fF})=82.8\,\mathrm{fF}
$$

입력 극점 사양 $f_{p,in}\approx\frac{1}{2\pi R_GC_X}\ge5\,\mathrm{GHz}$에서 허용 저항의 상한 $R_{G,\max}$를 역산해요.

$$
\begin{gathered} R_{G,\max} \approx \frac{1}{2\pi(5\,\mathrm{GHz})C_X} \\ = \frac{1}{2\pi(5\times10^9\,\mathrm{Hz})(82.8\times10^{-15}\,\mathrm{F})} \\ \approx 384.43\,\Omega \end{gathered}
$$

$$
R_G \le R_{G,\max} \approx 384.43\,\Omega
$$

㉡ $M_2$ 게이트($V_b$)가 교류 접지이므로 출력 노드에는 $C_{GD2}$만 접지로 붙고($\lambda=0$), 출력 극점 사양 $f_{p,out}=\frac{1}{2\pi R_DC_{GD2}}\ge10\,\mathrm{GHz}$에서 $R_{D,\max}$를 역산해요.

$$
\begin{gathered} R_{D,\max} = \frac{1}{2\pi(10\,\mathrm{GHz})C_{GD2}} \\ = \frac{1}{2\pi(10\times10^9\,\mathrm{Hz})(9\times10^{-15}\,\mathrm{F})} \\ = \frac{50}{9\pi}\,\mathrm{k}\Omega \approx 1.77\,\mathrm{k}\Omega \end{gathered}
$$

$$
R_D \le R_{D,\max} \approx 1.77\,\mathrm{k}\Omega
$$

저주파에서 게이트 전류가 0이라 $v_X/v_{in}=1$이고, $v_{out}/v_Y=+g_{m2}R_D$이므로 연쇄 곱으로 전체 이득을 구해요. 반올림 전의 $R_{D,\max}=\frac{50}{9\pi}\,\mathrm{k}\Omega$를 그대로 대입해요.

$$
\begin{aligned} A_v &= \frac{v_X}{v_{in}}\frac{v_Y}{v_X}\frac{v_{out}}{v_Y} \\ &= 1\cdot\left(-\frac{g_{m1}}{g_{m2}}\right)(g_{m2}R_D) \\ &= -g_{m1}R_D \end{aligned}
$$

$$
A_v\big|_{R_{D,\max}}=-(5\,\mathrm{mS})\left(\frac{50}{9\pi}\,\mathrm{k}\Omega\right)=-\frac{250}{9\pi}\approx-8.84\ [\mathrm{V/V}]
$$

검산: $R_G=R_{G,\max}$, $R_D=R_{D,\max}$에서 $f_{p,in}\approx5\,\mathrm{GHz}$, $f_{p,out}=10\,\mathrm{GHz}$를 만족하고, $R_G\le384.43\,\Omega$, $R_D\le1.77\,\mathrm{k}\Omega$이면 두 극점이 사양 이상으로 유지돼요.

$$
R_{G,\max}\approx384.43\,\Omega
$$

$$
R_{D,\max}=\frac{50}{9\pi}\,\mathrm{k}\Omega\approx1.77\,\mathrm{k}\Omega
$$

$$
A_v\big|_{R_{D,\max}}\approx-8.84\ [\mathrm{V/V}]\quad(|A_v|\approx8.84\ [\mathrm{V/V}])
$$

**페이지 요약**

입력은 밀러 용량 $C_{GS1}+2C_{GD1}$로 $R_{G,\max}$를, 출력은 $C_{GD2}$로 $R_{D,\max}$를 정해요.

$$
R_{G,\max}\approx384.43\,\Omega
$$

$$
R_{D,\max}\approx1.77\,\mathrm{k}\Omega
$$

$$
A_v\big|_{R_{D,\max}}\approx-8.84\ [\mathrm{V/V}]
$$

---

원 문제·정리노트·PDF는 보존해요.
