# 전자회로2 복습 1104 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 공통 소스 뒤에 붙은 소스 팔로워의 출력 임피던스](#p1)
  - [P2. 유한 출력저항을 포함한 소스 팔로워의 출력 임피던스](#p2)
  - [P3. 베이스–컬렉터 커패시턴스가 있는 이미터 팔로워](#p3)
  - [P4. 중간 노드에 기생 저항이 생긴 MOS 캐스코드](#p4)
  - [P5. 입력과 출력 극 사양을 맞추는 MOS 캐스코드 설계](#p5)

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

*입력을 0으로 둔 소스 팔로워 원 회로($M_3$)에 $C_{GS3}$를 직접 덧붙인 출력 시험 회로예요.*

| 기생 용량 | M₁ | M₂ | M₃ |
|---|---|---|---|
| C<sub>GS</sub> | 0–0 | 0–0 | G₃–Y |
| C<sub>GD</sub> | 0–G₃ | 0–G₃ | G₃–0 |
| C<sub>DB</sub> | G₃–0 | G₃–0 | 0–0 |
| C<sub>SB</sub> | 0–0 | 0–0 | Y–0 |

입력을 0으로 두고 커패시터를 열어요. 전단 공통 드레인 G₃는 $R_G=r_{o1}\parallel r_{o2}$를 거쳐 접지되고, 문제에서 유지하는 용량은 G₃–Y의 $C_{GS3}$ 하나예요. $R_Y=Z_{out}(0)=1/g_{m3}$예요. 주파수가 올라가면 게이트로 시험 전류가 흘러 $Z_{out}(s)$가 달라져요.

㉠ 입력을 0으로 두면 $M_1,M_2$의 제어 전류가 사라져 게이트에는 두 출력저항만 남아요.

$$
R_G=r_{o1}\parallel r_{o2}
$$

유지하는 커패시터가 $C_{GS3}$ 하나뿐인 1차 회로예요. $C_{GS3}$를 열면($s\to0$, $\lambda=0$) $V_G=0$이고, 단락하면($s\to\infty$) $V_{GS3}=0$이 되어 제어 전류가 사라져요.

$$
Z_{out}(0)=1/g_{m3}
$$

$$
Z_{out}(\infty)=R_G
$$

출력을 접지로 단락($V_X=0$)하면 $C_{GS3}$ 양단에서 본 저항은 $R_G$이므로 영점 시정수는

$$
\tau_z=R_GC_{GS3}
$$

1차 임피던스 비율식으로 극점 시정수를 바로 구해요.

$$
\tau_p=\tau_z\cdot\frac{Z_{out}(0)}{Z_{out}(\infty)}=\frac{C_{GS3}}{g_{m3}}
$$

$$
Z_{out}(s)=Z_{out}(0)\frac{1+s\tau_z}{1+s\tau_p}=\frac{1}{g_{m3}}\frac{1+sR_GC_{GS3}}{1+sC_{GS3}/g_{m3}}=\frac{1+sR_GC_{GS3}}{g_{m3}+sC_{GS3}}
$$

저주파에서는 $1/g_{m3}$, 고주파에서는 $R_G$로 수렴해요.

**페이지 요약**

커패시터가 하나인 1차 회로이므로 저주파·고주파 극한과 영점 시정수로 출력 임피던스를 바로 조립해요.

---

<a id="p2"></a>

### P2. 유한 출력저항을 포함한 소스 팔로워의 출력 임피던스

X11.24 · 연습문제 11.24 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1104_Cascode_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 예제 11.24의 회로: Fig 11.49(a) 이단 증폭기 (CS 단 $M_1$, $M_2$ + 소스 폴로어 $M_3$)
- 변경: $M_1$–$M_3$ 모두 $\lambda \neq 0$ (예제는 $M_3$의 $\lambda = 0$)
- 그 밖의 가정 ($C_{GS3}$를 제외한 모든 커패시턴스 무시)은 예제와 같다고 봄

#### 구할 것

- 예제 11.24의 회로에서 $Z_{out}$

![그림 X11.24](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1104_Cascode_Frequency_Response/987fa03d89679685-fig11-49-a.png)

<details><summary>원문 보기</summary>

$M_1 \sim M_3$에 대하여 $\lambda \neq 0$일 때, 위의 예제에서 $Z_{out}$을 결정하라.

</details>

![입력 영점에서 전단 등가저항 R G가 접지와 M3 게이트 G3(V G)를 잇고, 원 회로 NMOS M3(드레인 V DD 교류 접지 0)의 게이트–소스 사이에 C GS3, 소스–접지 사이에 유한 출력저항 r o3를 병렬로 덧붙인 시험 회로. 오른쪽 끝 출력 단자 Y(V X)(+)로 시험전류 I X가 왼쪽 방향으로 들어온다.](figures_문제설명_1104_Cascode_Frequency_Response/p2-fig-p2-1.svg)

*유한한 $r_{o3}$ 가지를 포함한 소스 팔로워 원 회로($M_3$)와 $C_{GS3}$ 시험 회로예요.*

| 기생 용량 | M₁ | M₂ | M₃ |
|---|---|---|---|
| C<sub>GS</sub> | 0–0 | 0–0 | G₃–Y |
| C<sub>GD</sub> | 0–G₃ | 0–G₃ | G₃–0 |
| C<sub>DB</sub> | G₃–0 | G₃–0 | 0–0 |
| C<sub>SB</sub> | 0–0 | 0–0 | Y–0 |

입력을 0으로 두고 커패시터를 열어요. 전단 공통 드레인 G₃는 $R_G=r_{o1}\parallel r_{o2}$를 거쳐 접지되고, 문제에서 유지하는 용량은 G₃–Y의 $C_{GS3}$ 하나예요. $R_Y=Z_{out}(0)=(1/g_{m3})\parallel r_{o3}$예요. 주파수가 올라가면 게이트로 시험 전류가 흘러 $Z_{out}(s)$가 달라져요.

㉠ 입력을 영점에 두면 게이트 종단은 $R_G=r_{o1}\parallel r_{o2}$이고, ㉡ $r_{o3}$가 소스에서 접지로 병렬 연결돼요. $C_{GS3}$를 개방($s\to0$)하거나 단락($s\to\infty$, $V_{GS3}=0$)하면

$$
Z_{out}(0)=r_{o3}\parallel\frac{1}{g_{m3}}=\frac{r_{o3}}{1+g_{m3}r_{o3}}
$$

$$
Z_{out}(\infty)=r_{o3}\parallel R_G=\frac{r_{o3}R_G}{r_{o3}+R_G}
$$

출력을 접지로 단락($V_X=0$)하면 $r_{o3}$ 양단이 묶여 사라지고 $C_{GS3}$가 보는 저항은 $R_G$ 그대로예요.

$$
\tau_z=R_GC_{GS3}
$$

$$
\tau_p=\tau_z\cdot\frac{Z_{out}(0)}{Z_{out}(\infty)}=\frac{r_{o3}+R_G}{1+g_{m3}r_{o3}}\,C_{GS3}
$$

$$
Z_{out}(s)=Z_{out}(0)\frac{1+s\tau_z}{1+s\tau_p}=\frac{r_{o3}(1+sR_GC_{GS3})}{1+g_{m3}r_{o3}+s(r_{o3}+R_G)C_{GS3}}=r_{o3}\parallel\frac{1+sR_GC_{GS3}}{g_{m3}+sC_{GS3}}
$$

저주파에서는 $r_{o3}\parallel(1/g_{m3})$, 고주파에서는 $r_{o3}\parallel R_G$로 수렴해요.

**페이지 요약**

유한 $r_{o3}$가 병렬로 붙어도 커패시터가 하나인 1차 회로여서 두 극한과 같은 영점 시정수로 바로 구해요.

---

<a id="p3"></a>

### P3. 베이스–컬렉터 커패시턴스가 있는 이미터 팔로워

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

![입력 영점에서 R B가 접지와 Q1 베이스 노드 X(v b)를 잇고, 컬렉터가 V CC(교류 접지 0)에 연결된 원 회로 NPN Q1 이미터 팔로워. 내부 기생 커패시터 C 뮤는 베이스와 컬렉터(교류 접지) 사이, C 파이는 베이스와 이미터 사이에 직접 연결된다. 오른쪽 끝 이미터 단자 Y(v t)(+)로 시험전류 i t가 왼쪽 방향으로 들어온다.](figures_문제설명_1104_Cascode_Frequency_Response/p3-fig-p3-1.svg)

*컬렉터를 교류 접지($V_{CC}$)로 둔 이미터 팔로워 원 회로($Q_1$)에 $C_\mu, C_\pi$를 직접 덧붙인 시험 회로예요.*

| 기생 용량 | Q₁ |
|---|---|
| C<sub>π</sub> | X–Y |
| C<sub>μ</sub> | X–0 |
| C<sub>CS</sub> | 0–0 |

입력을 0으로 두고 컬렉터($V_{CC}$)와 기판을 교류 접지(0)로 보면 $C_\pi$는 베이스–이미터(X–Y), $C_\mu$는 베이스–접지(X–0) 사이에 놓이고 $C_{CS}$는 양단이 접지라 소거돼요. 독립 커패시터가 2개이고 고주파에서 $C_\pi\to C_\mu\to 0$으로 출력이 접지에 단락되어 $Z_{out}(\infty)=0$이므로, 1차 극한 공식 대신 저주파 출력저항 공식에 가지 임피던스를 치환해 구해요.

㉠ 커패시터가 없을 때(저주파) 베이스 쪽 저항은 이미터에서 $1/(\beta+1)$배로 작게 보여요. 익숙한 근사 꼴에서 $1/g_m=r_\pi/\beta$, $\beta=g_m r_\pi$로 정확식을 정리해요.

$$
R_{out}\approx\frac{1}{g_m}+\frac{R_B}{\beta+1}
$$

$$
R_{out}=\frac{r_\pi+R_B}{\beta+1}=\frac{r_\pi+R_B}{1+g_m r_\pi}
$$

이제 커패시터를 고려해 두 **가지 임피던스**를 정의해요. 특정 노드에서 본 전체 임피던스가 아니라, 어느 두 노드 사이에 병렬로 걸린 소자들만 묶은 값이에요.

**$Z_B$**는 트랜지스터 쪽을 제외하고 **베이스(X)–교류 접지(0) 사이**에 병렬로 걸린 $R_B$와 $C_\mu$만 묶은 가지 임피던스예요.

$$
Z_B=R_B\parallel\frac{1}{sC_\mu}=\frac{R_B}{1+sR_BC_\mu}
$$

**$Z_\pi$**는 **베이스(X)–이미터(Y) 두 단자 사이**에 병렬로 걸린 $r_\pi$와 $C_\pi$만 묶은 가지 임피던스예요.

$$
Z_\pi=r_\pi\parallel\frac{1}{sC_\pi}=\frac{r_\pi}{1+sr_\pi C_\pi}
$$

㉡ 저주파 출력저항 공식에서 $R_B\to Z_B$, $r_\pi\to Z_\pi$로 치환해요. 이때 분모의 $\beta=g_m r_\pi$도 상수로 두지 않고 $g_m Z_\pi$로 함께 바뀌어요.

$$
Z_{out}(s)=\frac{Z_\pi+Z_B}{1+g_m Z_\pi}=\frac{\left(r_\pi\parallel\dfrac{1}{sC_\pi}\right)+\left(R_B\parallel\dfrac{1}{sC_\mu}\right)}{1+g_m\left(r_\pi\parallel\dfrac{1}{sC_\pi}\right)}
$$

분자·분모에 $(1+sR_BC_\mu)(1+sr_\pi C_\pi)$를 곱해 통분하고 $\beta=g_m r_\pi$로 정리하면 유리함수 꼴이 돼요.

영점과 두 극점의 각주파수 크기는

$$
\omega_z=\frac{1}{(R_B\parallel r_\pi)(C_\pi+C_\mu)}
$$

$$
\omega_B=1/(R_B C_\mu)
$$

$$
\omega_\pi=(\beta+1)/(r_\pi C_\pi)
$$

$$
Z_{out}(s)=\frac{r_\pi+R_B+s r_\pi R_B(C_\pi+C_\mu)}{(1+sR_B C_\mu)(\beta+1+s r_\pi C_\pi)}
$$

![영점이 두 극점보다 낮을 때 보드 크기 선도는 저주파 평탄, 영점 이후 상승, 첫 극점 이후 평탄, 둘째 극점 이후 하강합니다.](figures_문제설명_1104_Cascode_Frequency_Response/p3-svg2-fig-p3-2.svg)

*저주파 크기는 $(r_\pi+R_B)/(\beta+1)$이고 고주파에서는 $0$으로 떨어져요. 그림은 영점이 먼저인 경우예요. 첫 극점이 영점보다 낮으면 기울기는 차례로 $0,-20,0,-20\;\mathrm{dB/dec}$예요.*

**페이지 요약**

저주파 출력저항 공식에 베이스–접지($Z_B$)와 베이스–이미터($Z_\pi$) 가지 임피던스를 치환해 두 극점을 구해요.

---

<a id="p4"></a>

### P4. 중간 노드에 기생 저항이 생긴 MOS 캐스코드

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

![NMOS 캐스코드 M1, M2 원 회로(V DD 교류 접지 0, M2 게이트 V b 교류 접지 0, 부하 R D, 중간 노드 Y에 기생 저항 R P) 위에 내부 기생 커패시터를 직접 덧그린 밀러 분리 전 회로. 입력 X(v X)에 C GS1(접지), X와 Y(v Y) 사이에 브리지 C GD1, Y에 C Y0(접지), 출력에 C GD2와 C DB2(접지)가 연결된다.](figures_문제설명_1104_Cascode_Frequency_Response/p4-fig-p4-1.svg)

*밀러 분리 전의 캐스코드 원 회로와 내부 기생 캡이에요. ($C_{Y0}=C_{DB1}+C_{GS2}+C_{SB2}$)*

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| C<sub>GS</sub> | X–0 | 0–Y |
| C<sub>GD</sub> | X–Y | 0–출력 |
| C<sub>DB</sub> | Y–0 | 출력–0 |
| C<sub>SB</sub> | 0–0 | Y–0 |

0은 교류 접지예요. 중간 노드의 기생 저항을 포함하면 $R_Y=R_P\parallel(1/g_{m2})$예요. 이 저항이 X–Y의 $C_{GD1}$에 쓸 국소 이득 $-g_{m1}R_Y$를 정해요.

㉠ $\lambda=0$이고 몸체 효과를 생략하면 Y에서 $M_2$의 소스를 본 저항에 $R_P$가 병렬로 걸려요. $M_1$은 이 부하를 구동하는 공통 소스 단이에요.

$$
R_Y=R_P\parallel(1/g_{m2})
$$

$$
A_{XY}=v_Y/v_X=-g_{m1}R_Y
$$

![왼쪽은 X와 Y 사이에 연결된 C_GD1입니다. 오른쪽은 X와 Y에 각각 접지로 연결된 밀러 커패시터입니다.](figures_문제설명_1104_Cascode_Frequency_Response/p4-svg2-fig-p4-2.svg)

*X–Y 사이의 $C_{GD1}$을 저주파 이득으로 양쪽 접지 가지에 나눠요.*

$$
C_X=C_{GS1}+(1-A_{XY})C_{GD1}
$$

$$
C_Y=C_{Y0}+(1-1/A_{XY})C_{GD1}
$$

㉡ $M_2$의 게이트·벌크는 교류 접지이므로 출력 두 용량이 병렬이에요. $r_{o2}$는 개방되어 출력 저항은 $R_D$예요.

$$
C_{out}=C_{DB2}+C_{GD2}
$$

![입력 X, 중간 Y, 출력에서 각각 노드 저항과 접지 기준 커패시턴스가 병렬로 연결된 세 개의 자연응답 회로](figures_문제설명_1104_Cascode_Frequency_Response/p4-svg3-fig-p4-3.svg)

*입력을 0으로 두었을 때 각 노드가 보는 저항과 용량*

$$
p_X\approx-1/(R_S C_X)
$$

$$
p_Y\approx-1/(R_Y C_Y)
$$

$$
p_{out}=-1/(R_D C_{out})
$$

**페이지 요약**

기생 저항이 중간 노드의 저항과 밀러 분배를 함께 바꿔요.

---

<a id="p5"></a>

### P5. 입력과 출력 극 사양을 맞추는 MOS 캐스코드 설계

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

![NMOS 캐스코드 M1, M2 원 회로(V DD 교류 접지 0, M2 게이트 V b 교류 접지 0, 부하 R D)에서 C GD1을 밀러 분리한 뒤 각 노드의 접지 기생 커패시터를 표시한 회로. 입력 X(v X)에 C GS1과 C in,M, 중간 노드 Y(v Y)에 C out,M과 C GS2, 출력에 C GD2가 접지로 연결된다.](figures_문제설명_1104_Cascode_Frequency_Response/p5-fig-p5-1.svg)

*밀러 분리 후 캐스코드 원 회로에서 입력 $X$, 중간 $Y$, 출력에 남는 기생 용량과 저항이에요.*

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| C<sub>GS</sub> | X–0 | 0–Y |
| C<sub>GD</sub> | X–Y | 0–출력 |
| C<sub>DB</sub> | Y–0 | 출력–0 |
| C<sub>SB</sub> | 0–0 | Y–0 |

0은 교류 접지예요. 이 설계에서는 값이 주어진 GS·GD 용량만 사용해요. $R_Y=1/g_{m2}$이고 두 소자가 같아서 $A_{XY}=-g_{m1}R_Y=-1$이에요.

㉠ 두 소자가 같고 $\lambda=0$이므로 Y의 공통 게이트 입력저항은 $1/g_{m2}$예요. 여기에 $M_1$이 전류를 흘려요.

$$
A_{XY}=-g_{m1}/g_{m2}=-1
$$

$$
W=\frac{2I_D L}{\mu_n C_{ox}V_{ov}^2}=45\,\mu\mathrm m
$$

$$
g_{m1}=g_{m2}=2I_D/V_{ov}=5\,\mathrm{mS}
$$

$$
C_{GS}=\tfrac23 WLC_{ox}=64.8\,\mathrm{fF}
$$

$$
C_{GD}=C_0W=9\,\mathrm{fF}
$$

![밀러 분리 전후](figures_문제설명_1104_Cascode_Frequency_Response/p5-svg2-fig-p5-2.svg)

*$A_{XY}=-1$이므로 $C_{GD1}$이 양쪽에서 각각 두 배로 보여요.*

$$
C_X\approx C_{GS1}+2C_{GD1}=82.8\,\mathrm{fF}
$$

㉡ 주어진 용량만 고려하면 출력에는 $C_{GD2}$가 접지로 이어져요. 각 극점 주파수가 목표값과 같을 때 허용 저항이 가장 커요. 저주파에서는 게이트 전류가 0이므로 $v_X=v_{in}$이에요.

$$
A_v=\frac{v_Y}{v_{in}}\frac{v_{out}}{v_Y}=\left(-\frac{g_{m1}}{g_{m2}}\right)g_{m2}R_D=-g_{m1}R_D
$$

$$
R_{G,\max}\approx\frac{1}{2\pi(5\,\mathrm{GHz})C_X}\approx384.43\,\Omega
$$

$$
R_{D,\max}=\frac{1}{2\pi(10\,\mathrm{GHz})C_{GD2}}\approx1.77\,\mathrm{k}\Omega
$$

$$
A_v\big|_{R_{D,\max}}\approx-8.84\,\mathrm{V/V}
$$

**페이지 요약**

입력은 밀러 용량을 포함하고, 출력은 위쪽 소자의 게이트–드레인 용량을 보아요.

---

원 문제·정리노트·PDF는 보존해요.
