# 전자회로2 복습 1204 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 이득 K를 갖는 Sallen-Key 전달 함수](#p1)
  - [P2. 소자값이 같은 Sallen-Key의 복소 극점](#p2)
  - [P3. R3=R4인 Sallen-Key의 극점 주파수](#p3)
  - [P4. 단위 이득 Sallen-Key의 소자별 극점 궤적](#p4)
  - [P5. 미분기로 만든 바이쿼드 블록도](#p5)
  - [P6. KHN 대역 통과 전달 함수와 R5·R6 설계](#p6)
  - [P7. R5를 뺀 KHN의 전달 함수](#p7)
  - [P8. Tow-Thomas 저역 통과 전달 함수](#p8)
  - [P9. Tow-Thomas의 ω_n과 Q 따로 조절](#p9)
  - [P10. Tow-Thomas에서 같은 소자값의 가능 여부](#p10)
  - [P11. Tow-Thomas 저주파 이득 R4/R1의 직관](#p11)
  - [P12. 노턴 등가로 본 Tow-Thomas의 R1](#p12)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 이득 K를 갖는 Sallen-Key 전달 함수

2021-1_기말-Q6 · 기출 6

#### 주어진 조건

- 그림의 회로를 이용한 2차 filter를 설계
- 이상적인 op amp로 가정
- 소자 값은 주어지지 않음

#### 구할 것

- 회로의 전달 함수 $V_{out}/V_{in}$을 $R_1$, $R_2$, $R_3$, $R_4$, $C_1$, $C_2$로 나타낸 식

![그림 2021-1_기말-Q6](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/aeac88ab0d2c9225-fig-Q6.png)

<details><summary>원문 보기</summary>

다음 회로를 이용한 2차 filter를 설계한다. 회로의 전달함수($V_{out}/V_{in}$)를 $R_1$, $R_2$, $R_3$, $R_4$, $C_1$, $C_2$에 관한 식으로 구하시오. 단, 이상적인 op amp를 가정한다.

</details>

![입력 전압원 Vin에서 R1을 거쳐 노드 Y, 다시 R2를 거쳐 노드 X로 이어져요. X에서 C2가 접지로 내려가고 X는 op amp의 + 입력이에요. Y에서 C1이 위로 돌아 출력 노드 Vout에 연결돼요. op amp의 − 입력은 R3를 거쳐 출력에, R4를 거쳐 접지에 연결돼요.](figures_문제설명_1204_Biquad_Filters/p1-fig-p1-sallen-key-gain.svg)

*R3·R4가 비반전 증폭기를 이루고, C1이 Y와 출력 사이를 잇는 Sallen-Key 회로*

#### 전달함수 $V_{out}/V_{in}$

op amp의 + 입력이 X라서 X 노드를 거쳐 두 인자의 곱으로 나눠요.

$$
\frac{V_{out}}{V_{in}}=\frac{V_X}{V_{in}}\cdot\frac{V_{out}}{V_X}
$$

㉠ 이상적인 op amp라 − 입력 전압이 $V_X$와 같고, − 입력으로 전류가 들어가지 않아 $R_3$·$R_4$는 출력 전압의 분압기예요. 그래서 $R_3$·$R_4$와 op amp는 비반전 증폭기(non-inverting amplifier)예요.

$$
V_X=\frac{R_4}{R_3+R_4}V_{out}
$$

$$
K=\frac{V_{out}}{V_X}=1+\frac{R_3}{R_4}\ [\mathrm{V/V}]
$$

선형 회로이므로 기준 노드를 $V_X=1$로 두면 $V_{out}=K$이고, 목표 전달함수는 $\dfrac{V_{out}}{V_{in}}=\dfrac{K}{V_{in}}$이에요.

㉡ + 입력으로도 전류가 들어가지 않아 $R_2$를 지난 전류가 모두 $C_2$로 흘러요. X 노드 KCL에 $V_X=1$을 넣어요.

$$
\frac{V_Y-1}{R_2}=sC_2
$$

$$
V_Y=1+sR_2C_2
$$

㉢ Y 노드 KCL에서는 $R_1$으로 들어온 전류가 $R_2$와 $C_1$ 두 가지로 나가요. $C_1$의 다른 끝은 출력($V_{out}=K$)이라 양단 전압이 $V_Y-K$예요.

$$
\frac{V_{in}-V_Y}{R_1}=\frac{V_Y-1}{R_2}+sC_1\left(V_Y-K\right)
$$

앞에서 구한 $\dfrac{V_Y-1}{R_2}=sC_2$와 $V_Y=1+sR_2C_2$를 그대로 넣고 양변에 $R_1$을 곱해요.

$$
\begin{aligned}V_{in}&=(1+sR_2C_2)+sR_1C_2\\&\quad+sR_1C_1\bigl((1-K)+sR_2C_2\bigr)\end{aligned}
$$

$V_{in}$이 곧 분모 $D(s)$예요. $s$의 차수별로 모아요.

$$
\begin{aligned}D(s)=V_{in}&=s^2R_1R_2C_1C_2\\&\quad+s(R_1+R_2)C_2\\&\quad+s(1-K)R_1C_1+1\end{aligned}
$$

$V_{out}/V_{in}=K/V_{in}=K/D(s)$에 $1-K=-R_3/R_4$를 넣어요.

$$
\frac{V_{out}}{V_{in}}=\frac{K}{V_{in}}=\frac{K}{D(s)}
$$

검산: $s=0$이면 커패시터가 개방돼 $V_X=V_{in}$이므로 DC 이득이 $K$여야 하고, $D(0)=1$이라 식도 $K$가 돼요.

$$
\frac{V_{out}}{V_{in}}=\frac{1+\dfrac{R_3}{R_4}}{D(s)}
$$

$$
\begin{aligned}D(s)&=s^2R_1R_2C_1C_2\\&\quad+s(R_1+R_2)C_2\\&\quad-s\frac{R_3}{R_4}R_1C_1+1\end{aligned}
$$

분자가 상수라 DC 이득 $1+R_3/R_4$인 2차 low-pass예요.

**페이지 요약**

$V_X=1$, $V_{out}=K$로 기준을 두고 X·Y 노드 KCL을 차례로 정리하면 $V_{in}$이 곧 분모 $D(s)$예요.

$$
K=1+\frac{R_3}{R_4}
$$

$$
H(s)=\frac{K}{D(s)}
$$

$$
\begin{aligned}D(s)&=s^2R_1R_2C_1C_2\\&\quad+s(R_1+R_2)C_2\\&\quad+s(1-K)R_1C_1+1\end{aligned}
$$

$C_1$은 출력에 걸려 있어 Y 노드 KCL에서 양단 전압이 $V_Y-V_{out}$이에요.

---

<a id="p2"></a>

### P2. 소자값이 같은 Sallen-Key의 복소 극점

E15.17 · 예제 15.17

#### 주어진 조건

- Fig 15.34의 일반적인 SK 회로에서 $R_1=R_2$, $C_1=C_2$로 둔다.
- 식 (15.66)의 전달 함수는 $\dfrac{V_{out}}{V_{in}}=\dfrac{K}{R_1R_2C_1C_2s^2+[(R_1+R_2)C_2-(K-1)R_1C_1]s+1}$, $K=1+R_3/R_4$이다.

#### 구할 것

- 이 필터가 복소 극점을 갖는지 판별한다.

![그림 E15.17](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/408cb446aa477f53-fig15-34.png)

![입력 전압원 Vin이 R1을 거쳐 노드 Y, 다시 R2를 거쳐 노드 X로 이어져요. X에서 C2가 접지로 내려가고 X는 연산 증폭기의 + 입력이에요. C1은 노드 Y와 출력 Vout 사이에 걸려 있어요. 출력에서 R3를 거쳐 − 입력 노드로 돌아오고, 그 노드에서 R4가 접지로 내려가 비반전 증폭기를 이뤄요.](figures_문제설명_1204_Biquad_Filters/p2-fig-p2-general-sk.svg)

*$C_1$이 Y와 출력 사이에 걸리고 $R_3$, $R_4$가 이득 $K$를 정하는 원 회로(이상 연산 증폭기)*

#### 복소 극점 판별

㉡ $R_3$, $R_4$는 비반전 증폭기(non-inverting amplifier)의 분압이라 $K$는 1보다 작아질 수 없어요.

$$
K=1+\frac{R_3}{R_4}\ge1
$$

㉠ $C_1$은 Y를 출력에 묶는 양귀환(positive feedback) 경로라 $s$ 계수(감쇠 항)에서 $(K-1)R_1C_1$을 빼요. $R_1=R_2=R$, $C_1=C_2=C$이면 수동 항 $(R_1+R_2)C_2=2RC$에서 $(K-1)RC$가 빠져요.

$$
D(s)=R^2C^2s^2+(3-K)RCs+1
$$

2차 표준형 $s^2/\omega_n^2+s/(\omega_nQ)+1$과 비교해요.

$$
\omega_n=\frac{1}{RC}
$$

$$
Q=\frac{1}{3-K}
$$

극점이 복소수가 되려면 분모 판별식(discriminant)이 음수여야 해요.

$$
\Delta=(3-K)^2R^2C^2-4R^2C^2=(K-1)(K-5)R^2C^2
$$

$\Delta\lt0$은 $1\lt K\lt5$, 곧 $Q\gt1/2$와 같아요. $K=1$(단위 이득 버퍼)이면 $\Delta=0$이라 $D(s)=(1+sRC)^2$, $-1/(RC)$의 실수 중근이에요.

극점의 실수부가 $-(3-K)/(2RC)$라 왼쪽 반평면(LHP)에 있으려면 $K\lt3$이어야 해요. $3\le K\lt5$의 복소 극점은 $j\omega$ 축 위나 오른쪽 반평면이라 필터로 쓸 수 없어요.

**판별:** $K\gt1$($R_3/R_4\gt0$)이면 복소 극점을 가져요. 정확한 범위는 다음과 같아요.

$$
1\lt K\lt5\ \Leftrightarrow\ 0\lt\frac{R_3}{R_4}\lt4
$$

$$
s_{p1,2}=\frac{-(3-K)\pm j\sqrt{(K-1)(5-K)}}{2RC}
$$

안정한 필터로 쓰는 범위는 $1\lt K\lt3$($0\lt R_3/R_4\lt2$)이고, $K=1$이면 $-1/(RC)$ 중근이라 복소 극점이 없어요.

**페이지 요약**

$R_1=R_2$, $C_1=C_2$이면 감쇠 항이 $(3-K)RC$가 되어 $K\gt1$일 때만 복소 극점이 생겨요.

$$
D(s)=R^2C^2s^2+(3-K)RCs+1
$$

$$
Q=\frac{1}{3-K}
$$

$\Delta\propto(K-1)(K-5)\lt0$ → $1\lt K\lt5$가 복소 극점이고, 안정하려면 $K\lt3$이에요.

$K=1$은 $-1/(RC)$ 실수 중근이에요.

---

<a id="p3"></a>

### P3. R3=R4인 Sallen-Key의 극점 주파수

X15.17 · 연습문제 15.17

#### 주어진 조건

- Fig 15.34에서 $R_3=R_4$로 둔다.
- 예제 15.17의 조건 $R_1=R_2$, $C_1=C_2$와 같은 회로를 사용한다.
- 식 (15.68)의 $1/Q=2-R_3/R_4$와 고유 각주파수 $\omega_n=1/\sqrt{R_1R_2C_1C_2}$를 사용한다.

#### 구할 것

- 극점 주파수를 계산한다.

![그림 X15.17](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/408cb446aa477f53-fig15-34.png)

![Sallen-Key 저역 통과 필터. 왼쪽 전압원 V in에서 저항 R 1을 지나 노드 Y, 저항 R 2를 지나 노드 X에 닿고, X가 op amp의 플러스 입력이에요. C 2는 X와 접지 사이, C 1은 Y에서 위로 올라가 출력 V out으로 이어져요. op amp 출력은 R 3을 지나 마이너스 입력 분기점으로 돌아오고, 그 분기점에서 R 4가 접지로 내려가 비반전 증폭기를 이뤄요. 노드 점은 V in과 X가 파랑, Y와 V out이 빨강이에요.](figures_문제설명_1204_Biquad_Filters/p3-fig-p3-sk-gain.svg)

*Fig 15.34 원 회로에서 $R_3=R_4$, $R_1=R_2$, $C_1=C_2$로 둔 상태(이상 op amp)*

#### 비반전 이득 $K$에서 $Q$와 극점으로

㉠ 출력이 $R_3$–$R_4$ 분압을 거쳐 − 입력으로 돌아오는 비반전 증폭기(non-inverting amplifier)라 $V_{out}=KV_X$예요. $R_3=R_4$면 이득이 2가 돼요.

$$
K=1+\frac{R_3}{R_4}=1+1=2
$$

㉡ $C_1$은 노드 Y에 출력 $KV_X$를 되돌리는 양귀환(positive feedback) 경로라 $K$가 클수록 감쇠 항이 줄어요. $R_1=R_2$, $C_1=C_2$에서 이 효과가 식 (15.68)이에요.

$$
\frac{1}{Q}=3-K=2-\frac{R_3}{R_4}=1
$$

$$
Q=1
$$

같은 값 소자라 근호 안이 완전제곱이 돼요.

$$
\omega_n=\frac{1}{\sqrt{R_1R_2C_1C_2}}=\frac{1}{R_1C_1}
$$

분모 $s^2+(\omega_n/Q)s+\omega_n^2=0$의 근이에요. $Q=1>1/2$이라 판별식이 음수여서 켤레 복소 극점이에요.

$$
s_{1,2}=-\frac{\omega_n}{2Q}\pm j\,\omega_n\sqrt{1-\frac{1}{4Q^2}}
$$

$$
s_{1,2}=\omega_n\left(-\frac{1}{2}\pm j\frac{\sqrt{3}}{2}\right)=-\frac{1}{2R_1C_1}\pm j\frac{\sqrt{3}}{2R_1C_1}
$$

$$
\boxed{|s_{1,2}|=\omega_n=\frac{1}{R_1C_1}\ [\mathrm{rad/s}]}
$$

두 극점은 크기 $\omega_n$인 원 위에서 음의 실수축과 $\pm60^\circ$(양의 실수축 기준 $\pm120^\circ$)를 이뤄요. 검산: 두 근의 곱 $|s_{1,2}|^2=\omega_n^2\left(\frac14+\frac34\right)=\omega_n^2$으로 분모의 상수항과 같아요.

**페이지 요약**

$R_3=R_4$면 비반전 이득 $K=2$라 $1/Q=2-R_3/R_4=1$이고, 극점은 크기 $\omega_n$인 켤레 복소쌍이에요.

$$
\omega_n=\frac{1}{R_1C_1}
$$

$$
s_{1,2}=\omega_n\left(-\frac12\pm j\frac{\sqrt3}{2}\right)
$$

$Q=1>1/2$이면 극점이 실수축을 벗어나 복소 극점이 돼요.

---

<a id="p4"></a>

### P4. 단위 이득 Sallen-Key의 소자별 극점 궤적

P15.17 · 장말문제 15.17

#### 주어진 조건

- Fig 15.33에서 한 번에 한 소자값만 바꾸며 나머지는 고정한다.

#### 구할 것

- 극점을 구하고 다음 각 경우에 두 극점의 복소평면상 위치를 그린다.
- (a) $R_1$을 0부터 $\infty$까지 변화시킨다.
- (b) $R_2$를 0부터 $\infty$까지 변화시킨다.
- (c) $C_1$을 0부터 $\infty$까지 변화시킨다.
- (d) $C_2$를 0부터 $\infty$까지 변화시킨다.

![그림 P15.17](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/9c8b45264874bd36-fig15-33.png)

![입력 V_in이 R1을 거쳐 노드 Y로, Y에서 R2를 거쳐 노드 X로 가요. X에서 C2가 접지로 내려가고 X는 연산 증폭기의 플러스 입력이에요. C1은 노드 Y와 출력 V_out 사이에 걸려 있고, 출력은 마이너스 입력으로 되돌아가 단위 이득 버퍼를 이뤄요.](figures_문제설명_1204_Biquad_Filters/p4-fig-p4-sallen-key.svg)

*$C_1$이 노드 Y와 출력 사이에 걸린 단위 이득 Sallen-Key(이상 연산 증폭기)*

#### (a) $R_1$을 0에서 $\infty$까지

㉠ 출력이 − 입력에 묶인 단위 이득 버퍼(unity-gain buffer)라 $V_{out}=V_X$예요. 선형 회로이므로 $V_X=V_{out}=1$로 두면 $V_{out}/V_{in}=1/V_{in}$이에요.

㉡ + 입력은 전류를 받지 않으니 X 노드 KCL에서 $R_2$ 전류가 모두 $C_2$로 흘러요.

$$
\frac{V_Y-1}{R_2}=sC_2 \quad\Rightarrow\quad V_Y=1+sR_2C_2
$$

㉢ Y 노드 KCL에서 $R_1$ 전류가 $R_2$와 $C_1$으로 나뉘어요. $(V_Y-1)/R_2=sC_2$와 $V_Y-1=sR_2C_2$를 그대로 넣어요.

$$
\frac{V_{in}-V_Y}{R_1}=sC_2+sC_1\left(V_Y-1\right)=sC_2+s^2R_2C_1C_2
$$

양변에 $R_1$을 곱해 $V_{in}$을 정리하면 분모 $D(s)$가 나와요.

$$
V_{in}=R_1R_2C_1C_2s^2+\left(R_1+R_2\right)C_2s+1
$$

$$
\frac{V_{out}}{V_{in}}=\frac{1}{V_{in}}=\frac{1}{R_1R_2C_1C_2s^2+\left(R_1+R_2\right)C_2s+1}
$$

$$
s_{1,2}=\frac{-\left(R_1+R_2\right)C_2\pm\sqrt{\left(R_1+R_2\right)^2C_2^2-4R_1R_2C_1C_2}}{2R_1R_2C_1C_2}
$$

궤적은 근의 합과 곱으로 읽어요. 복소 극점이면 합의 절반이 실수부, 곱이 $|s|^2$예요.

$$
s_1+s_2=-\frac{R_1+R_2}{R_1R_2C_1}
$$

$$
s_1s_2=\frac{1}{R_1R_2C_1C_2}
$$

근호 안이 음수일 때, 즉 $(R_1+R_2)^2C_2\lt 4R_1R_2C_1$일 때 복소 극점이에요.

$R_1\to0$이면 $s^2$ 항이 사라져 극점 하나만 유한하게 남아요.

$$
R_1\to0:\ s=-\frac{1}{R_2C_2},\ -\infty
$$

$R_1\to\infty$이면 $D/R_1\to R_2C_1C_2s^2+C_2s$예요.

$$
R_1\to\infty:\ s=0,\ -\frac{1}{R_2C_1}
$$

$(R_1+R_2)^2/(R_1R_2)$는 $R_1=R_2$에서 최소 4라서 $C_1\gt C_2$일 때만 복소 구간이 생겨요.

$$
\frac{\left(R_1+R_2\right)^2}{R_1R_2}\lt \frac{4C_1}{C_2}
$$

$s=\sigma+j\omega$로 두고 합·곱 두 식에서 $1/R_1$을 지워요.

$$
\sigma=-\frac{1}{2C_1}\left(\frac{1}{R_1}+\frac{1}{R_2}\right)
$$

$$
\sigma^2+\omega^2=\frac{1}{R_1R_2C_1C_2}
$$

$$
\left(\sigma+\frac{1}{R_2C_2}\right)^2+\omega^2=\frac{1}{\left(R_2C_2\right)^2}\left(1-\frac{C_2}{C_1}\right)
$$

![s평면에서 R1이 커질 때 극점 궤적이에요. 한 극점은 마이너스 1 나누기 R2C2에서 왼쪽으로, 다른 극점은 마이너스 무한대에서 오른쪽으로 와서 실축에서 만나고, 중심이 마이너스 1 나누기 R2C2인 원을 위아래로 돌아 다시 실축에서 만난 뒤 하나는 원점, 하나는 마이너스 1 나누기 R2C1로 가요.](figures_문제설명_1204_Biquad_Filters/p4-svg2-fig-p4-locus-a.svg)

*$C_1\gt C_2$의 개형($C_1=\frac43C_2$로 그림). ×는 $R_1=0$의 출발점, ○는 $R_1\to\infty$의 도착점이에요.*

$C_1\gt C_2$: $-1/(R_2C_2)$에서 왼쪽으로, $-\infty$에서 오른쪽으로 온 두 극점이 실축에서 만나고, 중심 $-1/(R_2C_2)$·반지름 $\frac{1}{R_2C_2}\sqrt{1-C_2/C_1}$인 원을 따라 켤레로 돈 뒤 다시 실축에서 갈라져 $0$과 $-1/(R_2C_1)$로 가요.

$$
\text{만나는 점: } s=-\frac{1}{R_2C_2}\left(1\pm\sqrt{1-\frac{C_2}{C_1}}\right)
$$

$C_1\le C_2$: 두 극점이 끝까지 실축에 있어요. $-1/(R_2C_2)$는 $0$으로, $-\infty$에서 온 극점은 $-1/(R_2C_1)$로 가요.

#### (b) $R_2$를 0에서 $\infty$까지

(a)의 $D(s)$는 $R_1R_2$와 $R_1+R_2$로만 이뤄져 $R_1\leftrightarrow R_2$를 바꿔도 같아요. (a)의 결과에서 $R_2$ 자리에 $R_1$을 넣어요.

$$
R_2\to0:\ s=-\frac{1}{R_1C_2},\ -\infty
$$

$$
R_2\to\infty:\ s=0,\ -\frac{1}{R_1C_1}
$$

$$
\left(\sigma+\frac{1}{R_1C_2}\right)^2+\omega^2=\frac{1}{\left(R_1C_2\right)^2}\left(1-\frac{C_2}{C_1}\right)
$$

![s평면에서 R2가 커질 때 극점 궤적이에요. 한 극점은 마이너스 1 나누기 R1C2에서 왼쪽으로, 다른 극점은 마이너스 무한대에서 오른쪽으로 와서 실축에서 만나고, 중심이 마이너스 1 나누기 R1C2인 원을 위아래로 돌아 다시 실축에서 만난 뒤 하나는 원점, 하나는 마이너스 1 나누기 R1C1로 가요.](figures_문제설명_1204_Biquad_Filters/p4-svg3-fig-p4-locus-b.svg)

*$C_1\gt C_2$의 개형($C_1=\frac43C_2$로 그림). ×는 $R_2=0$의 출발점, ○는 $R_2\to\infty$의 도착점이에요.*

$C_1\gt C_2$: $-1/(R_1C_2)$와 $-\infty$에서 출발한 두 극점이 실축에서 만나 중심 $-1/(R_1C_2)$·반지름 $\frac{1}{R_1C_2}\sqrt{1-C_2/C_1}$인 원을 돈 뒤 $0$과 $-1/(R_1C_1)$로 가요.

$$
\text{만나는 점: } s=-\frac{1}{R_1C_2}\left(1\pm\sqrt{1-\frac{C_2}{C_1}}\right)
$$

$C_1\le C_2$: 실축에서만 움직여 $-1/(R_1C_2)\to0$, $-\infty\to-1/(R_1C_1)$이에요.

#### (c) $C_1$을 0에서 $\infty$까지

$C_1$은 $D(s)$의 $s^2$ 계수에만 있어요.

$$
C_1\to0:\ s=-\frac{1}{\left(R_1+R_2\right)C_2},\ -\infty
$$

$C_1\to\infty$이면 합과 곱이 모두 0으로 가서 원점의 중근이 돼요.

$$
C_1\to\infty:\ s_1=s_2\to0
$$

$C_1$이 경계를 넘으면 복소 극점이에요.

$$
C_1\gt \frac{\left(R_1+R_2\right)^2C_2}{4R_1R_2}
$$

합·곱 두 식에서 $1/C_1=R_1R_2C_2(\sigma^2+\omega^2)$로 $C_1$을 지워요.

$$
\sigma=-\frac{R_1+R_2}{2R_1R_2C_1}=-\frac{\left(R_1+R_2\right)C_2}{2}\left(\sigma^2+\omega^2\right)
$$

$$
\left(\sigma+\frac{1}{\left(R_1+R_2\right)C_2}\right)^2+\omega^2=\frac{1}{\left(R_1+R_2\right)^2C_2^2}
$$

![s평면에서 C1이 커질 때 극점 궤적이에요. 한 극점은 마이너스 1 나누기 R1+R2 곱 C2에서 왼쪽으로, 다른 극점은 마이너스 무한대에서 오른쪽으로 와서 그 두 배 지점에서 만나고, 원점을 지나는 원을 위아래로 따라 원점에 중근으로 다가가요.](figures_문제설명_1204_Biquad_Filters/p4-svg4-fig-p4-locus-c.svg)

*×는 $C_1=0$의 출발점, ○는 $C_1\to\infty$에서 두 극점이 모이는 원점이에요.*

$-1/[(R_1+R_2)C_2]$에서 왼쪽으로, $-\infty$에서 오른쪽으로 온 두 극점이 $s=-2/[(R_1+R_2)C_2]$에서 만나고($Q=\frac12$), 중심 $-1/[(R_1+R_2)C_2]$·반지름 $1/[(R_1+R_2)C_2]$인 원(원점을 지남)을 따라 켤레로 돌아 원점으로 다가가요.

$C_1$이 유한하면 $\sigma\lt 0$이라 $Q$가 커져도 극점은 왼쪽 반평면에 있어요.

#### (d) $C_2$를 0에서 $\infty$까지

$C_2$는 $s_1+s_2$에 없어요. 그래서 복소 구간의 실수부가 고정돼요.

$$
\sigma_0=\frac{s_1+s_2}{2}=-\frac{R_1+R_2}{2R_1R_2C_1}
$$

$C_2\to0$이면 곱 $s_1s_2$가 무한대라 극점이 $\sigma_0\pm j\infty$에서 출발해요.

$C_2\to\infty$이면 $D/C_2\to R_1R_2C_1s^2+(R_1+R_2)s$예요.

$$
C_2\to\infty:\ s=0,\ 2\sigma_0=-\frac{R_1+R_2}{R_1R_2C_1}
$$

복소 극점은 $C_2$가 경계보다 작을 때이고, 경계에서 $\sigma_0$의 중근이에요.

$$
C_2\lt \frac{4R_1R_2C_1}{\left(R_1+R_2\right)^2}
$$

![s평면에서 C2가 커질 때 극점 궤적이에요. 두 극점이 실수부 시그마0인 세로선을 따라 위아래 무한대에서 실축으로 내려와 시그마0에서 만나고, 실축을 따라 하나는 원점, 하나는 2시그마0으로 가요.](figures_문제설명_1204_Biquad_Filters/p4-svg5-fig-p4-locus-d.svg)

*$C_2\to0$에서 $\sigma_0\pm j\infty$로 출발하고, ○는 $C_2\to\infty$의 도착점이에요.*

두 극점이 $\sigma_0\pm j\infty$에서 세로선 $\mathrm{Re}\{s\}=\sigma_0$를 따라 실축으로 내려와 $C_2=4R_1R_2C_1/(R_1+R_2)^2$에서 $\sigma_0$의 중근이 되고, 그 뒤 실축을 따라 하나는 $0$, 하나는 $2\sigma_0$로 가요.

$$
\sigma_0=-\frac{R_1+R_2}{2R_1R_2C_1}
$$

**페이지 요약**

버퍼로 $V_{out}=V_X$, X·Y 노드 KCL로 분모를 구한 뒤 극점의 합(실수부)과 곱($|s|^2$)이 어떤 소자에 묶였는지로 궤적을 읽어요.

$$
D(s)=R_1R_2C_1C_2s^2+\left(R_1+R_2\right)C_2s+1
$$

$$
s_1+s_2=-\frac{R_1+R_2}{R_1R_2C_1}
$$

$$
s_1s_2=\frac{1}{R_1R_2C_1C_2}
$$

**(a)(b) 저항:** $C_1\gt C_2$일 때만 원 궤적(중심 $-1/(R_{\text{고정}}C_2)$)을 거쳐 $0$과 $-1/(R_{\text{고정}}C_1)$로 가요.

$C_1\le C_2$면 두 극점이 실축에서만 움직여요.

**(c) $C_1$:** 원점을 지나는 원을 따라 원점의 중근으로 가요.

**(d) $C_2$:** 실수부 $\sigma_0$ 고정 세로선에서 내려와 $0$과 $2\sigma_0$로 갈라져요.

---

<a id="p5"></a>

### P5. 미분기로 만든 바이쿼드 블록도

P15.24 · 장말문제 15.24

#### 주어진 조건

- 식 (15.95)의 전달 함수를 적분기 대신 미분기로 구현한다.
- 식 (15.95)는 $V_{out}/V_{in}=\alpha s^2/[s^2+(\omega_n/Q)s+\omega_n^2]$이다.
- 주파수 영역의 $s$는 시간 영역의 미분 $d/dt$에 대응한다.
- 고주파에서 잡음이 증폭되므로 이 구현은 덜 쓰인다.

#### 구할 것

- Fig 15.36(a)를 참고해, 미분기만 사용하여 식 (15.95)의 전달 함수를 구현하는 블록도를 구성한다.

![그림 P15.24](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/367e4c549300c8b8-fig15-36-a.png)

![입력 V_in이 이득 α 블록을 거쳐 덧셈기의 플러스 입력으로 들어가요. 덧셈기 출력 노드 V_X는 미분기 s/ω_n을 거쳐 노드 V_Y가 되고, 다시 미분기 s/ω_n을 거쳐 맨 오른쪽 출력 V_out이 돼요. V_Y는 1/Q 블록을 거쳐 덧셈기 위쪽 마이너스 입력으로, V_out은 아래쪽 경로로 덧셈기 아래쪽 마이너스 입력으로 되먹여져요.](figures_문제설명_1204_Biquad_Filters/p5-fig-p5-diff-biquad.svg)

*적분기 대신 미분기 두 개를 쓴 바이쿼드 블록도*

#### 분모를 $s/\omega_n$의 거듭제곱으로

Fig 15.36(a)는 분자·분모를 $s^2$으로 나눠 $1/s$ 항(적분기)만 남겼어요. 미분기만 쓰려면 반대로 $\omega_n^2$으로 나눠 $s/\omega_n$ 항만 남겨요.

$$
\frac{V_{out}}{V_{in}}=\frac{\alpha\left(s/\omega_n\right)^2}{1+\frac{1}{Q}\cdot\frac{s}{\omega_n}+\left(s/\omega_n\right)^2}
$$

분모는 덧셈기를 감는 귀환 루프가 되고, 분자의 $(s/\omega_n)^2$은 출력을 미분기 두 개 뒤에서 꺼낸다는 뜻이에요.

㉠ 덧셈기 출력 $V_X$에 미분기 $s/\omega_n$ 두 개를 직렬로 달고, 첫 미분기 출력 $V_Y$는 $1/Q$배, 두 번째 출력 $V_{out}$은 그대로 빼서 되먹여요.

$$
V_X=\alpha V_{in}-\frac{1}{Q}V_Y-V_{out}
$$

$$
V_Y=\frac{s}{\omega_n}V_X
$$

$$
V_{out}=\frac{s}{\omega_n}V_Y=\frac{s^2}{\omega_n^2}V_X
$$

$V_Y$, $V_{out}$을 첫 식에 대입해 $V_X$로 모아요.

$$
V_X\left(1+\frac{s}{Q\omega_n}+\frac{s^2}{\omega_n^2}\right)=\alpha V_{in}
$$

$$
\frac{V_X}{V_{in}}=\frac{\alpha\omega_n^2}{s^2+(\omega_n/Q)s+\omega_n^2}
$$

적분기 구현과 반대로 덧셈기 출력 $V_X$는 저역 통과(low-pass)예요. 그래서 출력을 덧셈기가 아니라 끝에서 꺼내야 해요.

㉡ 두 번째 미분기 출력을 $V_{out}$으로 잡으면 식 (15.95)가 돼요.

$$
\frac{V_{out}}{V_{in}}=\frac{s^2}{\omega_n^2}\cdot\frac{V_X}{V_{in}}=\frac{\alpha s^2}{s^2+(\omega_n/Q)s+\omega_n^2}
$$

블록도: $\alpha V_{in}$, $-V_Y/Q$, $-V_{out}$을 더하는 덧셈기 → 미분기 $s/\omega_n$ → 미분기 $s/\omega_n$ → $V_{out}$이에요. 중간 $V_Y$는 대역 통과(band-pass) 출력이에요.

검산: $s\to\infty$에서 $V_{out}/V_{in}\to\alpha$, $s\to0$에서 $0$이라 고역 통과(high-pass)가 맞아요.

**페이지 요약**

미분기 구현은 분자·분모를 $\omega_n^2$으로 나눠 $s/\omega_n$ 항만 남기고, 덧셈기 → 미분기 두 개 → 출력 순으로 만들어요.

$V_X=\alpha V_{in}-V_Y/Q-V_{out}$

$V_{out}=(s/\omega_n)^2V_X$

덧셈기 출력은 저역, 첫 미분기 출력은 대역, 두 번째 미분기 출력이 고역 통과예요.

---

<a id="p6"></a>

### P6. KHN 대역 통과 전달 함수와 R5·R6 설계

2021-1_기말-Q5 · 기출 5

#### 주어진 조건

- 그림의 KHN biquad 회로를 이용해 filter를 설계
- 그림 오른쪽 회로는 첫 연산증폭기 단을 따로 그린 것으로, 입력 $V_{in}$, $V_X$, $V_Y$가 각각 $R_4$, $R_5$, $R_3$을 거쳐 들어감
- 연산증폭기에 대한 가정은 적혀 있지 않음
- (2) 전용: $C_1 = C_2 = 10\ \text{pF}$, $R_1 = R_2 = 1\ \text{k}\Omega$, $R_3 = R_4 = 1\ \text{k}\Omega$으로 설계
- (2) 전용: 목표 $\omega_n = 200\ \text{M rad/s}$ ($\approx 2\pi \times 32\ \text{MHz}$), $Q = 4$

#### 구할 것

- (1) 회로에서 $V_{out}$을 $V_{in}$, $V_X$, $V_Y$, $R_3$, $R_4$, $R_5$, $R_6$으로 나타낸 식. 그리고 KHN biquad band-pass filter의 전달 함수를 $R_1$, $R_2$, $R_3$, $R_4$, $R_5$, $R_6$, $C_1$, $C_2$로 나타낸 식
- (2) KHN biquad filter의 $\omega_n = 200\ \text{M rad/s}$, $Q = 4$가 되도록 하는 $R_5$, $R_6$ 값

![그림 2021-1_기말-Q5](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/17e03a6ec1a75a21-fig-Q5.png)

<details><summary>원문 보기</summary>

그림과 같은 KHN biquad 회로를 이용한 filter를 설계한다.

(1) 회로에서 $V_{out}$을 $V_{in}$, $V_X$, $V_Y$, $R_3$, $R_4$, $R_5$, $R_6$에 관한 식으로 구하시오. 그리고, KHN biquad band-pass filter의 전달함수를 $R_1$, $R_2$, $R_3$, $R_4$, $R_5$, $R_6$, $C_1$, $C_2$에 관한 식으로 구하시오.

(2) KHN biquad filter의 $\omega_n = 200\ \text{M rad/s}$ ($\approx 2\pi \times 32\ \text{MHz}$), $Q = 4$가 되도록 하는 $R_5$, $R_6$ 값을 각각 구하시오. 단, $C_1 = C_2 = 10\ \text{pF}$, $R_1 = R_2 = 1\ \text{K}\Omega$, $R_3 = R_4 = 1\ \text{K}\Omega$으로 설계한다.

</details>

![V_Y는 R3를 거쳐, V_out은 R6를 거쳐 반전 입력 노드 V마이너스에 모여요. V_in은 R4를 거쳐, V_X는 R5를 거쳐 비반전 입력 노드 V플러스에 모여요. 연산증폭기 출력이 V_out이고 R6가 출력에서 반전 입력으로 되돌아가요.](figures_문제설명_1204_Biquad_Filters/p6-fig-p6-summer.svg)

*첫 연산증폭기 합산단 (V<sub>X</sub>, V<sub>Y</sub>는 두 적분기 출력)*

#### (1) 합산단의 $V_{out}$과 대역 통과 전달 함수

원문에 연산증폭기 가정이 없어 이상적 연산증폭기(입력 전류 0, $V_+=V_-$)로 풀어요.

㉠ 비반전 입력으로 전류가 흐르지 않아 $V_{in}$과 $V_X$가 $R_4$·$R_5$로 분압(중첩)돼요.

$$
V_+=\frac{R_5}{R_4+R_5}V_{in}+\frac{R_4}{R_4+R_5}V_X=\frac{R_5V_{in}+R_4V_X}{R_4+R_5}
$$

㉡ 반전 입력도 같은 이유로 $V_Y$와 $V_{out}$이 $R_3$·$R_6$로 분압돼요.

$$
V_-=\frac{R_6}{R_3+R_6}V_Y+\frac{R_3}{R_3+R_6}V_{out}=\frac{R_6V_Y+R_3V_{out}}{R_3+R_6}
$$

가상 단락 $V_-=V_+$를 세워 양변에 $(R_3+R_6)$을 곱한 뒤 $V_{out}$ 항만 남겨요.

$$
\frac{R_6V_Y+R_3V_{out}}{R_3+R_6}=V_+ \quad\Rightarrow\quad R_3V_{out}=(R_3+R_6)V_+-R_6V_Y
$$

양변을 $R_3$로 나누면 비반전 이득 $1+R_6/R_3$와 반전 이득 $-R_6/R_3$의 합으로 정리돼요.

$$
V_{out}=\frac{R_3+R_6}{R_3}V_+-\frac{R_6}{R_3}V_Y=\left(1+\frac{R_6}{R_3}\right)V_+-\frac{R_6}{R_3}V_Y
$$

여기에 ㉠의 $V_+$ 식을 대입하면 합산단의 $V_{out}$ 식이 완성돼요.

$$
V_{out}=\left(1+\frac{R_6}{R_3}\right)\frac{R_5}{R_4+R_5}V_{in}+\left(1+\frac{R_6}{R_3}\right)\frac{R_4}{R_4+R_5}V_X-\frac{R_6}{R_3}V_Y
$$

복잡한 저항비 계수를 매 줄 끌고 가지 않도록 세 상수 $a$, $b$, $c$로 묶어둬요.

$$
V_{out}=aV_{in}+bV_X-cV_Y
$$

$$
a=\left(1+\frac{R_6}{R_3}\right)\frac{R_5}{R_4+R_5}
$$

$$
b=\left(1+\frac{R_6}{R_3}\right)\frac{R_4}{R_4+R_5}
$$

$$
c=\frac{R_6}{R_3}
$$

선형 회로이므로 맨 뒤 저역 통과 출력 노드를 $V_Y=1$로 두면 분수 $1/(sRC)$ 없이 거꾸로 올라갈 수 있어요.

㉣ $V_Y$는 $V_X$를 $R_2$·$C_2$ 반전 적분기로 적분한 출력($V_Y=-\frac{1}{sR_2C_2}V_X$)이라 거꾸로 풀면 $V_X=-sR_2C_2V_Y$예요.

$$
V_X=-sR_2C_2
$$

㉢ $V_X$는 $V_{out}$을 $R_1$·$C_1$ 반전 적분기로 적분한 대역 통과 출력($V_X=-\frac{1}{sR_1C_1}V_{out}$)이라 $V_{out}=-sR_1C_1V_X$예요.

$$
V_{out}=-sR_1C_1(-sR_2C_2)=s^2R_1R_2C_1C_2
$$

합산단 식을 $aV_{in}$에 대해 넘긴 뒤 $V_Y=1$, $V_X=-sR_2C_2$, $V_{out}=s^2R_1R_2C_1C_2$를 그대로 넣어요.

$$
aV_{in}=V_{out}-bV_X+cV_Y=s^2R_1R_2C_1C_2+b\,sR_2C_2+c
$$

목표 전달함수를 $\dfrac{V_X}{V_{in}}=\dfrac{aV_X}{aV_{in}}$로 세우고 분자·분모를 $R_1R_2C_1C_2$로 한 번에 나누면 $R_2C_2$가 약분되며 표준 2차형이 바로 완성돼요.

$$
H_{BP}(s)=\frac{V_X}{V_{in}}=\frac{aV_X}{aV_{in}}=\frac{-a\,sR_2C_2}{s^2R_1R_2C_1C_2+b\,sR_2C_2+c}=\frac{-\dfrac{a}{R_1C_1}\,s}{s^2+\dfrac{b}{R_1C_1}\,s+\dfrac{c}{R_1R_2C_1C_2}}
$$

분자의 $a/b=R_5/R_4$이므로 $a=b\,(R_5/R_4)$이고, 마지막에 $a$, $b$, $c$ 자리에 원래 저항비를 되돌리면 표준형이 완성돼요.

$$
V_{out}=\left(1+\frac{R_6}{R_3}\right)\frac{R_5}{R_4+R_5}V_{in}+\left(1+\frac{R_6}{R_3}\right)\frac{R_4}{R_4+R_5}V_X-\frac{R_6}{R_3}V_Y
$$

$$
H_{BP}(s)=\frac{V_X}{V_{in}}=\frac{-\left(1+\dfrac{R_6}{R_3}\right)\dfrac{R_5}{R_4+R_5}\cdot\dfrac{1}{R_1C_1}\,s}{s^2+\left(1+\dfrac{R_6}{R_3}\right)\dfrac{R_4}{R_4+R_5}\cdot\dfrac{1}{R_1C_1}\,s+\dfrac{R_6}{R_3}\cdot\dfrac{1}{R_1R_2C_1C_2}}=-\frac{R_5}{R_4}\cdot\frac{(\omega_n/Q)\,s}{s^2+(\omega_n/Q)\,s+\omega_n^2}
$$

$$
\omega_n^2=\frac{c}{R_1R_2C_1C_2}=\frac{R_6}{R_3}\cdot\frac{1}{R_1R_2C_1C_2}
$$

$$
\frac{\omega_n}{Q}=\frac{b}{R_1C_1}=\left(1+\frac{R_6}{R_3}\right)\frac{R_4}{R_4+R_5}\cdot\frac{1}{R_1C_1}
$$

#### (2) $\omega_n=200\ \mathrm{M\,rad/s}$, $Q=4$인 $R_5$, $R_6$

$$
R_1C_1=R_2C_2=1\ \mathrm{k\Omega}\cdot10\ \mathrm{pF}=10\ \mathrm{ns}
$$

$$
\frac{1}{R_1C_1}=\frac{1}{R_2C_2}=100\ \mathrm{M\,rad/s}
$$

$\omega_n^2=\dfrac{c}{R_1R_2C_1C_2}$에는 $R_5$가 없어 $\omega_n$이 $c=R_6/R_3$만 정해요.

$$
c=\left(\omega_nR_1C_1\right)^2=\left(200\ \mathrm{M\,rad/s}\cdot10\ \mathrm{ns}\right)^2=2^2=4
$$

$$
c=\frac{R_6}{R_3}=4 \quad\Rightarrow\quad R_6=4R_3=4\ \mathrm{k\Omega}
$$

$\dfrac{\omega_n}{Q}=\dfrac{b}{R_1C_1}$에서 $b$를 먼저 구한 뒤, $b=\dfrac{1+c}{1+R_5/R_4}$에 $c=4$를 넣어 $R_5$를 역산해요.

$$
b=\frac{\omega_nR_1C_1}{Q}=\frac{2}{4}=0.5
$$

$$
b=\frac{1+c}{1+R_5/R_4}=\frac{5}{1+R_5/R_4}=0.5 \quad\Rightarrow\quad 1+\frac{R_5}{R_4}=10
$$

$$
\frac{R_5}{R_4}=9 \quad\Rightarrow\quad R_5=9R_4=9\ \mathrm{k\Omega}
$$

검산: $Q=\dfrac{\omega_nR_1C_1}{b}=\dfrac{2}{0.5}=4$로 목표와 같아요.

$$
R_6=4\ \mathrm{k\Omega}
$$

$$
R_5=9\ \mathrm{k\Omega}
$$

**페이지 요약**

합산단 저항비를 $a$, $b$, $c$로 치환해 $V_{out}=aV_{in}+bV_X-cV_Y$로 묶고, $V_Y=1$ 역방향 대입 후 $\frac{aV_X}{aV_{in}}$을 $R_1R_2C_1C_2$로 한 번에 나눠요.

$$
aV_{in}=s^2R_1R_2C_1C_2+b\,sR_2C_2+c
$$

$$
\omega_n^2=\frac{c}{R_1R_2C_1C_2}
$$

$$
\frac{\omega_n}{Q}=\frac{b}{R_1C_1}
$$

설계 순서: $\omega_n$으로 $c=R_6/R_3$를 먼저 구하고, $b=\frac{1+c}{1+R_5/R_4}$로 $R_5$를 연쇄 역산해요.

---

<a id="p7"></a>

### P7. R5를 뺀 KHN의 전달 함수

P15.29 · 장말문제 15.29

#### 주어진 조건

- Fig 15.36(b)에서 $R_5$를 빠뜨려 해당 귀환 가지가 개방된다.
- 식 (15.95)의 표준형은 $V_{out}/V_{in}=\alpha s^2/[s^2+(\omega_n/Q)s+\omega_n^2]$이며 $\alpha$는 분자 계수이다.

#### 구할 것

- 변경된 $V_{out}/V_{in}$을 유도하고 $\alpha,Q,\omega_n$을 구한다.

![그림 P15.29](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/98486b02070206cc-fig15-36-b.png)

![입력 V_in이 R4를 거쳐 첫 연산 증폭기 A1의 플러스 입력 노드 P에 연결되고, R5가 빠져 P에는 다른 가지가 없어요. A1의 마이너스 입력 노드 N은 R6를 거쳐 A1 출력 V_out에, R3를 거쳐 맨 오른쪽 적분기 출력 Y에 연결돼요. V_out은 R1과 C1로 된 반전 적분기를 지나 노드 X가 되고, X는 R2와 C2로 된 두 번째 반전 적분기를 지나 Y가 돼요. 두 적분기의 플러스 입력은 접지이고, V_out은 아래쪽 도선으로 오른쪽 출력 단자까지 이어져요.](figures_문제설명_1204_Biquad_Filters/p7-fig-p7-khn-no-r5.svg)

*$R_5$를 뺀 Fig 15.36(b) KHN 바이쿼드(이상 연산 증폭기). P·N은 A1의 +·− 입력이에요.*

#### R5를 뺀 KHN의 전달 함수

㉠ $R_5$가 빠지면 A1의 + 입력 노드 P에는 $R_4$만 남아요. 이상 연산 증폭기 입력 전류가 0이라 $R_4$에 전압 강하가 없고, 대역 통과 출력 X를 P로 되돌리던 경로도 사라져요.

$$
V_P=V_{in}
$$

㉡ − 입력 노드 N은 $R_6$로 $V_{out}$, $R_3$로 $V_Y$에 이어져 두 전압의 중첩(superposition)이에요. 가상 단락(virtual short)으로 $V_N=V_P=V_{in}$이에요.

$$
V_N=\frac{R_3V_{out}+R_6V_Y}{R_3+R_6}=V_{in}
$$

$$
V_{out}=\left(1+\frac{R_6}{R_3}\right)V_{in}-\frac{R_6}{R_3}V_Y
$$

P6과 같은 틀로 계수를 $a$, $c$로 묶어둬요($R_5$ 귀환이 빠져 $b=0$인 경우예요).

$$
V_{out}=aV_{in}-cV_Y
$$

$$
a=1+\frac{R_6}{R_3}
$$

$$
c=\frac{R_6}{R_3}
$$

㉢ 선형 회로이므로 $V_Y=1$로 두고 $R_2C_2$, $R_1C_1$ 반전 적분기(inverting integrator)를 거꾸로 올라가면 분수 없이 표현돼요.

$$
V_X=-sR_2C_2
$$

$$
V_{out}=-sR_1C_1V_X=s^2R_1R_2C_1C_2
$$

$aV_{in}=V_{out}+cV_Y$에 $V_Y=1$, $V_{out}=s^2R_1R_2C_1C_2$를 그대로 넣어요.

$$
aV_{in}=s^2R_1R_2C_1C_2+c
$$

목표 전달함수를 $\dfrac{V_{out}}{V_{in}}=\dfrac{aV_{out}}{aV_{in}}$로 세우고 분자·분모를 $R_1R_2C_1C_2$로 한 번에 나누면 표준형이 바로 나와요. $R_4$는 전류가 흐르지 않아 답에서 사라져요.

$$
\frac{V_{out}}{V_{in}}=\frac{aV_{out}}{aV_{in}}=\frac{a\,s^2R_1R_2C_1C_2}{s^2R_1R_2C_1C_2+c}=\frac{a\,s^2}{s^2+\dfrac{c}{R_1R_2C_1C_2}}
$$

$$
\frac{V_{out}}{V_{in}}=\frac{\left(1+\dfrac{R_6}{R_3}\right)s^2}{s^2+\dfrac{R_6}{R_3}\cdot\dfrac{1}{R_1R_2C_1C_2}}
$$

식 (15.95)의 표준형과 계수를 맞추면 $b=0$이라 $s^1$ 항이 없어 $\omega_n/Q=0$이에요.

$$
\boxed{\alpha=a=1+\frac{R_6}{R_3}}
$$

$$
\boxed{\omega_n=\sqrt{\frac{c}{R_1R_2C_1C_2}}=\sqrt{\frac{R_6}{R_3}\cdot\frac{1}{R_1R_2C_1C_2}}}
$$

$$
\boxed{\frac{\omega_n}{Q}=0\ \Rightarrow\ Q\to\infty}
$$

**의미:** 감쇠($s$ 항)는 X를 + 입력으로 되돌리던 $R_5$ 경로에서만 생겼어요. 그 경로가 끊겨 극점이 허축 위 $s=\pm j\omega_n$에 놓이고, 회로는 $\omega_n$에서 감쇠 없이 진동할 수 있는 경계 상태예요.

**페이지 요약**

$R_5$를 빼면 $V_{out}=aV_{in}-cV_Y$($b=0$)가 되고, $V_Y=1$ 대입 후 $\frac{aV_{out}}{aV_{in}}$을 $R_1R_2C_1C_2$로 나누면 감쇠 $s$ 항이 0인 고역 통과가 돼요.

$$
\frac{V_{out}}{V_{in}}=\frac{a\,s^2}{s^2+\frac{c}{R_1R_2C_1C_2}}=\frac{(1+R_6/R_3)s^2}{s^2+\frac{R_6}{R_3R_1R_2C_1C_2}}
$$

$\alpha=a=1+R_6/R_3$, $\omega_n^2=\dfrac{c}{R_1R_2C_1C_2}=\dfrac{R_6}{R_3R_1R_2C_1C_2}$, $Q\to\infty$(허축 극점)

---

<a id="p8"></a>

### P8. Tow-Thomas 저역 통과 전달 함수

2023-1_기말-Q5 · 기출 5

#### 주어진 조건

- 그림의 회로를 이용해 filter를 설계
- 이상적인 op amp로 가정
- 소자 값은 주어지지 않음

#### 구할 것

- Low-pass filter의 전달함수 $V_Y/V_{in}(s)$를 $R_1$, $R_2$, $R_3$, $R_4$, $C_1$, $C_2$로 나타낸 식

![그림 2023-1_기말-Q5](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/952e40a9ae1e448f-fig-Q5.png)

<details><summary>원문 보기</summary>

다음 회로를 이용한 filter를 설계한다. 단, 이상적인 op amp를 가정한다. Low-pass filter의 전달함수($V_Y/V_{in}(s)$)를 $R_1$, $R_2$, $R_3$, $R_4$, $C_1$, $C_2$에 관한 식으로 구하시오.

</details>

![입력 Vin이 R1을 거쳐 첫 op amp의 − 입력 노드로 들어가요. 이 노드와 첫 op amp 출력 Vout 사이에 R3과 C1이 병렬로 걸려 있어요. Vout은 R2를 거쳐 둘째 op amp의 − 입력으로 가고, 그 − 입력과 출력 Y 사이에 C2가 있어요. Y는 이득 −1 반전기를 지나 X가 되고, X는 맨 위 R4를 거쳐 첫 op amp의 − 입력 노드로 돌아와요. 두 op amp의 + 입력은 접지예요. Y에서 아래로 내려간 도선이 맨 오른쪽 출력 단자 V_Y로 이어져요.](figures_문제설명_1204_Biquad_Filters/p8-fig-p8-tow-thomas.svg)

*반전기 −1, C<sub>2</sub> 적분기, 첫 op amp의 가상 접지 노드와 출력 단자 V<sub>Y</sub>*

#### 전달함수 $V_Y/V_{in}(s)$

구할 출력은 둘째 op amp 출력 $Y$를 맨 오른쪽 단자로 낸 $V_Y$예요. 선형 회로이므로 기준을 $V_Y=1$로 두면 $V_Y/V_{in}=1/V_{in}$이에요.

㉠ 이득 $-1$ 반전기(inverter)라 귀환 노드 $X$는 $Y$의 부호만 바꿔요.

$$
V_X=-V_Y=-1
$$

㉡ 둘째 op amp의 − 입력이 가상 접지라 $R_2$ 전류 $V_{out}/R_2$가 모두 $C_2$로 흘러요. 반전 적분기(integrator)에서 $V_Y=1$을 넣어요.

$$
V_{out}=-sR_2C_2V_Y=-sR_2C_2
$$

㉢ 첫 op amp의 − 입력도 가상 접지(0 V)라 $R_1$, $R_4$, $R_3$, $C_1$ 네 가지 전류는 각 소자 반대쪽 끝 전압만으로 정해져요. 이 노드로 들어오는 전류의 합이 0이에요.

$$
\frac{V_{in}}{R_1}+\frac{V_X}{R_4}+V_{out}\left(\frac{1}{R_3}+sC_1\right)=0
$$

$V_X=-1$, $V_{out}=-sR_2C_2$를 그대로 넣으면 바로 $V_{in}$이 정리돼요.

$$
\frac{V_{in}}{R_1}-\frac{1}{R_4}-sR_2C_2\left(\frac{1}{R_3}+sC_1\right)=0
$$

$$
\frac{V_{in}}{R_1}=s^2R_2C_1C_2+\frac{sR_2C_2}{R_3}+\frac{1}{R_4}
$$

양변에 $R_4$를 곱해 상수항을 1로 맞춘 뒤 $V_Y/V_{in}=1/V_{in}$을 취해요.

$$
\frac{V_Y}{V_{in}}(s)=\frac{R_4/R_1}{s^2R_2R_4C_1C_2+s\,\dfrac{R_2R_4C_2}{R_3}+1}
$$

$$
\frac{V_Y}{V_{in}}(s)=\frac{1/\left(R_1R_2C_1C_2\right)}{s^2+\dfrac{s}{R_3C_1}+\dfrac{1}{R_2R_4C_1C_2}}
$$

분자에 $s$가 없고 분모가 2차라 2차 low-pass예요.

검산: $s\to0$이면 $+R_4/R_1$이에요. DC에서는 $C_2$ 적분기가 $V_{out}=0$을 강제하므로 가상 접지 노드 KCL이 $V_{in}/R_1+V_X/R_4=0$, 즉 $V_X=-(R_4/R_1)V_{in}$이 되고, 반전기를 지난 $V_Y=+(R_4/R_1)V_{in}$과 맞아요.

**페이지 요약**

$V_Y=1$로 두고 $V_X=-1$, $V_{out}=-sR_2C_2$를 첫 단 가상 접지 KCL에 넣으면 $1/V_{in}$이 2차 low-pass예요.

$$
\frac{V_{in}}{R_1}+\frac{V_X}{R_4}+V_{out}\left(\frac{1}{R_3}+sC_1\right)=0
$$

$$
\frac{V_Y}{V_{in}}=\frac{R_4/R_1}{s^2R_2R_4C_1C_2+sR_2R_4C_2/R_3+1}
$$

DC 이득이 $+R_4/R_1$인지로 반전기 부호를 검산해요.

---

<a id="p9"></a>

### P9. Tow-Thomas의 ω_n과 Q 따로 조절

E15.20 · 예제 15.20

#### 주어진 조건

- 대상은 토우–토마스 바이쿼드이다.
- 본문 Fig 15.37의 첫 연산증폭기 출력은 대역통과, 노드 $Y$는 저역통과 출력을 제공하며 식 (15.114)의 분모는 $R_2R_3R_4C_1C_2s^2+R_2R_4C_2s+R_3$이다.

#### 구할 것

- $\omega_n$과 $Q$를 독립적으로 조절할 수 있음을 증명한다.

![그림 E15.20](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/c7334d83ae8b09b7-fig15-37.png)

![입력 V_in이 R1을 거쳐 첫 연산증폭기의 반전 입력에 연결되고, 그 노드와 첫 출력 V_out 사이에 R3와 C1이 병렬로 걸려 있어요. V_out은 R2를 거쳐 둘째 연산증폭기의 반전 입력으로 가고, 그 입력과 출력 Y 사이에 C2가 있어요. Y는 -1 반전기를 지나 X가 되고, X는 R4를 거쳐 첫 연산증폭기의 반전 입력으로 되돌아가요. 두 연산증폭기의 비반전 입력은 접지예요.](figures_문제설명_1204_Biquad_Filters/p9-fig-p9-tow-thomas.svg)

*$V_{out}$(대역통과) → 적분기 $Y$(저역통과) → 반전기 $X$ → $R_4$로 첫 단 입력에 되돌아오는 루프*

#### 루프를 따라 첫 단 가상 접지까지

선형 회로이므로 기준을 $V_Y=1$로 두면 $1/(sR_2C_2)$ 분수 없이 첫 단 KCL로 올라갈 수 있어요.

㉠ 둘째 연산증폭기는 $R_2$로 들어온 전류를 $C_2$에 쌓는 반전 적분기(inverting integrator)라 $V_{out}=-sR_2C_2V_Y$예요.

$$
V_{out}=-sR_2C_2
$$

㉡ $-1$ 반전기가 부호를 뒤집어 $R_4$ 끝의 전압은 $-1$이에요.

$$
V_X=-V_Y=-1
$$

㉢ 첫 연산증폭기의 반전 입력은 가상 접지(virtual ground)이고 입력 전류가 0이라, $R_1$과 $R_4$로 들어온 전류가 모두 $R_3\parallel C_1$을 지나 $V_{out}$으로 나가요.

$$
\frac{V_{in}}{R_1}+\frac{V_X}{R_4}+V_{out}\left(\frac{1}{R_3}+sC_1\right)=0
$$

$V_X=-1$, $V_{out}=-sR_2C_2$를 넣고 양변에 $R_3R_4$를 곱하면 식 (15.114)의 분모가 바로 나와요.

$$
\frac{R_3R_4}{R_1}V_{in}=R_2R_3R_4C_1C_2s^2+R_2R_4C_2s+R_3
$$

$$
\frac{V_{out}}{V_{in}}=\frac{-sR_2C_2}{V_{in}}=-\frac{sR_2R_3R_4C_2/R_1}{R_2R_3R_4C_1C_2s^2+R_2R_4C_2s+R_3}
$$

#### 분모를 표준형과 비교

분모를 $R_2R_3R_4C_1C_2$로 나눠 $s^2+(\omega_n/Q)s+\omega_n^2$과 계수를 맞춰요.

$$
s^2+\frac{1}{R_3C_1}s+\frac{1}{R_2R_4C_1C_2}
$$

$$
\omega_n=\frac{1}{\sqrt{R_2R_4C_1C_2}}
$$

$$
Q=\omega_nR_3C_1=R_3\sqrt{\frac{C_1}{R_2R_4C_2}}
$$

**$R_3$는 $\omega_n$에 없고 $Q$에만 비례해요.** $R_2$(또는 $R_4$)를 바꾸면 $\omega_n$과 함께 $Q$도 변하므로, 먼저 $R_2$(또는 $R_4$)로 $\omega_n$을 맞춘 뒤 $R_3$로 $Q$를 맞춰요. 이때 $\omega_n$은 그대로라 $\omega_n$과 $Q$를 독립적으로 조절할 수 있어요.

**페이지 요약**

$V_Y=1$로 두고 $V_X=-1$, $V_{out}=-sR_2C_2$를 첫 단 가상 접지 KCL에 넣으면 $R_3$는 $Q$에만 들어가요.

$$
\omega_n=\frac{1}{\sqrt{R_2R_4C_1C_2}}
$$

$$
Q=R_3\sqrt{\frac{C_1}{R_2R_4C_2}}
$$

조절 순서는 $R_2$(또는 $R_4$)로 $\omega_n$ → $R_3$로 $Q$예요.

---

<a id="p10"></a>

### P10. Tow-Thomas에서 같은 소자값의 가능 여부

X15.20 · 연습문제 15.20

#### 주어진 조건

- 토우–토마스 필터의 목표는 $\omega_n=2\pi\times10\ \mathrm{MHz}$와 $Q=5$이다.
- 예제 15.20에서 얻은 관계는 $\omega_n=1/\sqrt{R_2R_4C_1C_2}$, $1/Q=\sqrt{R_2R_4C_2/C_1}/R_3$이다.

#### 구할 것

- $R_1=R_2=R_3$와 $C_1=C_2$를 동시에 선택할 수 있는지 판단한다.

![그림 X15.20](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/c7334d83ae8b09b7-fig15-37.png)

![입력 Vin에서 R1을 거쳐 첫 op amp의 − 입력 노드로 들어가요. 이 노드와 첫 op amp 출력 사이에 R3와 C1이 병렬로 걸리고, 첫 op amp 출력이 Vout이에요. 첫 op amp 출력은 R2를 거쳐 둘째 op amp의 − 입력으로 가고, C2가 그 입력과 출력 Y 사이에 걸려 적분기를 이뤄요. Y는 −1 반전단을 거쳐 X가 되고, X는 R4를 거쳐 첫 op amp의 − 입력 노드로 돌아와요. 두 op amp의 + 입력은 접지예요.](figures_문제설명_1204_Biquad_Filters/p10-fig-p10-tow-thomas.svg)

*R3·C1 손실 적분기, R2·C2 적분기, −1 반전단, R4 귀환 저항이 루프를 이루고 R1만 루프 밖 입력 경로에 있는 Tow-Thomas 회로*

#### 같은 소자값으로 $\omega_n$과 $Q$를 맞출 수 있는지

㉠ $R_1$은 $V_{in}$을 첫 op amp의 − 입력으로 넣는 입력 저항이고 루프($R_3$·$C_1$ → $R_2$·$C_2$ → −1 → $R_4$) 밖에 있어요. 그래서 $\omega_n$과 $Q$ 식에 $R_1$이 없고, $R_1=R_2=R_3$는 실제로는 $R_2=R_3$라는 제약만 남겨요.

$$
R_1=R_2=R_3\equiv R
$$

$$
C_1=C_2\equiv C
$$

㉡ $C_1=C_2$이면 $1/Q$ 식의 용량비 $C_2/C_1$이 1이 되어, $Q$는 $R_3$가 $\sqrt{R_2R_4}$의 몇 배인지로만 정해져요.

$$
\frac{1}{Q}=\frac{\sqrt{R_2R_4}}{R_3}=\frac{\sqrt{RR_4}}{R}=\sqrt{\frac{R_4}{R}}
$$

㉢ 남은 자유 소자는 루프를 닫는 $R_4$뿐이라 $Q=5$를 $R_4$가 맡아요.

$$
R_4=\frac{R}{Q^2}=\frac{R}{25}
$$

검산: $R_4$까지 $R$로 같게 두면 $1/Q=1$, 즉 $Q=1$이라 $Q=5$를 만들 수 없어요.

$R_2R_4=R^2/Q^2$를 $\omega_n$ 식에 넣으면 $RC$ 곱 하나만 정해져요.

$$
\omega_n=\frac{1}{\sqrt{R_2R_4C_1C_2}}=\frac{1}{C\sqrt{RR_4}}=\frac{Q}{RC}
$$

$$
RC=\frac{Q}{\omega_n}=\frac{5}{2\pi\times10^{7}\ \mathrm{s^{-1}}}\approx79.58\ \mathrm{ns}
$$

$R$과 $C$ 중 하나는 자유롭게 골라요. 예를 들어 $C=10\ \mathrm{pF}$로 고르면 $R\approx7.96\ \mathrm{k\Omega}$, $R_4\approx318.31\ \Omega$예요.

**가능해요.** $R_1=R_2=R_3=R$, $C_1=C_2=C$로 두고 다음 두 조건을 맞추면 돼요.

$$
RC=\frac{Q}{\omega_n}\approx79.58\ \mathrm{ns}
$$

$$
R_4=\frac{R}{25}
$$

단, $R_4$는 $R$과 같을 수 없어요($R_4=R$이면 $Q=1$).

**페이지 요약**

$R_1$은 루프 밖이라 $\omega_n$·$Q$와 무관하고, $C_1=C_2$·$R_2=R_3$이면 $Q$는 $R_4$로, $\omega_n$은 $RC$로 맞춰요.

$$
\frac{1}{Q}=\sqrt{\frac{R_4}{R}}
$$

$$
R_4=\frac{R}{Q^2}=\frac{R}{25}
$$

$$
RC=\frac{Q}{\omega_n}\approx79.58\ \mathrm{ns}
$$

$R_4$까지 같게 두면 $Q=1$이라 불가능해요.

---

<a id="p11"></a>

### P11. Tow-Thomas 저주파 이득 R4/R1의 직관

P15.31 · 장말문제 15.31

#### 주어진 조건

- 식 (15.114)는 토우–토마스 저역통과 출력의 저주파 이득이 $R_4/R_1$임을 나타낸다.
- 식 (15.114)는 $V_Y/V_{in}=(R_3R_4/R_1)/(R_2R_3R_4C_1C_2s^2+R_2R_4C_2s+R_3)$이다.
- Fig 15.37에서 $C_1=C_2=0$으로 둔다.

#### 구할 것

- 이 조건에서 왜 위 이득이 나오는지 회로를 보고 직관적으로 설명한다.

![그림 P15.31](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/c7334d83ae8b09b7-fig15-37.png)

![입력 Vin이 R1을 거쳐 노드 N에 이어지고 N은 첫째 op amp A1의 − 입력이에요. A1의 + 입력은 접지예요. N에서 위로 올라간 선이 R3를 거쳐 A1의 출력 노드 Vout에, 더 위에서 R4를 거쳐 오른쪽 끝 노드 X에 이어져요. Vout은 R2를 거쳐 둘째 op amp A2의 − 입력에 들어가고 A2의 + 입력은 접지예요. A2의 출력 노드 Y는 −1 반전단을 거쳐 X가 되고, Y에서 아래로 내려간 선이 오른쪽 끝 출력 단자 VY로 나가요. C1과 C2는 0이라 지웠어요.](figures_문제설명_1204_Biquad_Filters/p11-fig-p11-tow-thomas-dc.svg)

*$C_1=C_2=0$이라 두 커패시터를 개방해 지운 회로*

#### $C_1=C_2=0$에서 읽는 $V_Y/V_{in}$

㉠ $C_2=0$이면 $R_2$를 받는 둘째 op amp $A_2$에는 자기 귀환이 없어요. 입력 전류가 0이라 $R_2$에도 전류가 없고, $A_2$의 − 입력 전압이 곧 $V_{out}$이에요.

$$
V_Y=-A_2V_{out}
$$

$Y$가 유한하므로 $A_2\to\infty$에서 $A_1$의 출력이 0으로 눌려요.

$$
V_{out}=-\frac{V_Y}{A_2}\approx0
$$

루프 전체는 부귀환(negative feedback)이에요. $V_{out}$이 오르면 $Y$는 내려가고 $X$는 올라 $R_4$로 N을 올리니, 반전 입력인 $A_1$이 $V_{out}$을 다시 내려요.

㉡ $R_3$의 한쪽은 $A_1$의 가상 접지(virtual ground) N, 다른 쪽은 $V_{out}\approx0$이라 양단 전압이 0이에요.

$$
I_{R3}=\frac{V_{out}-V_N}{R_3}\approx\frac{0-0}{R_3}=0
$$

㉢ N에서 X까지 $A_1$, $A_2$, $-1$단을 차례로 지나면 $(-A_1)(-A_2)(-1)=-A_1A_2$인 큰 반전 증폭기 하나예요. 그래서 $R_1$이 입력 저항, $R_4$가 귀환 저항인 반전 증폭기(inverting amplifier)와 같고, $R_1$으로 들어온 전류가 모두 $R_4$로 나가요.

$$
\frac{V_{in}-0}{R_1}=\frac{0-V_X}{R_4}
$$

$$
V_X=-\frac{R_4}{R_1}V_{in}
$$

㉣ $-1$ 반전단이 $Y$를 뒤집어 $X$를 만들므로 부호만 되돌리면 돼요.

$$
V_Y=-V_X=\frac{R_4}{R_1}V_{in}
$$

$$
\frac{V_Y}{V_{in}}=\frac{R_4}{R_1}\ [\mathrm{V/V}]
$$

$R_2$와 $R_3$에 전류가 흐르지 않아 이득에서 빠지고, $R_1$·$R_4$ 반전 증폭기의 $-R_4/R_1$을 $-1$단이 한 번 더 뒤집어 양의 $R_4/R_1$이 돼요.

검산: 저주파($s\to0$)에서는 커패시터가 개방이라 $C_1=C_2=0$과 같고, 식 (15.114)에 $C_1=C_2=0$을 넣으면 $\dfrac{R_3R_4/R_1}{R_3}=\dfrac{R_4}{R_1}$로 같아요.

**페이지 요약**

$C_1=C_2=0$이면 $A_1$·$A_2$·$-1$단이 N에서 X까지 큰 반전 증폭기 하나가 되어, $R_1$ 입력·$R_4$ 귀환의 반전 증폭기로 읽혀요.

귀환 없는 $A_2$ 때문에 $V_{out}\approx0$이라 $R_2$·$R_3$에는 전류가 없어요.

$$
V_X=-\frac{R_4}{R_1}V_{in}
$$

$$
\frac{V_Y}{V_{in}}=\frac{-V_X}{V_{in}}=\frac{R_4}{R_1}
$$

---

<a id="p12"></a>

### P12. 노턴 등가로 본 Tow-Thomas의 R1

P15.33 · 장말문제 15.33

#### 주어진 조건

- 식 (15.114)에 따르면 $R_1$은 토우–토마스 필터의 저주파 이득에 영향을 주고 주파수 응답의 모양은 바꾸지 않는다.
- 식 (15.114)는 $V_Y/V_{in}=(R_3R_4/R_1)/(R_2R_3R_4C_1C_2s^2+R_2R_4C_2s+R_3)$이다.
- Fig 15.37에서 $V_{in}$과 $R_1$을 노턴 등가로 바꾼다.

#### 구할 것

- 이득과 주파수 응답에 미치는 효과가 다른 이유를 노턴 회로로 직관적으로 설명한다.

![그림 P15.33](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/c7334d83ae8b09b7-fig15-37.png)

![입력 전류원 I_in이 접지에서 첫 op amp의 반전 입력 노드로 전류를 넣고, 같은 노드와 접지 사이에 R1이 병렬로 걸려요. 반전 입력 노드와 V_out 사이에 R3와 C1이 병렬로 있고, V_out은 R2를 거쳐 C2 적분기의 반전 입력으로 가서 출력 Y가 돼요. Y는 -1 증폭기를 거쳐 X가 되고, X는 R4를 거쳐 첫 op amp의 반전 입력 노드로 돌아와요. Y에서 아래로 내려온 도선이 맨 오른쪽의 출력 단자 V_Y로 이어져요. 두 op amp의 비반전 입력은 접지예요.](figures_문제설명_1204_Biquad_Filters/p12-fig-p12-norton.svg)

*$V_{in}$과 직렬 $R_1$을 노턴 등가로 바꾼 회로*

#### 노턴 등가로 본 입력

㉠ $V_{in}$과 직렬 $R_1$을 노턴 등가(Norton equivalent)로 바꾸면 전류원 $I_{in}$과 병렬 $R_1$이 돼요.

$$
I_{in}=\frac{V_{in}}{R_1}
$$

㉡ 병렬 $R_1$은 첫 op amp의 반전 입력(가상 접지, $V_-=0$)과 접지 사이에 걸려 양단 전압이 0이에요. 전류가 흐르지 않으니 회로에서 지워져요. 이 노드가 가상 접지가 아니었다면 $R_1$이 노드를 로딩해 극점이 바뀌었을 거예요.

$$
I_{R_1}=\frac{V_-}{R_1}=0
$$

반전 입력 노드로 들어오는 전류는 $I_{in}$ 하나이고, 나가는 전류는 $R_4$와 $R_3\parallel C_1$ 가지예요. 적분기와 반전기에서 $V_{out}=-sR_2C_2V_Y$, $V_X=-V_Y$를 대입해요.

$$
I_{in}=\frac{V_Y}{R_4}+sR_2C_2V_Y\left(sC_1+\frac{1}{R_3}\right)
$$

$$
\frac{V_Y}{I_{in}}=\frac{R_3R_4}{R_2R_3R_4C_1C_2s^2+R_2R_4C_2s+R_3}
$$

분모는 $R_2,R_3,R_4,C_1,C_2$만으로 정해지고 $R_1$이 없어요.

$$
\omega_0=\frac{1}{\sqrt{R_2R_4C_1C_2}}
$$

$$
Q=R_3\sqrt{\frac{C_1}{R_2R_4C_2}}
$$

$R_1$은 주입 전류의 크기만 $1/R_1$배로 정하는 앞단 인자예요.

$$
\frac{V_Y}{V_{in}}=\frac{1}{R_1}\cdot\frac{V_Y}{I_{in}}
$$

$$
\left.\frac{V_Y}{V_{in}}\right|_{s=0}=\frac{R_4}{R_1}
$$

∴ $R_1$을 바꾸면 저주파 이득 $R_4/R_1$만 달라지고, $\omega_0$·$Q$를 정하는 나머지 망은 $R_1$을 보지 못하므로 주파수 응답의 모양은 그대로예요.

**페이지 요약**

노턴 등가에서 병렬 $R_1$은 가상 접지와 접지 사이에 걸려 전류가 0이라 사라지고, $R_1$은 주입 전류 $I_{in}=V_{in}/R_1$의 크기만 정해요.

$V_Y/V_{in}=(1/R_1)(V_Y/I_{in})$에서 분모에 $R_1$이 없어 $\omega_0$·$Q$는 그대로이고 저주파 이득 $R_4/R_1$만 변해요.

---

원 문제·정리노트·PDF는 보존해요.
