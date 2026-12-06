# 전자회로2 복습 1127 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 수동 RC 필터의 전달함수와 극점·영점](#p1)
  - [P2. 능동 반전 RC 필터의 전달함수와 이득](#p2)
  - [P3. 극점·영점 일치 시 수동·능동 전달함수 비교](#p3)
  - [P4. 2차 바이쿼드의 두 극점이 일치하는 Q](#p4)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 수동 RC 필터의 전달함수와 극점·영점

E15.08 · 예제 15.8 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1127_Second_Order_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- Fig 15.17(a)에서 입력과 출력 사이, 출력과 접지 사이에 각각 병렬 RC 가지가 있다.

#### 구할 것

- 이 회로의 주파수 응답을 구한다.

![그림 E15.08](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1127_Second_Order_Filters/64b577d6c75c4542-fig15-17-a.png)

![수동 1차 필터. 왼쪽 V in 단자에서 R 1과 C 1이 병렬로 연결된 직렬 가지를 지나 오른쪽으로 가면 V out 노드예요. V out 노드에서 R 2와 C 2가 각각 접지로 내려가고, 맨 오른쪽 끝이 개방된 V out 단자예요. 입력 쪽 점은 파랑, 출력 노드의 점들은 빨강이에요.](figures_문제설명_1127_Second_Order_Filters/p1-fig-p1-passive-rc.svg)

*두 병렬 RC 임피던스의 무부하 수동 전압 분배기*

#### 병렬 RC 두 가지의 수동 분압과 주파수 응답

㉠ 입력과 출력 사이의 직렬 가지 $Z_1$과 ㉡ 출력과 접지 사이의 분로 가지 $Z_2$는 각각 저항과 커패시터의 병렬이에요.

$$
Z_1=R_1\parallel\frac{1}{sC_1}=\frac{R_1}{1+R_1C_1s}
$$

$$
Z_2=R_2\parallel\frac{1}{sC_2}=\frac{R_2}{1+R_2C_2s}
$$

㉢ 출력 단자가 무부하(개방)로 유지되므로 $Z_1$을 지난 전류가 모두 $Z_2$로 흘러 전압 분배가 성립해요.

$$
H(s)=\frac{V_{out}}{V_{in}}=\frac{Z_2}{Z_1+Z_2}
$$

$Z_1$과 $Z_2$를 대입하고 분자·분모에 $(1+R_1C_1s)(1+R_2C_2s)$를 곱해 분모 $D(s)$를 $s$의 차수별로 묶어요.

$$
H(s)=\frac{\dfrac{R_2}{1+R_2C_2s}}{\dfrac{R_1}{1+R_1C_1s}+\dfrac{R_2}{1+R_2C_2s}}
$$

$$
\begin{aligned}D(s)&=R_1(1+R_2C_2s)\\&\quad+R_2(1+R_1C_1s)\\&=R_1R_2(C_1+C_2)s+R_1+R_2\end{aligned}
$$

$$
H(s)=\frac{R_2(1+R_1C_1s)}{R_1R_2(C_1+C_2)s+R_1+R_2}
$$

분자가 $0$이 되는 $s$에서 영점 $z=-1/(R_1C_1)$, 분모가 $0$이 되는 $s$에서 극점 $p=-(R_1+R_2)/[R_1R_2(C_1+C_2)]$를 얻으므로 각주파수는 크기로 구해요.

$$
\omega_z=\frac{1}{R_1C_1}
$$

$$
\begin{aligned}\omega_p&=\frac{R_1+R_2}{R_1R_2(C_1+C_2)}\\&=\frac{1}{(C_1+C_2)(R_1\parallel R_2)}\end{aligned}
$$

분자·분모를 $R_1+R_2$로 나눈 뒤 $s=j\omega$를 대입하면 저주파와 고주파 레벨이 드러나요.

$$
H(j\omega)=\frac{R_2}{R_1+R_2}\frac{1+j\omega/\omega_z}{1+j\omega/\omega_p}
$$

저주파($\omega\to0$)에서는 커패시터가 개방되어 저항 분압이 남고, 고주파($\omega\to\infty$)에서는 분자·분모의 $j\omega$ 주항 비로 용량 분압이 남아요.

$$
H(0)=\frac{R_2}{R_1+R_2}
$$

$$
\begin{aligned}H(\infty)&=\lim_{\omega\to\infty}H(j\omega)\\&=\lim_{\omega\to\infty}\frac{j\omega R_1R_2C_1}{j\omega R_1R_2(C_1+C_2)}\\&=\frac{C_1}{C_1+C_2}\end{aligned}
$$

영점이 극점보다 먼저 오는 조건 $\omega_z\lt\omega_p$를 양수인 분모로 정리하면 두 시정수의 부등식이 나와요.

$$
\begin{aligned}\frac{1}{R_1C_1}&\lt\frac{R_1+R_2}{R_1R_2(C_1+C_2)}\\R_2(C_1+C_2)&\lt C_1(R_1+R_2)\\R_2C_2&\lt R_1C_1\end{aligned}
$$

따라서 $R_2C_2\lt R_1C_1$이면 $\omega_z$부터 $\omega_p$까지 상승하고(Fig. 15.17(b)), 반대 부등식 $R_2C_2\gt R_1C_1$이면 $\omega_p$부터 $\omega_z$까지 하강하며(Fig. 15.17(c)), $R_1C_1=R_2C_2$이면 전 주파수에서 평탄해요.

이상적인 수동 소자와 출력 무부하 조건에서 전달함수와 극·영점, 크기 응답 $|H(\omega)|$는 다음과 같아요.

$$
H(s)=\frac{R_2(1+R_1C_1s)}{R_1R_2(C_1+C_2)s+R_1+R_2}
$$

$$
\omega_z=\frac{1}{R_1C_1}
$$

$$
\omega_p=\frac{1}{(C_1+C_2)(R_1\parallel R_2)}
$$

$|H(\omega)|$는 저주파 레벨 $\dfrac{R_2}{R_1+R_2}$에서 고주파 레벨 $\dfrac{C_1}{C_1+C_2}$로 변하며, **$R_2C_2\lt R_1C_1$이면 $\omega_z$부터 $\omega_p$까지 상승**하고 **$R_2C_2\gt R_1C_1$이면 $\omega_p$부터 $\omega_z$까지 하강**해요.

**페이지 요약**

출력 무부하 조건의 병렬 RC 전압 분배기이므로 $H(s)=Z_2/(Z_1+Z_2)$로 전달함수와 극·영점을 구해요.

*핵심 식*

- 전달함수 $H(s)$ (출력 무부하)

  $$
  \frac{R_2(1+R_1C_1s)}{R_1R_2(C_1+C_2)s+R_1+R_2}
  $$
- 영점 각주파수

  $$
  \omega_z=\frac{1}{R_1C_1}
  $$
- 극점 각주파수

  $$
  \omega_p=\frac{1}{(C_1+C_2)(R_1\parallel R_2)}
  $$

*성립 조건과 응답 형태*

이상적인 수동 소자와 출력 무부하 조건에서 성립하며 저주파 레벨 $R_2/(R_1+R_2)$와 고주파 레벨 $C_1/(C_1+C_2)$는 모두 $1$보다 작아요.

$R_2C_2\lt R_1C_1$이면 $\omega_z$부터 $\omega_p$까지 상승하고, $R_2C_2\gt R_1C_1$이면 $\omega_p$부터 $\omega_z$까지 하강해요.

---

<a id="p2"></a>

### P2. 능동 반전 RC 필터의 전달함수와 이득

E15.09 · 예제 15.9 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1127_Second_Order_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- Fig 15.18(a)는 수동 필터 Fig 15.17(a)에 대응하는 연산증폭기 회로이다. 입력과 되먹임에 각각 병렬 RC 임피던스가 있다.
- 문제는 연산증폭기의 이득을 가정하라고만 적고 값이나 크기를 명시하지 않는다.
- 인쇄 풀이에서는 개방루프 이득이 충분히 큰 이상적 연산증폭기의 반전 연결을 사용한다.

#### 구할 것

- 회로의 응답을 계산한다.

![그림 E15.09](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1127_Second_Order_Filters/a59605858ccc6594-fig15-18-a.png)

![능동 1차 필터. 왼쪽 전압원 V in의 위 단자가 R 1과 C 1을 병렬로 묶은 입력 가지를 지나 연산증폭기의 반전 단자로 가요. 반전 단자에서 R 2와 C 2를 병렬로 묶은 귀환 가지가 위로 돌아 오른쪽 출력 노드 V out에 닿고, 비반전 단자는 접지예요. 입력 V in의 점은 파랑, 반전 단자 노드의 점들은 빨강, 출력 V out 노드의 점들은 다시 파랑이에요.](figures_문제설명_1127_Second_Order_Filters/p2-fig-p2-active-rc.svg)

*입력과 귀환에 병렬 RC 가지를 둔 반전 연산증폭기 필터*

#### 가상 접지와 임피던스 비로 구한 주파수 응답

원문은 연산증폭기의 이득 크기를 명시하지 않지만, 인쇄 풀이와 같이 개방루프 이득이 충분히 큰 이상적 연산증폭기($A_0\to\infty$, 입력 전류 $0$)로 가정해요. 음귀환으로 ㉡ 반전 단자는 접지와 같은 가상 접지($v_-=0$)가 되므로 ㉠ 입력 가지 전류가 모두 ㉢ 귀환 가지로 흘러요.

$$
\frac{V_{in}-0}{Z_1}+\frac{V_{out}-0}{Z_2}=0
$$

$$
H(s)=\frac{V_{out}}{V_{in}}=-\frac{Z_2}{Z_1}
$$

㉠ 입력 임피던스 $Z_1$과 ㉢ 귀환 임피던스 $Z_2$는 각각 병렬 RC 임피던스예요.

$$
Z_1=R_1\parallel\frac{1}{sC_1}=\frac{R_1}{1+R_1C_1s}
$$

$$
Z_2=R_2\parallel\frac{1}{sC_2}=\frac{R_2}{1+R_2C_2s}
$$

두 식을 $H(s)=-Z_2/Z_1$에 대입해 정리하면 극점과 영점이 분리된 전달함수가 나와요.

$$
\begin{aligned}H(s)&=-\frac{R_2/(1+R_2C_2s)}{R_1/(1+R_1C_1s)}\\&=-\frac{R_2}{R_1}\frac{1+R_1C_1s}{1+R_2C_2s}\end{aligned}
$$

분자의 $R_1C_1$이 영점, 분모의 $R_2C_2$가 극점을 각각 독립적으로 정해요.

$$
\omega_z=\frac{1}{R_1C_1}
$$

$$
\omega_p=\frac{1}{R_2C_2}
$$

$s=j\omega$를 대입한 뒤 저주파($\omega\to0$, 커패시터 개방)와 고주파($\omega\to\infty$, 커패시터 지배) 극한을 취해요.

$$
H(j\omega)=-\frac{R_2}{R_1}\frac{1+j\omega/\omega_z}{1+j\omega/\omega_p}
$$

$$
H(0)=-\frac{R_2}{R_1}
$$

$$
\lim_{\omega\to\infty}H(j\omega)=-\frac{R_2}{R_1}\cdot\frac{R_1C_1}{R_2C_2}=-\frac{C_1}{C_2}
$$

$R_1C_1\lt R_2C_2$이면 $\omega_p=1/(R_2C_2)$가 먼저 와서 $\omega_p$부터 $\omega_z=1/(R_1C_1)$까지 하강해요(Fig. 15.18(b)). 반대인 $R_1C_1\gt R_2C_2$이면 $1/(R_1C_1)$부터 $1/(R_2C_2)$까지 상승한 뒤 평탄해져요(Fig. 15.18(c)).

교재 풀이 본문은 Fig. 15.18(c)의 조건을 $R_1C_1\gt R_2C_3$로 인쇄하지만 회로와 전달함수에 $C_3$가 없으므로 $R_1C_1\gt R_2C_2$의 오식이에요.

개방루프 이득이 충분히 큰 이상적 연산증폭기 가정 아래 전달함수와 저주파·고주파 이득, 크기 응답 $|H(\omega)|$는 다음과 같아요.

$$
H(s)=-\frac{R_2}{R_1}\frac{1+R_1C_1s}{1+R_2C_2s}
$$

$$
H(0)=-\frac{R_2}{R_1}
$$

$$
\lim_{\omega\to\infty}H(j\omega)=-\frac{C_1}{C_2}
$$

**$R_1C_1\lt R_2C_2$**이면 $\dfrac{1}{R_2C_2}$와 $\dfrac{1}{R_1C_1}$ 사이에서 하강하고(Fig. 15.18(b)), **$R_1C_1\gt R_2C_2$**(교재의 $R_2C_3$ 오식 정정)이면 $\dfrac{1}{R_1C_1}$부터 $\dfrac{1}{R_2C_2}$까지 상승한 뒤 평탄해져요(Fig. 15.18(c)).

**페이지 요약**

개방루프 이득이 충분히 큰 이상적 연산증폭기의 반전 연결이므로 $H(s)=-Z_2/Z_1$이 되어 극점과 영점이 독립 분리돼요.

*핵심 식*

- 전달함수 (이상적 연산증폭기)

  $$
  H(s)=-\frac{R_2}{R_1}\frac{1+R_1C_1s}{1+R_2C_2s}
  $$
- 저주파 이득

  $$
  H(0)=-\frac{R_2}{R_1}
  $$
- 고주파 이득

  $$
  H(\infty)=-\frac{C_1}{C_2}
  $$

*성립 조건과 응답 형태*

이상적 연산증폭기(무한 개방루프 이득, 입력 전류 $0$) 가정에서 반전 단자 가상 접지가 성립해요.

영점은 $\omega_z=1/(R_1C_1)$, 극점은 $\omega_p=1/(R_2C_2)$로 두 가지가 따로 정해요.

$R_1C_1\lt R_2C_2$이면 하강하고, $R_1C_1\gt R_2C_2$($C_3$는 $C_2$의 오식)이면 상승한 뒤 평탄해져요.

---

<a id="p3"></a>

### P3. 극점·영점 일치 시 수동·능동 전달함수 비교

P15.09 · 장말문제 15.9 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1127_Second_Order_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- Fig 15.17(a)의 수동 필터와 Fig 15.18(a)의 능동 필터 각각에서 극점과 영점이 일치한다.

#### 구할 것

- 이때 두 회로의 전달 함수가 각각 어떻게 변하는지 설명한다.

![그림 P15.09](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1127_Second_Order_Filters/64b577d6c75c4542-fig15-17-a.png)

![그림 P15.09](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1127_Second_Order_Filters/a59605858ccc6594-fig15-18-a.png)

![수동 RC 필터. 왼쪽 입력 V in에서 R 1과 C 1이 병렬로 연결된 직렬 가지 Z 1을 지나 출력 노드 V out에 이르고, V out에서 R 2와 C 2가 병렬로 연결된 분로 가지 Z 2가 접지로 이어져요.](figures_문제설명_1127_Second_Order_Filters/p3-fig-p3-passive.svg)

*수동 필터(Fig 15.17(a)): 입력–출력 가지 $Z_1=R_1\parallel(1/sC_1)$와 출력–접지 가지 $Z_2=R_2\parallel(1/sC_2)$ (무부하 출력)*

![능동 반전 RC 필터. 왼쪽 입력 전압원 V in에서 R 1과 C 1이 병렬로 연결된 입력 가지 Z 1을 지나 연산증폭기 반전 단자로 연결되고, 반전 단자와 출력 V out 사이에 R 2와 C 2가 병렬로 연결된 귀환 가지 Z 2가 놓여요.](figures_문제설명_1127_Second_Order_Filters/p3-svg2-fig-p3-active.svg)

*능동 필터(Fig 15.18(a)): 입력 가지 $Z_1=R_1\parallel(1/sC_1)$와 귀환 가지 $Z_2=R_2\parallel(1/sC_2)$ (이상적 연산증폭기)*

#### 공통 시정수로 극점과 영점을 약분해요

출력 무부하 조건의 수동 필터에서는 ㉠ $Z_1$과 ㉡ $Z_2$의 전압 분배로 전달함수가 정해져요.

$$
\begin{aligned}H_{\mathrm{passive}}(s)&=\frac{Z_2}{Z_1+Z_2}\\&=\frac{R_2(1+R_1C_1s)}{R_1R_2(C_1+C_2)s+R_1+R_2}\end{aligned}
$$

영점 각주파수 $\omega_z=1/(R_1C_1)$과 극점 각주파수 $\omega_p=(R_1+R_2)/[R_1R_2(C_1+C_2)]$가 같아지는 조건을 정리해요.

$$
\frac{1}{R_1C_1}=\frac{R_1+R_2}{R_1R_2(C_1+C_2)}
$$

$$
(R_1+R_2)C_1=R_2(C_1+C_2)\implies R_1C_1=R_2C_2
$$

$\tau=R_1C_1=R_2C_2$로 두면 $Z_1=\dfrac{R_1}{1+s\tau}$와 $Z_2=\dfrac{R_2}{1+s\tau}$의 분모 $(1+s\tau)$가 같아져 분압비에서 약분되고, $R_2/R_1=C_1/C_2$이므로 두 비가 일치해요.

$$
\begin{aligned}H_{\mathrm{passive}}(s)&=\frac{R_2/(1+s\tau)}{R_1/(1+s\tau)+R_2/(1+s\tau)}\\&=\frac{R_2}{R_1+R_2}=\frac{C_1}{C_1+C_2}\end{aligned}
$$

개방루프 이득이 충분히 큰 이상적 연산증폭기($A_0\to\infty$)를 가정한 능동 필터는 반전 단자 가상 접지($v_-=0$)에 의해 ㉢ $Z_1$에 대한 ㉣ $Z_2$의 비가 돼요.

$$
H_{\mathrm{active}}(s)=-\frac{Z_2}{Z_1}=-\frac{R_2}{R_1}\frac{1+R_1C_1s}{1+R_2C_2s}
$$

영점 $\omega_z=1/(R_1C_1)$과 극점 $\omega_p=1/(R_2C_2)$가 일치하면 같은 시정수 조건을 얻어요.

$$
\frac{1}{R_1C_1}=\frac{1}{R_2C_2}\implies R_1C_1=R_2C_2=\tau
$$

분자·분모에서 공통 인자 $(1+s\tau)$가 그대로 약분되어 주파수에 무관한 반전 상수 이득이 남아요.

$$
H_{\mathrm{active}}(s)=-\frac{R_2}{R_1}\frac{1+s\tau}{1+s\tau}=-\frac{R_2}{R_1}=-\frac{C_1}{C_2}
$$

두 회로 모두 극점과 영점이 일치할 조건은 $R_1C_1=R_2C_2$($\Leftrightarrow R_2/R_1=C_1/C_2$)이며, 극점–영점 상쇄로 두 전달함수 모두 주파수에 무관한 평탄한 상수 이득으로 변해요.

$$
H_{\mathrm{passive}}(s)=\frac{R_2}{R_1+R_2}=\frac{C_1}{C_1+C_2}
$$

$$
H_{\mathrm{active}}(s)=-\frac{R_2}{R_1}=-\frac{C_1}{C_2}
$$

**수동 필터**(무부하 출력)는 크기가 항상 $1$보다 작은 양의 감쇠 상수가 되고, **능동 필터**(이상적 연산증폭기 대역폭 내)는 부호가 반전되며 $R_2/R_1\gt1$로 두면 크기가 $1$보다 큰 증폭 상수도 될 수 있어요.

**페이지 요약**

극점과 영점이 일치하면 두 회로 모두 $R_1C_1=R_2C_2$ 조건에서 1차 인자가 약분되어 주파수에 무관한 상수 이득이 돼요.

*핵심 식*

- 수동 필터 (무부하 출력)

  $$
  \begin{aligned}H_{\mathrm{passive}}(s)&=\frac{R_2}{R_1+R_2}\\&=\frac{C_1}{C_1+C_2}\end{aligned}
  $$
- 능동 필터 (이상적 연산증폭기)

  $$
  H_{\mathrm{active}}(s)=-\frac{R_2}{R_1}=-\frac{C_1}{C_2}
  $$

*성립 조건과 비교*

두 회로 모두 일치 조건은 $R_1C_1=R_2C_2$($R_2/R_1=C_1/C_2$)예요.

수동 필터는 출력 무부하 조건에서 양의 부호와 크기 $1$ 미만의 감쇠 상수로 남아요.

능동 필터는 이상적 연산증폭기(가상 접지, 무한 대역폭) 가정에서 음의 반전 상수 이득이 되며 크기를 $1$보다 크게 설계할 수 있어요.

---

<a id="p4"></a>

### P4. 2차 바이쿼드의 두 극점이 일치하는 Q

P15.10 · 장말문제 15.10 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1127_Second_Order_Filters-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 대상은 식 (15.23)의 바이쿼드 전달 함수이다.
- 식 (15.23)은 $H(s)=(\alpha s^2+\beta s+\gamma)/[s^2+(\omega_n/Q)s+\omega_n^2]$이다.

#### 구할 것

- 두 극점이 일치하는 $Q$를 구한다.
- 그때의 극점 주파수들을 구한다.

#### 표준 바이쿼드 분모의 판별식을 0으로 놓아요

식 (15.23)의 2차 바이쿼드 전달함수 $H(s)=(\alpha s^2+\beta s+\gamma)/[s^2+(\omega_n/Q)s+\omega_n^2]$에서 $\omega_n\gt0$, $Q\gt0$이고 분자와의 극점–영점 상쇄가 없을 때, 두 극점은 분모 다항식의 두 근이에요.

$$
s^2+\frac{\omega_n}{Q}s+\omega_n^2=0
$$

근의 공식에서 두 극점이 일치하려면 근호 안의 판별식 $\Delta$가 $0$이어야 해요.

$$
p_{1,2}=\frac{-\dfrac{\omega_n}{Q}\pm\sqrt{\left(\dfrac{\omega_n}{Q}\right)^2-4\omega_n^2}}{2}
$$

$$
\begin{aligned}\Delta&=\left(\frac{\omega_n}{Q}\right)^2-4\omega_n^2\\&=\omega_n^2\left(\frac{1}{Q^2}-4\right)=0\end{aligned}
$$

$\omega_n\gt0$이고 $Q\gt0$이므로 $\dfrac{1}{Q^2}=4$에서 $Q=\dfrac{1}{2}$이에요.

구한 $Q=\dfrac{1}{2}$을 분모에 대입하면 완전제곱식이 되어 음의 실수축 한 점에 두 극점이 겹쳐요.

$$
s^2+\frac{\omega_n}{1/2}s+\omega_n^2=s^2+2\omega_ns+\omega_n^2=(s+\omega_n)^2=0
$$

두 극점 $p_1$, $p_2$는 모두 $-\omega_n$에 놓이고, 극점 각주파수의 크기는 둘 다 $\omega_n\ [\mathrm{rad/s}]$예요. 헤르츠 단위로는 $f_{p1}=f_{p2}=\omega_n/(2\pi)\ [\mathrm{Hz}]$예요.

$\omega_n\gt0$, $Q\gt0$이며 분자와의 상쇄가 없는 표준 바이쿼드에서 두 극점이 일치하는 $Q$와 극점(극점 각주파수)은 다음과 같아요.

$$
Q=\frac{1}{2}
$$

$$
p_1=p_2=-\omega_n\ [\mathrm{rad/s}]
$$

$$
|p_1|=|p_2|=\omega_n\ [\mathrm{rad/s}]
$$

**페이지 요약**

표준 바이쿼드 $H(s)=(\alpha s^2+\beta s+\gamma)/[s^2+(\omega_n/Q)s+\omega_n^2]$에서 분모 판별식이 $0$이면 $Q=1/2$이고 두 극점이 $-\omega_n$에 겹쳐요.

*핵심 식*

- 바이쿼드 표준형 (식 15.23)

  $$
  H(s)=\frac{\alpha s^2+\beta s+\gamma}{s^2+\dfrac{\omega_n}{Q}s+\omega_n^2}
  $$
- 극점 일치 조건

  $$
  Q=\frac{1}{2}
  $$
- 중근 극점과 각주파수

  $$
  p_1=p_2=-\omega_n\ [\mathrm{rad/s}]
  $$

*성립 조건과 판별*

$\omega_n\gt0$, $Q\gt0$이고 분자($\alpha s^2+\beta s+\gamma$)와의 극점–영점 상쇄가 없을 때 성립해요.

판별식 $\Delta=(\omega_n/Q)^2-4\omega_n^2=0$에서 $Q=1/2$이 나오며 분모는 $(s+\omega_n)^2$이 돼요.

이때 두 극점의 각주파수 크기는 모두 $|p_1|=|p_2|=\omega_n\ [\mathrm{rad/s}]$($f_p=\omega_n/(2\pi)\ [\mathrm{Hz}]$)예요.

---

원 문제·정리노트·PDF는 보존해요.
