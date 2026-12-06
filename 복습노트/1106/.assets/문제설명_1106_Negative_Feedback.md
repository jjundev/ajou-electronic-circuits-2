# 전자회로2 복습 1106 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. Q3가 Q1 전류의 75%를 공급하는 BJT 캐스코드의 세 노드 극점](#p1)
  - [P2. M3 전류원이 붙은 MOS 캐스코드의 X·Y 노드 극점](#p2)
  - [P3. 캐스코드 MOS 차동쌍의 반회로 세 노드 극점 어림](#p3)
  - [P4. 능동 가지 캐스코드 극점과 능동 부하 차동쌍 전달함수](#p4)
  - [P5. 연산증폭기·MOSFET 결합 네 회로의 루프 이득](#p5)
  - [P6. 같은 네 회로의 순방향 경로 차이를 반영한 폐루프 이득](#p6)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. Q3가 Q1 전류의 75%를 공급하는 BJT 캐스코드의 세 노드 극점

P11.49 · 장말문제 11.49 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1106_Negative_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 회로: Fig 11.91 — 바이폴라 캐스코드 ($Q_1$ 입력, $Q_2$ 캐스코드, 부하 $R_C$). $Q_3$는 $Q_1$ 컬렉터–$Q_2$ 이미터 노드에 연결된 일정 전류원으로 동작하며 $Q_1$ 바이어스 전류의 75%를 공급
- $V_A = \infty$로 가정
- 밀러 이론을 이용
- 참고 회로 (본문 Fig 11.50(a)): $Q_3$ 같은 보조 전류원이 없는 표준 바이폴라 캐스코드. $V_{in}$이 $R_S$를 거쳐 $Q_1$ 베이스로, $Q_1$ 컬렉터가 $Q_2$ 이미터, $Q_2$ 베이스는 $V_{b1}$, $Q_2$ 컬렉터가 출력이며 부하 $R_L$을 거쳐 $V_{CC}$. 이 구조에서 $A_{v,XY} = -g_{m1}/g_{m2} = -1$

#### 구할 것

- 회로의 극점
- 여기서 밀러 효과가 Fig 11.50(a)의 표준 캐스코드 구조보다 더 중요한지 덜 중요한지

![그림 P11.49](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1106_Negative_Feedback/ab0bd728edba620d-fig11-91.png)

<details><summary>원문 보기</summary>

In the cascode of Fig. 11.91, $Q_3$ serves as a constant current source, providing 75% of the bias current of $Q_1$. Assuming $V_A = \infty$ and using Miller's theorem, determine the poles of the circuit. Is Miller's effect more or less significant here than in the standard cascode topology of Fig. 11.50(a)?

</details>

![BJT 캐스코드 증폭기 Q1, Q2와 정전류원 Q3 원 회로에 기생 커패시터 C_pi1, C_mu1, C_Y0, C_out을 표시한 변환 전 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-1.svg)

*① 변환 전: $V_{CC}, V_{b1}, V_{b2}$를 교류 접지 $(0)$으로 둔 원 회로에 내부 기생 커패시터를 직접 그렸어요. 여기서 $C_{Y0}=C_{CS1}+C_{\pi 2}+C_{\mu 3}+C_{CS3}$이고 $C_{out}=C_{\mu 2}+C_{CS2}$예요.*

![브리지 커패시터 C_mu1을 제거하고 입력 측 C_in,M과 노드 Y 측 C_Y,M을 접지로 분리한 밀러 변환 후 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-2.svg)

*② 변환 후: $C_{\mu 1}$ 브리지를 떼어내고 입력 측에 $C_{in,M}=5C_{\mu 1}$, 노드 $Y$ 측에 $C_{Y,M}=1.25C_{\mu 1}$을 접지로 내려 세 노드가 독립 RC 단으로 분리됐어요.*

#### 단자별 기생 커패시턴스와 내부 이득으로 세 극점 구하기

소신호(교류) 해석에서 바이어스 전압 $V_{b1}$, $V_{b2}$와 전원 $V_{CC}$는 모두 교류 접지 $(0)$이에요. $Q_3$의 베이스($V_{b2}$)와 이미터($V_{CC}$)는 둘 다 교류 접지이므로 양단 전압이 $0\ \mathrm{V}$가 되어 $C_{\pi 3}$는 단락 소거돼요.

| 소자 | $C_\pi$ (B–E) | $C_\mu$ (B–C) | $C_{CS}$ (C–기판 $0$) |
|---|---|---|---|
| $Q_1$ | $X$–$0$ | $X$–$Y$ | $Y$–$0$ |
| $Q_2$ | $0$–$Y$ | $0$–$\mathrm{out}$ | $\mathrm{out}$–$0$ |
| $Q_3$ | $0$–$0$ (단락) | $0$–$Y$ | $Y$–$0$ |

㉠ 정전류원 $Q_3$가 $Q_1$ 컬렉터 전류 $I_{C1}$의 $75\%$를 공급하므로 캐스코드 소자 $Q_2$에는 나머지 $25\%$만 흘러요 ($\beta$가 크다고 보고 베이스 전류는 생략해요).

$$
I_{C2} \simeq 0.25\,I_{C1} = \frac{1}{4}I_{C1}
$$

트랜스컨덕턴스(transconductance)는 $g_m = I_C / V_T$로 컬렉터 전류에 비례하므로 $Q_2$의 $g_{m2}$도 $Q_1$의 $1/4$로 줄어요.

$$
g_{m2} \simeq \frac{1}{4}g_{m1}
$$

$V_A = \infty$이므로 출력저항 $r_{O1}, r_{O2}, r_{O3}$가 모두 무한대여서 $Q_3$의 컬렉터 쪽은 개방이에요. 따라서 노드 $Y$에서 위쪽으로 본 소신호 저항 $R_Y$는 $Q_2$의 이미터 저항뿐이에요.

$$
R_Y = \frac{1}{g_{m2}}
$$

공통 이미터 단 $Q_1$의 노드 $X$에서 노드 $Y$까지의 전압 이득 $A_{XY}$를 구하면 다음과 같아요.

$$
A_{XY} = -g_{m1}R_Y = -\frac{g_{m1}}{g_{m2}} \simeq -4\quad[\mathrm{V/V}]
$$

㉡ 노드 $X$와 $Y$를 가로지르는 브리지 $C_{\mu 1}$에 밀러 정리(Miller's theorem)를 적용해 두 접지 커패시턴스로 나눠요.

$$
C_{in,M} = (1 - A_{XY})C_{\mu 1} = (1 + 4)C_{\mu 1} = 5C_{\mu 1}
$$

$$
C_{Y,M} = \left(1 - \frac{1}{A_{XY}}\right)C_{\mu 1} = \left(1 + \frac{1}{4}\right)C_{\mu 1} = 1.25\,C_{\mu 1}
$$

분리 후 각 노드에 모이는 전체 커패시턴스를 더해요. 노드 $Y$의 $C_{Y0}$에는 $Q_1$의 $C_{CS1}$, $Q_2$의 $C_{\pi 2}$, $Q_3$의 $C_{\mu 3}$와 $C_{CS3}$가 병렬로 합쳐져요.

$$
C_{in} = C_{\pi 1} + 5C_{\mu 1}
$$

$$
C_{Y0} = C_{CS1} + C_{\pi 2} + C_{\mu 3} + C_{CS3}
$$

$$
C_Y = 1.25\,C_{\mu 1} + C_{CS1} + C_{\pi 2} + C_{\mu 3} + C_{CS3}
$$

$$
C_{out} = C_{\mu 2} + C_{CS2}
$$

입력원을 $0$으로 둘 때 노드 $X$의 등가 저항은 바이어스/신호원 저항 $R_B$와 $Q_1$의 베이스 입력 저항 $r_{\pi 1}$의 병렬이에요.

$$
R_{in} = R_B \parallel r_{\pi 1}
$$

노드 $Y$의 저항은 $R_Y = 1/g_{m2} \simeq 4/g_{m1}$이고, 출력 노드의 저항은 $V_A = \infty$이므로 부하 저항 $R_{out} = R_C$만 남아요.

세 독립 노드의 시정수 $\tau = RC$의 역수로 극점을 어림하면 다음과 같아요.

$$
|\omega_{p,in}| \approx \frac{1}{(R_B \parallel r_{\pi 1})(C_{\pi 1} + 5C_{\mu 1})}
$$

$$
|\omega_{p,Y}| \approx \frac{g_{m1}/4}{1.25\,C_{\mu 1} + C_{CS1} + C_{\pi 2} + C_{\mu 3} + C_{CS3}}
$$

$$
|\omega_{p,out}| \approx \frac{1}{R_C(C_{\mu 2} + C_{CS2})}
$$

보조 전류원이 없는 표준 캐스코드(Fig. 11.50(a))에서는 $I_{C2}=I_{C1}$, $g_{m2}=g_{m1}$이어서 $A_{XY}=-1$이고 밀러 입력 커패시턴스가 $2C_{\mu 1}$이에요. 이 회로는 $Q_2$ 전류가 $1/4$로 줄어 $|A_{XY}|=4$가 되므로 $5C_{\mu 1}$($2.5$배)이 보여 밀러 효과가 표준 캐스코드보다 더 중요해요(더 커요).

**페이지 요약**

$Q_3$가 $Q_1$ 전류의 $75\%$를 대 주어 $Q_2$ 전류가 $1/4$로 줄어들어요.

그 결과 $g_{m2} = g_{m1}/4$가 되어 내부 이득이 $A_{XY} \simeq -4$로 커져요.

$Q_3$의 $C_{\pi 3}$는 양 끝이 모두 교류 접지여서 단락 소거돼요.

입력에는 표준 캐스코드($2C_{\mu 1}$)의 $2.5$배인 $5C_{\mu 1}$이 보여 밀러 효과가 더 중요해져요.

---

<a id="p2"></a>

### P2. M3 전류원이 붙은 MOS 캐스코드의 X·Y 노드 극점

2021-1_기말-Q1 · 기출 1 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1106_Negative_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $I_{D1} = 2\ \text{mA}$, $I_{D3} = 1\ \text{mA}$
- $(W/L)_1 = 200/0.2$, $(W/L)_2 = 100/0.2$, $(W/L)_3 = 200/0.2$
- $R_S = 100\ \Omega$, $R_L = 500\ \Omega$
- $\mu_n C_{ox} = 100\ \mu\text{A/V}^2$, $\mu_p C_{ox} = 50\ \mu\text{A/V}^2$
- $\lambda_n = \lambda_p = 0$
- 바이어스 전압 $V_{b1}$, $V_{b2}$와 $V_{DD}$ 값은 주어지지 않음

#### 구할 것

- 노드 X의 극점 주파수와 노드 Y의 극점 주파수를 각각 $M_1$, $M_2$, $M_3$의 커패시턴스로 나타낸 식

![그림 2021-1_기말-Q1](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1106_Negative_Feedback/4e95f5269dc1f66f-fig-Q1.png)

<details><summary>원문 보기</summary>

다음 증폭기에 대해 주어진 조건을 이용하여, 노드 X와 노드 Y의 pole 주파수를 $M_1$, $M_2$, $M_3$의 capacitance들에 관한 식으로 각각 구하시오.

: $I_{D1} = 2\ \text{mA}$, $I_{D3} = 1\ \text{mA}$, $(W/L)_1 = 200/0.2$, $(W/L)_2 = 100/0.2$, $(W/L)_3 = 200/0.2$, $R_S = 100\ \Omega$, $R_L = 500\ \Omega$, $\mu_n C_{ox} = 100\ \mu\text{A/V}^2$, $\mu_p C_{ox} = 50\ \mu\text{A/V}^2$, $\lambda_n = \lambda_p = 0$.

</details>

![MOS 캐스코드 증폭기 M1, M2와 PMOS 정전류원 M3 원 회로에 기생 커패시터 C_GS1, C_GD1, C_Y0를 표시한 변환 전 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-3.svg)

*① 변환 전: $V_{DD}, V_{b1}, V_{b2}$를 교류 접지 $(0)$으로 둔 원 회로에 기생 커패시터를 직접 그렸어요. 여기서 $C_{Y0}=C_{DB1}+C_{GS2}+C_{SB2}+C_{GD3}+C_{DB3}$예요.*

![브리지 커패시터 C_GD1을 제거하고 입력 측 C_in,M=3C_GD1과 노드 Y 측 C_Y,M=1.5C_GD1을 접지로 분리한 밀러 변환 후 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-4.svg)

*② 변환 후: $C_{GD1}$ 브리지를 제거하고 노드 $X$에 $C_{in,M}=3C_{GD1}$, 노드 $Y$에 $C_{Y,M}=1.5C_{GD1}$을 접지로 내려 두 노드의 RC 단을 분리했어요.*

#### 바이어스 분배와 내부 이득으로 노드 X·Y 극점 구하기

교류 해석에서 $V_{DD}, V_{b1}, V_{b2}$는 모두 교류 접지 $(0)$이에요. $M_1$의 소스·기판($0$)과 $M_3$의 게이트·소스·기판($0$)은 같은 교류 접지에 묶여 해당 단자 간 커패시턴스($C_{SB1}, C_{GS3}, C_{SB3}$)가 단락 소거돼요.

| 소자 | $C_{GS}$ | $C_{GD}$ | $C_{DB}$ | $C_{SB}$ |
|---|---|---|---|---|
| $M_1$ | $X$–$0$ | $X$–$Y$ | $Y$–$0$ | $0$–$0$ (단락) |
| $M_2$ | $0$–$Y$ | $0$–$\mathrm{out}$ | $\mathrm{out}$–$0$ | $Y$–$0$ |
| $M_3$ | $0$–$0$ (단락) | $0$–$Y$ | $Y$–$0$ | $0$–$0$ (단락) |

㉠ 노드 $Y$의 KCL로 $M_1$ 전류 $I_{D1}=2\ \mathrm{mA}$ 중 PMOS $M_3$가 $I_{D3}=1\ \mathrm{mA}$를 공급하므로 $M_2$에 흐르는 직류 전류를 구해요.

$$
I_{D2} = I_{D1} - I_{D3} = 2\ \mathrm{mA} - 1\ \mathrm{mA} = 1\ \mathrm{mA}
$$

전류를 $\mathrm{mA}$ 단위로 통일해 계산하기 위해 $\mu_n C_{ox} = 100\ \mu\mathrm{A/V}^2 = 0.1\ \mathrm{mA/V}^2$로 바꾸고, $(W/L)_1 = 200/0.2 = 1000$, $(W/L)_2 = 100/0.2 = 500$을 $g_m = \sqrt{2\mu_n C_{ox}(W/L)I_D}$에 각각 대입해요.

$$
g_{m1} = \sqrt{2\,(0.1\ \mathrm{mA/V}^2)(1000)(2\ \mathrm{mA})} = \sqrt{400}\ \mathrm{mS} = 20\ \mathrm{mS}
$$

$$
g_{m2} = \sqrt{2\,(0.1\ \mathrm{mA/V}^2)(500)(1\ \mathrm{mA})} = \sqrt{100}\ \mathrm{mS} = 10\ \mathrm{mS}
$$

$\lambda_n = \lambda_p = 0$이므로 $r_{O1}=r_{O2}=r_{O3}=\infty$여서 $M_3$ 쪽 소신호 저항은 개방이에요(이 때문에 $\mu_p C_{ox}$와 $(W/L)_3$는 답에 들어가지 않고, $R_L=500\ \Omega$도 출력 극점용이라 $X, Y$ 극점 식에서는 쓰이지 않아요). 몸체 효과를 생략하면 노드 $Y$에서 위쪽으로 본 저항은 $M_2$ 소스의 $1/g_{m2}$뿐이에요.

$$
R_Y = \frac{1}{g_{m2}} = \frac{1}{10\ \mathrm{mS}} = 100\ \Omega
$$

따라서 노드 $X$에서 노드 $Y$까지의 소신호 전압 이득 $A_{XY}$를 구해요.

$$
A_{XY} = -g_{m1}R_Y = -\frac{g_{m1}}{g_{m2}} = -\frac{20\ \mathrm{mS}}{10\ \mathrm{mS}} = -2\quad[\mathrm{V/V}]
$$

㉡ $X$와 $Y$ 사이의 $C_{GD1}$에 밀러 정리를 적용해 입력 측 $C_{in,M}$과 노드 $Y$ 측 $C_{Y,M}$으로 분리해요.

$$
C_{in,M} = (1 - A_{XY})C_{GD1} = (1 + 2)C_{GD1} = 3C_{GD1}
$$

$$
C_{Y,M} = \left(1 - \frac{1}{A_{XY}}\right)C_{GD1} = \left(1 + \frac{1}{2}\right)C_{GD1} = 1.5C_{GD1}
$$

표에서 양 끝이 모두 $0$이 아닌 커패시턴스를 모두 모아 노드 $X$와 노드 $Y$의 전체 커패시턴스를 구해요.

$$
C_X = C_{GS1} + 3C_{GD1}
$$

$$
C_{Y0} = C_{DB1} + C_{GS2} + C_{SB2} + C_{GD3} + C_{DB3}
$$

$$
C_Y = C_{DB1} + C_{GS2} + C_{SB2} + 1.5C_{GD1} + C_{GD3} + C_{DB3}
$$

입력원을 $0$으로 두면 노드 $X$의 저항은 $R_S = 100\ \Omega$, 노드 $Y$의 저항은 $R_Y = 100\ \Omega$이므로 각 노드의 극점 주파수를 어림하면 다음과 같아요.

$$
|\omega_{p,X}| \approx \frac{1}{R_S C_X} = \frac{1}{100\ \Omega\,(C_{GS1} + 3C_{GD1})}
$$

$$
|\omega_{p,Y}| \approx \frac{1}{R_Y C_Y} = \frac{1}{100\ \Omega\,(C_{DB1} + C_{GS2} + C_{SB2} + 1.5C_{GD1} + C_{GD3} + C_{DB3})}
$$

**페이지 요약**

$M_3$가 $1\ \mathrm{mA}$를 공급해 $I_{D2}=1\ \mathrm{mA}$, $g_{m2}=10\ \mathrm{mS}$가 돼요.

$\lambda=0$이어서 $M_3$의 게이트·소스는 교류 접지가 되고 $Y$의 저항은 $1/g_{m2}=100\ \Omega$이에요.

내부 이득 $A_{XY}=-2$를 적용하면 $C_{GD1}$이 $X$ 쪽 $3C_{GD1}$, $Y$ 쪽 $1.5C_{GD1}$로 분리돼요.

단락 소거된 $C_{SB1}, C_{GS3}, C_{SB3}$를 제외하고 각 노드의 커패시턴스를 합산해 극점을 구해요.

---

<a id="p3"></a>

### P3. 캐스코드 MOS 차동쌍의 반회로 세 노드 극점 어림

E11.27 · 예제 11.27 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1106_Negative_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 밀러 효과를 낮추기 위해 캐스코드 소자 사용
- 소자 값은 주어지지 않음 (답은 기호로)

#### 구할 것

- 회로의 극점 어림 계산

![그림 E11.27](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1106_Negative_Feedback/28a379146fc4b5d2-fig11-56-a.png)

<details><summary>원문 보기</summary>

차동쌍이 밀러 효과를 낮추기 위해서 캐스코드 소자를 사용한다[그림 11.56(a)]. 이 회로의 극점을 어림잡아 계산하라.

</details>

![차동 캐스코드 증폭기의 한쪽 반회로 M1, M3 원 회로에 기생 커패시터 C_GS1, C_GD1, C_Y0, C_out을 표시한 변환 전 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-5.svg)

*① 변환 전: 순수 차동 입력에서 $M_1$–$M_2$ 꼬리 노드가 가상 접지가 되어 얻은 한쪽 반회로예요. $C_{Y0}=C_{DB1}+C_{GS3}+C_{SB3}$, $C_{out}=C_{GD3}+C_{DB3}$예요.*

![브리지 커패시터 C_GD1을 제거하고 입력 측 C_in,M과 노드 Y 측 C_Y,M을 접지로 분리한 차동 반회로 밀러 변환 후 그림이에요.](figures_문제설명_1106_Negative_Feedback/explain-fig-6.svg)

*② 변환 후: $C_{GD1}$ 브리지를 제거하고 $X$ 쪽 $C_{in,M}=(1+g_{m1}/g_{m3})C_{GD1}$, $Y$ 쪽 $C_{Y,M}=(1+g_{m3}/g_{m1})C_{GD1}$을 접지로 내린 등가 회로예요.*

#### 차동 반회로의 기생 커패시턴스와 세 극점 구하기

회로가 좌우 완전히 대칭이고 순수 차동 입력($v_{in1}=-v_{in2}$)이 들어가면 $M_1$·$M_2$ 소스의 전류 변화가 크기는 같고 부호가 반대여서 꼬리 노드는 가상 교류 접지 $(0)$이에요. 따라서 왼쪽 절반($M_1, M_3, R_S, R_D$)만으로 전체 차동 회로의 극점을 그대로 구할 수 있어요.

바이어스 전압 $V_b$와 전원 $V_{DD}$도 교류 접지 $(0)$이므로 $M_1$의 소스·기판($0$) 사이에 걸리는 $C_{SB1}$은 단락 소거돼요. 교재 예제 11.27의 근사 모델에 따라 $\lambda$와 몸체 효과($g_{mb3}$)는 무시하되, $M_3$의 소스($Y$)와 기판($0$) 사이의 $C_{SB3}$는 그대로 남아요.

| 소자 | $C_{GS}$ | $C_{GD}$ | $C_{DB}$ | $C_{SB}$ |
|---|---|---|---|---|
| $M_1$ | $X$–$0$ | $X$–$Y$ | $Y$–$0$ | $0$–$0$ (단락) |
| $M_3$ | $0$–$Y$ | $0$–$\mathrm{out1}$ | $\mathrm{out1}$–$0$ | $Y$–$0$ |

㉠ $\lambda$와 몸체 효과를 무시하면 노드 $Y$에서 위쪽으로 본 저항은 $M_3$ 소스의 $1/g_{m3}$이에요.

$$
R_Y = \frac{1}{g_{m3}}
$$

따라서 노드 $X$에서 노드 $Y$까지의 전압 이득 $A_{XY}$를 구해요.

$$
A_{XY} = -g_{m1}R_Y = -\frac{g_{m1}}{g_{m3}}\quad[\mathrm{V/V}]
$$

㉡ $X$와 $Y$를 잇는 $C_{GD1}$에 밀러 정리를 적용해 입력 측 $C_{in,M}$과 노드 $Y$ 측 $C_{Y,M}$으로 나눠요.

$$
C_{in,M} = (1 - A_{XY})C_{GD1} = \left(1 + \frac{g_{m1}}{g_{m3}}\right)C_{GD1}
$$

$$
C_{Y,M} = \left(1 - \frac{1}{A_{XY}}\right)C_{GD1} = \left(1 + \frac{g_{m3}}{g_{m1}}\right)C_{GD1}
$$

분리 후 각 노드에 병렬로 모이는 전체 커패시턴스를 정리해요. 노드 $Y$에는 $C_{DB1}$, $C_{GS3}$, $C_{SB3}$와 함께 밀러 성분 $C_{Y,M}$이 합쳐져요(교재 식 (11.156)은 $(1+g_{m3}/g_{m1})C_{GD1}$과 $C_{SB3}$ 사이의 $+$ 기호가 빠진 오식이에요).

$$
C_X = C_{GS1} + \left(1 + \frac{g_{m1}}{g_{m3}}\right)C_{GD1}
$$

$$
C_{Y0} = C_{DB1} + C_{GS3} + C_{SB3}
$$

$$
C_Y = C_{DB1} + C_{GS3} + \left(1 + \frac{g_{m3}}{g_{m1}}\right)C_{GD1} + C_{SB3}
$$

$$
C_{out} = C_{DB3} + C_{GD3}
$$

입력원을 $0$으로 둘 때 노드 $X$의 저항은 $R_S$, 노드 $Y$의 저항은 $R_Y = 1/g_{m3}$, 출력 노드의 저항은 $\lambda$ 무시 조건에서 부하 저항 $R_D$예요(교재 식 (11.157)은 본문 그림의 $R_D$를 $R_L$로 적었어요).

세 노드의 시정수 역수로 극점 주파수를 어림하면 다음과 같아요.

$$
|\omega_{p,X}| \approx \frac{1}{R_S\left[C_{GS1} + \left(1 + \dfrac{g_{m1}}{g_{m3}}\right)C_{GD1}\right]}
$$

$$
|\omega_{p,Y}| \approx \frac{g_{m3}}{C_{DB1} + C_{GS3} + \left(1 + \dfrac{g_{m3}}{g_{m1}}\right)C_{GD1} + C_{SB3}}
$$

$$
|\omega_{p,out}| \approx \frac{1}{R_D(C_{DB3} + C_{GD3})}
$$

**페이지 요약**

순수 차동 입력과 대칭성 때문에 꼬리 노드가 가상 교류 접지가 되어 한쪽 반회로만 풀어요.

노드 $Y$의 저항 $1/g_{m3}$로 구한 내부 이득 $A_{XY}=-g_{m1}/g_{m3}$로 $C_{GD1}$을 양쪽에 분리해요.

$M_1$의 $C_{SB1}$은 단락 소거되고, $M_3$의 $C_{SB3}$는 $Y$와 접지 사이에 남아요.

세 노드의 저항($R_S$, $1/g_{m3}$, $R_D$)과 전체 커패시턴스를 곱해 세 극점을 구해요.

---

<a id="p4"></a>

### P4. 능동 가지 캐스코드 극점과 능동 부하 차동쌍 전달함수

2023-1_기말-Q1 · 기출 1 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1106_Negative_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- Miller's theorem을 사용해 답함
- (1) 전용 (회로 (a)): $\lambda = 0$으로 가정
- (2) 전용 (회로 (b), 차동 증폭기): $\lambda \neq 0$으로 가정
- 소자 값과 커패시턴스 값은 주어지지 않음 (답은 기호로)
- (2)의 전달함수는 $V_{out}/V_{in}(s)$로 인쇄돼 있으나, 그림 (b)에는 $V_{in}$이 없고 입력이 $V_{in1}$, $V_{in2}$로 인쇄돼 있음

#### 구할 것

- (1) 회로 (a)의 pole 주파수들을 각각 구함
- (2) 차동 증폭기 회로 (b)의 pole 주파수들과 전달함수 $V_{out}/V_{in}(s)$를 각각 구함

![그림 2023-1_기말-Q1](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1106_Negative_Feedback/6cb6594fd7a728a7-fig-Q1.png)

<details><summary>원문 보기</summary>

다음 증폭기에서 Miller's theorem을 사용하여 질문에 답하시오.

(1) 회로 (a)의 pole 주파수들을 각각 구하시오. 단, $\lambda = 0$으로 가정한다.

(2) 차동 증폭기 회로 (b)의 pole 주파수들과 전달함수($V_{out}/V_{in}(s)$)를 각각 구하시오. 단, $\lambda \neq 0$으로 가정한다.

</details>

![회로 (a) 원 회로에 내부 기생 커패시터 C_GS1, C_GD1, C_A0, C_out을 직접 표시한 변환 전 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-7.svg)

*(1) ① 변환 전: 회로 (a) 원 회로에 기생 커패시터를 그렸어요. $C_{A0}=C_{DB1}+C_{GS2}+C_{SB2}+C_{GS3}+C_{SB3}$, $C_{out}=C_{GD2}+C_{DB2}+C_{GS4}+C_{DB4}$예요.*

![회로 (a)에서 C_GD1 브리지를 제거하고 C_in,M과 C_A,M을 접지로 분리한 밀러 변환 후 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-8.svg)

*(1) ② 변환 후: $C_{GD1}$을 떼고 입력 쪽 $C_{in,M}=(1-A_{XA})C_{GD1}$과 노드 $A$ 쪽 $C_{A,M}=(1-1/A_{XA})C_{GD1}$을 접지로 내려 세 노드를 분리했어요.*

![차동 증폭기 회로 (b)의 왼쪽 반회로 M1, M3, M5에 기생 커패시터 C_GS1, C_GD1, C_o0를 표시한 변환 전 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-9.svg)

*(2) ① 변환 전: 꼬리 노드를 가상 교류 접지로 둔 반회로예요 ($\lambda \neq 0$이므로 $r_{O1}, r_{O3}, r_{O5}$를 모두 유지해요). $C_{o0}=C_{DB1}+C_{GD5}+C_{DB5}+C_{GS3}+C_{SB3}$예요.*

![차동 증폭기 회로 (b) 반회로에서 C_GD1을 제거하고 C_in,M과 C_o,M을 접지로 분리한 밀러 변환 후 회로도예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-10.svg)

*(2) ② 변환 후: $C_{GD1}$을 떼고 입력 $C_{in,M}=(1+g_{m1}R_{out})C_{GD1}$, 출력 $C_{o,M}=[1+1/(g_{m1}R_{out})]C_{GD1}$을 접지로 내려 두 극점으로 분리했어요.*

#### (1) 두 공통 게이트 소스의 병렬 부하와 세 극점

교류 해석에서 바이어스 전압 $V_{b1}$, $V_{b2}$와 전원 $V_{DD}$는 모두 교류 접지 $(0)$이에요. $M_3$는 게이트($V_{b2}$)와 드레인($V_{DD}$)이 둘 다 교류 접지이므로 $C_{GD3}, C_{DB3}$가 단락 소거되고, $M_4$는 게이트와 드레인이 모두 출력($\mathrm{out}$)에 묶여 $C_{GD4}$가 단락 소거돼요. $M_1$과 $M_4$의 소스·기판($0$) 사이 $C_{SB1}, C_{SB4}$도 단락돼요(몸체 효과 생략).

| 소자 | $C_{GS}$ | $C_{GD}$ | $C_{DB}$ | $C_{SB}$ |
|---|---|---|---|---|
| $M_1$ | $X$–$0$ | $X$–$A$ | $A$–$0$ | $0$–$0$ (단락) |
| $M_2$ | $0$–$A$ | $0$–$\mathrm{out}$ | $\mathrm{out}$–$0$ | $A$–$0$ |
| $M_3$ | $0$–$A$ | $0$–$0$ (단락) | $0$–$0$ (단락) | $A$–$0$ |
| $M_4$ | $\mathrm{out}$–$0$ | $\mathrm{out}$–$\mathrm{out}$ (단락) | $\mathrm{out}$–$0$ | $0$–$0$ (단락) |

㉠ $\lambda=0$이므로 모든 트랜지스터의 $r_O = \infty$예요. 노드 $A$에서 위쪽을 보면 게이트가 접지된 $M_2$ 소스의 $1/g_{m2}$와 $M_3$ 소스의 $1/g_{m3}$가 병렬로 보여요.

$$
R_A = \frac{1}{g_{m2}} \parallel \frac{1}{g_{m3}} = \frac{1}{g_{m2} + g_{m3}}
$$

따라서 노드 $X$에서 내부 노드 $A$까지의 소신호 전압 이득 $A_{XA}$를 구해요.

$$
A_{XA} = -g_{m1}R_A = -\frac{g_{m1}}{g_{m2} + g_{m3}}\quad[\mathrm{V/V}]
$$

출력 노드 $\mathrm{out}$에서는 $\lambda=0$이라 $M_2$ 드레인 쪽이 개방이고, 다이오드 연결된 PMOS $M_4$의 저항만 남아요.

$$
R_{out} = \frac{1}{g_{m4}}
$$

㉡ $X$와 $A$ 사이의 $C_{GD1}$에 밀러 정리를 적용해 입력 측 $C_{in,M}$과 노드 $A$ 측 $C_{A,M}$을 구해요.

$$
C_{in,M} = (1 - A_{XA})C_{GD1} = \left(1 + \frac{g_{m1}}{g_{m2} + g_{m3}}\right)C_{GD1}
$$

$$
C_{A,M} = \left(1 - \frac{1}{A_{XA}}\right)C_{GD1} = \left(1 + \frac{g_{m2} + g_{m3}}{g_{m1}}\right)C_{GD1}
$$

분리 후 세 노드에 걸리는 전체 커패시턴스를 각각 합해요.

$$
C_{in} = C_{GS1} + \left(1 + \frac{g_{m1}}{g_{m2} + g_{m3}}\right)C_{GD1}
$$

$$
C_{A0} = C_{DB1} + C_{GS2} + C_{SB2} + C_{GS3} + C_{SB3}
$$

$$
C_A = C_{DB1} + C_{GS2} + C_{SB2} + C_{GS3} + C_{SB3} + \left(1 + \frac{g_{m2} + g_{m3}}{g_{m1}}\right)C_{GD1}
$$

$$
C_{out} = C_{GD2} + C_{DB2} + C_{GS4} + C_{DB4}
$$

입력원을 $0$으로 둔 각 노드의 저항($R_G$, $R_A$, $R_{out}$)과 전체 커패시턴스로 세 극점 주파수를 구해요.

$$
|\omega_{p,in}| \approx \frac{1}{R_G C_{in}} = \frac{1}{R_G\left[C_{GS1} + \left(1 + \dfrac{g_{m1}}{g_{m2} + g_{m3}}\right)C_{GD1}\right]}
$$

$$
|\omega_{p,A}| \approx \frac{1}{R_A C_A} = \frac{g_{m2} + g_{m3}}{C_{DB1} + C_{GS2} + C_{SB2} + C_{GS3} + C_{SB3} + \left(1 + \dfrac{g_{m2} + g_{m3}}{g_{m1}}\right)C_{GD1}}
$$

$$
|\omega_{p,out}| \approx \frac{1}{R_{out} C_{out}} = \frac{g_{m4}}{C_{GD2} + C_{DB2} + C_{GS4} + C_{DB4}}
$$

#### (2) 유한 출력저항을 보존한 차동 반회로의 극점과 전달함수

문제지에는 전달함수가 $V_{out}/V_{in}(s)$로 인쇄돼 있고 그림 (b)에는 입력이 $V_{in1}, V_{in2}$로 적혀 있어요. 순수 차동 입력 $V_{in}=V_{in1}-V_{in2}$와 차동 출력 $V_{out}=v_{o1}-v_{o2}$를 쓰면 대칭성 때문에 $M_1$–$M_2$ 꼬리 노드가 가상 교류 접지 $(0)$이 되어 반회로 전달비 $v_{o1}/v_{in1}$이 곧 $V_{out}/V_{in}(s)$예요.

교류에서 $V_{DD}$와 $V_{b1}$은 접지 $(0)$이에요. $M_5$는 게이트·소스가 모두 $(0)$이라 $C_{GS5}$가 단락되고, $M_3$는 게이트·드레인이 모두 $V_{DD}(0)$이라 $C_{GD3}, C_{DB3}$가 단락돼요. $M_1$과 $M_5$의 소스·기판($0$) 사이 $C_{SB1}, C_{SB5}$도 단락돼요(몸체 효과 생략).

| 소자 | $C_{GS}$ | $C_{GD}$ | $C_{DB}$ | $C_{SB}$ |
|---|---|---|---|---|
| $M_1$ | $X$–$0$ | $X$–$\mathrm{o1}$ | $\mathrm{o1}$–$0$ | $0$–$0$ (단락) |
| $M_3$ | $0$–$\mathrm{o1}$ | $0$–$0$ (단락) | $0$–$0$ (단락) | $\mathrm{o1}$–$0$ |
| $M_5$ | $0$–$0$ (단락) | $0$–$\mathrm{o1}$ | $\mathrm{o1}$–$0$ | $0$–$0$ (단락) |

㉢ (2)에서는 $\lambda \neq 0$이므로 모든 소자의 출력저항 $r_O$를 유지해요. 출력 노드 $\mathrm{o1}$에서 $M_3$ 소스를 보면 $(1/g_{m3}) \parallel r_{O3}$이고, PMOS $M_5$의 드레인은 $r_{O5}$, NMOS $M_1$의 드레인은 소스가 가상 접지이므로 $r_{O1}$이 병렬로 걸려요.

$$
R_{out} = \frac{1}{g_{m3}} \parallel r_{O3} \parallel r_{O5} \parallel r_{O1}
$$

따라서 저주파 반회로 전압 이득 $A_v$를 구해요.

$$
A_v = \frac{v_{o1}}{v_{in1}} = -g_{m1}R_{out}\quad[\mathrm{V/V}]
$$

㉣ 노드 $X$와 출력 $\mathrm{o1}$ 사이의 $C_{GD1}$에 밀러 정리를 적용해요.

$$
C_{in,M} = (1 - A_v)C_{GD1} = (1 + g_{m1}R_{out})C_{GD1}
$$

$$
C_{in} = C_{GS1} + (1 + g_{m1}R_{out})C_{GD1}
$$

$$
C_{o,M} = \left(1 - \frac{1}{A_v}\right)C_{GD1} = \left(1 + \frac{1}{g_{m1}R_{out}}\right)C_{GD1}
$$

$$
C_{o0} = C_{DB1} + C_{GD5} + C_{DB5} + C_{GS3} + C_{SB3}
$$

$$
C_{out} = C_{DB1} + \left(1 + \frac{1}{g_{m1}R_{out}}\right)C_{GD1} + C_{GD5} + C_{DB5} + C_{GS3} + C_{SB3}
$$

밀러 분리에 의해 입력 노드(저항 $R_S$)와 출력 노드(저항 $R_{out}$)가 독립된 1차 RC 단이 되므로 두 극점 주파수와 전체 전달함수를 구해요.

$$
|\omega_{p,in}| \approx \frac{1}{R_S C_{in}} = \frac{1}{R_S\left[C_{GS1} + (1 + g_{m1}R_{out})C_{GD1}\right]}
$$

$$
|\omega_{p,out}| \approx \frac{1}{R_{out} C_{out}} = \frac{1}{R_{out}\left[C_{DB1} + \left(1 + \dfrac{1}{g_{m1}R_{out}}\right)C_{GD1} + C_{GD5} + C_{DB5} + C_{GS3} + C_{SB3}\right]}
$$

$$
\frac{V_{out}}{V_{in}}(s) \approx \frac{-g_{m1}R_{out}}{\left(1 + \dfrac{s}{|\omega_{p,in}|}\right)\left(1 + \dfrac{s}{|\omega_{p,out}|}\right)}
$$

**페이지 요약**

단락 소거된 기생 커패시턴스를 먼저 걸러 내고, 밀러 이득으로 브리지 $C_{GD1}$을 양쪽 노드에 나눠요.

(1)은 $\lambda=0$이어서 노드 $A$의 저항이 $1/(g_{m2}+g_{m3})$, 출력 저항이 $1/g_{m4}$가 돼요.

(2)는 대칭 차동 반회로에서 $\lambda \neq 0$을 유지해 $R_{out} = (1/g_{m3}) \parallel r_{O3} \parallel r_{O5} \parallel r_{O1}$로 구해요.

두 극점으로 근사한 전달함수의 직류 이득은 $-g_{m1}R_{out}$이에요.

---

<a id="p5"></a>

### P5. 연산증폭기·MOSFET 결합 네 회로의 루프 이득

P12.04 · 장말문제 12.4 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1106_Negative_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 연산증폭기의 개루프 이득은 $A_1$이고, 그 밖에는 이상적
- $\lambda = 0$
- 소자 값은 주어지지 않음. 답은 $A_1$, $K$, $R_1$, $R_2$, $R_D$, $g_m$ 등 기호로 나타냄

#### 구할 것

- (a)–(d) 각 회로의 루프 이득

![그림 P12.04](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1106_Negative_Feedback/180fe1e53c618de5-fig12-80.png)

<details><summary>원문 보기</summary>

Calculate the loop gain of the circuits illustrated in Fig. 12.80. Assume the op amp exhibits an open-loop gain of $A_1$, but is otherwise ideal. Also, $\lambda = 0$.

</details>

![회로 (a)에서 X를 0으로 두고 연산증폭기 출력을 N과 M으로 끊어 M에 V_test를 건 개루프 시험 회로예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-11.svg)

*(a)의 개루프 시험 회로: $M$에 걸린 $V_{\mathrm{test}}$가 분압기와 블록 $K$를 지나 반전 단자 $v_-$를 거쳐 $N$으로 돌아와요.*

![회로 (b)에서 X를 0으로 두고 연산증폭기 출력을 N과 M으로 끊어 M_3와 R_D를 지나 비반전 단자로 돌아오는 개루프 시험 회로예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-12.svg)

*(b)의 개루프 시험 회로: $M$의 $V_{\mathrm{test}}$가 $R_1$–$R_2$ 분압기와 공통 소스 단 $M_3$를 지나 비반전 입력으로 돌아와요.*

![회로 (c)에서 X를 0으로 두고 연산증폭기 출력을 끊어 M에 건 V_test가 M_3 게이트로 바로 들어가는 개루프 시험 회로예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-13.svg)

*(c)의 개루프 시험 회로: $M$의 $V_{\mathrm{test}}$가 $M_3$ 게이트에 바로 들어가 드레인 $v_{d3}$에서 비반전 입력으로 돌아와요.*

![회로 (d)에서 X를 0으로 두고 연산증폭기 출력을 끊어 M에 건 V_test가 소스 팔로워 M_1을 구동하는 개루프 시험 회로예요.](figures_문제설명_1106_Negative_Feedback/explain-fig-14.svg)

*(d)의 개루프 시험 회로: $M$의 $V_{\mathrm{test}}$가 소스 팔로워 $M_1$의 게이트를 구동하고, 소스 출력 $Y$가 반전 단자로 돌아와요.*

#### 시험점 M에서 출발해 출력 N까지 돌아오는 루프 이득

모든 회로에서 외부 입력을 $X=0$으로 두고 연산증폭기 출력 직후를 끊어요. 연산증폭기의 입력저항은 $\infty$이고 출력저항은 $0$이므로, 끊은 지점의 ㉠ 다음 단 쪽 노드 $M$에 시험 전압원 $V_{\mathrm{test}}$를 걸고 ㉡ 연산증폭기 출력 쪽 열린 노드 $N$에서 전압 $V_N$을 읽어도 부하 조건이 변하지 않아요.

반전 루프(negative feedback)의 루프 이득은 $T = -V_N/V_{\mathrm{test}}$로 정의하고, $M$에서 $N$까지 지나는 각 단의 전압비를 순서대로 곱한 뒤 전체 앞에 마이너스를 붙여 계산해요. 마지막 연산증폭기 단의 비는 신호가 반전 입력($-$)으로 들어오면 $-A_1$, 비반전 입력($+$)으로 들어오면 $+A_1$이에요.

(a) $V_{\mathrm{test}}$가 저항 분압기($R_1, R_2$)를 거쳐 노드 $V_1$을 만들고, 귀환 블록 $K$를 지나 연산증폭기 반전 입력 $v_-$로 돌아와요.

$$
\frac{V_1}{V_{\mathrm{test}}} = \frac{R_2}{R_1 + R_2}
$$

$$
\frac{v_-}{V_1} = K
$$

$$
\frac{V_N}{v_-} = -A_1
$$

(b) 분압기 출력 $v_{g3}$가 공통 소스 증폭기 $M_3$의 게이트를 구동해요. 게이트 전류가 $0$이므로 무부하 분압비가 성립하고, $\lambda=0$에서 공통 소스 이득은 $-g_m R_D$이며 드레인 $v_{d3}$가 연산증폭기 비반전 입력($+$)으로 들어가요.

$$
\frac{v_{g3}}{V_{\mathrm{test}}} = \frac{R_2}{R_1 + R_2}
$$

$$
\frac{v_{d3}}{v_{g3}} = -g_m R_D
$$

$$
\frac{V_N}{v_{d3}} = +A_1
$$

(c) $V_{\mathrm{test}}$가 분압기 없이 $M_3$ 게이트를 직접 구동하고($v_{g3} = V_{\mathrm{test}}$), 공통 소스 출력 $v_{d3}$가 비반전 입력($+$)으로 들어가요.

$$
\frac{v_{d3}}{V_{\mathrm{test}}} = -g_m R_D
$$

$$
\frac{V_N}{v_{d3}} = +A_1
$$

(d) $V_{\mathrm{test}}$가 소스 팔로워(source follower) $M_1$의 게이트를 구동해요. $\lambda=0$이고 몸체 효과를 생략할 때, 게이트를 $0$으로 두고 소스 노드 $Y$에서 보면 위쪽 $M_1$ 소스의 $1/g_m$과 아래쪽 $R_2$가 병렬이에요.

$$
R_Y = \frac{1}{g_m} \parallel R_2 = \frac{R_2}{1 + g_m R_2}
$$

따라서 $M_1$의 소스 팔로워 이득은 비반전이고, 출력 $Y$가 연산증폭기의 반전 입력($-$)으로 돌아와요.

$$
\frac{v_Y}{V_{\mathrm{test}}} = +g_m R_Y = \frac{g_m R_2}{1 + g_m R_2}
$$

$$
\frac{V_N}{v_Y} = -A_1
$$

각 단의 전압비 연쇄 곱 앞에 마이너스를 붙여 (a)–(d) 네 회로의 루프 이득을 구해요.

$$
-\frac{V_N}{V_{\mathrm{test}}}\Big|_{(a)} = -\left(\frac{V_1}{V_{\mathrm{test}}}\right)\left(\frac{v_-}{V_1}\right)\left(\frac{V_N}{v_-}\right) = -\left(\frac{R_2}{R_1 + R_2}\right)K(-A_1) = K A_1 \frac{R_2}{R_1 + R_2}\quad[\mathrm{V/V}]
$$

$$
-\frac{V_N}{V_{\mathrm{test}}}\Big|_{(b)} = -\left(\frac{v_{g3}}{V_{\mathrm{test}}}\right)\left(\frac{v_{d3}}{v_{g3}}\right)\left(\frac{V_N}{v_{d3}}\right) = -\left(\frac{R_2}{R_1 + R_2}\right)(-g_m R_D)(+A_1) = g_m R_D A_1 \frac{R_2}{R_1 + R_2}\quad[\mathrm{V/V}]
$$

$$
-\frac{V_N}{V_{\mathrm{test}}}\Big|_{(c)} = -\left(\frac{v_{d3}}{V_{\mathrm{test}}}\right)\left(\frac{V_N}{v_{d3}}\right) = -(-g_m R_D)(+A_1) = g_m R_D A_1\quad[\mathrm{V/V}]
$$

$$
-\frac{V_N}{V_{\mathrm{test}}}\Big|_{(d)} = -\left(\frac{v_Y}{V_{\mathrm{test}}}\right)\left(\frac{V_N}{v_Y}\right) = -\left(\frac{g_m R_2}{1 + g_m R_2}\right)(-A_1) = A_1 g_m R_Y = \frac{A_1 g_m R_2}{1 + g_m R_2}\quad[\mathrm{V/V}]
$$

**페이지 요약**

외부 입력 $X=0$에서 연산증폭기 출력 직후를 끊어 시험점 $M$에 $V_{\mathrm{test}}$를 걸고 열린 출력 $N$에서 $V_N$을 읽어요.

$M$부터 $N$까지 각 단의 전압비를 연쇄 곱한 뒤 앞에 마이너스를 붙여 루프 이득 $-V_N/V_{\mathrm{test}}$를 구해요.

(a)와 (d)는 연산증폭기 반전 입력에서 부호가 뒤집히고, (b)와 (c)는 공통 소스 단 $M_3$에서 부호가 뒤집혀요.

그 결과 네 회로 모두 양의 루프 이득을 얻어 전체가 음성 귀환(negative feedback)으로 동작해요.

---

<a id="p6"></a>

### P6. 같은 네 회로의 순방향 경로 차이를 반영한 폐루프 이득

P12.05 · 장말문제 12.5 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1106_Negative_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 문제 12.4의 결과(각 회로의 루프 이득)를 이용
- 문제 12.4에서 이어받는 가정: 연산증폭기의 개루프 이득은 $A_1$이고 그 밖에는 이상적, $\lambda = 0$
- 소자 값은 주어지지 않음. 답은 $A_1$, $K$, $R_1$, $R_2$, $R_D$, $g_m$ 등 기호로 나타냄
- 폐루프 이득은 입력 $X$에서 출력 $Y$까지의 이득 $Y/X$로 봄

#### 구할 것

- (a)–(d) 각 회로의 폐루프 이득

![그림 P12.05](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1106_Negative_Feedback/180fe1e53c618de5-fig12-80.png)

<details><summary>원문 보기</summary>

Using the results obtained in Problem 12.4, compute the closed-loop gain of the circuits shown in Fig. 12.80.

</details>

![회로 (a)의 폐루프 회로예요. 입력 X가 연산증폭기 비반전 입력으로 들어가고, 출력 Y가 분압기와 블록 K를 거쳐 반전 입력으로 돌아와요.](figures_문제설명_1106_Negative_Feedback/explain-fig-15.svg)

*(a)의 폐루프 회로: 입력 $X$가 비반전 단자에 들어가고 출력 $Y$는 연산증폭기 출력에 바로 있어요.*

![회로 (b)의 폐루프 회로예요. 입력 X가 연산증폭기 반전 입력에 들어가고, 출력 Y가 분압기와 M_3를 거쳐 비반전 입력으로 돌아와요.](figures_문제설명_1106_Negative_Feedback/explain-fig-16.svg)

*(b)의 폐루프 회로: 입력 $X$가 반전 단자에 들어가고 $Y$는 연산증폭기 출력이에요.*

![회로 (c)의 폐루프 회로예요. 입력 X가 연산증폭기 반전 입력에 들어가고, 출력 Y가 M_3 게이트를 바로 구동해요.](figures_문제설명_1106_Negative_Feedback/explain-fig-17.svg)

*(c)의 폐루프 회로: 입력 $X$가 반전 단자에 들어가고 $Y$는 연산증폭기 출력이에요.*

![회로 (d)의 폐루프 회로예요. 연산증폭기 출력 v_g1이 소스 팔로워 M_1의 게이트를 구동하고 소스 출력 Y가 반전 입력으로 돌아와요.](figures_문제설명_1106_Negative_Feedback/explain-fig-18.svg)

*(d)의 폐루프 회로: 소스 팔로워 $M_1$의 출력 $Y$가 연산증폭기의 반전 입력으로 그대로 돌아와요.*

#### 입력에서 출력까지의 개루프 이득과 P5의 루프 이득 결합

네 회로 모두 외부 입력 $X$가 연산증폭기의 한쪽 입력에만 들어가고, 귀환 신호가 반대쪽 입력에 더해져 감산 합산이 일어나요. 연산증폭기 입력전류는 $0$이고 출력저항도 $0$이므로, 귀환 입력을 $0$으로 두고 구한 개루프 순방향 이득 $A_{\mathrm{open}} = Y/X|_{\mathrm{open}}$과 P5(문제 12.4)의 루프 이득 $T = -V_N/V_{\mathrm{test}}$를 $A_{\mathrm{closed}} = A_{\mathrm{open}}/(1 + T)$에 그대로 넣을 수 있어요.

㉠ (a)–(c)는 출력 $Y$가 연산증폭기 출력에 바로 있으므로 개루프 이득이 $\pm A_1$이에요. (a)는 $X$가 비반전 입력($+$)으로, (b)와 (c)는 $X$가 반전 입력($-$)으로 들어가요.

$$
A_{\mathrm{open},a} = \left.\frac{Y}{X}\right|_{\mathrm{open},a} = +A_1\quad[\mathrm{V/V}]
$$

$$
A_{\mathrm{open},b} = \left.\frac{Y}{X}\right|_{\mathrm{open},b} = -A_1\quad[\mathrm{V/V}]
$$

$$
A_{\mathrm{open},c} = \left.\frac{Y}{X}\right|_{\mathrm{open},c} = -A_1\quad[\mathrm{V/V}]
$$

㉡ (d)의 출력 $Y$는 연산증폭기 출력 $v_{g1}$이 구동하는 소스 팔로워 $M_1$의 소스예요. P5(문제 12.4)와 같이 $\lambda=0$이고 몸체 효과를 생략할 때, 게이트를 $0$으로 둔 상태에서 $Y$에서 본 저항 $R_Y$와 소스 팔로워 이득을 차례로 구해요.

$$
R_Y = \frac{1}{g_m} \parallel R_2 = \frac{R_2}{1 + g_m R_2}
$$

$$
\frac{Y}{v_{g1}} = +g_m R_Y = \frac{g_m R_2}{1 + g_m R_2}
$$

여기에 $X$에서 $v_{g1}$까지의 비반전 연산증폭기 이득 $v_{g1}/X = +A_1$을 곱해 (d)의 개루프 이득을 구해요.

$$
A_{\mathrm{open},d} = \left(\frac{v_{g1}}{X}\right)\left(\frac{Y}{v_{g1}}\right) = A_1 g_m R_Y = \frac{A_1 g_m R_2}{1 + g_m R_2}\quad[\mathrm{V/V}]
$$

분자에 위에서 구한 $A_{\mathrm{open}}$을 두고, 분모에 $1$과 P5(문제 12.4)에서 구한 각 회로의 루프 이득 $-V_N/V_{\mathrm{test}}$를 더해 (a)–(d)의 폐루프 이득 $A_{\mathrm{closed}} = Y/X$를 구해요.

$$
A_{\mathrm{closed},a} = \frac{A_1}{1 + K A_1 \dfrac{R_2}{R_1 + R_2}}\quad[\mathrm{V/V}]
$$

$$
A_{\mathrm{closed},b} = \frac{-A_1}{1 + g_m R_D A_1 \dfrac{R_2}{R_1 + R_2}}\quad[\mathrm{V/V}]
$$

$$
A_{\mathrm{closed},c} = \frac{-A_1}{1 + g_m R_D A_1}\quad[\mathrm{V/V}]
$$

$$
A_{\mathrm{closed},d} = \frac{A_1 g_m R_Y}{1 + A_1 g_m R_Y} = \frac{A_1 g_m R_2}{1 + g_m R_2(1 + A_1)}\quad[\mathrm{V/V}]
$$

**페이지 요약**

분자에는 귀환을 뗀 상태에서 입력 $X$에서 출력 $Y$까지의 개루프 순방향 이득을 넣어요.

분모에는 $1$에 P5(문제 12.4)에서 구한 각 회로의 루프 이득 $-V_N/V_{\mathrm{test}}$를 더해요.

(b)와 (c)의 공통 소스 단 $M_3$은 귀환 경로에만 있어서 분모의 루프 이득에만 들어가요.

(d)의 소스 팔로워 $M_1$은 순방향 경로와 루프 경로에 모두 걸쳐 있어 분자와 분모에 다 들어가요.

---

원 문제·정리노트·PDF는 보존해요.
