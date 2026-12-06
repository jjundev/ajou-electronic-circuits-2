# 전자회로2 복습 1202 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 대역 통과 응답의 3 dB 대역폭](#p1)
  - [P2. 반전력 주파수 비가 2인 Q](#p2)
  - [P3. LC 탱크 임피던스의 양 끝 극한](#p3)
  - [P4. R1에 따른 RLC 탱크 극점 궤적](#p4)
  - [P5. C1에 따른 RLC 탱크 극점 궤적](#p5)
  - [P6. 이득이 1을 넘는 수동 RLC 저역 통과](#p6)
  - [P7. 피크 주파수와 고유 주파수의 이득](#p7)
  - [P8. 두 RLC 저역 통과의 고주파 감쇠](#p8)
  - [P9. L과 C를 맞바꾼 분배기 응답](#p9)
  - [P10. 커패시터를 잘못 단 Sallen-Key](#p10)
  - [P11. Sallen-Key 고역 통과의 R1과 Q](#p11)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 대역 통과 응답의 3 dB 대역폭

E15.12 · 예제 15.12

#### 주어진 조건

- 2차 대역통과 필터의 응답은 식 (15.28)로 주어진다.
- 식 (15.28)은 $H(s)=\beta s/[s^2+(\omega_n/Q)s+\omega_n^2]$이다.

#### 구할 것

- 이 응답의 $-3\ \mathrm{dB}$ 대역폭을 구한다.

#### 중심 이득을 떼어 낸 꼴로 바꾸기

분자·분모를 $(\omega_n/Q)s$로 나누면 상수인 중심 이득과 주파수에 따라 변하는 항이 분리돼요.

$$
H(s)=\frac{\beta Q/\omega_n}{1+\dfrac{Q}{\omega_n}\left(s+\dfrac{\omega_n^2}{s}\right)}
$$

$s=j\omega$를 넣으면 $s+\omega_n^2/s=j(\omega-\omega_n^2/\omega)$라 분모의 허수부만 $\omega$에 따라 변해요.

$$
H(j\omega)=\frac{\beta Q/\omega_n}{1+jQ\left(\dfrac{\omega}{\omega_n}-\dfrac{\omega_n}{\omega}\right)}
$$

허수부가 0인 $\omega=\omega_n$에서 크기가 가장 커요.

$$
|H(j\omega_n)|=\frac{\beta Q}{\omega_n}
$$

$-3\ \mathrm{dB}$는 크기가 최댓값의 $1/\sqrt2$, 곧 분모의 크기가 $\sqrt2$인 점이라 허수부가 $\pm1$이에요.

$$
Q\left(\frac{\omega}{\omega_n}-\frac{\omega_n}{\omega}\right)=\pm1
$$

양변에 $\omega_n\omega/Q$를 곱하면 $\omega$의 2차식이 되고, 양의 근만 차단 주파수예요.

$$
\omega^2\mp\frac{\omega_n}{Q}\omega-\omega_n^2=0
$$

$$
\omega_H=\frac{\omega_n}{2Q}\left(\sqrt{4Q^2+1}+1\right)
$$

$$
\omega_L=\frac{\omega_n}{2Q}\left(\sqrt{4Q^2+1}-1\right)
$$

근호 항은 두 근에 똑같이 들어 있어 차를 구하면 지워져요. 두 근의 곱은 $\omega_L\omega_H=\omega_n^2$이라 $\omega_n$은 두 차단 주파수의 기하 평균이에요.

$$
\mathrm{BW}_{-3\,\mathrm{dB}}=\omega_H-\omega_L=\frac{\omega_n}{Q}\ [\mathrm{rad/s}]
$$

$\beta$와 무관하며, 헤르츠로는 $\omega_n/(2\pi Q)\ [\mathrm{Hz}]$예요.

**페이지 요약**

2차 대역통과 응답의 $-3\ \mathrm{dB}$ 대역폭은 $\omega_n/Q$예요.

$H(j\omega)=\dfrac{\beta Q/\omega_n}{1+jQ(\omega/\omega_n-\omega_n/\omega)}$로 바꾸면 중심 이득과 편차 항이 분리돼요.

차단점은 $Q(\omega/\omega_n-\omega_n/\omega)=\pm1$인 두 양의 근이에요.

$\omega_H-\omega_L=\omega_n/Q$이고 $\omega_L\omega_H=\omega_n^2$예요.

---

<a id="p2"></a>

### P2. 반전력 주파수 비가 2인 Q

X15.12 · 연습문제 15.12

#### 주어진 조건

- 대역통과 응답의 상측 반전력 주파수 $\omega_2$가 하측 주파수 $\omega_1$의 2배이다.
- 예제 15.12의 식 (15.30)은 $\omega_{1,2}=\omega_0[\sqrt{1+1/(4Q^2)}\pm1/(2Q)]$이다. 작은 값이 하측, 큰 값이 상측 주파수이다.

#### 구할 것

- 이 조건을 만족하는 $Q$를 구한다.

#### 반전력 주파수의 비로 세운 첫 식

식 (15.30)에서 작은 값($-$)이 하측 $\omega_1$, 큰 값($+$)이 상측 $\omega_2$예요. 두 식을 나누면 $\omega_0$가 약분되어 $Q$만 남아요.

$$
\frac{\omega_2}{\omega_1}=\frac{\sqrt{1+\frac{1}{4Q^2}}+\frac{1}{2Q}}{\sqrt{1+\frac{1}{4Q^2}}-\frac{1}{2Q}}=2
$$

분모를 넘겨 정리하면 근호 항이 $\frac{1}{2Q}$의 3배가 돼요.

$$
\sqrt{1+\frac{1}{4Q^2}}=\frac{3}{2Q}
$$

$Q>0$이라 우변이 양수이므로 그대로 제곱할 수 있어요.

$$
1+\frac{1}{4Q^2}=\frac{9}{4Q^2}
$$

$$
Q^2=2
$$

$$
Q=\sqrt{2}\approx1.41
$$

검산: $\omega_1\omega_2=\omega_0^2$와 대역폭 $\omega_2-\omega_1=\omega_0/Q$에 $\omega_2=2\omega_1$을 넣으면 $\omega_0=\sqrt2\,\omega_1$, 대역폭 $=\omega_1$이라 $Q=\omega_0/(\omega_2-\omega_1)=\sqrt2$로 같아요.

**페이지 요약**

두 반전력 주파수의 비를 세우면 $\omega_0$가 약분되어 $Q$만의 식이 돼요.

$\omega_1\omega_2=\omega_0^2$, $\omega_2-\omega_1=\omega_0/Q$

$\omega_2/\omega_1=2$이면 $Q=\sqrt2\approx1.41$

---

<a id="p3"></a>

### P3. LC 탱크 임피던스의 양 끝 극한

E15.13 · 예제 15.13

#### 주어진 조건

- 대상은 병렬 LC 탱크이다.
- 본문 Fig 15.25(a)의 $L_1$과 $C_1$은 같은 두 단자 사이에 병렬 연결되어 있다.

#### 구할 것

- $\omega=0$과 $\omega=\infty$에서 탱크 임피던스가 0으로 가는 이유를 직관적으로 설명한다.

![그림 E15.13](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/c73af6d8e18a4323-fig15-25-a.png)

![위 도선과 아래 도선 사이에 인덕터 L1과 커패시터 C1이 나란히 연결돼요. 두 도선은 오른쪽 끝의 두 단자로 이어지고, 그 단자에서 왼쪽으로 들여다본 임피던스가 Z1이에요.](figures_문제설명_1202_Active_Filters/p3-fig-p3-tank.svg)

*같은 두 단자에 병렬로 걸린 $L_1$·$C_1$ 가지*

#### 가지 임피던스의 병렬

$L_1$과 $C_1$이 같은 두 단자 사이에 있으니 $Z_1$은 두 가지 임피던스(branch impedance)의 병렬이에요.

$$
Z_1=Z_L\parallel Z_C=\frac{Z_LZ_C}{Z_L+Z_C}
$$

한 가지가 0으로 가고 다른 가지가 크게 남으면 $Z_1\approx$ 작은 가지가 되어, 그 가지가 두 단자를 단락(short)해요.

㉠ $L_1$은 전류 변화에만 전압을 만들어서, 변하지 않는 직류(DC)에는 전압이 걸리지 않는 도선이에요.

$$
Z_L=j\omega L_1\to0\quad(\omega\to0)
$$

이때 $C_1$ 가지는 $|Z_C|=1/(\omega C_1)\to\infty$로 열려 있어요.

$$
Z_1\approx Z_L=j\omega L_1\to0
$$

㉡ $C_1$ 양단 전압은 순간적으로 바뀌지 못해서, 아주 빠른 신호에서는 양단 전압이 0에 머무는 도선이에요.

$$
Z_C=\frac{1}{j\omega C_1}\to0\quad(\omega\to\infty)
$$

이번에는 $L_1$ 가지가 빠른 전류 변화를 막아 $|Z_L|=\omega L_1\to\infty$로 열려 있어요.

$$
Z_1\approx Z_C=\frac{1}{j\omega C_1}\to0
$$

병렬식을 정리하면 두 극한이 한 식에서 함께 보여요.

$$
Z_1=\frac{j\omega L_1}{1-\omega^2L_1C_1}
$$

$\omega\to0$이면 분모가 1이라 분자 $j\omega L_1$을 따라 0, $\omega\to\infty$이면 $-\omega^2L_1C_1$이 분모를 지배해 $1/(j\omega C_1)$을 따라 0이에요. 그 사이 $\omega_0=1/\sqrt{L_1C_1}$에서는 분모가 0이라 두 가지 전류가 상쇄되고 $|Z_1|$이 가장 커요(손실 없으면 $\infty$).

손실 없는 이상 $L_1$, $C_1$ 기준으로, $\omega=0$에서는 **㉠ $L_1$이 DC 도선처럼 단락**되고 $\omega=\infty$에서는 **㉡ $C_1$이 고주파 도선처럼 단락**되어 두 단자가 묶이므로 양 끝에서 모두 $Z_1\to0$이에요.

$$
Z_1\big|_{\omega\to0}\approx j\omega L_1\to0
$$

$$
Z_1\big|_{\omega\to\infty}\approx\frac{1}{j\omega C_1}\to0
$$

**페이지 요약**

병렬 LC 탱크는 양 끝 주파수에서 한 가지가 단락되어 $Z_1\to0$이에요.

$Z_1=\dfrac{j\omega L_1}{1-\omega^2L_1C_1}$

$\omega\to0$: $L_1$이 도선, $Z_1\approx j\omega L_1\to0$

$\omega\to\infty$: $C_1$이 도선, $Z_1\approx 1/(j\omega C_1)\to0$

그 사이 $\omega_0=1/\sqrt{L_1C_1}$에서 $|Z_1|$이 최대예요.

---

<a id="p4"></a>

### P4. R1에 따른 RLC 탱크 극점 궤적

P15.14 · 장말문제 15.14

#### 주어진 조건

- Fig 15.26의 병렬 RLC 탱크에서 $L_1$, $C_1$은 일정하다.
- $R_1$을 매우 작은 값부터 매우 큰 값까지 변화시킨다.

#### 구할 것

- 회로 극점들의 위치를 복소평면에 그린다.

![그림 P15.14](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/8f2c7d6e657632d8-fig15-26.png)

![병렬 RLC 탱크. 위 도선과 아래 도선 사이에 왼쪽부터 R 1, C 1, L 1이 각각 세로로 걸려 있어요. 두 도선의 오른쪽 끝이 포트 단자이고, 포트 오른쪽에서 왼쪽을 향하는 화살표와 Z 2 라벨이 포트에서 들여다본 임피던스를 가리켜요.](figures_문제설명_1202_Active_Filters/p4-p4-rlc-tank.svg)

*포트에서 들여다본 병렬 RLC 탱크*

#### 병렬 어드미턴스에서 극점 방정식으로

㉠ $L_1$, $C_1$, $R_1$이 모두 포트의 같은 두 노드 사이에 걸려 있어 어드미턴스(admittance)를 그대로 더해요.

$$
\frac{1}{Z_2}=\frac{1}{L_1s}+C_1s+\frac{1}{R_1}
$$

$$
Z_2(s)=\frac{L_1s}{L_1C_1s^2+\dfrac{L_1}{R_1}s+1}
$$

극점은 분모의 두 근이에요. ㉡ $R_1$은 $s$의 1차 항에만 들어가므로 두 근의 곱 $\omega_0^2$는 고정되고, 감쇠를 정하는 $Q$만 $R_1$에 비례해서 변해요.

$$
s^2+\frac{\omega_0}{Q}s+\omega_0^2=0
$$

$$
\omega_0=\frac{1}{\sqrt{L_1C_1}}
$$

$$
Q=R_1\sqrt{\frac{C_1}{L_1}}
$$

$$
p_{1,2}=-\frac{\omega_0}{2Q}\pm\omega_0\sqrt{\frac{1}{4Q^2}-1}
$$

$Q\lt\frac12$이면 근호 안이 양수라 두 극점이 음의 실축 위에 있어요. $R_1\to0$에서는 한 극점이 원점 쪽으로, 다른 극점이 $-\infty$ 쪽으로 가요.

$$
p_1\approx-Q\omega_0=-\frac{R_1}{L_1}\to0^-
$$

$$
p_2\approx-\frac{\omega_0}{Q}=-\frac{1}{R_1C_1}\to-\infty
$$

근호 안이 0인 $Q=\frac12$에서 두 실수 극점이 만나요.

$$
R_1=\frac12\sqrt{\frac{L_1}{C_1}}
$$

$$
p_1=p_2=-\omega_0
$$

$Q\gt\frac12$이면 켤레 복소 극점이 되고, 곱이 $|p|^2=\omega_0^2$로 고정이라 반지름 $\omega_0$인 원 위에 있어요. 실수부만 $R_1$이 커질수록 0에 다가가요.

$$
|p_{1,2}|=\omega_0
$$

$$
\operatorname{Re}\,p_{1,2}=-\frac{\omega_0}{2Q}=-\frac{1}{2R_1C_1}
$$

![s 평면의 극점 궤적. 가로축은 실수축 시그마, 세로축은 허수축 j 오메가예요. 음의 실축 위에서 원점 쪽 극점은 왼쪽으로, 먼 왼쪽 극점은 오른쪽으로 움직여 마이너스 오메가 0에서 만나요. 그 뒤 두 극점은 원점을 중심으로 반지름 오메가 0인 왼쪽 반원을 따라 위아래로 갈라져 플러스 j 오메가 0과 마이너스 j 오메가 0으로 다가가요.](figures_문제설명_1202_Active_Filters/p4-svg2-p4-pole-locus.svg)

*화살표는 $R_1$이 커지는 방향이에요. ×는 $R_1\to\infty$의 극한 위치예요.*

**$R_1$을 키우면 두 극점은 음의 실축 위에서 서로 다가가 $R_1=\frac12\sqrt{L_1/C_1}$일 때 $-\omega_0$에서 만나고, 그 뒤 반지름 $\omega_0$인 왼쪽 반원을 따라 켤레로 갈라져 $R_1\to\infty$에서 $\pm j\omega_0$로 다가가요.**

$R_1\lt\frac12\sqrt{L_1/C_1}$이면 두 극점은 음의 실수이고, $R_1\gt\frac12\sqrt{L_1/C_1}$이면 켤레 복소 극점이 원 위에 있어요. 극점은 언제나 왼쪽 반평면에 있어요.

$$
|p_{1,2}|=\omega_0=\frac{1}{\sqrt{L_1C_1}}
$$

$$
\lim_{R_1\to\infty}p_{1,2}=\pm j\omega_0
$$

**페이지 요약**

$R_1$은 분모 $s$의 1차 항에만 있어 두 극점의 곱 $\omega_0^2=1/(L_1C_1)$은 그대로예요.

실축에서 만난 극점은 반지름 $\omega_0$인 원을 따라 $\pm j\omega_0$로 가요.

$$
Q=R_1\sqrt{\frac{C_1}{L_1}}
$$

$Q=\frac12$에서 $-\omega_0$ 중근, $Q\gt\frac12$이면 원 위의 켤레 복소 극점이에요.

---

<a id="p5"></a>

### P5. C1에 따른 RLC 탱크 극점 궤적

P15.15 · 장말문제 15.15

#### 주어진 조건

- 문제 15.14의 병렬 RLC 탱크에서 이번에는 $R_1,L_1$을 고정한다.
- $C_1$을 매우 작은 값부터 매우 큰 값까지 바꾼다.

#### 구할 것

- 두 극점의 위치가 어떻게 바뀌는지 복소평면에 그린다.

![그림 P15.15](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/8f2c7d6e657632d8-fig15-26.png)

![오른쪽 두 단자에서 Z2를 들여다봐요. 위 도선과 아래 도선 사이에 포트에 가까운 순서로 L1, C1, R1 세 가지가 병렬로 연결돼요.](figures_문제설명_1202_Active_Filters/p5-fig-p5-tank.svg)

*$R_1$, $L_1$ 고정, $C_1$만 바꾸는 병렬 탱크*

#### 극점 식에서 궤적으로

㉠ 세 가지가 같은 두 단자 사이에 병렬이라 어드미턴스(admittance)를 더해요.

$$
Y_2=\frac{1}{R_1}+\frac{1}{L_1s}+C_1s
$$

$$
Z_2=\frac{1}{Y_2}=\frac{L_1s}{L_1C_1s^2+\frac{L_1}{R_1}s+1}
$$

분모를 $L_1C_1$로 나누면 극점 방정식이에요. 영점 $s=0$은 $C_1$과 무관해요.

$$
s^2+\frac{1}{R_1C_1}s+\frac{1}{L_1C_1}=0
$$

$$
s_{1,2}=-\frac{1}{2R_1C_1}\pm\sqrt{\frac{1}{4R_1^2C_1^2}-\frac{1}{L_1C_1}}
$$

㉡ 바뀌는 소자는 $C_1$이에요. 근호 안이 0이 되는 $C_1$에서 두 극점이 만나요.

$$
C_{1,\mathrm{crit}}=\frac{L_1}{4R_1^2}
$$

$$
s_1=s_2=-\frac{1}{2R_1C_{1,\mathrm{crit}}}=-\frac{2R_1}{L_1}
$$

$C_1\lt C_{1,\mathrm{crit}}$이면 두 극점은 음의 실수예요. 근의 합과 곱으로 극한을 읽어요.

$$
s_1+s_2=-\frac{1}{R_1C_1}
$$

$$
s_1s_2=\frac{1}{L_1C_1}
$$

$C_1\to0$이면 $C_1$이 열려 한 극점은 $R_1C_1$ 시정수로 멀리 가고, 다른 극점은 $L_1$–$R_1$ 극점에 머물러요.

$$
s_1\approx-\frac{1}{R_1C_1}\to-\infty
$$

$$
s_2=\frac{s_1s_2}{s_1}\approx\frac{1/(L_1C_1)}{-1/(R_1C_1)}=-\frac{R_1}{L_1}
$$

$C_1$이 커지면 $s_1$은 $-\infty$에서 오른쪽으로, $s_2$는 $-R_1/L_1$에서 왼쪽으로 움직여 $-2R_1/L_1$에서 만나요.

$C_1\gt C_{1,\mathrm{crit}}$이면 $s=\sigma\pm j\omega$의 실수부와 크기가 모두 $C_1$로 정해져요.

$$
\sigma=-\frac{1}{2R_1C_1}
$$

$$
\sigma^2+\omega^2=|s|^2=\frac{1}{L_1C_1}
$$

첫 식의 $\frac{1}{C_1}=-2R_1\sigma$를 둘째 식에 넣어 $C_1$을 지우면 원이에요.

$$
\left(\sigma+\frac{R_1}{L_1}\right)^2+\omega^2=\left(\frac{R_1}{L_1}\right)^2
$$

$C_1\to\infty$이면 $\sigma\to0$, $|s|\to0$이라 두 극점은 원을 따라 원점으로 가고, 원점에서 $j\omega$축에 접하며 다가가요($Q=R_1\sqrt{C_1/L_1}$ 증가).

![복소평면에서 C1이 0에 가까울 때 한 극점은 음의 무한대, 다른 극점은 마이너스 R1 나누기 L1에 있어요. C1이 커지면 두 극점이 실수축을 따라 마이너스 2R1 나누기 L1에서 만나고, 이후 중심 마이너스 R1 나누기 L1, 반지름 R1 나누기 L1인 원을 위아래로 나눠 따라가 C1이 무한대일 때 원점으로 가요.](figures_문제설명_1202_Active_Filters/p5-svg2-fig-p5-locus.svg)

*화살표는 $C_1$이 커지는 방향, ×는 $C_1\to0$의 유한 극점과 중근, ○는 $C_1$과 무관한 영점이에요.*

**$C_1\lt\frac{L_1}{4R_1^2}$: 두 극점은 음의 실수축 위에 있고, $C_1\to0$에서 $-\infty$와 $-R_1/L_1$에서 출발해 $-2R_1/L_1$로 모여요.**

**$C_1\gt\frac{L_1}{4R_1^2}$: 켤레 복소 극점이 원 $\left(\sigma+\frac{R_1}{L_1}\right)^2+\omega^2=\left(\frac{R_1}{L_1}\right)^2$을 따라 원점으로 가요($C_1\to\infty$).**

**페이지 요약**

병렬 탱크 극점은 $s^2+\frac{s}{R_1C_1}+\frac{1}{L_1C_1}=0$이고, $C_1$만 키우면 실수축에서 만난 뒤 원을 따라 원점으로 가요.

경계: $C_1=\frac{L_1}{4R_1^2}$에서 중근 $-\frac{2R_1}{L_1}$.

작은 $C_1$: $s_1\approx-\frac{1}{R_1C_1}$, $s_2\approx-\frac{R_1}{L_1}$.

큰 $C_1$: 중심 $-\frac{R_1}{L_1}$, 반지름 $\frac{R_1}{L_1}$인 원.

---

<a id="p6"></a>

### P6. 이득이 1을 넘는 수동 RLC 저역 통과

E15.14 · 예제 15.14

#### 주어진 조건

- Fig 15.29의 전달 함수가 식 (15.47)로 주어진다.
- 식 (15.47)은 $H(s)=V_{out}/V_{in}=R_1/(R_1C_1L_1s^2+L_1s+R_1)$이다.

#### 구할 것

- 이 전달 함수가 어떻게 1보다 큰 전압 이득을 낼 수 있는지 설명한다.

![그림 E15.14](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/2a5641cd3f9be84d-fig15-29.png)

![입력 Vin에서 인덕터 L1을 직렬로 거쳐 출력 노드 Vout에 이르러요. 출력 노드와 접지 사이에 R1과 C1이 각각 연결되어 병렬이에요.](figures_문제설명_1202_Active_Filters/p6-fig-p6-rlc.svg)

*직렬 가지 $Z_S$와 병렬 가지 $Z_P$로 나눈 RLC 분압기*

#### 임피던스 분압과 리액턴스 상쇄

㉠ 입력과 출력 사이에 직렬로 놓인 $L_1$이 직렬 가지 $Z_S$예요.

$$
Z_S=sL_1
$$

㉡ $R_1$과 $C_1$은 둘 다 출력 노드와 접지 사이에 붙어 병렬 가지 $Z_P$가 돼요.

$$
Z_P=R_1\parallel\frac{1}{sC_1}=\frac{R_1}{1+sR_1C_1}
$$

$$
H(s)=\frac{Z_P}{Z_S+Z_P}=\frac{R_1}{R_1C_1L_1s^2+L_1s+R_1}
$$

$H(0)=1$이고 $s\to\infty$에서 0이라 저역 통과(low-pass)예요.

저항만으로 된 분압이면 $|Z_S+Z_P|\ge|Z_P|$라 이득이 1을 넘지 못해요. 여기서는 $s=j\omega$에서 $Z_S$의 리액턴스가 $+\omega L_1$이고 $Z_P$의 리액턴스는 음수(용량성)라 분모에서 서로 깎여요.

$$
Z_P(j\omega)=\frac{R_1(1-j\omega R_1C_1)}{1+\omega^2R_1^2C_1^2}
$$

$$
|H(j\omega)|=\frac{|Z_P|}{|Z_S+Z_P|}
$$

그래서 $|Z_S+Z_P|\lt |Z_P|$가 되는 주파수에서는 $|H|>1$이에요.

분모의 실수부가 0이 되는 $\omega_0$에서는 $L_1$과 $C_1$이 공진(resonance)해 분모에 $j\omega_0L_1$만 남아요.

$$
H(j\omega)=\frac{R_1}{R_1(1-\omega^2L_1C_1)+j\omega L_1}
$$

$$
\omega_0=\frac{1}{\sqrt{L_1C_1}}
$$

$$
|H(j\omega_0)|=\frac{R_1}{\omega_0L_1}=R_1\sqrt{\frac{C_1}{L_1}}=Q
$$

$x=\omega^2L_1C_1$로 두면 $|H(j\omega)|>1$은 분모 크기가 $R_1$보다 작다는 조건이에요.

$$
R_1^2(1-x)^2+\frac{L_1}{C_1}x\lt R_1^2
$$

$$
0\lt x\lt 2-\frac{L_1}{R_1^2C_1}=2-\frac{1}{Q^2}
$$

$$
0\lt \omega\lt \omega_0\sqrt{2-\frac{1}{Q^2}}
$$

이 구간이 비지 않으려면 $Q>1/\sqrt2$여야 해요. $Q=1/\sqrt2$(Butterworth)에서는 구간이 사라져 이득이 1을 넘지 않고 평탄해요.

**$Q=R_1\sqrt{C_1/L_1}>1/\sqrt2$이면 $0\lt \omega\lt \omega_0\sqrt{2-1/Q^2}$에서 $L_1$의 유도성 리액턴스와 $R_1\parallel C_1$의 용량성 리액턴스가 상쇄돼 $|Z_S+Z_P|\lt |Z_P|$가 되므로 $|H(j\omega)|>1$이에요.**

$$
|H(j\omega_0)|=Q=R_1\sqrt{\frac{C_1}{L_1}}
$$

수동 회로라 전력 이득은 없고, $L_1$과 $C_1$ 사이를 오가는 저장 에너지로 출력 전압만 커져요.

**페이지 요약**

$L_1$의 유도성 리액턴스와 $R_1\parallel C_1$의 용량성 리액턴스가 분모에서 상쇄되면 수동 분압기도 전압 이득이 1을 넘어요.

$$
H(s)=\frac{Z_P}{Z_S+Z_P}
$$

$$
|H(j\omega_0)|=Q=R_1\sqrt{\frac{C_1}{L_1}}
$$

$Q>1/\sqrt2$이면 피킹(peaking)이 생기고, 전력 이득은 없어요.

---

<a id="p7"></a>

### P7. 피크 주파수와 고유 주파수의 이득

X15.14 · 연습문제 15.14

#### 주어진 조건

- 예제 15.14의 식 (15.47)은 $H(s)=V_{out}/V_{in}=R_1/(R_1C_1L_1s^2+L_1s+R_1)$이다.
- $Q>1/\sqrt2$에서 $\omega_a^2=1/(L_1C_1)-1/(2R_1^2C_1^2)$로 피크의 주파수를 정한다.

#### 구할 것

- $\omega_a$와 $1/\sqrt{L_1C_1}$에서 각각의 이득을 비교한다.

![그림 X15.14](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/2a5641cd3f9be84d-fig15-29.png)

![입력 Vin에서 직렬 인덕터 L1을 지나 출력 노드 Vout에 닿아요. 출력 노드에서 저항 R1과 커패시터 C1이 각각 접지로 병렬 연결돼요.](figures_문제설명_1202_Active_Filters/p7-fig-p7-divider.svg)

*직렬 $L_1$과 출력 노드의 병렬 $R_1\parallel C_1$이 만드는 분압기*

#### 표준 2차형으로 바꾼 뒤 두 주파수에서 크기 비교

㉠ 직렬 $L_1$이 $Z_S=L_1s$, ㉡ 출력 노드의 $R_1\parallel C_1$이 $Z_P$인 분압이라 식 (15.47)의 분자·분모를 $R_1$로 나눠 상수항을 1로 맞춰요.

$$
H(s)=\frac{1}{L_1C_1s^2+\dfrac{L_1}{R_1}s+1}
$$

$s^2/\omega_n^2+s/(Q\omega_n)+1$과 계수를 맞추면 고유 주파수와 $Q$가 나와요.

$$
\omega_n=\frac{1}{\sqrt{L_1C_1}}
$$

$$
Q=\frac{R_1}{\omega_nL_1}=R_1\sqrt{\frac{C_1}{L_1}}
$$

$s=j\omega$를 넣으면 분모의 실수부와 허수부가 갈라져요.

$$
|H(j\omega)|^2=\frac{1}{\left(1-\dfrac{\omega^2}{\omega_n^2}\right)^2+\dfrac{\omega^2}{Q^2\omega_n^2}}
$$

$\omega=\omega_n$에서는 실수부가 0이 되어 허수부만 남아요.

$$
|H(j\omega_n)|=Q=R_1\sqrt{\frac{C_1}{L_1}}
$$

주어진 $\omega_a^2$를 $Q$로 쓰면 $\omega_a^2=\omega_n^2\left(1-\frac{1}{2Q^2}\right)$이라 $1-\omega_a^2/\omega_n^2=1/(2Q^2)$이에요. 이를 분모에 대입해요.

$$
\left(\frac{1}{2Q^2}\right)^2+\frac{1}{Q^2}\left(1-\frac{1}{2Q^2}\right)=\frac{1}{Q^2}-\frac{1}{4Q^4}
$$

$$
|H(j\omega_a)|=\frac{Q}{\sqrt{1-\dfrac{1}{4Q^2}}}=\frac{2R_1^2C_1}{\sqrt{L_1\left(4R_1^2C_1-L_1\right)}}
$$

검산: $Q\to1/\sqrt2$이면 $\omega_a\to0$이고 $|H(j\omega_a)|\to1$로 직류 이득과 같아져요.

$Q>1/\sqrt2$에서 두 이득은 다음과 같고, 피크가 고유 주파수보다 낮은 주파수($\omega_a<\omega_n$)에서 더 크게 나와요.

$$
|H(j\omega_n)|=Q=R_1\sqrt{\frac{C_1}{L_1}}
$$

$$
|H(j\omega_a)|=\frac{Q}{\sqrt{1-1/(4Q^2)}}
$$

$$
\frac{|H(j\omega_a)|}{|H(j\omega_n)|}=\frac{1}{\sqrt{1-1/(4Q^2)}}>1
$$

$Q\gg1$이면 비가 $\approx1+1/(8Q^2)\approx1$이라 두 이득 모두 $\approx Q$로 거의 같아요.

**페이지 요약**

분압식을 $1/(s^2/\omega_n^2+s/(Q\omega_n)+1)$로 정리하면 $\omega_n$에서 이득이 정확히 $Q$이고, 피크는 그보다 낮은 $\omega_a$에서 조금 더 커요.

$Q=R_1\sqrt{C_1/L_1}$

$|H(j\omega_n)|=Q$

$|H(j\omega_a)|=Q/\sqrt{1-1/(4Q^2)}$ ($Q>1/\sqrt2$)

---

<a id="p8"></a>

### P8. 두 RLC 저역 통과의 고주파 감쇠

E15.15 · 예제 15.15

#### 주어진 조건

- Fig 15.30은 입력과 출력 사이에 병렬 RL, 출력과 접지 사이에 커패시터를 둔다. 비교할 Fig 15.29는 직렬 L 다음에 접지로 병렬 RC를 둔다.

#### 구할 것

- Fig 15.30이 Fig 15.29보다 덜 유용한 이유를 설명한다.

![그림 E15.15](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/d3b91b8c26d9e60e-fig15-30.png)

![그림 E15.15](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/2a5641cd3f9be84d-fig15-29.png)

![입력 Vin에서 R1과 L1이 병렬로 묶인 직렬 가지를 지나 출력 Vout에 이어져요. 출력 노드에서 C1이 접지로 연결돼요.](figures_문제설명_1202_Active_Filters/p8-fig-p8-rl-series.svg)

*Fig 15.30: 직렬 가지 $Z_S=R_1\parallel sL_1$, 분로 $Z_P=1/(sC_1)$*

#### 직렬 가지가 고주파에서 멈추는 곳

㉠ 고주파에서 $sL_1$이 커져 $L_1$은 개방처럼 되고, 직렬 가지(series branch) $Z_S$는 $R_1$에서 더 커지지 않아요. 남는 회로는 $R_1$–$C_1$ 1차 RC 저역 통과(low-pass)예요.

$$
Z_S=R_1\parallel sL_1=\frac{sL_1R_1}{R_1+sL_1}\ \xrightarrow{\ \omega\to\infty\ }\ R_1
$$

㉡ 출력에서 접지로 가는 분로(shunt)는 $C_1$ 하나라 $Z_P=1/(sC_1)$로 두고 분압식에서 출발해요.

$$
H_{30}(s)=\frac{Z_P}{Z_S+Z_P}=\frac{1}{1+sC_1Z_S}
$$

$$
H_{30}(s)=\frac{1+sL_1/R_1}{1+sL_1/R_1+s^2L_1C_1}
$$

고주파에서는 분자의 $sL_1/R_1$과 분모의 $s^2L_1C_1$만 남아 1차로만 떨어져요.

$$
|H_{30}(j\omega)|\approx\frac{1}{\omega R_1C_1}\quad(-20\ \mathrm{dB/dec})
$$

Fig 15.29는 $L_1$이 직렬이고 $R_1\parallel C_1$이 분로라, 고주파에서 $Z_S=sL_1$은 계속 커지고 $Z_P$는 $1/(sC_1)$로 작아져요.

$$
H_{29}(s)=\frac{Z_P}{sL_1+Z_P}=\frac{1}{1+sL_1/R_1+s^2L_1C_1}
$$

$$
|H_{29}(j\omega)|\approx\frac{1}{\omega^2L_1C_1}\quad(-40\ \mathrm{dB/dec})
$$

분모가 같아 두 회로의 극점($\omega_0=1/\sqrt{L_1C_1}$, $Q=R_1\sqrt{C_1/L_1}$)은 같아요. 차이는 Fig 15.30에만 있는 영점(zero) $s=-R_1/L_1$ 하나예요.

$$
\frac{H_{30}(s)}{H_{29}(s)}=1+\frac{sL_1}{R_1}
$$

**답:** 두 회로의 극점은 같지만, Fig 15.30은 고주파에서 $L_1$이 개방되어 $R_1C_1$ 1차 저역 통과로 남고 영점 $s=-R_1/L_1$이 생겨요. 그래서 저지 대역(stopband) 감쇠가 $1/(\omega R_1C_1)$($-20$ dB/dec)에 그치고, Fig 15.29는 $1/(\omega^2L_1C_1)$($-40$ dB/dec)로 떨어져요. $\omega\gg R_1/L_1$에서 Fig 15.30의 출력이 약 $\omega L_1/R_1$배 크게 새므로 2차 저역 통과 필터로서 덜 유용해요.

**페이지 요약**

고주파에서 직렬 가지가 계속 커지는지 보면 저역 통과의 감쇠 차수가 보여요.

Fig 15.30: $L_1$ 개방 → $Z_S\to R_1$, $|H_{30}|\approx1/(\omega R_1C_1)$ ($-20$ dB/dec)

Fig 15.29: $Z_S=sL_1$, $|H_{29}|\approx1/(\omega^2L_1C_1)$ ($-40$ dB/dec)

극점은 같고 $H_{30}/H_{29}=1+sL_1/R_1$, 영점 $-R_1/L_1$이 차이예요.

---

<a id="p9"></a>

### P9. L과 C를 맞바꾼 분배기 응답

X15.15 · 연습문제 15.15

#### 주어진 조건

- Fig 15.30의 $L_1$과 $C_1$의 위치를 바꾼다.
- 교환 뒤 입력과 출력 사이에는 $R_1$과 $C_1$이 병렬이고 출력과 접지 사이에 $L_1$이 연결된다.

#### 구할 것

- 교환 뒤의 주파수 응답 유형을 판별한다.

![그림 X15.15](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/d3b91b8c26d9e60e-fig15-30.png)

![입력 Vin에서 출력 Vout까지 R1과 C1이 병렬로 연결된 직렬 가지가 있고, 출력 노드와 접지 사이에 L1이 연결돼요.](figures_문제설명_1202_Active_Filters/p9-fig-p9-swapped.svg)

*$L_1$과 $C_1$을 맞바꾼 회로: 직렬 가지 $R_1\parallel C_1$, 출력–접지 가지 $L_1$*

#### 두 가지 임피던스의 분압

㉠ 입력과 출력 사이에서 $R_1$과 $C_1$이 병렬이라 한 임피던스(impedance)로 묶어요.

$$
Z_1=R_1\parallel\frac{1}{sC_1}=\frac{R_1}{1+sR_1C_1}
$$

㉡ 출력과 접지 사이에는 $L_1$ 하나($Z_2=sL_1$)이고 출력에 부하가 없으니 $Z_1$과 $Z_2$의 분압이에요.

$$
\frac{V_{out}}{V_{in}}=\frac{sL_1}{sL_1+Z_1}
$$

$Z_1$을 넣고 분자·분모에 $1+sR_1C_1$을 곱해 정리해요.

$$
\begin{aligned}\frac{V_{out}}{V_{in}}&=\frac{sL_1(1+sR_1C_1)}{R_1L_1C_1s^2+L_1s+R_1}\\&=\frac{s\left(s+\frac{1}{R_1C_1}\right)}{s^2+\frac{s}{R_1C_1}+\frac{1}{L_1C_1}}\end{aligned}
$$

저주파에서는 $L_1$이 출력을 접지로 단락해 출력이 0으로 가요. 분자의 영점 $s=-1/(R_1C_1)$ 때문에 저역 기울기는 +40이 아니라 +20 dB/dec예요.

$$
\left.\frac{V_{out}}{V_{in}}\right|_{s\to0}\approx\frac{sL_1}{R_1}\to0
$$

고주파에서는 $C_1$이 $R_1$을 단락하고 $L_1$은 개방이라 입력이 그대로 출력돼요. 교환 전 회로는 양 끝이 반대(1 → 0)인 저역통과였어요.

$$
\left.\frac{V_{out}}{V_{in}}\right|_{s\to\infty}\to1
$$

**답: 고역통과 필터(high-pass filter)**예요. 분모는 2차이고 응답은 아래와 같아요.

$$
\frac{V_{out}}{V_{in}}=\frac{s\left(s+\frac{1}{R_1C_1}\right)}{s^2+\frac{s}{R_1C_1}+\frac{1}{L_1C_1}}
$$

$$
\omega_0=\frac{1}{\sqrt{L_1C_1}}
$$

$$
Q=R_1\sqrt{\frac{C_1}{L_1}}
$$

**페이지 요약**

$L_1$과 $C_1$을 맞바꾸면 직렬 $R_1\parallel C_1$, 접지 쪽 $L_1$의 분압이 되어 고역통과 필터가 돼요.

$$
\frac{V_{out}}{V_{in}}=\frac{sL_1}{sL_1+R_1\parallel\frac{1}{sC_1}}
$$

$\omega\to0$: $L_1$ 단락으로 0, $\omega\to\infty$: $C_1$이 $R_1$을 단락해 1이에요.

분자 영점이 $s=0$과 $s=-1/(R_1C_1)$이라 저역 기울기는 +20 dB/dec예요.

---

<a id="p10"></a>

### P10. 커패시터를 잘못 단 Sallen-Key

P15.18 · 장말문제 15.18

#### 주어진 조건

- 학생이 Fig 15.60처럼 SK 필터를 잘못 구성했다.

#### 구할 것

- 전달 함수를 구하고 이 회로가 유용하지 않은 이유를 설명한다.

![그림 P15.18](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/b1bce883f4a963ef-fig15-60.png)

![입력 V_in이 R1을 거쳐 노드 X로 가고, X에서 C2가 접지로 내려가요. X에서 R2를 거쳐 노드 P가 연산 증폭기의 플러스 입력에 연결돼요. C1은 노드 P와 출력 V_out 사이에 걸려 있고, 출력은 마이너스 입력으로 되돌아가 단위 이득 팔로워를 이뤄요.](figures_문제설명_1202_Active_Filters/p10-fig-p10-wrong-sk.svg)

*$C_1$이 + 입력 노드 P와 출력 사이에 걸린 원 회로(이상 연산 증폭기)*

#### 전달 함수와 쓸모없는 이유

㉠ 출력이 − 입력에 묶인 단위 이득 팔로워(unity-gain buffer)라 $V_{out}=V_P$예요. $C_1$은 같은 전압인 P와 출력 사이에 걸려 전류가 흐르지 않아요.

$$
I_{C1}=sC_1(V_{out}-V_P)=0
$$

+ 입력도 전류를 받지 않으니 $R_2$ 전류가 0이고 전압 강하가 없어요.

$$
I_{R2}=0\ \Rightarrow\ V_P=V_X
$$

㉡ 노드 X에서 빠지는 전류는 $C_2$뿐이라 $R_1$과 $C_2$만의 분압이 남아요.

$$
\frac{V_X}{V_{in}}=\frac{1/(sC_2)}{R_1+1/(sC_2)}=\frac{1}{1+sR_1C_2}
$$

$$
\frac{V_{out}}{V_{in}}=\frac{V_X}{V_{in}}\cdot\frac{V_P}{V_X}\cdot\frac{V_{out}}{V_P}=\frac{1}{1+sR_1C_2}
$$

$$
\boxed{\frac{V_{out}}{V_{in}}(s)=\frac{1}{1+sR_1C_2}}
$$

**유용하지 않은 이유:** $C_1$과 $R_2$가 전달 함수에서 사라져 극점이 $\omega_p=1/(R_1C_2)$ 하나뿐인 1차 저역 통과(low-pass)예요. 복소 극점이 없어 $Q$나 2차 감쇠(−40 dB/dec)를 만들 수 없고, 수동 $R_1C_2$ 뒤에 버퍼를 단 것과 같아요. 올바른 Sallen-Key는 $C_1$을 $R_1$–$R_2$ 사이 노드 X에서 출력으로 걸어 양귀환(positive feedback)으로 복소 극점을 만들어요.

**페이지 요약**

팔로워 출력과 + 입력 사이에 건 $C_1$은 양단 전압이 같아 전류가 0이라 회로가 1차 RC 저역 통과로 줄어요.

$$
\frac{V_{out}}{V_{in}}=\frac{1}{1+sR_1C_2}
$$

$C_1$은 노드 X(두 저항 사이)에서 출력으로 걸어야 복소 극점이 생겨요.

---

<a id="p11"></a>

### P11. Sallen-Key 고역 통과의 R1과 Q

2023-1_기말-Q4 · 기출 4

#### 주어진 조건

- 그림의 회로를 이용해 2차 high-pass filter를 설계
- 이상적인 op amp로 가정
- (2) 전용: Biquad filter에서 $C_1 = C_2 = 1\ \text{pF}$, $R_2 = 10\ \text{k}\Omega$으로 설계
- (2) 전용: 목표 $\omega_n = 50\ \text{M rad/s}$ ($\approx 2\pi \times 8\ \text{MHz}$)

#### 구할 것

- (1) 회로의 전달함수 $V_{out}/V_{in}$을 $R_1$, $R_2$, $C_1$, $C_2$로 나타낸 식
- (2) $\omega_n = 50\ \text{M rad/s}$가 되도록 하는 $R_1$ 값, 그리고 2차 filter의 $Q$ 값

![그림 2023-1_기말-Q4](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/0553f32b61342682-fig-Q4.png)

<details><summary>원문 보기</summary>

다음 회로를 이용한 2차 high-pass filter를 설계한다. 단, 이상적인 op amp를 가정한다.

(1) 회로의 전달함수($V_{out}/V_{in}$)를 $R_1$, $R_2$, $C_1$, $C_2$에 관한 식으로 구하시오.

(2) Biquad filter에서, $C_1 = C_2 = 1\ \text{pF}$, $R_2 = 10\ \text{K}\Omega$으로 설계한다. $\omega_n = 50\ \text{M rad/s}$ ($\approx 2\pi \times 8\ \text{MHz}$)가 되도록 $R_1$ 값을 구하고, 2차 filter의 $Q$ 값을 구하시오.

</details>

![입력 전압원 Vin에서 C1을 거쳐 노드 X, 다시 C2를 거쳐 노드 P로 이어져요. P에서 R1이 접지로 내려가고 P는 op amp의 + 입력이에요. X에서 R2가 위로 돌아 출력 노드 Vout에 연결돼요. op amp의 − 입력은 출력에 직접 연결된 단위 이득 버퍼예요.](figures_문제설명_1202_Active_Filters/p11-fig-p11-sallen-key.svg)

*출력이 − 입력에 바로 연결된 단위 이득 버퍼와 두 노드 X, P*

#### (1) 전달함수 $V_{out}/V_{in}$

㉠ 출력이 − 입력에 바로 연결된 단위 이득 버퍼(unity-gain buffer)라 $V_P=V_{out}$이고, 이상적인 op amp의 + 입력으로는 전류가 들어가지 않아요. 선형 회로이므로 기준을 $V_P=V_{out}=1$로 두면 $V_{out}/V_{in}=1/V_{in}$이에요.

㉡ P 노드 KCL에서 $C_2$를 지난 전류가 모두 $R_1$으로 흘러요.

$$
sC_2\left(V_X-1\right)=\frac{1}{R_1}
$$

$$
V_X=1+\frac{1}{sR_1C_2}
$$

㉢ X 노드 KCL에서 $C_1$으로 들어오는 전류가 $C_2$와 $R_2$로 나가는 전류의 합이에요. $C_2$ 전류 $1/R_1$과 $V_X-1=1/(sR_1C_2)$를 그대로 대입해요.

$$
sC_1\left(V_{in}-V_X\right)=\frac{1}{R_1}+\frac{V_X-1}{R_2}=\frac{1}{R_1}+\frac{1}{sR_1R_2C_2}
$$

$V_X=1+\dfrac{1}{sR_1C_2}$를 넘겨 정리한 뒤 양변에 $sR_1R_2C_2$를 곱해요.

$$
sC_1V_{in}=sC_1+\frac{C_1+C_2}{R_1C_2}+\frac{1}{sR_1R_2C_2}
$$

$$
s^2R_1R_2C_1C_2\,V_{in}=s^2R_1R_2C_1C_2+sR_2\left(C_1+C_2\right)+1
$$

$$
\frac{V_{out}}{V_{in}}=\frac{s^2R_1R_2C_1C_2}{s^2R_1R_2C_1C_2+sR_2\left(C_1+C_2\right)+1}
$$

분자가 $s^2$라 DC에서 0, 고주파에서 1로 가는 2차 high-pass예요.

#### (2) $\omega_n=50\ \mathrm{M\,rad/s}$가 되는 $R_1$과 $Q$

(1)의 분모를 $R_1R_2C_1C_2$로 나눠 $s^2+\dfrac{\omega_n}{Q}s+\omega_n^2$과 비교해요.

$$
\omega_n^2=\frac{1}{R_1R_2C_1C_2}
$$

$$
\frac{\omega_n}{Q}=\frac{R_2\left(C_1+C_2\right)}{R_1R_2C_1C_2}=\omega_n^2R_2\left(C_1+C_2\right)
$$

$$
Q=\frac{1}{\omega_nR_2\left(C_1+C_2\right)}
$$

kΩ·pF = ns이므로 시정수로 계산해요. 원문 근삿값 $2\pi\times8\ \mathrm{MHz}$ 대신 정확한 $50\ \mathrm{M\,rad/s}$를 써요.

$$
\frac{1}{\omega_n}=\frac{1}{50\ \mathrm{M\,rad/s}}=20\ \mathrm{ns}
$$

$$
R_2C_1=10\ \mathrm{k\Omega}\cdot1\ \mathrm{pF}=10\ \mathrm{ns}
$$

$$
R_1C_2=\frac{\left(1/\omega_n\right)^2}{R_2C_1}=\frac{\left(20\ \mathrm{ns}\right)^2}{10\ \mathrm{ns}}=40\ \mathrm{ns}
$$

$$
R_1=\frac{40\ \mathrm{ns}}{1\ \mathrm{pF}}=40\ \mathrm{k\Omega}
$$

검산: $\sqrt{R_1C_2\cdot R_2C_1}=\sqrt{40\ \mathrm{ns}\cdot10\ \mathrm{ns}}=20\ \mathrm{ns}$라 $\omega_n=50\ \mathrm{M\,rad/s}$가 맞아요.

$$
Q=\frac{1/\omega_n}{R_2\left(C_1+C_2\right)}=\frac{20\ \mathrm{ns}}{10\ \mathrm{k\Omega}\cdot2\ \mathrm{pF}}=\frac{20\ \mathrm{ns}}{20\ \mathrm{ns}}=1
$$

$$
R_1=40\ \mathrm{k\Omega}
$$

$$
Q=1
$$

**페이지 요약**

단위 이득 버퍼라 $V_P=V_{out}$, P 노드 전류 관계를 X 노드 KCL에 넣으면 2차 high-pass가 나와요.

$$
H(s)=\frac{s^2R_1R_2C_1C_2}{s^2R_1R_2C_1C_2+sR_2(C_1+C_2)+1}
$$

$$
\omega_n=\frac{1}{\sqrt{R_1R_2C_1C_2}}
$$

$$
Q=\frac{1}{\omega_nR_2(C_1+C_2)}
$$

$1/\omega_n=20\ \mathrm{ns}$, $R_2C_1=10\ \mathrm{ns}$ → $R_1=40\ \mathrm{k\Omega}$, $Q=1$이에요.

---

원 문제·정리노트·PDF는 보존해요.
