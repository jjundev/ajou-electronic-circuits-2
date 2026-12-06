# 전자회로2 복습 1028 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. MOSFET f_T의 정의와 ω_T 식 (2023-1 기말 6)](#p1)
  - [P2. CE 단의 밀러 극점과 대역폭을 제한하는 노드](#p2)
  - [P3. pnp 전류원 부하 CE 단의 입력·출력 극점 (2021-1 기말 2)](#p3)
  - [P4. 부하가 다른 세 CS 단의 밀러 입력·출력 극점](#p4)
  - [P5. 입력 극점 500 MHz·출력 극점 2 GHz CE 단 설계](#p5)
  - [P6. 게이트를 묶은 NMOS·PMOS 단의 전달 함수 (직접 해석)](#p6)
  - [P7. CS 단의 밀러 근사와 정확한 극점 비교](#p7)
  - [P8. 전류원 부하 CS 단의 주극점 근사](#p8)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. MOSFET f_T의 정의와 ω_T 식 (2023-1 기말 6)

2023-1_기말-Q6 · 기출 6 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1028_CS_Stage_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- MOSFET은 saturation 영역에서 동작
- $C_{GD}$는 무시
- 둘째 식에서는 $C_{GS} = (2/3)WLC_{ox}$
- 식을 구하는 과정이 없으면 점수를 주지 않음

#### 구할 것

- MOSFET의 transit frequency ($f_T$)의 정의를 설명
- 그 정의를 이용해 $\omega_T\ (= 2\pi f_T)$의 식을 구함
- $C_{GS} = (2/3)WLC_{ox}$일 때 $\omega_T\ (= 2\pi f_T)$의 식을 $\mu_n$, $L$ (channel length), $V_{GS} - V_{TH}$로 나타냄

<details><summary>원문 보기</summary>

MOSFET에서 transit frequency($f_T$)의 정의를 설명하고, 이를 이용하여 $\omega_T\ (= 2\pi f_T)$의 식을 구하시오. 그리고, $C_{GS} = (2/3)WLC_{ox}$일 때, $\omega_T\ (= 2\pi f_T)$의 식을 $\mu_n$, $L$ (channel length), $V_{GS} - V_{TH}$에 관한 식으로 구하시오. 단, MOSFET은 saturation 영역에서 동작하고, $C_{GD}$는 무시한다. (식을 구하는 과정이 없으면 점수 미부여)

</details>

![NMOS M1 원 회로에 내부 커패시터 C GS를 덧붙인 트랜싯 주파수 측정 회로. 왼쪽 전류원 i in이 게이트 노드 G로 들어가고 C GS가 접지로 연결된다. M1의 소스는 접지이고, 드레인 D는 오른쪽 끝에서 교류 접지로 단락되어 v out은 0이며 단락선에서 왼쪽 방향 i out이 드레인으로 들어온다.](figures_문제설명_1028_CS_Stage_Frequency_Response/p1-fig-p1-ft.svg)

*원 회로 NMOS에 $C_{GS}$를 덧붙이고 드레인을 교류 단락해 $|I_{out}/I_{in}|=1$을 비교해요.*

㉠ 드레인을 교류 접지($v_{out}=0$)로 단락하고 게이트에 소신호 전류 $I_{in}$을 넣을 때, 드레인 전류와의 전류 이득 $|I_{out}/I_{in}|$이 $1$이 되는 주파수가 트랜싯 주파수(transit frequency) $f_T$예요. $C_{GD}$를 무시하면 게이트 전류는 모두 $C_{GS}$로 흘러요.

$$
I_{in}=sC_{GS}V_{GS}
$$

$$
I_{out}=g_mV_{GS}
$$

$$
\left|\frac{I_{out}}{I_{in}}\right|_{\omega=\omega_T}=\frac{g_m}{\omega_T C_{GS}}=1
$$

$$
\omega_T=2\pi f_T=\frac{g_m}{C_{GS}}
$$

포화 영역 트랜스컨덕턴스 $g_m$과 주어진 게이트–소스 커패시턴스 $C_{GS}$를 대입하면 폭 $W$와 산화막 용량 $C_{ox}$가 약분돼요.

$$
g_m=\mu_n C_{ox}\frac{W}{L}(V_{GS}-V_{TH})
$$

$$
C_{GS}=\frac{2}{3}WLC_{ox}
$$

$$
\omega_T=\frac{\mu_n C_{ox}(W/L)(V_{GS}-V_{TH})}{(2/3)WLC_{ox}}
$$

$f_T$는 드레인을 교류 접지한 MOSFET의 소신호 전류 이득 $|I_{out}/I_{in}|$이 $1$이 되는 주파수예요.

$$
\omega_T=2\pi f_T=\frac{g_m}{C_{GS}}
$$

$$
\omega_T=\frac{3\mu_n(V_{GS}-V_{TH})}{2L^2}
$$

**페이지 요약**

트랜싯 주파수 $f_T$는 드레인을 교류 단락했을 때 소신호 전류 이득이 $1$이 되는 주파수예요.

$C_{GD}$를 무시하면 $\omega_T=g_m/C_{GS}$가 돼요.

포화 영역에서 $C_{GS}=(2/3)WLC_{ox}$를 대입하면 $\omega_T=\dfrac{3\mu_n(V_{GS}-V_{TH})}{2L^2}$를 얻어요.

---

<a id="p2"></a>

### P2. CE 단의 밀러 극점과 대역폭을 제한하는 노드

E11.15 · 예제 11.15 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1028_CS_Stage_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_S = 200\ \Omega$
- $I_C = 1\ \text{mA}$
- $\beta = 100$
- $C_\pi = 100\ \text{fF}$
- $C_\mu = 20\ \text{fF}$
- $C_{CS} = 30\ \text{fF}$
- (a)에서 $R_L = 2\ \text{k}\Omega$ ($R_L$은 그림의 $R_C$ 자리)

#### 구할 것

- (a) $R_L = 2\ \text{k}\Omega$일 경우, 입력과 출력 극점 계산. 어떤 노드가 (대역폭을 제한하는) 속도의 장애요인으로 나타나는가?
- (b) 출력 극점이 대역폭을 제한하도록 $R_L$을 선택하는 것이 가능한가?

![그림 E11.15](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1028_CS_Stage_Frequency_Response/f20451cb91abb6af-fig11-31-ce.png)

<details><summary>원문 보기</summary>

그림 11.31(a)의 CE 단에서 $R_S = 200\ \Omega$, $I_C = 1\ \text{mA}$, $\beta = 100$, $C_\pi = 100\ \text{fF}$, $C_\mu = 20\ \text{fF}$, $C_{CS} = 30\ \text{fF}$이다.

(a) 만약 $R_L = 2\ \text{k}\Omega$일 경우, 입력과 출력 극점을 계산하라. 어떤 노드가 (대역폭을 제한하는) 속도의 장애요인으로 나타나는가?

(b) 출력 극점이 대역폭을 제한하도록 $R_L$을 선택하는 것이 가능한가?

</details>

![① 변환 전: 원 회로 CE 단(v in, R S, NPN Q1, 부하 저항 R L, V CC 교류 접지 0)에 내부 커패시터 C 파이(베이스 X–접지), C 뮤(X–컬렉터 출력 Y 사이 브리지), C CS(Y–접지)를 직접 덧그린 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p2-fig-p2-miller-before.svg)

*원 회로 CE 단($R_L$은 그림의 $R_C$ 자리)에 내부 캡 $C_\pi, C_\mu, C_{CS}$를 덧그린 회로예요. (입력 $r_\pi$는 수식에서 $R_{Thev}=R_S\parallel r_\pi$로 합쳐요)*

![② 변환 후: 같은 CE 원 회로(v in, R S, NPN Q1, R L, V CC 교류 접지 0)에서 C 뮤를 제거하고 X에 C in,M, 출력 Y에 C out,M을 접지로 분리한 밀러 등가 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p2-svg2-fig-p2-miller-after.svg)

*브리지 $C_\mu$를 밀러 등가 $C_{in,M}, C_{out,M}$으로 분리한 회로예요. (입력 저항은 $R_{Thev}=R_S\parallel r_\pi$)*

#### (a) 입력·출력 극점과 대역폭 제한 노드

㉠ 원 회로의 $R_C$ 자리가 문제의 $R_L$이에요. $V_T=26\,\mathrm{mV}$를 쓰고 $V_A$가 주어지지 않아 $r_o\to\infty$로 둬요.

| 기생 용량 | $Q_1$ |
|---|---|
| $C_\pi$ | X–0 |
| $C_\mu$ | X–Y |
| $C_{CS}$ | Y–0 |

$$
g_m=\frac{I_C}{V_T}=\frac{1\,\mathrm{mA}}{26\,\mathrm{mV}}=\frac{1000}{26}\,\mathrm{mS}\approx38.46\,\mathrm{mS}
$$

$$
r_\pi=\frac{\beta}{g_m}=2.6\,\mathrm{k\Omega}
$$

$$
R_{Thev}=R_S\parallel r_\pi=\frac{1300}{7}\,\Omega\approx185.71\,\Omega
$$

$$
A_{XY}=-g_m R_L=-\frac{1000}{26}\,\mathrm{mS}\cdot2\,\mathrm{k\Omega}=-\frac{1000}{13}\approx-76.92\,[\mathrm{V/V}]
$$

브리지 $C_\mu$를 입력 $X$와 출력 $Y$의 접지 커패시턴스로 분리한 뒤 각 노드 시상수를 계산해요.

$$
C_{in,M}=(1-A_{XY})C_\mu=\left(1+\frac{1000}{13}\right)\cdot20\,\mathrm{fF}\approx1.56\,\mathrm{pF}
$$

$$
C_{out,M}=\left(1-\frac{1}{A_{XY}}\right)C_\mu=\left(1+\frac{13}{1000}\right)\cdot20\,\mathrm{fF}=20.26\,\mathrm{fF}
$$

$$
\tau_{in}=R_{Thev}(C_\pi+C_{in,M})=\frac{1300}{7}\,\Omega\cdot\left(100+\frac{20260}{13}\right)\,\mathrm{fF}=308\,\mathrm{ps}
$$

$$
\tau_{out}=R_L(C_{CS}+C_{out,M})=2\,\mathrm{k\Omega}\cdot(30+20.26)\,\mathrm{fF}=100.52\,\mathrm{ps}
$$

$$
|\omega_{p,in}|=2\pi f_{p,in}\approx\frac{1}{\tau_{in}}\approx2\pi\times516.74\,\mathrm{MHz}
$$

$$
|\omega_{p,out}|=2\pi f_{p,out}\approx\frac{1}{\tau_{out}}\approx2\pi\times1.58\,\mathrm{GHz}
$$

밀러 효과로 $C_\mu$가 약 $77.92$배로 커져 입력 극점이 훨씬 낮으므로, 입력 노드(베이스)가 대역폭을 제한하는 속도 장애요인이에요.

#### (b) 출력 극점으로 지배극 전환 가능 여부

출력 극점이 대역폭을 제한하려면 $|\omega_{p,out}|<|\omega_{p,in}|$, 즉 $\tau_{out}>\tau_{in}$을 만족해야 해요.

$$
R_L\left[C_{CS}+\left(1+\frac{1}{g_m R_L}\right)C_\mu\right]>R_{Thev}\left[C_\pi+(1+g_m R_L)C_\mu\right]
$$

$$
R_L(C_{CS}+C_\mu-g_m R_{Thev} C_\mu)>R_{Thev}(C_\pi+C_\mu)-\frac{C_\mu}{g_m}
$$

$$
C_{CS}+C_\mu-g_m R_{Thev} C_\mu=50\,\mathrm{fF}-\frac{1000}{7}\,\mathrm{fF}=-\frac{650}{7}\,\mathrm{fF}\approx-92.86\,\mathrm{fF}
$$

$$
R_{Thev}(C_\pi+C_\mu)-\frac{C_\mu}{g_m}=\frac{156000}{7}\,\mathrm{fs}-520\,\mathrm{fs}\approx21.77\,\mathrm{ps}
$$

부등식의 좌변은 음수($\approx(-92.86\,\mathrm{fF})R_L<0$)이고 우변은 양수($\approx21.77\,\mathrm{ps}>0$)이므로, 어떤 양의 $R_L$로도 출력 극점이 대역폭을 제한하게 만들 수 없어요.

**페이지 요약**

밀러 효과로 입력 용량이 $(1+g_m R_L)C_\mu$만큼 커져 CE 단의 대역폭은 보통 입력 노드가 제한해요.

(a) $|\omega_{p,in}|\approx2\pi\times516.74\,\mathrm{MHz}$, $|\omega_{p,out}|\approx2\pi\times1.58\,\mathrm{GHz}$로 입력 노드가 지배적이에요.

(b) $R_L$을 키워도 밀러 배수가 함께 늘어 $C_{CS}+C_\mu-g_m R_{Thev}C_\mu<0$이므로 출력 극점을 지배 극점으로 바꿀 수 없어요.

---

<a id="p3"></a>

### P3. pnp 전류원 부하 CE 단의 입력·출력 극점 (2021-1 기말 2)

2021-1_기말-Q2 · 기출 2 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1028_CS_Stage_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_S = 10\ \text{k}\Omega$
- $I_{D1} = 0.5\ \text{mA}$
- BJT 회로이므로 $I_{D1}$은 $Q_1$의 컬렉터 바이어스 전류로 보임
- $V_T = 25\ \text{mV}$, $\beta = 200$
- $V_{A,n} = V_{A,p} = 5\ \text{V}$
- 바이어스 전압 $V_b$와 $V_{CC}$ 값은 주어지지 않음

#### 구할 것

- 입력 노드의 극점 주파수와 출력 노드의 극점 주파수를 각각 $Q_1$, $Q_2$의 커패시턴스로 나타낸 식

![그림 2021-1_기말-Q2](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1028_CS_Stage_Frequency_Response/7f9c59bf6a0da2a9-fig-Q2.png)

<details><summary>원문 보기</summary>

다음 회로에 대해 주어진 조건을 이용하여, 입력과 출력 노드의 pole 주파수를 $Q_1$, $Q_2$의 capacitance들에 관한 식으로 각각 구하시오.

: $R_S = 10\ \text{K}\Omega$, $I_{D1} = 0.5\ \text{mA}$, $V_T = 25\ \text{mV}$, $\beta = 200$, $V_{A,n} = V_{A,p} = 5\ \text{V}$.

</details>

![① 변환 전: NPN Q1과 PNP 전류원 부하 Q2 원 회로에 Q1의 C 파이1(X–접지), C 뮤1(X–출력 Y 브리지)과 출력 측 접지 용량 C out(C CS1+C 뮤2+C CS2)을 직접 덧그린 회로. V b와 V CC는 교류 접지 0이다.](figures_문제설명_1028_CS_Stage_Frequency_Response/p3-fig-p3-miller-before.svg)

*PNP 전류원 부하 원 회로에 내부 캡 $C_{\pi1}, C_{\mu1}$과 출력 접지 용량 $C_{out}=C_{CS1}+C_{\mu2}+C_{CS2}$를 덧그린 회로예요.*

![② 변환 후: 같은 PNP 전류원 부하 CE 원 회로에서 브리지 C 뮤1을 제거하고 X에 C in,M, 출력 Y에 C out,M을 접지로 분리한 밀러 등가 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p3-svg2-fig-p3-miller-after.svg)

*브리지 $C_{\mu1}$을 제거하고 입력 $C_{in,M}$과 출력 $C_{out,M}$을 접지로 분리한 밀러 등가 회로예요.*

㉠ 원문의 $I_{D1}$은 BJT 회로이므로 $Q_1$의 컬렉터 바이어스 전류 $I_{C1}=0.5\,\mathrm{mA}$로 해석해요. 직렬 연결된 $Q_2$도 같은 컬렉터 전류 $|I_{C2}|=0.5\,\mathrm{mA}$가 흘러요.

| 기생 용량 | $Q_1$ | $Q_2$ |
|---|---|---|
| $C_\pi$ | X–0 | 0–0 |
| $C_\mu$ | X–Y | 0–Y |
| $C_{CS}$ | Y–0 | Y–0 |

부하 $Q_2$의 베이스($V_b$)와 이미터($V_{CC}$)가 모두 교류 접지이므로, 양단 전압 차가 $0$인 $C_{\pi2}$는 단락되어 빠져요.

$$
g_{m1}=\frac{I_{C1}}{V_T}=\frac{0.5\,\mathrm{mA}}{25\,\mathrm{mV}}=20\,\mathrm{mS}
$$

$$
r_{\pi1}=\frac{\beta}{g_{m1}}=\frac{200}{20\,\mathrm{mS}}=10\,\mathrm{k\Omega}
$$

$$
R_{Thev}=R_S\parallel r_{\pi1}=10\,\mathrm{k\Omega}\parallel10\,\mathrm{k\Omega}=5\,\mathrm{k\Omega}
$$

$$
r_{o1}=r_{o2}=\frac{V_{A,n}}{I_{C1}}=\frac{5\,\mathrm{V}}{0.5\,\mathrm{mA}}=10\,\mathrm{k\Omega}
$$

$$
R_{out}=r_{o1}\parallel r_{o2}=5\,\mathrm{k\Omega}
$$

$C_{\mu1}$ 양단($X$–$Y$)의 저주파 이득을 구해요. $C_{\mu2}$(베이스 $V_b$–컬렉터 $Y$)와 $C_{CS2}$(컬렉터 $Y$–기판)는 모두 출력 $Y$와 교류 접지 사이에 걸려 밀러 배수 없이 $C_{out}$에 그대로 더해져요.

$$
A_{XY}=-g_{m1}R_{out}=-20\,\mathrm{mS}\cdot5\,\mathrm{k\Omega}=-100\,[\mathrm{V/V}]
$$

$$
C_X=C_{\pi1}+(1-A_{XY})C_{\mu1}=C_{\pi1}+101C_{\mu1}
$$

$$
C_{out}=C_{CS1}+C_{\mu2}+C_{CS2}
$$

$$
C_Y=C_{out}+\left(1-\frac{1}{A_{XY}}\right)C_{\mu1}=C_{CS1}+C_{\mu2}+C_{CS2}+1.01C_{\mu1}
$$

$$
|\omega_{p,in}|=2\pi f_{p,in}\approx\frac{1}{R_{Thev}C_X}=\frac{1}{5\,\mathrm{k\Omega}\,(C_{\pi1}+101C_{\mu1})}
$$

$$
|\omega_{p,out}|=2\pi f_{p,out}\approx\frac{1}{R_{out}C_Y}=\frac{1}{5\,\mathrm{k\Omega}\,(1.01C_{\mu1}+C_{CS1}+C_{\mu2}+C_{CS2})}
$$

**페이지 요약**

신호 노드 $X$–$Y$를 잇는 $C_{\mu1}$에만 밀러 배수를 적용하고, 부하 $Q_2$의 접지 연결 용량은 그대로 출력에 더해요.

$Q_2$의 $C_{\pi2}$는 양단이 $V_b, V_{CC}$ 교류 접지라 단락되어 빠져요.

$|\omega_{p,in}|\approx1/[5\,\mathrm{k\Omega}(C_{\pi1}+101C_{\mu1})]$, $|\omega_{p,out}|\approx1/[5\,\mathrm{k\Omega}(1.01C_{\mu1}+C_{CS1}+C_{\mu2}+C_{CS2})]$예요.

---

<a id="p4"></a>

### P4. 부하가 다른 세 CS 단의 밀러 입력·출력 극점

P11.38 · 장말문제 11.38 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1028_CS_Stage_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\lambda > 0$으로 가정

#### 구할 것

- 밀러 이론을 이용해 세 단 각각의 입력 극점과 출력 극점 구하기

![그림 P11.38](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1028_CS_Stage_Frequency_Response/0f95bb8bdb4cce55-fig11-82.png)

<details><summary>원문 보기</summary>

Assuming $\lambda > 0$ and using Miller's theorem, determine the input and output poles of the stages depicted in Fig. 11.82.

</details>

![① 변환 전 (a): 다이오드 접속 PMOS 부하 CS 원 회로에 입력 소자 M1의 C GS1, 브리지 C GD1와 출력 접지 용량 C out,a(C DB1+C GS2+C DB2)를 직접 덧그린 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p4-fig-p4-a-before.svg)

*(a) 다이오드 접속 PMOS 부하 CS 원 회로에 $C_{GS1}$, 브리지 $C_{GD1}$, 출력 접지 용량 $C_{out,a}=C_{DB1}+C_{GS2}+C_{DB2}$를 덧그린 회로예요.*

![② 변환 후 (a): 같은 다이오드 접속 PMOS 부하 CS 원 회로에서 브리지 C GD1를 제거하고 입력 X에 C in,M, 출력 Y에 C out,M을 접지로 분리한 밀러 등가 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p4-svg2-fig-p4-a-after.svg)

*(a) 브리지 $C_{GD1}$를 제거하고 입력 $C_{in,M}$과 출력 $C_{out,M}$을 접지로 분리한 밀러 등가 회로예요.*

![① 변환 전 (b): 다이오드 접속 NMOS 부하 CS 원 회로에 입력 소자 M1의 C GS1, 브리지 C GD1와 출력 접지 용량 C out,b(C DB1+C GS2+C SB2)를 직접 덧그린 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p4-svg3-fig-p4-b-before.svg)

*(b) 다이오드 접속 NMOS 부하 CS 원 회로에 $C_{GS1}$, 브리지 $C_{GD1}$, 출력 접지 용량 $C_{out,b}=C_{DB1}+C_{GS2}+C_{SB2}$를 덧그린 회로예요.*

![② 변환 후 (b): 같은 다이오드 접속 NMOS 부하 CS 원 회로에서 브리지 C GD1를 제거하고 입력 X에 C in,M, 출력 Y에 C out,M을 접지로 분리한 밀러 등가 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p4-svg4-fig-p4-b-after.svg)

*(b) 브리지 $C_{GD1}$를 제거하고 입력 $C_{in,M}$과 출력 $C_{out,M}$을 접지로 분리한 밀러 등가 회로예요.*

![① 변환 전 (c): PMOS 입력·NMOS 전류원 부하 CS 원 회로에 입력 소자 M2의 C GS2, 브리지 C GD2와 출력 접지 용량 C out,c(C DB1+C GD1+C DB2)를 직접 덧그린 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p4-svg5-fig-p4-c-before.svg)

*(c) PMOS 입력·NMOS 전류원 부하 CS 원 회로에 $C_{GS2}$, 브리지 $C_{GD2}$, 출력 접지 용량 $C_{out,c}=C_{DB1}+C_{GD1}+C_{DB2}$를 덧그린 회로예요.*

![② 변환 후 (c): 같은 PMOS 입력·NMOS 전류원 부하 CS 원 회로에서 브리지 C GD2를 제거하고 입력 X에 C in,M, 출력 Y에 C out,M을 접지로 분리한 밀러 등가 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p4-svg6-fig-p4-c-after.svg)

*(c) 브리지 $C_{GD2}$를 제거하고 입력 $C_{in,M}$과 출력 $C_{out,M}$을 접지로 분리한 밀러 등가 회로예요.*

모든 소자의 벌크는 고정 교류 접지에 연결되고, 양 끝이 같은 교류 노드에 묶인 가지는 취소선으로 지워요.

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | X–0 | Y–0 |
| $C_{GD}$ | X–Y | Y–Y |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | 0–0 | 0–0 |

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | X–0 | 0–Y |
| $C_{GD}$ | X–Y | 0–0 |
| $C_{DB}$ | Y–0 | 0–0 |
| $C_{SB}$ | 0–0 | Y–0 |

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | 0–0 | X–0 |
| $C_{GD}$ | 0–Y | X–Y |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | 0–0 | 0–0 |

㉠ 입력은 $M_1$이고 $\lambda>0$이므로 두 $r_O$를 모두 유지해요. 다이오드 접속 $M_2$는 게이트·드레인이 출력 $Y$로 묶여 $C_{GD2}$가 단락되어 빠지고, $C_{SB1}, C_{SB2}$도 양단이 교류 접지라 빠져요.

$$
R_{L,a}=(1/g_{m2})\parallel r_{O1}\parallel r_{O2}
$$

$$
C_{out,a}=C_{DB1}+C_{GS2}+C_{DB2}
$$

$$
A_a=-g_{m1}R_{L,a}
$$

㉡ 입력은 $M_1$이고, $M_2$는 소스가 출력 $Y$이며 게이트·드레인이 모두 $V_{DD}$(교류 접지)라 $C_{GD2}, C_{DB2}$가 단락되어 빠져요. 몸체 효과를 생략하면 $M_2$의 소스 쪽 저항은 $1/g_{m2}$예요(몸체 효과 포함 시 $1/(g_{m2}+g_{mb2})$).

$$
R_{L,b}=(1/g_{m2})\parallel r_{O1}\parallel r_{O2}
$$

$$
C_{out,b}=C_{DB1}+C_{GS2}+C_{SB2}
$$

$$
A_b=-g_{m1}R_{L,b}
$$

㉢ 입력은 위쪽 PMOS $M_2$이고 아래쪽 NMOS $M_1$은 전류원 부하예요. $M_1$의 게이트($V_b$)와 소스가 모두 교류 접지라 $C_{GS1}, C_{SB1}$이 단락되어 빠지고, $M_2$의 $C_{SB2}$도 빠져요.

$$
R_{L,c}=r_{O1}\parallel r_{O2}
$$

$$
C_{out,c}=C_{DB1}+C_{GD1}+C_{DB2}
$$

$$
A_c=-g_{m2}R_{L,c}
$$

각 회로에서 $R_{L,a}=R_{L,b}=(1/g_{m2})\parallel r_{O1}\parallel r_{O2}$, $R_{L,c}=r_{O1}\parallel r_{O2}$를 써서 밀러 분리하면

$$
|\omega_{p,in,a}|\approx\frac{1}{R_S[C_{GS1}+(1+g_{m1}R_{L,a})C_{GD1}]}
$$

$$
|\omega_{p,out,a}|\approx\frac{1}{R_{L,a}[C_{out,a}+(1+1/(g_{m1}R_{L,a}))C_{GD1}]}
$$

$$
|\omega_{p,in,b}|\approx\frac{1}{R_S[C_{GS1}+(1+g_{m1}R_{L,b})C_{GD1}]}
$$

$$
|\omega_{p,out,b}|\approx\frac{1}{R_{L,b}[C_{out,b}+(1+1/(g_{m1}R_{L,b}))C_{GD1}]}
$$

$$
|\omega_{p,in,c}|\approx\frac{1}{R_S[C_{GS2}+(1+g_{m2}R_{L,c})C_{GD2}]}
$$

$$
|\omega_{p,out,c}|\approx\frac{1}{R_{L,c}[C_{out,c}+(1+1/(g_{m2}R_{L,c}))C_{GD2}]}
$$

여기서 $C_{out,a}=C_{DB1}+C_{GS2}+C_{DB2}$, $C_{out,b}=C_{DB1}+C_{GS2}+C_{SB2}$, $C_{out,c}=C_{DB1}+C_{GD1}+C_{DB2}$예요.

**페이지 요약**

각 회로에서 입력 트랜지스터의 $C_{GD}$만 밀러 분리하고, 부하 소자의 단락되지 않은 용량만 $C_{out}$에 더해요.

(a)는 $C_{GD2}$가, (b)는 $C_{GD2}, C_{DB2}$가, (c)는 $C_{GS1}$이 양단 동일 교류 노드로 빠져요.

부하 저항은 다이오드 부하(a, b)에서 $(1/g_{m2})\parallel r_{O1}\parallel r_{O2}$, 전류원 부하(c)에서 $r_{O1}\parallel r_{O2}$예요.

---

<a id="p5"></a>

### P5. 입력 극점 500 MHz·출력 극점 2 GHz CE 단 설계

P11.53 · 장말문제 11.53 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1028_CS_Stage_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 설계 대상: Fig 11.94의 CE 단
- 입력 극점 $500\ \text{MHz}$, 출력 극점 $2\ \text{GHz}$
- $I_C = 1\ \text{mA}$, $C_\pi = 20\ \text{fF}$, $C_\mu = 5\ \text{fF}$, $C_{CS} = 10\ \text{fF}$, $V_A = \infty$
- 밀러 이론을 이용
- 반복 계산이 필요할 수 있음
- $\beta$가 주어지지 않으므로 $r_\pi$는 무시함 ($r_\pi \to \infty$)

#### 구할 것

- (저주파) 전압 이득이 최대가 되도록 하는 $R_B$와 $R_C$ 값

![그림 P11.53](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1028_CS_Stage_Frequency_Response/80b95b38e7eeff8a-fig11-94.png)

<details><summary>원문 보기</summary>

We wish to design the CE stage of Fig. 11.94 for an input pole at $500\ \text{MHz}$ and an output pole at $2\ \text{GHz}$. Assuming $I_C = 1\ \text{mA}$, $C_\pi = 20\ \text{fF}$, $C_\mu = 5\ \text{fF}$, $C_{CS} = 10\ \text{fF}$, and $V_A = \infty$, and using Miller's theorem, determine the values of $R_B$ and $R_C$ such that the (low-frequency) voltage gain is maximized. You may need to use iteration.

</details>

![① 변환 전: 원 회로 CE 단(v in, R B, NPN Q1, 부하 저항 R C, V CC 교류 접지 0)에 내부 커패시터 C 파이(베이스 X–접지), C 뮤(X–컬렉터 출력 Y 사이 브리지), C CS(Y–접지)를 직접 덧그린 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p5-fig-p5-miller-before.svg)

*원 회로 CE 단에 내부 캡 $C_\pi, C_\mu, C_{CS}$를 덧그린 회로예요. ($\beta$ 미제시로 $r_\pi\to\infty$ 적용)*

![② 변환 후: 같은 CE 원 회로(v in, R B, NPN Q1, R C, V CC 교류 접지 0)에서 C 뮤를 제거하고 X에 C in,M, 출력 Y에 C out,M을 접지로 분리한 밀러 등가 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p5-svg2-fig-p5-miller-after.svg)

*브리지 $C_\mu$를 밀러 등가 $C_{in,M}, C_{out,M}$으로 분리한 회로예요. (유한 $r_\pi$ 시 입력 저항 $R_B\parallel r_\pi$)*

㉠ 원문에 $\beta$가 주어지지 않았으므로 $r_\pi\to\infty$를 적용하고, $V_A=\infty$($r_o\to\infty$)와 $V_T=26\,\mathrm{mV}$를 써요.

| 기생 용량 | $Q_1$ |
|---|---|
| $C_\pi$ | X–0 |
| $C_\mu$ | X–Y |
| $C_{CS}$ | Y–0 |

$$
g_m=\frac{I_C}{V_T}=\frac{1\,\mathrm{mA}}{26\,\mathrm{mV}}=\frac{1000}{26}\,\mathrm{mS}\approx38.46\,\mathrm{mS}
$$

$$
A_{XY}=-g_m R_C
$$

저주파 전압 이득 크기 $|A_v|=g_m R_C$는 $R_B$와 무관하고 $R_C$가 클수록 커져요. 따라서 출력 극점 조건 $f_{p,out}=2\,\mathrm{GHz}$에서 $R_C$가 먼저 정해지며, $R_C$에 대한 1차식이라 반복 계산 없이 바로 풀려요.

$$
\frac{1}{2\pi f_{p,out}}=R_C\left[C_{CS}+\left(1+\frac{1}{g_m R_C}\right)C_\mu\right]=R_C(C_{CS}+C_\mu)+\frac{C_\mu}{g_m}
$$

$$
R_C=\frac{1/(2\pi\cdot2\,\mathrm{GHz})-C_\mu/g_m}{C_{CS}+C_\mu}=\frac{\frac{1}{4\pi}\,\mathrm{ns}-0.13\,\mathrm{ps}}{15\,\mathrm{fF}}\approx5.30\,\mathrm{k\Omega}
$$

반올림 전 $R_C$ 값으로 저주파 이득과 밀러 입력 커패시턴스를 구한 뒤, 입력 극점 $f_{p,in}=500\,\mathrm{MHz}$에서 $R_B$를 역산해요.

$$
|A_v|=g_m R_C\approx203.71
$$

$$
C_X=C_\pi+(1+g_m R_C)C_\mu\approx1.04\,\mathrm{pF}
$$

$$
R_B=\frac{1}{2\pi f_{p,in} C_X}\approx305.02\,\Omega
$$

구한 값을 두 극점 식에 재대입하면 $f_{p,out}=2\,\mathrm{GHz}$, $f_{p,in}=500\,\mathrm{MHz}$를 모두 만족해요. (유한 $r_\pi>305.02\,\Omega$를 두는 경우엔 $R_B\parallel r_\pi\approx305.02\,\Omega$을 풀면 돼요.)

$$
R_B\approx305.02\,\Omega
$$

$$
R_C\approx5.30\,\mathrm{k\Omega}
$$

$$
|A_v|\approx203.71
$$

**페이지 요약**

출력 극점 식을 $R_C$의 1차식으로 풀어 $R_C$를 먼저 정한 뒤, 그 이득의 밀러 입력 용량으로 $R_B$를 역산해요.

$\beta$ 미제시로 $r_\pi\to\infty$를 적용하면 $R_C\approx5.30\,\mathrm{k\Omega}$, $R_B\approx305.02\,\Omega$, $|A_v|\approx203.71$이에요.

---

<a id="p6"></a>

### P6. 게이트를 묶은 NMOS·PMOS 단의 전달 함수 (직접 해석)

P11.44 · 장말문제 11.44 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1028_CS_Stage_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\lambda > 0$으로 가정

#### 구할 것

- 밀러 이론을 쓰지 않고 회로의 전달 함수 $V_{out}/V_{in}$ 계산

![그림 P11.44](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1028_CS_Stage_Frequency_Response/0f27fad2131eef3c-fig11-86.png)

<details><summary>원문 보기</summary>

Compute the transfer function of the circuit shown in Fig. 11.86 without using Miller's theorem. Assume $\lambda > 0$.

</details>

![게이트를 묶은 NMOS M1과 PMOS M2 상보 원 회로에 내부 커패시터를 직접 덧그린 회로. 입력 노드 X에 C GS1(접지)과 C GS2(V DD 교류 접지 0), X와 출력 Y 사이에 브리지 C GD1+C GD2, 출력 노드 Y에 C DB1(접지)과 C DB2(V DD 교류 접지 0)가 붙어 있다.](figures_문제설명_1028_CS_Stage_Frequency_Response/p6-fig-p6-model.svg)

*NMOS $M_1$·PMOS $M_2$ 상보 원 회로에 각 소자의 내부 커패시터를 직접 덧그린 고주파 회로예요.*

㉠ 두 게이트가 모두 입력 노드 $X$에, 두 드레인이 모두 출력 $Y$에 묶여 있고, $M_1$의 소스는 GND, $M_2$의 소스는 $V_{DD}$(교류 접지)예요. $M_1$의 소스와 벌크는 GND, $M_2$의 소스와 벌크는 $V_{DD}$에 연결되어 양단이 모두 교류 접지이므로 $C_{SB1}$과 $C_{SB2}$는 단락되어 빠져요.

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | X–0 | X–0 |
| $C_{GD}$ | X–Y | X–Y |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | 0–0 | 0–0 |

$v_X$가 오르면 $M_1$은 $g_{m1}v_X$를 더 끌어내리고 $M_2$는 $g_{m2}v_X$를 덜 밀어 올리므로, 출력에서 빠져나가는 전류 변화와 $\lambda>0$ 출력 저항 및 각 기생 용량이 병렬로 합쳐져요.

$$
g_m=g_{m1}+g_{m2}
$$

$$
R_L=r_{O1}\parallel r_{O2}
$$

$$
C_X=C_{GS1}+C_{GS2}
$$

$$
C_{XY}=C_{GD1}+C_{GD2}
$$

$$
C_Y=C_{DB1}+C_{DB2}
$$

브리지 커패시터 $C_{XY}$를 통해 $X$에서 $Y$로 흐르는 전류 $sC_{XY}(V_X-V_{out})$을 기준으로 두 노드 KCL을 세워요.

$$
\frac{V_{in}-V_X}{R_S}=sC_X V_X+sC_{XY}(V_X-V_{out})
$$

$$
sC_{XY}(V_X-V_{out})=g_m V_X+\left(\frac{1}{R_L}+sC_Y\right)V_{out}
$$

출력 노드 KCL에서 $V_X$를 $V_{out}$으로 정리한 뒤 입력 노드 KCL에 대입해 전달함수를 구해요.

$$
V_X=\frac{1/R_L+s(C_Y+C_{XY})}{sC_{XY}-g_m}\,V_{out}
$$

$$
\frac{V_{out}}{V_{in}}(s)=\frac{(sC_{XY}-g_m)R_L}{as^2+bs+1}
$$

$$
a=R_S R_L[C_X C_{XY}+C_Y C_{XY}+C_X C_Y]
$$

$$
b=(1+g_m R_L)C_{XY}R_S+R_S C_X+R_L(C_{XY}+C_Y)
$$

여기서 $g_m=g_{m1}+g_{m2}$, $R_L=r_{O1}\parallel r_{O2}$, $C_X=C_{GS1}+C_{GS2}$, $C_{XY}=C_{GD1}+C_{GD2}$, $C_Y=C_{DB1}+C_{DB2}$예요.

**페이지 요약**

$M_1$과 $M_2$의 소신호 파라미터를 병렬로 묶어 단일 통합 모델의 두 노드 KCL로 풀어요.

각 $C_{SB}$는 양단이 교류 접지라 단락되어 빠지고, $g_m=g_{m1}+g_{m2}$, $R_L=r_{O1}\parallel r_{O2}$가 돼요.

전달함수는 $\dfrac{(sC_{XY}-g_m)R_L}{as^2+bs+1}$로 우반면 영점 $\omega_z=g_m/C_{XY}$를 가져요.

---

<a id="p7"></a>

### P7. CS 단의 밀러 근사와 정확한 극점 비교

P11.39 · 장말문제 11.39 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1028_CS_Stage_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_S = 200\ \Omega$
- $R_D = 1\ \text{k}\Omega$
- $I_{D1} = 1\ \text{mA}$
- $C_{GS} = 50\ \text{fF}$
- $C_{GD} = 10\ \text{fF}$
- $C_{DB} = 15\ \text{fF}$
- $V_{GS} - V_{TH} = 200\ \text{mV}$
- $\lambda$ 값은 주어지지 않음. 본문 해석(각주 10)처럼 채널길이 변조를 무시하는 것으로 봄
- 식 (11.73)–(11.75): 통합 모델 $V_{Thev}$–$R_{Thev}$–노드 X, X–접지 $C_{in}$, X–Y 사이 $C_{XY}$, Y = $V_{out}$, Y–접지 $C_{out}$과 부하 $R_L$, 종속 전류원 $g_m V_X$에서 $\dfrac{V_{out}}{V_{Thev}}(s) = \dfrac{(C_{XY}s - g_m)R_L}{as^2 + bs + 1}$, $a = R_{Thev}R_L(C_{in}C_{XY} + C_{out}C_{XY} + C_{in}C_{out})$, $b = (1 + g_m R_L)C_{XY}R_{Thev} + R_{Thev}C_{in} + R_L(C_{XY} + C_{out})$
- CS 단 대응: $R_{Thev} = R_S$, $C_{in} = C_{GS}$, $C_{XY} = C_{GD}$, $C_{out} = C_{DB}$, $R_L = R_D$

#### 구할 것

- 회로의 극점 구하기

  - (a) 밀러 근사 이용
  - (b) 식 (11.73)의 전달 함수 이용
- 두 결과 비교

![그림 P11.39](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1028_CS_Stage_Frequency_Response/dac69228bb890e66-fig11-31.png)

<details><summary>원문 보기</summary>

In the CS stage of Fig. 11.31(a), $R_S = 200\ \Omega$, $R_D = 1\ \text{k}\Omega$, $I_{D1} = 1\ \text{mA}$, $C_{GS} = 50\ \text{fF}$, $C_{GD} = 10\ \text{fF}$, $C_{DB} = 15\ \text{fF}$, and $V_{GS} - V_{TH} = 200\ \text{mV}$. Determine the poles of the circuit using (a) Miller's approximation, and (b) the transfer function given by Eq. (11.73). Compare the results.

</details>

![① 변환 전: 원 회로 CS 단(v in, R S, NMOS M1, 부하 저항 R D, V DD 교류 접지 0)에 내부 커패시터 C GS(게이트 X–접지), C GD(X–드레인 출력 Y 사이 브리지), C DB(Y–접지)를 직접 덧그린 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p7-fig-p7-miller-before.svg)

*원 회로 CS 단에 브리지 $C_{GD}$ 결합을 그대로 둔 고주파 회로예요.*

![② 변환 후: 같은 CS 원 회로(v in, R S, NMOS M1, R D, V DD 교류 접지 0)에서 브리지 C GD를 제거하고 입력 X에 C in,M, 출력 Y에 C out,M을 접지로 분리한 밀러 등가 회로.](figures_문제설명_1028_CS_Stage_Frequency_Response/p7-svg2-fig-p7-miller-after.svg)

*브리지 $C_{GD}$를 $C_{in,M}, C_{out,M}$으로 분리해 입출력 극점을 비교하는 밀러 등가 회로예요.*

㉠ 그림 11.31(a)의 오른쪽 CS 단이에요. $\lambda$가 주어지지 않아 채널길이 변조를 무시($r_o\to\infty$, $R_L=R_D=1\,\mathrm{k\Omega}$)해요. $M_1$의 소스와 벌크가 모두 접지이므로 $C_{SB}$는 빠져요.

| 기생 용량 | $M_1$ |
|---|---|
| $C_{GS}$ | X–0 |
| $C_{GD}$ | X–Y |
| $C_{DB}$ | Y–0 |
| $C_{SB}$ | 0–0 |

$$
g_m=\frac{2I_{D1}}{V_{GS}-V_{TH}}=\frac{2\cdot1\,\mathrm{mA}}{200\,\mathrm{mV}}=10\,\mathrm{mS}
$$

$$
A_{XY}=-g_m R_D=-10\,\mathrm{mS}\cdot1\,\mathrm{k\Omega}=-10\,[\mathrm{V/V}]
$$

브리지 $C_{GD}$를 입력과 출력 접지 용량으로 나눈 뒤 각 노드의 시상수를 계산해요.

$$
C_{in,M}=(1-A_{XY})C_{GD}=11\cdot10\,\mathrm{fF}=110\,\mathrm{fF}
$$

$$
C_{out,M}=\left(1-\frac{1}{A_{XY}}\right)C_{GD}=1.1\cdot10\,\mathrm{fF}=11\,\mathrm{fF}
$$

$$
\tau_X=R_S(C_{GS}+C_{in,M})=200\,\Omega\cdot(50+110)\,\mathrm{fF}=32\,\mathrm{ps}
$$

$$
\tau_Y=R_D(C_{DB}+C_{out,M})=1\,\mathrm{k\Omega}\cdot(15+11)\,\mathrm{fF}=26\,\mathrm{ps}
$$

원래 $C_{GD}$ 결합을 유지한 통합 모델($R_{Thev}=R_S$, $C_{in}=C_{GS}$, $C_{XY}=C_{GD}$, $C_{out}=C_{DB}$, $R_L=R_D$)의 식 (11.73) 분모 $as^2+bs+1=0$에서 두 근을 구해요.

$$
a=R_S R_D(C_{GS}C_{GD}+C_{DB}C_{GD}+C_{GS}C_{DB})=2.8\times10^{-22}\,\mathrm{s}^2
$$

$$
b=(1+g_m R_D)C_{GD}R_S+R_S C_{GS}+R_D(C_{GD}+C_{DB})=57\,\mathrm{ps}
$$

$$
p_{1,2}=\frac{-b\pm\sqrt{b^2-4a}}{2a}
$$

(a) 밀러 근사

$$
|\omega_{p,in}|=|p_X|\approx\frac{1}{\tau_X}\approx3.13\times10^{10}\,\mathrm{rad/s}
$$

$$
|\omega_{p,out}|=|p_Y|\approx\frac{1}{\tau_Y}\approx3.85\times10^{10}\,\mathrm{rad/s}
$$

(b) 식 (11.73) 전달함수

$$
|\omega_{p1}|=|p_1|\approx1.94\times10^{10}\,\mathrm{rad/s}
$$

$$
|\omega_{p2}|=|p_2|\approx1.84\times10^{11}\,\mathrm{rad/s}
$$

비교: 두 극점이 가까워 밀러 근사가 두 노드의 상호작용을 놓치면서 낮은 극점 크기를 약 $1.61$배 크게, 높은 극점 크기를 약 $4.79$배 작게 추정해요.

**페이지 요약**

밀러 근사로 구한 두 극점이 비슷할수록 두 노드의 결합 때문에 실제 극점과의 오차가 커져요.

(a) $|\omega_{p,in}|\approx3.13\times10^{10}\,\mathrm{rad/s}$, $|\omega_{p,out}|\approx3.85\times10^{10}\,\mathrm{rad/s}$예요.

(b) 정확한 극점은 $|\omega_{p1}|\approx1.94\times10^{10}\,\mathrm{rad/s}$, $|\omega_{p2}|\approx1.84\times10^{11}\,\mathrm{rad/s}$로 밀러 근사가 저주파 극점을 과대평가해요.

---

<a id="p8"></a>

### P8. 전류원 부하 CS 단의 주극점 근사

E11.17 · 예제 11.17 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1028_CS_Stage_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 트랜지스터는 모두 포화 영역에서 동작
- $\lambda \neq 0$
- 소자 값은 주어지지 않음 (답은 기호로)

#### 구할 것

- 주극점 근사를 사용하여 회로의 극점들 계산

![그림 E11.17](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1028_CS_Stage_Frequency_Response/4d5a3b8f1c3d2da6-fig11-33-a.png)

<details><summary>원문 보기</summary>

주극점 근사를 사용하여, 그림 11.33(a)에 보인 회로의 극점들을 계산하라. 트랜지스터들은 모두 포화 영역에서 동작하며 $\lambda \neq 0$이라고 가정한다.

</details>

![PMOS M2 전류원 부하를 둔 NMOS M1 공통 소스 원 회로에 내부 커패시터를 직접 덧그린 회로. 입력 노드 X에 C GS1(접지), X와 출력 Y 사이에 브리지 C GD1, 출력 노드 Y에 C DB1(접지)과 M2의 C GD2+C DB2(V DD 교류 접지 0)가 붙어 있다. V b와 V DD는 교류 접지 0이다.](figures_문제설명_1028_CS_Stage_Frequency_Response/p8-fig-p8-model.svg)

*PMOS 전류원 부하 CS 원 회로에 $M_1, M_2$의 기생 커패시터를 직접 덧그린 회로예요. ($C_{GD2}$와 $C_{DB2}$는 모두 출력 $Y$–교류 접지 사이에 걸려요)*

㉠ $M_1$의 소스와 벌크가 모두 접지, $M_2$의 소스와 벌크가 모두 $V_{DD}$(교류 접지)이므로 $C_{SB1}$과 $C_{SB2}$는 빠져요. 또한 $M_2$의 게이트($V_b$)와 소스($V_{DD}$)가 모두 교류 접지이므로 양단 전압 차가 $0$인 $C_{GS2}$도 단락되어 빠져요.

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | X–0 | 0–0 |
| $C_{GD}$ | X–Y | 0–Y |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | 0–0 | 0–0 |

게이트와 소스가 교류 접지인 $M_2$는 제어 전류 변화가 없어 출력 저항 $r_{O2}$와 출력–교류 접지 용량 $C_{GD2}, C_{DB2}$로만 남아요. 두 출력 저항이 모두 출력 $Y$와 교류 접지 사이에 걸려요.

$$
R_L=r_{O1}\parallel r_{O2}
$$

$$
C_{in}=C_{GS1}
$$

$$
C_{XY}=C_{GD1}
$$

$$
C_{out}=C_{DB1}+C_{GD2}+C_{DB2}
$$

신호원 $R_{Thev}=R_S$와 결합 용량 $C_{XY}$를 유지한 통합 모델의 분모 $as^2+bs+1$에서 계수를 구해요.

$$
b=[1+g_{m1}(r_{O1}\parallel r_{O2})]C_{XY}R_S+R_S C_{in}+(r_{O1}\parallel r_{O2})(C_{XY}+C_{out})
$$

$$
a=R_S(r_{O1}\parallel r_{O2})(C_{in}C_{XY}+C_{out}C_{XY}+C_{in}C_{out})
$$

주극점 근사 조건($|\omega_{p2}|\gg|\omega_{p1}|$, 즉 $b^2\gg4a$)이 성립하면 $as^2+bs+1\approx(1+s/|\omega_{p1}|)(1+s/|\omega_{p2}|)$에서 두 극점의 크기를 바로 얻어요.

$$
|\omega_{p1}|\approx\frac{1}{b}
$$

$$
|\omega_{p2}|\approx\frac{b}{a}
$$

$C_{in}=C_{GS1}$, $C_{XY}=C_{GD1}$, $C_{out}=C_{DB1}+C_{GD2}+C_{DB2}$, $R_L=r_{O1}\parallel r_{O2}$로 두면

$$
|\omega_{p1}|\approx\frac{1}{b}
$$

$$
|\omega_{p2}|\approx\frac{b}{a}
$$

$$
b=[1+g_{m1}(r_{O1}\parallel r_{O2})]C_{GD1}R_S+R_S C_{GS1}+(r_{O1}\parallel r_{O2})(C_{GD1}+C_{out})
$$

$$
a=R_S(r_{O1}\parallel r_{O2})(C_{GS1}C_{GD1}+C_{out}C_{GD1}+C_{GS1}C_{out})
$$

여기서 $C_{out}=C_{DB1}+C_{GD2}+C_{DB2}$예요.

**페이지 요약**

전류원 부하 $M_2$는 $C_{GS2}$가 교류 접지로 단락되고, $r_{O2}$와 $C_{GD2}+C_{DB2}$로 출력 부하를 이뤄요.

$R_L=r_{O1}\parallel r_{O2}$, $C_{in}=C_{GS1}$, $C_{XY}=C_{GD1}$, $C_{out}=C_{DB1}+C_{GD2}+C_{DB2}$로 통합 모델에 대입해요.

주극점 근사($b^2\gg4a$)에서 $|\omega_{p1}|\approx1/b$, $|\omega_{p2}|\approx b/a$를 얻어요.

---

원 문제·정리노트·PDF는 보존해요.
