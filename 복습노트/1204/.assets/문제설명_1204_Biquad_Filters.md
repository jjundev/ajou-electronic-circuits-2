# 전자회로2 복습 1204 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 통과대역 이득 K를 갖는 Sallen-Key 전달함수와 Q](#p1)
  - [P2. 동일 소자 Sallen-Key의 복소 극점과 K=3 발진 경계](#p2)
  - [P3. KHN 대역통과 전달함수 유도와 R5·R6 설계](#p3)
  - [P4. 귀환 저항 R5를 제거한 KHN의 고역통과 전달함수](#p4)
  - [P5. Tow-Thomas 저역통과 전달함수 유도와 필터 설계](#p5)
  - [P6. Tow-Thomas 바이쿼드의 ω_n과 Q 독립 조절 설계](#p6)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 통과대역 이득 K를 갖는 Sallen-Key 전달함수와 Q

2021-1_기말-Q6 · 기출 6 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1204_Biquad_Filters-%EB%AC%B8%EC%A0%9C.pdf)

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

![입력 전압원 Vin에서 R1을 거쳐 노드 Y, 다시 R2를 거쳐 노드 X로 이어져요. X에서 C2가 접지로 내려가고 X는 op amp의 + 입력이에요. Y에서 C1이 위로 돌아 출력 노드 Vout에 연결돼요. op amp의 − 입력은 R3를 거쳐 출력에, R4를 거쳐 접지에 연결돼요.](figures_문제설명_1204_Biquad_Filters/p1-fig-sallen-key-gain.svg)

*$R_3$·$R_4$가 비반전 증폭기를 이루고, $C_1$이 $Y$와 출력 사이를 잇는 Sallen-Key 회로(이상 연산증폭기)*

#### 전달함수 $V_{out}/V_{in}$

op amp의 + 입력이 $X$라서 $X$ 노드를 거쳐 두 인자의 곱으로 나눠요.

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

㉡ + 입력으로도 전류가 들어가지 않아 $R_2$를 지난 전류가 모두 $C_2$로 흘러요. $X$ 노드 KCL에 $V_X=1$을 넣어요.

$$
\frac{V_Y-1}{R_2}=sC_2
$$

$$
V_Y=1+sR_2C_2
$$

㉢ $Y$ 노드 KCL에서는 $R_1$으로 들어온 전류가 $R_2$와 $C_1$ 두 가지로 나가요. $C_1$의 다른 끝은 출력($V_{out}=K$)이라 양단 전압이 $V_Y-K$예요.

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

$V_{out}/V_{in}=K/V_{in}=K/D(s)$에 $K=1+R_3/R_4$와 $1-K=-R_3/R_4$를 대입해요.

$$
\begin{aligned}D(s)&=s^2R_1R_2C_1C_2\\&\quad+s(R_1+R_2)C_2\\&\quad-s\frac{R_3}{R_4}R_1C_1+1\end{aligned}
$$

검산: $s=0$이면 커패시터가 개방돼 $V_X=V_{in}$이므로 DC 이득이 $K$여야 하고, $D(0)=1$이라 식도 $K$가 돼요.

$$
\frac{V_{out}}{V_{in}}=\frac{1+\dfrac{R_3}{R_4}}{D(s)}
$$

$$
\begin{aligned}D(s)&=s^2R_1R_2C_1C_2\\&\quad+s(R_1+R_2)C_2\\&\quad-s\frac{R_3}{R_4}R_1C_1+1\end{aligned}
$$

분자가 상수라 DC 이득 $1+R_3/R_4$인 2차 low-pass예요.

성립 조건: 이상 연산증폭기(가상 단락, 입력 전류 $0$).

**페이지 요약**

이상 연산증폭기 조건에서 $V_X=1$, $V_{out}=K$로 기준을 두고 $X$·$Y$ 노드 KCL을 차례로 정리하면 $V_{in}$이 곧 분모 $D(s)$예요.

$$
K=1+\frac{R_3}{R_4}
$$

$$
H(s)=\frac{K}{D(s)}
$$

$$
\begin{aligned}D(s)&=s^2R_1R_2C_1C_2\\&\quad+s(R_1+R_2)C_2\\&\quad-s\frac{R_3}{R_4}R_1C_1+1\end{aligned}
$$

$C_1$은 출력에 걸려 있어 $Y$ 노드 KCL에서 양단 전압이 $V_Y-V_{out}$이에요.

---

<a id="p2"></a>

### P2. 동일 소자 Sallen-Key의 복소 극점과 K=3 발진 경계

E15.17 · 예제 15.17 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1204_Biquad_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- Fig 15.34의 일반적인 SK 회로에서 $R_1=R_2$, $C_1=C_2$로 둔다.
- 식 (15.66)의 전달 함수는 $\dfrac{V_{out}}{V_{in}}=\dfrac{K}{R_1R_2C_1C_2s^2+[(R_1+R_2)C_2-(K-1)R_1C_1]s+1}$, $K=1+R_3/R_4$이다.

#### 구할 것

- 이 필터가 복소 극점을 갖는지 판별한다.

![그림 E15.17](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/408cb446aa477f53-fig15-34.png)

![입력 전압원 Vin이 R1을 거쳐 노드 Y, 다시 R2를 거쳐 노드 X로 이어져요. X에서 C2가 접지로 내려가고 X는 연산 증폭기의 + 입력이에요. C1은 노드 Y와 출력 Vout 사이에 걸려 있어요. 출력에서 R3를 거쳐 − 입력 노드로 돌아오고, 그 노드에서 R4가 접지로 내려가 비반전 증폭기를 이뤄요.](figures_문제설명_1204_Biquad_Filters/p2-fig-general-sk.svg)

*$C_1$이 $Y$와 출력 사이에 걸리고 $R_3$, $R_4$가 이득 $K$를 정하는 원 회로(이상 연산 증폭기)*

#### 복소 극점 판별

㉡ 이상 연산증폭기(가상 단락, 입력 전류 $0$)에서 $R_3$, $R_4$는 비반전 증폭기(non-inverting amplifier)의 분압이라 $K$는 1보다 작아질 수 없어요.

$$
K=1+\frac{R_3}{R_4}\ge1
$$

㉠ $C_1$은 $Y$를 출력에 묶는 양귀환(positive feedback) 경로라 $s$ 계수(감쇠 항)에서 $(K-1)R_1C_1$을 빼요. $R_1=R_2=R$, $C_1=C_2=C$이면 수동 항 $(R_1+R_2)C_2=2RC$에서 $(K-1)RC$가 빠져요.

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

$\Delta\lt0$은 $1\lt K\lt5$이고, 이 중 안정한 LHP 복소 극점 구간 $1\lt K\lt3$이 $Q\gt1/2$에 대응해요. $K=1$(단위 이득 버퍼)이면 $\Delta=0$이라 $D(s)=(1+sRC)^2$, $-1/(RC)$의 실수 중근이에요.

극점의 실수부가 $-(3-K)/(2RC)$라 왼쪽 반평면(LHP)에 있으려면 $K\lt3$이어야 해요. $3\le K\lt5$의 복소 극점은 $j\omega$ 축 위나 오른쪽 반평면이라 필터로 쓸 수 없어요.

**판별:** $1\lt K\lt5$($0\lt R_3/R_4\lt4$)이면 복소 극점을 가져요.

$$
1\lt K\lt5\ \Leftrightarrow\ 0\lt\frac{R_3}{R_4}\lt4
$$

$$
s_{p1,2}=\frac{-(3-K)\pm j\sqrt{(K-1)(5-K)}}{2RC}
$$

안정한 필터로 쓰는 범위는 $1\lt K\lt3$($0\lt R_3/R_4\lt2$)이고, $K=1$이면 $-1/(RC)$ 중근이라 복소 극점이 없어요.

성립 조건: 이상 연산증폭기(가상 단락, 입력 전류 $0$), $R_1=R_2=R$, $C_1=C_2=C$.

**페이지 요약**

이상 연산증폭기에서 $R_1=R_2$, $C_1=C_2$이면 감쇠 항이 $(3-K)RC$가 되어 $1\lt K\lt5$일 때 복소 극점이 생겨요.

$$
D(s)=R^2C^2s^2+(3-K)RCs+1
$$

$$
Q=\frac{1}{3-K}
$$

안정한 복소 극점 범위는 $1\lt K\lt3$($0\lt R_3/R_4\lt2$)이에요.

$K=1$은 $-1/(RC)$ 실수 중근이에요.

---

<a id="p3"></a>

### P3. KHN 대역통과 전달함수 유도와 R5·R6 설계

2021-1_기말-Q5 · 기출 5 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1204_Biquad_Filters-%EB%AC%B8%EC%A0%9C.pdf)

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

![V_Y는 R3를 거쳐, V_out은 R6를 거쳐 반전 입력 노드 V마이너스에 모여요. V_in은 R4를 거쳐, V_X는 R5를 거쳐 비반전 입력 노드 V플러스에 모여요. 연산증폭기 출력이 V_out이고 R6가 출력에서 반전 입력으로 되돌아가요.](figures_문제설명_1204_Biquad_Filters/p3-fig-khn-summer.svg)

*첫 연산증폭기 합산단 ($V_X$, $V_Y$는 두 적분기 출력, 이상 연산증폭기)*

#### (1) 합산단의 $V_{out}$과 대역 통과 전달 함수

원문에 연산증폭기 가정이 없어 이상 연산증폭기(입력 전류 $0$, $V_+=V_-$)로 풀어요.

㉠ 비반전 입력으로 전류가 흐르지 않아 $V_{in}$과 $V_X$가 $R_4$·$R_5$로 분압(superposition)돼요.

$$
V_+=\frac{R_5}{R_4+R_5}V_{in}+\frac{R_4}{R_4+R_5}V_X=\frac{R_5V_{in}+R_4V_X}{R_4+R_5}
$$

㉡ 반전 입력도 같은 이유로 $V_Y$와 $V_{out}$이 $R_3$·$R_6$로 분압돼요.

$$
V_-=\frac{R_6}{R_3+R_6}V_Y+\frac{R_3}{R_3+R_6}V_{out}=\frac{R_6V_Y+R_3V_{out}}{R_3+R_6}
$$

가상 단락(virtual short) $V_-=V_+$를 세워 양변에 $(R_3+R_6)$을 곱한 뒤 $V_{out}$ 항만 남겨요.

$$
\frac{R_6V_Y+R_3V_{out}}{R_3+R_6}=V_+ \quad\Rightarrow\quad R_3V_{out}=(R_3+R_6)V_+-R_6V_Y
$$

양변을 $R_3$로 나누면 비반전 이득 $1+R_6/R_3$와 반전 이득 $-R_6/R_3$의 합으로 정리돼요.

$$
V_{out}=\frac{R_3+R_6}{R_3}V_+-\frac{R_6}{R_3}V_Y=\left(1+\frac{R_6}{R_3}\right)V_+-\frac{R_6}{R_3}V_Y
$$

여기에 위에서 구한 $V_+$ 식을 대입하면 합산단의 $V_{out}$ 식이 완성돼요.

$$
\begin{aligned}V_{out}&=\left(1+\frac{R_6}{R_3}\right)\frac{R_5}{R_4+R_5}V_{in}\\&\quad+\left(1+\frac{R_6}{R_3}\right)\frac{R_4}{R_4+R_5}V_X-\frac{R_6}{R_3}V_Y\end{aligned}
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
\begin{aligned}H_{BP}(s)=\frac{V_X}{V_{in}}=\frac{aV_X}{aV_{in}}&=\frac{-a\,sR_2C_2}{s^2R_1R_2C_1C_2+b\,sR_2C_2+c}\\&=\frac{-\dfrac{a}{R_1C_1}\,s}{s^2+\dfrac{b}{R_1C_1}\,s+\dfrac{c}{R_1R_2C_1C_2}}\end{aligned}
$$

분자의 $a/b=R_5/R_4$이므로 $a=b\,(R_5/R_4)$이고, 마지막에 $a$, $b$, $c$ 자리에 원래 저항비를 되돌리면 표준형이 완성돼요.

검산: $s\to0$과 $s\to\infty$에서 $H_{BP}(s)\to0$이고, 공진 주파수 $s=j\omega_n$에서는 $s^2+\omega_n^2=0$이라 $H_{BP}(j\omega_n)=-R_5/R_4$가 돼요.

$$
\begin{aligned}V_{out}&=\left(1+\frac{R_6}{R_3}\right)\frac{R_5}{R_4+R_5}V_{in}\\&\quad+\left(1+\frac{R_6}{R_3}\right)\frac{R_4}{R_4+R_5}V_X-\frac{R_6}{R_3}V_Y\end{aligned}
$$

$$
\begin{aligned}H_{BP}(s)=\frac{V_X}{V_{in}}&=\frac{-\left(1+\dfrac{R_6}{R_3}\right)\dfrac{R_5}{R_4+R_5}\cdot\dfrac{1}{R_1C_1}\,s}{s^2+\left(1+\dfrac{R_6}{R_3}\right)\dfrac{R_4}{R_4+R_5}\cdot\dfrac{1}{R_1C_1}\,s+\dfrac{R_6}{R_3R_1R_2C_1C_2}}\\&=-\frac{R_5}{R_4}\cdot\frac{(\omega_n/Q)\,s}{s^2+(\omega_n/Q)\,s+\omega_n^2}\end{aligned}
$$

$$
\omega_n^2=\frac{c}{R_1R_2C_1C_2}=\frac{R_6}{R_3R_1R_2C_1C_2}
$$

$$
\frac{\omega_n}{Q}=\frac{b}{R_1C_1}=\left(1+\frac{R_6}{R_3}\right)\frac{R_4}{R_4+R_5}\cdot\frac{1}{R_1C_1}
$$

성립 조건: 이상 연산증폭기 가정(원문 미제시, 가상 단락 및 입력 전류 $0$).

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

성립 조건: 이상 연산증폭기 가정(원문 미제시) 및 $R_1=R_2=R_3=R_4=1\ \mathrm{k\Omega}$, $C_1=C_2=10\ \mathrm{pF}$.

**페이지 요약**

원문에 가정이 없어 이상 연산증폭기로 두고, 합산단 저항비를 $a$, $b$, $c$로 묶어 $V_Y=1$부터 역방향으로 대입해요.

$$
V_{out}=aV_{in}+bV_X-cV_Y
$$

$$
aV_{in}=s^2R_1R_2C_1C_2+b\,sR_2C_2+c
$$

$$
\omega_n^2=\frac{c}{R_1R_2C_1C_2}
$$

$$
\frac{\omega_n}{Q}=\frac{b}{R_1C_1}
$$

설계 순서: $\omega_n$으로 $c=R_6/R_3$를 먼저 구한 뒤 $b=\frac{1+c}{1+R_5/R_4}$로 $R_5$를 연쇄 역산해요.

---

<a id="p4"></a>

### P4. 귀환 저항 R5를 제거한 KHN의 고역통과 전달함수

P15.29 · 장말문제 15.29 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1204_Biquad_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- Fig 15.36(b)에서 $R_5$를 빠뜨려 해당 귀환 가지가 개방된다.
- 식 (15.95)의 표준형은 $V_{out}/V_{in}=\alpha s^2/[s^2+(\omega_n/Q)s+\omega_n^2]$이며 $\alpha$는 분자 계수이다.

#### 구할 것

- 변경된 $V_{out}/V_{in}$을 유도하고 $\alpha,Q,\omega_n$을 구한다.

![그림 P15.29](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/98486b02070206cc-fig15-36-b.png)

![입력 V_in이 R4를 거쳐 첫 연산 증폭기 A1의 플러스 입력 노드 P에 연결되고, R5가 빠져 P에는 다른 가지가 없어요. A1의 마이너스 입력 노드 N은 R6를 거쳐 A1 출력 V_out에, R3를 거쳐 맨 오른쪽 적분기 출력 Y에 연결돼요. V_out은 R1과 C1로 된 반전 적분기를 지나 노드 X가 되고, X는 R2와 C2로 된 두 번째 반전 적분기를 지나 Y가 돼요. 두 적분기의 플러스 입력은 접지이고, V_out은 아래쪽 도선으로 오른쪽 출력 단자까지 이어져요.](figures_문제설명_1204_Biquad_Filters/p4-fig-khn-no-r5.svg)

*$R_5$를 뺀 Fig 15.36(b) KHN 바이쿼드(이상 연산 증폭기). $P$·$N$은 A1의 +·− 입력이에요.*

#### $R_5$를 뺀 KHN의 전달 함수

㉠ $R_5$가 빠지면 A1의 + 입력 노드 $P$에는 $R_4$만 남아요. 이상 연산증폭기 입력 전류가 $0$이라 $R_4$에 전압 강하가 없고, 대역 통과 출력 $X$를 $P$로 되돌리던 경로도 사라져요.

$$
V_P=V_{in}
$$

㉡ − 입력 노드 $N$은 $R_6$로 $V_{out}$, $R_3$로 $V_Y$에 이어져 두 전압의 중첩(superposition)이에요. 가상 단락(virtual short)으로 $V_N=V_P=V_{in}$이에요.

$$
V_N=\frac{R_3V_{out}+R_6V_Y}{R_3+R_6}=V_{in}
$$

$$
V_{out}=\left(1+\frac{R_6}{R_3}\right)V_{in}-\frac{R_6}{R_3}V_Y
$$

P3과 같은 틀로 계수를 $a$, $c$로 묶어둬요($R_5$ 귀환이 빠져 $b=0$인 경우예요).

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
\begin{aligned}\frac{V_{out}}{V_{in}}=\frac{aV_{out}}{aV_{in}}&=\frac{a\,s^2R_1R_2C_1C_2}{s^2R_1R_2C_1C_2+c}\\&=\frac{a\,s^2}{s^2+\dfrac{c}{R_1R_2C_1C_2}}\end{aligned}
$$

검산: $s\to0$이면 적분기 출력이 커져 저주파가 막히므로 $V_{out}/V_{in}\to0$이고, $s\to\infty$이면 $V_X,V_Y\to0$이라 비반전 이득 $V_{out}/V_{in}\to1+R_6/R_3=\alpha$와 같아요.

$$
\frac{V_{out}}{V_{in}}=\frac{\left(1+\dfrac{R_6}{R_3}\right)s^2}{s^2+\dfrac{R_6}{R_3R_1R_2C_1C_2}}
$$

식 (15.95)의 표준형과 계수를 맞추면 $b=0$이라 $s^1$ 항이 없어 $\omega_n/Q=0$이에요.

$$
\boxed{\alpha=a=1+\frac{R_6}{R_3}}
$$

$$
\boxed{\omega_n=\sqrt{\frac{c}{R_1R_2C_1C_2}}=\sqrt{\frac{R_6}{R_3R_1R_2C_1C_2}}}
$$

$$
\boxed{\frac{\omega_n}{Q}=0\ \Rightarrow\ Q\to\infty}
$$

**의미:** 감쇠($s$ 항)는 $X$를 + 입력으로 되돌리던 $R_5$ 경로에서만 생겼고, 그 경로가 끊겨 극점이 허수축 위 $s=\pm j\omega_n$에 놓여요.

성립 조건: 이상 연산증폭기(가상 단락, 입력 전류 $0$) 및 $R_5$ 개방.

**페이지 요약**

이상 연산증폭기에서 $R_5$를 빼면 $V_{out}=aV_{in}-cV_Y$($b=0$)가 되고, $V_Y=1$ 대입 뒤 $R_1R_2C_1C_2$로 나누면 감쇠 $s$ 항이 0인 고역 통과가 돼요.

$$
\frac{V_{out}}{V_{in}}=\frac{\left(1+R_6/R_3\right)s^2}{s^2+\dfrac{R_6}{R_3R_1R_2C_1C_2}}
$$

$$
\alpha=1+\frac{R_6}{R_3}
$$

$$
\omega_n=\sqrt{\frac{R_6}{R_3R_1R_2C_1C_2}}
$$

$b=0$이므로 $Q\to\infty$(허수축 극점)예요.

---

<a id="p5"></a>

### P5. Tow-Thomas 저역통과 전달함수 유도와 필터 설계

2023-1_기말-Q5 · 기출 5 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1204_Biquad_Filters-%EB%AC%B8%EC%A0%9C.pdf)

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

![입력 Vin이 R1을 거쳐 첫 op amp의 − 입력 노드로 들어가요. 이 노드와 첫 op amp 출력 Vout 사이에 R3과 C1이 병렬로 걸려 있어요. Vout은 R2를 거쳐 둘째 op amp의 − 입력으로 가고, 그 − 입력과 출력 Y 사이에 C2가 있어요. Y는 이득 −1 반전기를 지나 X가 되고, X는 맨 위 R4를 거쳐 첫 op amp의 − 입력 노드로 돌아와요. 두 op amp의 + 입력은 접지예요. Y에서 아래로 내려간 도선이 맨 오른쪽 출력 단자 V_Y로 이어져요.](figures_문제설명_1204_Biquad_Filters/p5-fig-tow-thomas.svg)

*반전기 −1, $C_2$ 적분기, 첫 op amp의 가상 접지 노드와 출력 단자 $V_Y$(이상 연산증폭기)*

#### 전달함수 $V_Y/V_{in}(s)$

구할 출력은 둘째 op amp 출력 $Y$를 맨 오른쪽 단자로 낸 $V_Y$예요. 선형 회로이므로 기준을 $V_Y=1$로 두면 $V_Y/V_{in}=1/V_{in}$이에요.

㉠ 이득 $-1$ 반전기(inverter)라 귀환 노드 $X$는 $Y$의 부호만 바꿔요.

$$
V_X=-V_Y=-1
$$

㉡ 이상 op amp의 + 입력이 접지라 둘째 op amp의 − 입력은 가상 접지(virtual ground)이고 입력 전류가 $0$이에요. $R_2$와 $C_2$ 가지 전류 KCL에서 $V_Y=1$을 넣어요.

$$
\frac{V_{out}}{R_2}+sC_2V_Y=0 \quad\Rightarrow\quad V_{out}=-sR_2C_2V_Y=-sR_2C_2
$$

㉢ 첫 op amp의 − 입력도 가상 접지($0\ \mathrm{V}$)라 $R_1$, $R_4$, $R_3$, $C_1$ 네 가지 전류는 각 소자 반대쪽 끝 전압만으로 정해져요. 이 노드로 들어오는 전류의 합이 $0$이에요.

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

양변에 $R_4$를 곱해 상수항을 $1$로 맞춘 뒤 $V_Y/V_{in}=1/V_{in}$을 취해요.

$$
\frac{V_Y}{V_{in}}(s)=\frac{R_4/R_1}{s^2R_2R_4C_1C_2+s\,\dfrac{R_2R_4C_2}{R_3}+1}
$$

$$
\frac{V_Y}{V_{in}}(s)=\frac{1/\left(R_1R_2C_1C_2\right)}{s^2+\dfrac{s}{R_3C_1}+\dfrac{1}{R_2R_4C_1C_2}}
$$

분자에 $s$가 없고 분모가 2차라 2차 low-pass예요.

검산: $s\to0$이면 $+R_4/R_1$이에요. DC에서는 $C_2$ 적분기가 $V_{out}=0$을 강제하므로 가상 접지 노드 KCL이 $V_{in}/R_1+V_X/R_4=0$, 즉 $V_X=-(R_4/R_1)V_{in}$이 되고, 반전기를 지난 $V_Y=+(R_4/R_1)V_{in}$과 맞아요.

성립 조건: 이상 연산증폭기(두 반전 입력이 가상 접지, 입력 전류 $0$).

**페이지 요약**

이상 연산증폭기 조건에서 $V_Y=1$로 두고 $V_X=-1$, $V_{out}=-sR_2C_2$를 첫 단 가상 접지 KCL에 넣으면 $1/V_{in}$이 2차 low-pass예요.

$$
\frac{V_{in}}{R_1}+\frac{V_X}{R_4}+V_{out}\left(\frac{1}{R_3}+sC_1\right)=0
$$

$$
\frac{V_Y}{V_{in}}=\frac{R_4/R_1}{s^2R_2R_4C_1C_2+\dfrac{sR_2R_4C_2}{R_3}+1}
$$

DC 이득이 $+R_4/R_1$인지로 반전기 부호를 검산해요.

---

<a id="p6"></a>

### P6. Tow-Thomas 바이쿼드의 ω_n과 Q 독립 조절 설계

E15.20 · 예제 15.20 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1204_Biquad_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 대상은 토우–토마스 바이쿼드이다.
- 본문 Fig 15.37의 첫 연산증폭기 출력은 대역통과, 노드 $Y$는 저역통과 출력을 제공하며 식 (15.114)의 분모는 $R_2R_3R_4C_1C_2s^2+R_2R_4C_2s+R_3$이다.

#### 구할 것

- $\omega_n$과 $Q$를 독립적으로 조절할 수 있음을 증명한다.

![그림 E15.20](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1204_Biquad_Filters/c7334d83ae8b09b7-fig15-37.png)

![입력 V_in이 R1을 거쳐 첫 연산증폭기의 반전 입력에 연결되고, 그 노드와 첫 출력 V_out 사이에 R3와 C1이 병렬로 걸려 있어요. V_out은 R2를 거쳐 둘째 연산증폭기의 반전 입력으로 가고, 그 입력과 출력 Y 사이에 C2가 있어요. Y는 -1 반전기를 지나 X가 되고, X는 R4를 거쳐 첫 연산증폭기의 반전 입력으로 되돌아가요. 두 연산증폭기의 비반전 입력은 접지예요.](figures_문제설명_1204_Biquad_Filters/p6-fig-tow-thomas-loop.svg)

*$V_{out}$(대역통과) → 적분기 $Y$(저역통과) → 반전기 $X$ → $R_4$로 첫 단 입력에 되돌아오는 루프(이상 연산증폭기)*

#### 루프를 따라 첫 단 가상 접지까지

선형 회로이므로 기준을 $V_Y=1$로 두면 $1/(sR_2C_2)$ 분수 없이 첫 단 KCL로 올라갈 수 있어요.

㉠ 이상 연산증폭기의 비반전 입력이 접지라 반전 입력은 가상 접지(virtual ground)이고 입력 전류가 $0$이에요. 둘째 연산증폭기는 $R_2$로 들어온 전류가 $C_2$에 흐르는 반전 적분기(inverting integrator)라 KCL에서 $V_{out}=-sR_2C_2V_Y$예요.

$$
\frac{V_{out}}{R_2}+sC_2V_Y=0 \quad\Rightarrow\quad V_{out}=-sR_2C_2
$$

㉡ $-1$ 반전기가 부호를 뒤집어 $R_4$ 끝의 전압은 $-1$이에요.

$$
V_X=-V_Y=-1
$$

㉢ 첫 연산증폭기의 반전 입력은 가상 접지이고 입력 전류가 $0$이라, $R_1$과 $R_4$로 들어온 전류가 모두 $R_3\parallel C_1$을 지나 $V_{out}$으로 나가요.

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

극한 확인: $R_3\to\infty$이면 $\omega_n$은 그대로인 채 $Q\to\infty$가 되어 두 극점이 허수축에 놓여요.

성립 조건: 이상 연산증폭기(두 반전 입력이 가상 접지, 입력 전류 $0$).

**페이지 요약**

이상 연산증폭기 조건에서 $V_Y=1$로 두고 $V_X=-1$, $V_{out}=-sR_2C_2$를 첫 단 가상 접지 KCL에 넣으면 $R_3$는 $Q$에만 들어가요.

$$
\omega_n=\frac{1}{\sqrt{R_2R_4C_1C_2}}
$$

$$
Q=R_3\sqrt{\frac{C_1}{R_2R_4C_2}}
$$

먼저 $R_2$(또는 $R_4$)로 $\omega_n$을 맞춘 뒤 $R_3$로 $Q$를 조절해요.

$R_3\to\infty$이면 $\omega_n$은 그대로인 채 $Q\to\infty$가 되어 두 극점이 허수축에 놓여요.

---

원 문제·정리노트·PDF는 보존해요.
