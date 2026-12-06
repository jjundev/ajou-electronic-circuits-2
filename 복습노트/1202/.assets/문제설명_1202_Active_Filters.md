# 전자회로2 복습 1202 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 2차 대역통과 응답의 3 dB 반전력 대역폭](#p1)
  - [P2. 고역통과 Sallen-Key 전달함수와 R1·Q 조건](#p2)
  - [P3. 커패시터 위치가 바뀐 Sallen-Key 전달함수 해석](#p3)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 2차 대역통과 응답의 3 dB 반전력 대역폭

E15.12 · 예제 15.12 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1202_Active_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 2차 대역통과 필터의 응답은 식 (15.28)로 주어진다.
- 식 (15.28)은 $H(s)=\beta s/[s^2+(\omega_n/Q)s+\omega_n^2]$이다.

#### 구할 것

- 이 응답의 $-3\ \mathrm{dB}$ 대역폭을 구한다.

#### 중심 이득과 주파수 편차 항으로 정리하기

안정한 2차 대역통과 필터($\omega_n\gt0$, $Q\gt0$, $\beta\gt0$)의 전달함수 식 (15.28)에서 분자·분모를 $(\omega_n/Q)s$로 나누면 상수인 중심 이득과 주파수 편차 항이 분리돼요.

$$
H(s)=\frac{\beta s}{s^2+\dfrac{\omega_n}{Q}s+\omega_n^2}=\frac{\beta Q/\omega_n}{1+\dfrac{Q}{\omega_n}\left(s+\dfrac{\omega_n^2}{s}\right)}
$$

$s=j\omega$ ($\omega\gt0$)를 대입하면 $s+\omega_n^2/s=j(\omega-\omega_n^2/\omega)$가 되어 분모의 허수부만 주파수에 따라 변해요.

$$
H(j\omega)=\frac{\beta Q/\omega_n}{1+jQ\left(\dfrac{\omega}{\omega_n}-\dfrac{\omega_n}{\omega}\right)}
$$

허수부가 $0$이 되는 중심 주파수 $\omega=\omega_n$에서 이득의 크기가 최댓값에 도달해요.

$$
|H(j\omega_n)|=\frac{\beta Q}{\omega_n}
$$

$-3\ \mathrm{dB}$ 반전력 지점은 크기가 최댓값의 $1/\sqrt{2}$인 곳, 즉 분모의 크기가 $\sqrt{2}$인 주파수이므로 허수부가 $\pm1$이어야 해요.

$$
Q\left(\frac{\omega}{\omega_n}-\frac{\omega_n}{\omega}\right)=\pm1
$$

양변에 $\omega_n\omega/Q$를 곱하면 $\omega$에 관한 2차 방정식이 되고, $\omega\gt0$인 양의 근이 각각 위쪽과 아래쪽 반전력 주파수 $\omega_2$, $\omega_1$이에요.

$$
\omega^2\mp\frac{\omega_n}{Q}\omega-\omega_n^2=0
$$

$$
\omega_2=\omega_n\left(\sqrt{1+\frac{1}{4Q^2}}+\frac{1}{2Q}\right)
$$

$$
\omega_1=\omega_n\left(\sqrt{1+\frac{1}{4Q^2}}-\frac{1}{2Q}\right)
$$

근호 항이 두 근에 같게 들어 있어 차를 구하면 소거돼요. 또한 $\omega_1\omega_2=\omega_n^2$이라 $\omega_n$은 두 반전력 주파수의 기하 평균이고, 식 (15.30)의 $\omega_0$는 여기의 $\omega_n$에 해당해요.

$$
\mathrm{BW}_{-3\,\mathrm{dB}}=\omega_2-\omega_1=\frac{\omega_n}{Q}\ [\mathrm{rad/s}]
$$

$\omega_n\gt0$, $Q\gt0$, $\beta\gt0$인 2차 대역통과 응답에서 최댓값 $\beta Q/\omega_n$의 $1/\sqrt{2}$ 지점을 $-3\ \mathrm{dB}$ 기준으로 삼을 때 성립하며, $\beta$와 무관해요(정규화 대역폭은 $1/Q$, 헤르츠 단위는 $\omega_n/(2\pi Q)\ [\mathrm{Hz}]$).

**페이지 요약**

2차 대역통과 응답의 $-3\ \mathrm{dB}$ 대역폭은 $\omega_2-\omega_1=\omega_n/Q\ [\mathrm{rad/s}]$예요.

성립 조건은 $\omega_n\gt0$, $Q\gt0$, $\beta\gt0$인 2차 대역통과 필터에서 최댓값 $|H(j\omega_n)|=\beta Q/\omega_n$의 $1/\sqrt{2}$ 지점을 $-3\ \mathrm{dB}$ 차단 주파수로 정의하는 거예요.

$$
H(j\omega)=\frac{\beta Q/\omega_n}{1+jQ\left(\dfrac{\omega}{\omega_n}-\dfrac{\omega_n}{\omega}\right)}
$$

반전력 조건 $Q(\omega/\omega_n-\omega_n/\omega)=\pm1$의 두 양의 근이 $\omega_1$, $\omega_2$이고 $\omega_1\omega_2=\omega_n^2$이에요.

정규화 대역폭은 $1/Q$이고 식 (15.30)의 $\omega_0$는 $\omega_n$에 해당해요.

---

<a id="p2"></a>

### P2. 고역통과 Sallen-Key 전달함수와 R1·Q 조건

2023-1_기말-Q4 · 기출 4 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1202_Active_Filters-%EB%AC%B8%EC%A0%9C.pdf)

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

![입력 전압원 Vin에서 커패시터 C1을 거쳐 분기 노드 Y, 다시 커패시터 C2를 거쳐 노드 X로 이어져요. X에서 저항 R1이 접지로 내려가고 X는 연산증폭기의 + 입력이에요. Y에서 저항 R2가 위로 돌아 출력 노드 Vout에 연결돼요. 연산증폭기 출력과 R2 귀환선, − 입력 귀환선, 오른쪽 Vout 단자선이 출력 합류점(4-갈래 접속점)에서 만나 단위이득 버퍼를 이뤄요.](figures_문제설명_1202_Active_Filters/p2-fig-p2-sallen-key-hpf.svg)

*출력이 − 입력에 바로 연결된 단위이득 버퍼와 두 노드 Y, X (이상적인 연산증폭기)*

#### (1) 전달함수 $V_{out}/V_{in}$

㉠ 이상적인 연산증폭기(op amp)의 출력이 $-$ 입력에 바로 연결된 단위이득 버퍼(unity-gain buffer)이므로 가상 단락에 의해 $V_X=V_{out}$이고, $+$ 입력으로는 전류가 흐르지 않아 $I_+=0$이에요.

선형 회로의 전달비를 구하므로 출력 쪽 기준 노드 전압을 $V_X=1$로 정규화하면 $V_{out}=1$이 되어 $\dfrac{V_{out}}{V_{in}}=\dfrac{1}{V_{in}}$을 바로 구할 수 있어요.

㉡ 노드 $X$에서 $+$ 입력으로 들어가는 전류가 $0$이므로, $C_2$를 통해 들어오는 전류는 모두 $R_1$을 통해 접지로 빠져나가요.

$$
sC_2(V_Y-1)=\frac{1}{R_1}
$$

$$
V_Y=1+\frac{1}{sR_1C_2}
$$

㉢ 노드 $Y$로 $C_1$을 통해 들어오는 전류는 $C_2$로 나가는 전류 $\dfrac{1}{R_1}$과 $R_2$로 나가는 전류 $\dfrac{V_Y-V_{out}}{R_2}$의 합이에요.

$V_{out}=1$과 앞서 구한 $V_Y-1=\dfrac{1}{sR_1C_2}$를 그대로 대입해 분수 중첩을 없애요.

$$
sC_1(V_{in}-V_Y)=\frac{1}{R_1}+\frac{V_Y-1}{R_2}=\frac{1}{R_1}+\frac{1}{sR_1R_2C_2}
$$

$V_Y=1+\dfrac{1}{sR_1C_2}$를 대입해 $V_{in}$ 항만 남긴 뒤 양변에 $sR_1R_2C_2$를 곱해요.

$$
sC_1V_{in}=sC_1+\frac{C_1+C_2}{R_1C_2}+\frac{1}{sR_1R_2C_2}
$$

$$
s^2R_1R_2C_1C_2\,V_{in}=s^2R_1R_2C_1C_2+sR_2(C_1+C_2)+1
$$

극한 검산: $s\to0$이면 $C_1$, $C_2$가 개방돼 $V_{out}=V_X=0$, $s\to\infty$이면 단락돼 $V_{out}=V_{in}$으로 아래 식의 극한($0$과 $1$)과 일치해요.

$$
\frac{V_{out}}{V_{in}}=\frac{s^2R_1R_2C_1C_2}{s^2R_1R_2C_1C_2+sR_2(C_1+C_2)+1}
$$

이상적인 연산증폭기(단위이득 버퍼, $I_+=0$) 조건에서 성립하며, 분자가 $s^2$라 DC에서 $0$, 고주파에서 $1$로 가는 2차 고역통과(high-pass) 전달함수예요.

#### (2) $\omega_n=50\ \mathrm{M\,rad/s}$가 되는 $R_1$과 $Q$

(1)의 분자·분모를 최고차항 계수 $R_1R_2C_1C_2$로 나눠 표준 2차형 $s^2+\dfrac{\omega_n}{Q}s+\omega_n^2$과 비교해요.

$$
\frac{V_{out}}{V_{in}}=\frac{s^2}{s^2+\dfrac{C_1+C_2}{R_1C_1C_2}s+\dfrac{1}{R_1R_2C_1C_2}}
$$

$$
\omega_n^2=\frac{1}{R_1R_2C_1C_2}
$$

$$
\frac{\omega_n}{Q}=\frac{C_1+C_2}{R_1C_1C_2}
$$

$$
Q=\frac{1}{\omega_n R_2(C_1+C_2)}=\frac{\sqrt{C_1C_2}}{C_1+C_2}\sqrt{\frac{R_1}{R_2}}
$$

단위이득 버퍼($K=1$)에서는 모든 양의 소자값에서 분모의 $s$ 계수가 양수라 발진하지 않고 안정하며, $C_1=C_2$일 때 $R_1\gt R_2$이면 $Q\gt1/2$인 복소 극점이 돼요.

$\mathrm{k\Omega\cdot pF=ns}$로 환산하고, 원문 괄호의 참고 근삿값($2\pi\times8\ \mathrm{MHz}$) 대신 정확한 목표 $\omega_n=50\ \mathrm{M\,rad/s}$를 대입해요.

$$
\frac{1}{\omega_n}=\frac{1}{50\ \mathrm{M\,rad/s}}=20\ \mathrm{ns}
$$

$$
R_2C_1=10\ \mathrm{k\Omega}\cdot1\ \mathrm{pF}=10\ \mathrm{ns}
$$

$$
R_1C_2=\frac{(1/\omega_n)^2}{R_2C_1}=\frac{(20\ \mathrm{ns})^2}{10\ \mathrm{ns}}=40\ \mathrm{ns}
$$

$$
R_1=\frac{40\ \mathrm{ns}}{1\ \mathrm{pF}}=40\ \mathrm{k\Omega}
$$

검산: $\omega_n=\dfrac{1}{\sqrt{R_1R_2C_1C_2}}=\dfrac{1}{\sqrt{40\ \mathrm{ns}\cdot10\ \mathrm{ns}}}=50\ \mathrm{M\,rad/s}$로 목표값과 같아요.

$$
Q=\frac{\sqrt{C_1C_2}}{C_1+C_2}\sqrt{\frac{R_1}{R_2}}=\frac{1}{2}\sqrt{\frac{40\ \mathrm{k\Omega}}{10\ \mathrm{k\Omega}}}=1
$$

검산: $Q=\dfrac{1}{\omega_n R_2(C_1+C_2)}=\dfrac{20\ \mathrm{ns}}{10\ \mathrm{k\Omega}\cdot2\ \mathrm{pF}}=1$이에요.

$$
R_1=40\ \mathrm{k\Omega}
$$

$$
Q=1
$$

이상적인 연산증폭기(단위이득 버퍼)와 정확한 목표 $\omega_n=50\ \mathrm{M\,rad/s}$ 조건에서 얻은 값이에요.

**페이지 요약**

이상적인 단위이득 버퍼($I_+=0$)라 $V_X=V_{out}=1$로 두고 노드 $X$와 노드 $Y$의 KCL을 차례로 풀면 2차 고역통과 전달함수가 나와요.

$$
H(s)=\frac{s^2R_1R_2C_1C_2}{s^2R_1R_2C_1C_2+sR_2(C_1+C_2)+1}
$$

$$
\omega_n=\frac{1}{\sqrt{R_1R_2C_1C_2}}
$$

$$
Q=\frac{1}{\omega_n R_2(C_1+C_2)}=\frac{\sqrt{C_1C_2}}{C_1+C_2}\sqrt{\frac{R_1}{R_2}}
$$

$\mathrm{k\Omega\cdot pF=ns}$ 단위 환산과 목표 $\omega_n=50\ \mathrm{M\,rad/s}$ 조건에서 $R_1=40\ \mathrm{k\Omega}$, $Q=1$이에요.

---

<a id="p3"></a>

### P3. 커패시터 위치가 바뀐 Sallen-Key 전달함수 해석

P15.18 · 장말문제 15.18 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1202_Active_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 학생이 Fig 15.60처럼 SK 필터를 잘못 구성했다.

#### 구할 것

- 전달 함수를 구하고 이 회로가 유용하지 않은 이유를 설명한다.

![그림 P15.18](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1202_Active_Filters/b1bce883f4a963ef-fig15-60.png)

![입력 전압원 Vin이 저항 R1을 거쳐 노드 Y로 가고, Y에서 커패시터 C2가 접지로 내려가요. Y에서 저항 R2를 거쳐 노드 X가 연산증폭기의 + 입력에 연결돼요. 커패시터 C1은 노드 X와 출력 Vout 사이에 걸려 있고, 연산증폭기 출력과 C1 귀환선, − 입력 귀환선, 오른쪽 Vout 단자선이 출력 합류점(4-갈래 접속점)에서 만나 단위이득 버퍼를 이뤄요.](figures_문제설명_1202_Active_Filters/p3-fig-p3-wrong-sk.svg)

*$C_1$이 + 입력 노드 X와 출력 Vout 사이에 잘못 연결된 원 회로(이상적인 연산증폭기)*

#### 전달함수와 유용하지 않은 이유

㉠ 이상적인 연산증폭기(op amp)가 출력을 $-$ 입력에 바로 묶은 단위이득 버퍼(unity-gain buffer)이므로 가상 단락에 의해 $V_X=V_{out}$이고, $+$ 입력 전류는 $I_+=0$이에요.

선형 회로의 전달비를 구하므로 기준 노드 전압을 $V_X=1$로 정규화하면 $V_{out}=1$이 되어 $\dfrac{V_{out}}{V_{in}}=\dfrac{1}{V_{in}}$이 돼요.

$C_1$이 같은 전압인 노드 $X$와 출력 $V_{out}$ 사이에 걸려 양단 전압이 $0$이므로 전류가 흐르지 않아요.

$$
I_{C1}=sC_1(V_X-V_{out})=sC_1(1-1)=0
$$

㉡ 노드 $X$에서 $I_+=0$이고 $I_{C1}=0$이므로 $R_2$를 통해 들어오는 전류도 $0$이에요.

$$
\frac{V_Y-1}{R_2}=I_{C1}+I_+=0
$$

$$
V_Y=1
$$

㉢ 노드 $Y$로 $R_1$을 통해 들어오는 전류는 $C_2$와 $R_2$로 나가는 전류의 합이에요. 앞서 구한 $V_Y=1$과 $R_2$ 전류 $0$을 그대로 대입해요.

$$
\frac{V_{in}-V_Y}{R_1}=sC_2 V_Y+\frac{V_Y-1}{R_2}=sC_2
$$

$$
V_{in}=1+sR_1C_2
$$

극한 검산: $s\to0$이면 커패시터 개방과 $I_{R2}=0$으로 $V_{out}=V_X=V_Y=V_{in}$($1$), $s\to\infty$이면 $C_2$ 단락으로 $V_Y=0$이라 $V_{out}=0$이 되어 식과 일치해요.

$$
\frac{V_{out}}{V_{in}}=\frac{1}{1+sR_1C_2}
$$

**유용하지 않은 이유:** 이상적인 연산증폭기(단위이득 버퍼, $I_+=0$) 조건에서 $C_1$ 양단 전압이 $0$이 되어 $C_1$과 $R_2$에 전류가 흐르지 않으므로 두 소자가 전달함수에서 사라져요. 극점이 $\omega_p=1/(R_1C_2)$ 하나뿐인 1차 저역통과(first-order low-pass) 필터로 퇴화해 복소 극점이나 $Q$ 조절, $-40\ \mathrm{dB/dec}$ 감쇠를 만들 수 없고 수동 $R_1$–$C_2$ 분압기 뒤에 버퍼만 붙인 회로와 같아요(올바른 Sallen-Key 필터는 $C_1$을 노드 $Y$에서 출력으로 걸어 양귀환으로 복소 극점을 만들어요).

**페이지 요약**

이상적인 단위이득 버퍼($I_+=0$) 조건에서 $V_X=V_{out}=1$로 두면 $C_1$ 전류가 $0$이라 1차 RC 저역통과로 퇴화해요.

노드 $X$ KCL에서 $I_{C1}=0$과 $I_+=0$으로 $I_{R2}=0$, $V_Y=1$이 되어 $C_1$과 $R_2$가 전달함수에서 사라져요.

노드 $Y$ KCL에서 $V_{in}=1+sR_1C_2$가 나와요.

$$
\frac{V_{out}}{V_{in}}=\frac{1}{1+sR_1C_2}
$$

극점이 하나뿐인 1차 응답이라 복소 극점과 $Q$ 제어를 못 하므로 2차 능동 필터로 유용하지 않아요.

---

원 문제·정리노트·PDF는 보존해요.
