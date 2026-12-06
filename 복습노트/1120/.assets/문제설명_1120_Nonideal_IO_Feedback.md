# 전자회로2 복습 1120 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 복제 종단으로 푸는 분배기 귀환 CG 단](#p1)
  - [P2. 바이폴라 CB 단의 분배기 귀환 로딩](#p2)
  - [P3. 분배기 귀환 차동 증폭기의 로딩 해석](#p3)
  - [P4. 소스로 귀환하는 2단 CS 증폭기의 로딩 해석](#p4)
  - [P5. CG와 PMOS CS로 만든 트랜스임피던스 증폭기의 개루프·폐루프 해석 (2023-1 기말 2)](#p5)
  - [P6. CG와 소스 팔로워 귀환 회로의 루프 부호와 폐루프 해석 (2021-1 기말 3)](#p6)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 복제 종단으로 푸는 분배기 귀환 CG 단

E12.26 · 예제 12.26 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1120_Nonideal_IO_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 조건: $R_1 + R_2$가 $R_D$보다 충분히 작지 않을 때
- 문맥과 맞지 않음(오식으로 보임): 같은 회로를 다룬 예제 12.25는 "$R_1 + R_2$가 $R_D$에 비해 훨씬 크지 않다", 다음 예제 12.27은 "충분히 크지 않을 때"로 적고, 이 예제 풀이도 결과가 예제 12.25와 일치한다고 함. "충분히 크지 않을 때"의 뜻으로 보임
- 해석 = 12.7.1절의 여섯 단계로 개루프·폐루프 이득과 I/O 임피던스를 구함
- 12.7.1절의 여섯 단계: 순방향 증폭기 확인, 귀환 회로망 확인, 법칙에 따라 귀환 회로망 끊기, 개루프 변수 계산, 법칙에 따라 귀환율 결정, 폐루프 변수 계산
- 전압-전압 귀환에서 귀환 회로망을 끊는 법칙 (본문 Fig 12.53(a)): 출력에 연결한 복사물(감지 복제)의 출력 포트는 개방, 입력에 연결한 복사물(반송 복제)의 입력 포트는 단락
- 전압-전압 귀환의 귀환율 (본문 Fig 12.54(a)): 귀환 회로망 입력 포트에 $V_1$을 인가하고 출력 포트를 개방한 채 출력 전압 $V_2$를 보아 $K = V_2/V_1$
- 소자 값은 주어지지 않음 (답은 $g_{m1}$, $R_D$, $R_1$, $R_2$의 식으로)

#### 구할 것

- 증폭기의 해석: 개루프·폐루프 전압 이득, 폐루프 입력·출력 임피던스

![그림 E12.26](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1120_Nonideal_IO_Feedback/a3a76a952146d040-fig12-55-a.png)

<details><summary>원문 보기</summary>

$R_1 + R_2$가 $R_D$보다 충분히 작지 않을 때 그림 12.55(a)에 그려진 증폭기를 해석하라.

</details>

![루프를 끊은 공통 게이트 개루프 회로예요. 출력에 감지 복제 R1과 R2 직렬 분압기가 달리고 가운데 단자는 개방돼 있어요. M1 게이트에는 반송 복제의 가운데 노드가 붙고 R1 위 끝과 R2 아래 끝이 접지돼 있어요.](figures_문제설명_1120_Nonideal_IO_Feedback/p1-fig-p1-cg-open-loop.svg)

*감지·반송 복제를 붙인 CG 개루프 회로*

#### 복제 회로에서 첫 식 세우기

분배기 부하를 포함하고 $\lambda=0$, 몸체 효과는 생략해요. 출력 전압을 감지해 게이트–소스 전압으로 직렬 비교하는 전압–전압(V-V) 귀환이에요.

㉠ 감지 복제의 가운데 포트를 개방하면 출력에서 접지까지 $R_1+R_2$가 보여요.

㉡ 반송 복제의 $V_{out}$ 쪽 포트를 단락(접지)하면 ㉢ 게이트에 $R_1\parallel R_2$가 연결돼요. 게이트 전류가 0이므로 게이트는 교류 접지예요.

㉣ 소스가 입력이고 $\lambda=0$이므로 개루프 입력 임피던스는 바로 읽혀요.

$$
R_{\mathrm{in,open}}=\frac{1}{g_{m1}}
$$

㉣ 소스로 $v_{in}$을 넣고 출력을 단락($v_{out}=0$)한 뒤 드레인으로 들어가는 전류를 양으로 잡아요.

$$
G_m=-g_{m1}
$$

입력 $v_{in}=0$(교류 접지)으로 두면 ㉠ 감지 복제 $R_1+R_2$와 $R_D$가 같은 출력 노드와 교류 접지 사이에 병렬이에요.

$$
R_{\mathrm{out,open}}=R_D\parallel(R_1+R_2)
$$

$$
\begin{aligned} A_{\mathrm{open}}&=-G_mR_{\mathrm{out,open}}\\ &=g_{m1}[R_D\parallel(R_1+R_2)]\ [\mathrm{V/V}] \end{aligned}
$$

분압기만 떼어 입력 포트에 $V_1$을 걸고 개방한 출력 단자의 전압 $V_2$를 읽어요.

$$
K=\frac{V_2}{V_1}=\frac{R_2}{R_1+R_2}
$$

$$
KA_{\mathrm{open}}=\frac{R_2}{R_1+R_2}g_{m1}[R_D\parallel(R_1+R_2)]
$$

#### 폐루프 답

귀환망을 통한 직접 전달을 생략하는 복제 종단 모델의 결과예요.

$$
\begin{gathered} A_{\mathrm{closed}}=\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\\ =\frac{g_{m1}[R_D\parallel(R_1+R_2)]}{1+\dfrac{R_2}{R_1+R_2}g_{m1}[R_D\parallel(R_1+R_2)]} \end{gathered}
$$

$$
\begin{gathered} R_{\mathrm{in,closed}}=R_{\mathrm{in,open}}(1+KA_{\mathrm{open}})\\ =\frac{1}{g_{m1}}\Bigl\{1+\frac{R_2}{R_1+R_2}\\ \times g_{m1}[R_D\parallel(R_1+R_2)]\Bigr\} \end{gathered}
$$

$$
\begin{gathered} R_{\mathrm{out,closed}}=\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}\\ =\frac{R_D\parallel(R_1+R_2)}{1+\dfrac{R_2}{R_1+R_2}g_{m1}[R_D\parallel(R_1+R_2)]} \end{gathered}
$$

**검산** $R_1+R_2\gg R_D$ 극한이면 $R_{\mathrm{out,open}}\approx R_D$가 되어 분배기 로딩을 무시한 이상적 귀환 결과와 일치해요.

**페이지 요약**

감지 복제를 개방하고 반송 복제를 단락해 출력 부하에 $R_1+R_2$를 남겨요.

#### 개루프와 폐루프 핵심

$R_{\mathrm{out,open}}=R_D\parallel(R_1+R_2)$이고 $R_{\mathrm{in,open}}=1/g_{m1}$이에요.

분압비 $K=R_2/(R_1+R_2)$를 $1+KA_{\mathrm{open}}$에 넣어 폐루프 이득과 임피던스를 구해요.

---

<a id="p2"></a>

### P2. 바이폴라 CB 단의 분배기 귀환 로딩

P12.42 · 장말문제 12.42 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1120_Nonideal_IO_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 예제 12.26의 회로 (본문 Fig 12.55(a)): $R_D$를 부하로 한 NMOS 공통 게이트 단, $V_{out}$과 접지 사이 $R_1$, $R_2$ 분압기의 가운데 노드가 $M_1$ 게이트로 귀환. $R_1 + R_2$가 $R_D$보다 충분히 작지 않을 때 해석
- $R_1 + R_2$는 매우 크지 않다고 가정 (부하 효과를 고려)
- $1 \ll \beta < \infty$
- $V_A = \infty$
- 소자 값은 주어지지 않음 (답은 기호로)

#### 구할 것

- 폐루프 이득
- 폐루프 입력·출력 임피던스

![그림 P12.42](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1120_Nonideal_IO_Feedback/e312bc90b9bec784-fig12-105.png)

<details><summary>원문 보기</summary>

Figure 12.105 depicts the bipolar counterpart of the circuit studied in Example 12-26. Assuming $R_1 + R_2$ is not very large, $1 \ll \beta < \infty$ and $V_A = \infty$, determine the closed-loop gain and I/O impedances.

</details>

![공통 베이스 개루프 회로예요. 감지 복제의 직렬 분압기는 컬렉터 출력에, 반송 복제의 병렬 분압기는 베이스에 붙어요.](figures_문제설명_1120_Nonideal_IO_Feedback/p2-fig-p2-cb-open-loop.svg)

*베이스에 반송 복제가 붙은 CB 개루프 회로*

#### 이미터에서 보는 저항과 복제 부하

㉠ 반송 복제의 $V_{out}$ 쪽 포트를 단락하면 베이스에 $R_B$가 교류 접지로 붙어요. ㉡ 감지 복제의 가운데 포트를 개방하면 출력에 $R_1+R_2$가 붙어요. $V_A=\infty$이므로 $r_o$는 생략해요.

$$
R_B=R_1\parallel R_2
$$

㉢ 이미터에서 보면 $1\ll\beta\lt\infty$ 조건에서 베이스 저항 $R_B$가 $\beta$로 나뉘어 $1/g_m$에 직렬로 더해져요.

$$
R_{\mathrm{in,open}}=\frac{r_\pi+R_B}{\beta+1}\approx\frac{1}{g_m}+\frac{R_B}{\beta}
$$

㉢ 이미터를 입력으로 두고 출력을 단락($v_{out}=0$)하며 컬렉터로 들어가는 전류를 양으로 잡아요. 베이스가 바로 교류 접지면 $R_B=0$이라 $-g_m$으로 줄어요.

$$
G_m=-\frac{1}{1/g_m+R_B/\beta}
$$

입력 $v_{in}=0$(교류 접지)으로 두면 $V_A=\infty$에서 $R_C$와 ㉡ 감지 복제 $R_1+R_2$가 병렬이에요.

$$
R_{\mathrm{out,open}}=R_C\parallel(R_1+R_2)
$$

$$
A_{\mathrm{open}}=-G_mR_{\mathrm{out,open}}=\frac{R_{\mathrm{out,open}}}{1/g_m+R_B/\beta}\ [\mathrm{V/V}]
$$

분압기만 떼어 입력에 $V_1$을 걸고 개방한 출력 단자의 전압 $V_2$를 읽어요.

$$
K=\frac{R_2}{R_1+R_2}
$$

$$
KA_{\mathrm{open}}=\frac{R_2}{R_1+R_2}A_{\mathrm{open}}
$$

#### 폐루프 답

$1\ll\beta\lt\infty$와 직접 전달을 생략하는 복제 종단 모델의 결과예요.

$$
\begin{gathered} A_{\mathrm{closed}}\approx\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\\ =\frac{\frac{R_C\parallel(R_1+R_2)}{1/g_m+(R_1\parallel R_2)/\beta}}{1+\frac{R_2}{R_1+R_2}\frac{R_C\parallel(R_1+R_2)}{1/g_m+(R_1\parallel R_2)/\beta}} \end{gathered}
$$

$$
\begin{gathered} R_{\mathrm{in,closed}}\approx R_{\mathrm{in,open}}(1+KA_{\mathrm{open}})\\ \approx\frac{1}{g_m}+\frac{R_1\parallel R_2}{\beta}\\ \quad+\frac{R_2}{R_1+R_2}\bigl[R_C\parallel(R_1+R_2)\bigr] \end{gathered}
$$

$$
\begin{gathered} R_{\mathrm{out,closed}}\approx\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}\\ =\frac{R_C\parallel(R_1+R_2)}{1+\frac{R_2}{R_1+R_2}\frac{R_C\parallel(R_1+R_2)}{1/g_m+(R_1\parallel R_2)/\beta}} \end{gathered}
$$

**검산** $R_B=0$ 또는 $\beta\to\infty$ 극한에서 $1/g_m+R_B/\beta\to1/g_m$이 되어 P1의 MOS 공통 게이트 결과와 같은 꼴이 돼요.

**페이지 요약**

반송 복제 $R_B=R_1\parallel R_2$가 베이스에 붙어 이미터 쪽 저항이 $1/g_m+R_B/\beta$가 돼요.

#### 개루프 핵심 값

$G_m=-1/(1/g_m+R_B/\beta)$와 $R_{\mathrm{out,open}}=R_C\parallel(R_1+R_2)$로 $A_{\mathrm{open}}$을 구해요.

$1\ll\beta\lt\infty$에서 $R_{\mathrm{in,open}}\approx1/g_m+R_B/\beta$를 써서 폐루프 이득과 임피던스를 얻어요.

---

<a id="p3"></a>

### P3. 분배기 귀환 차동 증폭기의 로딩 해석

E12.27 · 예제 12.27 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1120_Nonideal_IO_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 조건: $R_1 + R_2$가 $r_{OP} \parallel r_{ON}$보다 충분히 크지 않음
- $r_{ON}$, $r_{OP}$: NMOS($M_1$, $M_2$)와 PMOS($M_3$, $M_4$)의 출력 저항, $g_{mN}$: NMOS 입력 쌍의 트랜스컨덕턴스
- 해석 = 개루프·폐루프 이득과 I/O 임피던스를 구함
- 전압-전압 귀환에서 귀환 회로망을 끊는 법칙 (본문 Fig 12.53(a)): 감지 복제의 출력 포트는 개방, 반송 복제의 입력 포트는 단락. 귀환율은 입력 포트에 $V_1$을 인가하고 출력 포트를 개방해 $K = V_2/V_1$ (본문 Fig 12.54(a))
- 소자 값은 주어지지 않음

#### 구할 것

- 회로의 해석: 개루프·폐루프 전압 이득, 폐루프 입력·출력 임피던스

![그림 E12.27](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1120_Nonideal_IO_Feedback/c6d70566abed4fc9-fig12-56-a.png)

<details><summary>원문 보기</summary>

$R_1 + R_2$가 $r_{OP} \parallel r_{ON}$보다 충분히 크지 않을 때 그림 12.56(a)의 회로를 해석하라.

</details>

![전류 거울 부하 차동쌍의 개루프 회로예요. M2 게이트에는 반송 복제의 병렬 저항 R1과 R2의 병렬, 출력에는 감지 복제의 직렬 저항 R1과 R2의 합이 붙어요. 이상적 테일 전류원 I_SS는 개방돼 있어요.](figures_문제설명_1120_Nonideal_IO_Feedback/p3-fig-p3-diff-open-loop.svg)

*두 복제를 저항으로 합친 차동쌍 개루프 회로 ($I_{SS}$ 개방)*

#### 전류 거울 출력에 분압기 부하가 붙어요

㉠ 반송 복제의 $V_{out}$ 쪽 포트를 단락해 만든 $R_1\parallel R_2$에는 게이트 전류가 흐르지 않으므로 $M_2$ 게이트가 교류 접지예요. ㉡ 감지 복제의 가운데 포트를 개방하면 $R_1+R_2$가 출력 저항과 병렬이에요.

입력은 $M_1$ 게이트로 들어가며 게이트 전류가 0이므로 개루프 입력 임피던스는 무한대예요.

$$
R_{\mathrm{in,open}}=\infty
$$

대칭 차동쌍($g_{m1}=g_{m2}=g_{mN}$), 이상적 테일 전류원 $I_{SS}$(교류 개방)와 ㉢ 전류 거울 근사 $g_{mP}(r_{ON}\parallel r_{OP})\gg1$을 써요.

![출력 단락 상태예요. 아래를 양으로 잰 전류 변화는 M4에서 양수, M2에서 음수예요. 오른쪽 단락선에서 증폭기로 들어가는 왼쪽 방향 화살표가 출력 단락 전류 i_sc의 기준 방향이에요.](figures_문제설명_1120_Nonideal_IO_Feedback/p3-svg2-fig-p3-diff-gm-short.svg)

*출력 단락 · 양의 입력에서의 소신호 전류 변화*

입력을 올리면 $M_4$는 위에서 더 공급하고 $M_2$는 아래로 덜 끌어가요. 그림에서 두 가지 전류는 아래를 양으로, $i_{\mathrm{sc}}$는 오른쪽 단락선에서 증폭기로 들어가는 쪽을 양으로 잡아요. 출력 노드 KCL($\Delta i_4+i_{\mathrm{sc}}=\Delta i_2$)에서 $i_{\mathrm{sc}}$는 음수예요.

$$
\Delta i_4\approx+\frac{g_{mN}v_{in}}{2}
$$

$$
\Delta i_2\approx-\frac{g_{mN}v_{in}}{2}
$$

$$
i_{\mathrm{sc}}=\Delta i_2-\Delta i_4\approx-g_{mN}v_{in}
$$

$$
G_m=\frac{i_{\mathrm{sc}}}{v_{in}}\approx-g_{mN}
$$

입력 $v_{in}=0$(교류 접지)으로 두고 출력에서 보면 $M_2$의 $r_{ON}$, $M_4$의 $r_{OP}$, ㉡ 감지 복제 $R_1+R_2$가 병렬이에요.

$$
R_{\mathrm{out,open}}\approx r_{ON}\parallel r_{OP}\parallel(R_1+R_2)
$$

$$
A_{\mathrm{open}}=-G_mR_{\mathrm{out,open}}\approx g_{mN}\bigl[r_{ON}\parallel r_{OP}\parallel(R_1+R_2)\bigr]\ [\mathrm{V/V}]
$$

분압기만 떼어 입력에 $V_1$을 걸고 개방한 출력 단자의 전압 $V_2$를 읽어요.

$$
K=\frac{R_2}{R_1+R_2}
$$

$$
KA_{\mathrm{open}}\approx\frac{R_2}{R_1+R_2}g_{mN}\bigl[r_{ON}\parallel r_{OP}\parallel(R_1+R_2)\bigr]
$$

#### 폐루프 답

거울 근사($g_{mP}(r_{ON}\parallel r_{OP})\gg1$)와 직접 전달을 생략하는 복제 종단 모델의 결과예요.

$$
\begin{gathered} A_{\mathrm{closed}}\approx\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\\ =\frac{g_{mN}\bigl[r_{ON}\parallel r_{OP}\parallel(R_1+R_2)\bigr]}{\begin{gathered}1+\frac{R_2}{R_1+R_2}g_{mN}\\\times\bigl[r_{ON}\parallel r_{OP}\parallel(R_1+R_2)\bigr]\end{gathered}} \end{gathered}
$$

$$
R_{\mathrm{in,closed}}=\infty
$$

$$
\begin{gathered} R_{\mathrm{out,closed}}\approx\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}\\ =\frac{r_{ON}\parallel r_{OP}\parallel(R_1+R_2)}{\begin{gathered}1+\frac{R_2}{R_1+R_2}g_{mN}\\\times\bigl[r_{ON}\parallel r_{OP}\parallel(R_1+R_2)\bigr]\end{gathered}} \end{gathered}
$$

**페이지 요약**

감지 복제 $R_1+R_2$가 차동쌍의 능동 부하 $r_{ON}\parallel r_{OP}$에 병렬로 더해져요.

#### 개루프 핵심 값

$G_m\approx-g_{mN}$이고 $R_{\mathrm{out,open}}\approx r_{ON}\parallel r_{OP}\parallel(R_1+R_2)$예요.

게이트 입력이므로 $R_{\mathrm{in,open}}=R_{\mathrm{in,closed}}=\infty$예요.

---

<a id="p4"></a>

### P4. 소스로 귀환하는 2단 CS 증폭기의 로딩 해석

E12.28 · 예제 12.28 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1120_Nonideal_IO_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 해석 = 개루프·폐루프 이득과 I/O 임피던스를 구함
- 전압-전압 귀환에서 귀환 회로망을 끊는 법칙 (본문 Fig 12.53(a)): 감지 복제의 출력 포트는 개방, 반송 복제의 입력 포트는 단락. 귀환율은 입력 포트에 $V_1$을 인가하고 출력 포트를 개방해 $K = V_2/V_1$ (본문 Fig 12.54(a))
- 소자 값은 주어지지 않음

#### 구할 것

- 회로의 해석: 개루프·폐루프 전압 이득, 폐루프 입력·출력 임피던스

![그림 E12.28](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1120_Nonideal_IO_Feedback/82fb31540b771af0-fig12-57-a.png)

<details><summary>원문 보기</summary>

그림 12.57(a)의 회로를 해석하라.

</details>

![두 공통 소스 단의 개루프 등가 회로예요. 반송 복제의 병렬 저항 R_S는 M1 소스에, 감지 복제의 직렬 저항 R1과 R2의 합은 출력에 붙고 첫 단 출력 X는 둘째 단 M2 게이트로 연결돼요.](figures_문제설명_1120_Nonideal_IO_Feedback/p4-fig-p4-cs-degen-open-loop.svg)

*두 복제를 저항으로 합친 2단 CS 개루프 회로*

출력 전압을 감지하고 입력 쪽에서는 $M_1$ 소스로 전압을 되돌리는 전압–전압(V-V) 귀환이에요. 두 MOS는 $\lambda=0$이고 몸체 효과는 생략해요.

㉠ 반송 복제의 $V_{out}$ 쪽 포트를 단락하면 $R_S$가 첫 단 $M_1$ 소스에 축퇴 저항으로 달려요.

$$
R_S=R_1\parallel R_2
$$

입력은 $M_1$ 게이트로 들어가므로 개루프 입력 임피던스는 무한대예요.

$$
R_{\mathrm{in,open}}=\infty
$$

㉡ 감지 복제의 가운데 포트를 개방하면 $R_1+R_2$가 $R_{D2}$에 병렬로 붙어요.

$$
R_{\mathrm{out,open}}=R_{D2}\parallel(R_1+R_2)
$$

㉢ 첫 단의 출력 $X$가 둘째 단 $M_2$ 게이트를 구동하므로 두 단의 전압비를 곱해요.

$$
A_{\mathrm{open}}=\frac{v_X}{v_{in}}\frac{v_{out}}{v_X}\ [\mathrm{V/V}]
$$

$M_2$ 게이트 전류가 0이라 첫 단 드레인 부하는 $R_{D1}$이에요. 게이트 전압 $v_{in}$이 오르면 $R_S$ 양단의 소스 전압도 따라 올라 남는 제어 전압 $v_{gs1}$이 줄어들므로, $\lambda=0$에서 소스 축퇴 CS 단의 이득식이 돼요.

$$
\frac{v_X}{v_{in}}=-\frac{g_{m1}R_{D1}}{1+g_{m1}R_S}=-\frac{R_{D1}}{1/g_{m1}+R_S}
$$

둘째 단도 반전 CS 단이며 앞에서 구한 $R_{\mathrm{out,open}}$을 부하로 써요.

$$
\frac{v_{out}}{v_X}=-g_{m2}R_{\mathrm{out,open}}
$$

두 반전 단을 곱하면 개루프 이득은 양수가 돼요.

$$
A_{\mathrm{open}}=\frac{R_{D1}}{1/g_{m1}+R_1\parallel R_2}\cdot g_{m2}\bigl[R_{D2}\parallel(R_1+R_2)\bigr]\ [\mathrm{V/V}]
$$

귀환망에 출력 전압을 걸고 반송 포트를 개방하면 $R_2$ 양단의 전압이 돌아가요.

$$
K=\frac{R_2}{R_1+R_2}
$$

$$
KA_{\mathrm{open}}=\frac{R_2}{R_1+R_2}A_{\mathrm{open}}
$$

#### 폐루프 답

분압기를 통한 직접 전달을 생략하는 복제 종단 모델의 결과예요.

$$
A_{\mathrm{closed}}=\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}=\frac{A_{\mathrm{open}}}{1+\dfrac{R_2}{R_1+R_2}A_{\mathrm{open}}}
$$

$$
R_{\mathrm{in,closed}}=\infty
$$

$$
R_{\mathrm{out,closed}}=\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}=\frac{R_{D2}\parallel(R_1+R_2)}{1+\dfrac{R_2}{R_1+R_2}A_{\mathrm{open}}}
$$

**페이지 요약**

반송 복제 $R_1\parallel R_2$는 첫 단의 소스 축퇴 저항, 감지 복제 $R_1+R_2$는 둘째 단의 출력 부하예요.

#### 단별 곱과 입출력 임피던스

중간 노드 $X$를 기준으로 $(v_X/v_{in})(v_{out}/v_X)$를 곱해 $A_{\mathrm{open}}$을 구해요.

게이트 입력이므로 $R_{\mathrm{in,open}}=R_{\mathrm{in,closed}}=\infty$예요.

---

<a id="p5"></a>

### P5. CG와 PMOS CS로 만든 트랜스임피던스 증폭기의 개루프·폐루프 해석 (2023-1 기말 2)

2023-1_기말-Q2 · 기출 2 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1120_Nonideal_IO_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_F$는 매우 크지 않다고 가정
- $\lambda = 0$으로 가정
- 소자 값($R_D$, $R_F$, $R_M$, $V_b$, $V_{DD}$, 트랜지스터 크기)은 주어지지 않음

#### 구할 것

- (1) Open-loop gain과 open-loop 입력 임피던스, open-loop 출력 임피던스를 각각 구함
- (2) Feedback factor, closed-loop gain, closed-loop 입력 임피던스를 각각 구함

![그림 2023-1_기말-Q2](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1120_Nonideal_IO_Feedback/e8e06b7b1b76ac7d-fig-Q2.png)

<details><summary>원문 보기</summary>

다음 회로에서 $R_F$는 매우 크지 않다고 가정하며, $\lambda = 0$으로 가정한다.

(1) Open-loop gain과 open-loop 입력 및 출력 임피던스를 각각 구하시오.

(2) Feedback factor, closed-loop gain, closed-loop 입력 임피던스를 각각 구하시오.

</details>

![입력과 출력 포트 각각에 단락된 귀환 복제 R_F가 붙어요. M1 드레인 X가 PMOS M2 게이트를 구동하고, M2 드레인 출력에는 R_M과 R_F가 병렬이에요.](figures_문제설명_1120_Nonideal_IO_Feedback/p5-fig-p5-pmos-cs-open-loop.svg)

*단락 복제를 붙인 CG–PMOS CS 개루프 회로*

#### (1) 개루프 이득과 입출력 임피던스

㉡ 출력 전압을 감지해 ㉠ 입력에서 전류를 병렬로 합치는 전압–전류(V-C) 귀환이에요. 두 복제의 반대 포트를 모두 단락하면 입력과 출력에 각각 $R_F$가 교류 접지로 붙어요. $\lambda=0$이고 몸체 효과는 생략해요.

입력 전류원을 개방($I_{in}=0$)하면 $v_X=0$이고 $\lambda=0$이라 $M_2$ 드레인 쪽 저항은 무한대예요. 따라서 출력 노드와 교류 접지 사이에서 $R_M$과 $R_F$가 병렬이에요.

$$
R_{\mathrm{out,open}}=R_M\parallel R_F
$$

입력에서는 게이트가 교류 접지($V_b$)인 CG 소스 저항 $1/g_{m1}$과 반송 복제 $R_F$가 병렬이에요.

$$
R_{\mathrm{in,open}}=\frac{1}{g_{m1}}\parallel R_F
$$

㉠ $I_{in}\parallel R_F$를 테브난 전압 $v_{\mathrm{Th}}=I_{in}R_F$와 직렬 $R_F$로 바꿔요. 목표 전달비의 첫 인자 $R_F$는 $v_{\mathrm{Th}}/I_{in}$이고, ㉢ 중간 노드 $X$에서 두 단을 나눠요.

$$
A_{\mathrm{open}}=\frac{v_{out}}{I_{in}}=R_F\frac{v_X}{v_{\mathrm{Th}}}\frac{v_{out}}{v_X}\ [\mathrm{V/A}]
$$

$M_1$ 소스 전압을 $v_{S1}$이라 하면 $v_{\mathrm{Th}}$가 직렬 $R_F$와 소스 쪽 저항 $1/g_{m1}$ 사이에 분배되고, CG 단이 $v_{S1}$을 $g_{m1}R_D$배로 증폭해 $v_X$를 만들어요.

$$
\frac{v_{S1}}{v_{\mathrm{Th}}}=\frac{1/g_{m1}}{R_F+1/g_{m1}}
$$

$$
\frac{v_X}{v_{S1}}=g_{m1}R_D
$$

$$
\frac{v_X}{v_{\mathrm{Th}}}=\frac{1/g_{m1}}{R_F+1/g_{m1}}\cdot g_{m1}R_D=\frac{R_D}{R_F+1/g_{m1}}
$$

㉣ PMOS 공통 소스 단은 $v_X$가 오르면 출력에 공급하는 전류가 줄어 반전해요. 앞에서 구한 $R_{\mathrm{out,open}}$을 부하로 써요.

$$
\frac{v_{out}}{v_X}=-g_{m2}R_{\mathrm{out,open}}
$$

위 식들을 곱하고 $\frac{R_F(1/g_{m1})}{R_F+1/g_{m1}}=R_F\parallel\frac{1}{g_{m1}}$로 정리해요.

$$
\begin{gathered} A_{\mathrm{open}}=-\frac{g_{m2}R_F R_D R_{\mathrm{out,open}}}{R_F+1/g_{m1}}\\ =-g_{m1}g_{m2}R_D\left(R_F\parallel\frac{1}{g_{m1}}\right)\\ \times(R_M\parallel R_F)\ [\mathrm{V/A}] \end{gathered}
$$

$$
R_{\mathrm{in,open}}=\frac{1}{g_{m1}}\parallel R_F
$$

$$
R_{\mathrm{out,open}}=R_M\parallel R_F
$$

#### (2) 귀환율과 폐루프 이득·입력 임피던스

![왼쪽 반송단은 접지예요. 귀환 저항 R_F 오른쪽에 출력 전압 v_out을 걸고 귀환 전류 I_F의 양의 방향은 왼쪽에서 오른쪽으로 잡아요.](figures_문제설명_1120_Nonideal_IO_Feedback/p5-svg2-fig-p5-rf-test.svg)

*반송단을 단락한 귀환율 시험*

귀환망만 떼어 왼쪽 반송단($M_1$ 소스 쪽)을 접지로 단락하고, 그 단자에서 오른쪽 출력 쪽으로 향하는 방향을 $I_F$의 양으로 잡아요.

$$
v_{out}=-R_F I_F
$$

$$
K=\frac{I_F}{v_{out}}=-\frac{1}{R_F}
$$

$K\lt0$이고 $A_{\mathrm{open}}\lt0$이므로 $KA_{\mathrm{open}}=-A_{\mathrm{open}}/R_F\gt0$인 부귀환이에요(기출 풀이의 $A_{OL}, A_{CL}, \beta$가 여기서 $A_{\mathrm{open}}, A_{\mathrm{closed}}, K$에 해당해요). 귀환 저항을 통한 직접 전달을 생략하는 복제 종단 모델에서 입력 쪽 병렬 합산이므로 $1+KA_{\mathrm{open}}$으로 나눠요.

$$
K=-\frac{1}{R_F}
$$

$$
A_{\mathrm{closed}}=\frac{v_{out}}{I_{in}}\approx\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}=\frac{A_{\mathrm{open}}}{1-A_{\mathrm{open}}/R_F}
$$

$$
R_{\mathrm{in,closed}}\approx\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}=\frac{(1/g_{m1})\parallel R_F}{1-A_{\mathrm{open}}/R_F}
$$

**페이지 요약**

PMOS 공통 소스 단이 반전하므로 $A_{\mathrm{open}}\lt0$이고 $K=-1/R_F\lt0$이라 부귀환이에요.

#### 개루프와 폐루프

입력과 출력에 모두 단락 복제 $R_F$가 병렬로 붙어요.

$A_{\mathrm{closed}}$와 $R_{\mathrm{in,closed}}$ 모두 $1+KA_{\mathrm{open}}=1-A_{\mathrm{open}}/R_F$로 나눠요.

---

<a id="p6"></a>

### P6. CG와 소스 팔로워 귀환 회로의 루프 부호와 폐루프 해석 (2021-1 기말 3)

2021-1_기말-Q3 · 기출 3 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1120_Nonideal_IO_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_F$는 매우 크지 않다고 가정
- $\lambda = 0$으로 가정
- 소자 값($R_D$, $R_F$, $R_M$, $V_b$, $V_{DD}$, 트랜지스터 크기)은 주어지지 않음

#### 구할 것

- (1) Feedback factor와 closed-loop gain을 각각 구함
- (2) Closed-loop input impedance와 closed-loop output impedance를 각각 구함

![그림 2021-1_기말-Q3](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1120_Nonideal_IO_Feedback/0ae5ae6010d8cce4-fig-Q3.png)

<details><summary>원문 보기</summary>

다음 회로에서 $R_F$는 매우 크지 않다고 가정하며, $\lambda = 0$으로 가정한다.

(1) Feedback factor와 closed-loop gain을 각각 구하시오.

(2) Closed-loop input impedance와 closed-loop output impedance를 각각 구하시오.

</details>

![입력과 출력 포트 각각에 단락된 귀환 복제 R_F가 붙어요. M1 드레인 X가 NMOS 소스 팔로워 M2 게이트를 구동하고, M2 소스의 출력에는 R_M과 R_F가 병렬이에요.](figures_문제설명_1120_Nonideal_IO_Feedback/p6-fig-p6-sf-open-loop.svg)

*단락 복제를 붙인 CG–소스 팔로워 개루프 회로*

#### (1) 귀환율과 폐루프 이득

㉡ 출력 전압을 감지해 ㉠ 입력에서 전류를 병렬로 합치는 전압–전류(V-C) 귀환이에요. 두 복제의 반대 포트를 모두 단락하면 입력과 출력에 각각 $R_F$가 교류 접지로 붙어요. $\lambda=0$이고 몸체 효과는 생략해요.

㉠ $I_{in}\parallel R_F$를 테브난 전압 $v_{\mathrm{Th}}=I_{in}R_F$와 직렬 $R_F$로 바꿔요. 첫 인자 $R_F=v_{\mathrm{Th}}/I_{in}$을 쓰고 ㉢ 중간 노드 $X$에서 두 단을 나눠요.

$$
A_{\mathrm{open}}=\frac{v_{out}}{I_{in}}=R_F\frac{v_X}{v_{\mathrm{Th}}}\frac{v_{out}}{v_X}\ [\mathrm{V/A}]
$$

$M_1$ 소스 전압을 $v_{S1}$이라 하면 $v_{\mathrm{Th}}$가 직렬 $R_F$와 소스 저항 $1/g_{m1}$ 사이에 분배되고, CG 단이 $g_{m1}R_D$배 증폭해 $v_X$가 돼요.

$$
\frac{v_{S1}}{v_{\mathrm{Th}}}=\frac{1/g_{m1}}{R_F+1/g_{m1}}
$$

$$
\frac{v_X}{v_{S1}}=g_{m1}R_D
$$

$$
\frac{v_X}{v_{\mathrm{Th}}}=\frac{1/g_{m1}}{R_F+1/g_{m1}}\cdot g_{m1}R_D=\frac{R_D}{R_F+1/g_{m1}}
$$

㉣ $M_2$ 소스에는 $R_M$과 감지 복제 $R_F$가 병렬로 달려요. 게이트 $X$를 교류 접지로 둘 때 출력 소스 노드에서 교류 접지까지 보이는 저항 $R_Y$를 먼저 두면, 소스 팔로워 이득은 양수예요.

$$
R_Y=\frac{1}{g_{m2}}\parallel R_M\parallel R_F
$$

$$
\frac{v_{out}}{v_X}=\frac{R_M\parallel R_F}{R_M\parallel R_F+1/g_{m2}}=+g_{m2}R_Y
$$

앞의 $R_F$와 두 단의 전압비를 곱하고 $R_F\frac{R_D}{R_F+1/g_{m1}}$을 $\frac{g_{m1}R_FR_D}{1+g_{m1}R_F}$로 정리하면 개루프 트랜스임피던스가 나와요.

$$
A_{\mathrm{open}}=\frac{g_{m1}R_FR_D}{1+g_{m1}R_F}\cdot\frac{R_M\parallel R_F}{R_M\parallel R_F+1/g_{m2}}\ [\mathrm{V/A}]
$$

![왼쪽 반송단은 접지예요. 귀환 저항 R_F 오른쪽에 출력 전압 v_out을 걸고 귀환 전류 I_F의 양의 방향은 왼쪽에서 오른쪽으로 잡아요.](figures_문제설명_1120_Nonideal_IO_Feedback/p6-svg2-fig-p6-rf-test.svg)

*반송단을 단락한 귀환율 시험*

귀환망만 떼어 왼쪽 반송단을 접지하고, 그 단자에서 오른쪽 출력 쪽으로 향하는 방향을 $I_F$의 양으로 잡아요.

$$
v_{out}=-R_F I_F
$$

$$
K=\frac{I_F}{v_{out}}=-\frac{1}{R_F}
$$

CG와 소스 팔로워가 모두 비반전이므로 $A_{\mathrm{open}}\gt0$이고 $K\lt0$이어서 $KA_{\mathrm{open}}=-A_{\mathrm{open}}/R_F\lt0$인 **양의 귀환(positive feedback)**이에요(기출 풀이의 $A_{OL}, A_{CL}, \beta$가 여기서 $A_{\mathrm{open}}, A_{\mathrm{closed}}, K$에 해당해요). 직접 전달을 생략하는 복제 종단 모델에서 안정 조건 $-1\lt KA_{\mathrm{open}}\lt0$(즉 $A_{\mathrm{open}}\lt R_F$)일 때 폐루프 이득은 아래와 같아요.

$$
K=-\frac{1}{R_F}
$$

$$
A_{\mathrm{closed}}=\frac{v_{out}}{I_{in}}\approx\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}=\frac{A_{\mathrm{open}}}{1-A_{\mathrm{open}}/R_F}
$$

#### (2) 폐루프 입출력 임피던스

입력에서 보면 게이트가 교류 접지($V_b$)인 CG 소스 저항 $1/g_{m1}$과 반송 복제 $R_F$가 병렬이에요.

$$
R_{\mathrm{in,open}}=\frac{1}{g_{m1}}\parallel R_F
$$

출력 저항을 볼 때는 입력 전류원을 개방($I_{in}=0$)해요. 이때 $v_X=0$이므로 $M_2$ 소스에서 교류 접지까지 $1/g_{m2}$, $R_M$, 감지 복제 $R_F$가 병렬로 보여 (1)에서 쓴 $R_Y$와 같아요.

$$
R_{\mathrm{out,open}}=\frac{1}{g_{m2}}\parallel R_M\parallel R_F
$$

입력(전류 귀환)과 출력(전압 감지)이 모두 병렬 연결이므로 두 포트 임피던스를 $1+KA_{\mathrm{open}}=1-A_{\mathrm{open}}/R_F$로 나눠요. 안정한 양귀환 범위($0\lt A_{\mathrm{open}}\lt R_F$)에서는 분모가 1보다 작아 폐루프 저항이 개루프보다 커져요.

$$
R_{\mathrm{in,closed}}\approx\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}=\frac{(1/g_{m1})\parallel R_F}{1-A_{\mathrm{open}}/R_F}
$$

$$
R_{\mathrm{out,closed}}\approx\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}=\frac{(1/g_{m2})\parallel R_M\parallel R_F}{1-A_{\mathrm{open}}/R_F}
$$

**페이지 요약**

CG와 소스 팔로워가 모두 비반전이라 $A_{\mathrm{open}}\gt0$이고, $K=-1/R_F$라 $KA_{\mathrm{open}}\lt0$인 양의 귀환이에요.

#### 폐루프 특징

안정 조건 $A_{\mathrm{open}}\lt R_F$에서 분모가 $1-A_{\mathrm{open}}/R_F\lt1$이 돼요.

입출력 모두 병렬 연결이라 $R_{\mathrm{in,closed}}$와 $R_{\mathrm{out,closed}}$가 개루프보다 커져요.

---

원 문제·정리노트·PDF는 보존해요.
