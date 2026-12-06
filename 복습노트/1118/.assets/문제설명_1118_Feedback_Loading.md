# 전자회로2 복습 1118 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 차동쌍과 소스 폴로어 단위 이득 귀환 증폭기의 이득과 출력저항](#p1)
  - [P2. 트랜스임피던스 귀환의 극성과 이득](#p2)
  - [P3. 전류 반송으로 낮아지는 입력저항](#p3)
  - [P4. 전압 출력의 폐루프 출력저항](#p4)
  - [P5. 능동 전류 반송의 이득과 두 임피던스](#p5)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 차동쌍과 소스 폴로어 단위 이득 귀환 증폭기의 이득과 출력저항

P12.27 · 장말문제 12.27 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1118_Feedback_Loading-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 이 증폭기는 폐루프 이득이 1에 가깝고 출력 임피던스가 매우 낮음
- $\lambda > 0$
- 소자 값은 주어지지 않음 (답은 $g_m$, $r_O$의 식으로)

#### 구할 것

- 폐루프 이득
- 출력 임피던스
- 두 결과를 단순한 소스 폴로어의 결과와 비교

![그림 P12.27](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1118_Feedback_Loading/538e8670a6342e9d-fig12-92.png)

<details><summary>원문 보기</summary>

The amplifier shown in Fig. 12.92 provides a closed-loop gain close to unity but a very low output impedance. Assuming $\lambda > 0$, determine the closed-loop gain and output impedance and compare the results with those of a simple source follower.

</details>

![전류 거울 부하 차동쌍 M1~M4의 M1 게이트에 입력 v_in을 넣고, M2 게이트에서 귀환을 끊어 교류 접지에 연결한 개루프 회로. M4와 M2 드레인이 만나는 노드 X가 NMOS 소스 폴로어 M5의 게이트를 구동하고, M5 소스가 오른쪽 끝 출력 v_out이에요. 이상적 테일 전류원 I_SS와 출력 전류원은 개방돼 있어요.](figures_문제설명_1118_Feedback_Loading/p1-fig-p1-open-loop.svg)

*$M_2$ 게이트에서 루프를 열어 교류 접지에 둔 개루프 회로 ($V_{DD}$는 교류 접지, 이상 전류원은 개방)*

#### 귀환 구조와 개루프 출력 임피던스

㉠ 출력 $v_{out}$이 $M_2$ 게이트로 바로 연결된 단위 이득 전압–전압(V-V) 귀환이에요. $v_{in}$이 오르면 $M_1$과 거울 $M_3\text{–}M_4$의 전류가 늘어 $v_X$가 오르고, 소스 폴로어 $M_5$의 $v_{out}$도 올라 $v_{in}-v_{out}$을 줄이므로 부귀환이에요. $M_2$ 게이트에는 전류가 흐르지 않아 개루프 양쪽 포트에 로딩이 남지 않으며 귀환율은 $K=1$이에요.

$$
K=\frac{v_F}{v_{out}}=1
$$

![입력을 0으로 두어 M5 게이트 v_X가 교류 접지가 된 상태에서 출력에 시험전압 v_t를 건 소신호 등가회로. 제어 전류원 g_m5 v_gs5가 왼쪽, 출력 저항 r_O5가 오른쪽에 병렬로 놓이고, 맨 오른쪽 끝 점에 v_t(+)와 그 왼쪽에 왼쪽 방향 시험전류 i_t가 있어요.](figures_문제설명_1118_Feedback_Loading/p1-svg2-fig-p1-sf-rout.svg)

*$v_{in}=0$에서 $M_5$ 게이트($v_X=0$)와 드레인($V_{DD}$)이 교류 접지이고 출력 전류원은 개방된 $R_{\mathrm{out,open}}$ 시험 회로*

㉢ 입력을 0으로 두면 $v_X=0$이고, $M_5$ 드레인($V_{DD}$)은 교류 접지이며 출력 바이어스 전류원은 개방돼요. 몸체 효과를 무시하면 $v_{gs5}=-v_t$이므로 출력 끝점 $v_t$의 KCL에서 개루프 출력 임피던스가 나와요.

$$
i_t=\frac{v_t}{r_{O5}}-g_{m5}v_{gs5}=\left(g_{m5}+\frac{1}{r_{O5}}\right)v_t
$$

$$
R_{\mathrm{out,open}}=\frac{v_t}{i_t}=\frac{1}{g_{m5}}\parallel r_{O5}=\frac{r_{O5}}{1+g_{m5}r_{O5}}
$$

#### 두 단의 연쇄 개루프 이득

중간 노드 $X$를 기준으로 두 단의 전압 이득을 곱해요.

$$
A_{\mathrm{open}}=\frac{v_X}{v_{in}}\frac{v_{out}}{v_X}\ [\mathrm{V/V}]
$$

㉡ 대칭 차동쌍($g_{m1}=g_{m2}=g_{mN}$, $r_{O1}=r_{O2}=r_{ON}$)과 1:1 전류 거울($r_{O3}=r_{O4}=r_{OP}$), 이상적 $I_{SS}$, 거울 근사 $g_{mP}r_{OP}\gg1$에서 $M_5$ 게이트가 전류를 끌지 않으므로 첫째 단 이득은 다음과 같아요.

$$
\frac{v_X}{v_{in}}\approx g_{mN}(r_{ON}\parallel r_{OP})
$$

㉢ 둘째 단 $M_5$의 소신호 KCL은 $g_{m5}(v_X-v_{out})=v_{out}/r_{O5}$이므로 앞서 구한 $R_{\mathrm{out,open}}$을 써서 소스 폴로어 이득을 얻어요.

$$
\frac{v_{out}}{v_X}=g_{m5}R_{\mathrm{out,open}}=\frac{g_{m5}r_{O5}}{1+g_{m5}r_{O5}}
$$

$$
A_{\mathrm{open}}\approx g_{mN}(r_{ON}\parallel r_{OP})\,\frac{g_{m5}r_{O5}}{1+g_{m5}r_{O5}}\ [\mathrm{V/V}]
$$

#### 단순한 소스 폴로어와 비교

이상 전류원 부하를 단 단순한 소스 폴로어($M_5$ 단독, $\lambda\gt0$, 몸체 효과 무시)의 이득과 출력 임피던스는 개루프 둘째 단과 같아요.

$$
A_{v,\mathrm{SF}}=\frac{g_{m5}r_{O5}}{1+g_{m5}r_{O5}}
$$

$$
R_{\mathrm{out,SF}}=\frac{1}{g_{m5}}\parallel r_{O5}=\frac{r_{O5}}{1+g_{m5}r_{O5}}
$$

$K=1$인 V-V 부귀환이므로 폐루프 이득과 출력 임피던스는 다음과 같아요.

$$
A_{\mathrm{closed}}=\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\approx\frac{g_{mN}(r_{ON}\parallel r_{OP})\,\dfrac{g_{m5}r_{O5}}{1+g_{m5}r_{O5}}}{1+g_{mN}(r_{ON}\parallel r_{OP})\,\dfrac{g_{m5}r_{O5}}{1+g_{m5}r_{O5}}}
$$

$$
R_{\mathrm{out,closed}}=\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}\approx\frac{\frac{1}{g_{m5}}\parallel r_{O5}}{1+g_{mN}(r_{ON}\parallel r_{OP})\,\dfrac{g_{m5}r_{O5}}{1+g_{m5}r_{O5}}}
$$

수업 기본 근사 $g_mr_O\gg1$($g_{m5}r_{O5}\gg1$, $g_{mN}(r_{ON}\parallel r_{OP})\gg1$)을 적용하면 $A_{\mathrm{open}}\approx g_{mN}(r_{ON}\parallel r_{OP})$와 $R_{\mathrm{out,open}}\approx1/g_{m5}$가 되어 식이 간단해져요.

$$
A_{\mathrm{closed}}\approx\frac{g_{mN}(r_{ON}\parallel r_{OP})}{1+g_{mN}(r_{ON}\parallel r_{OP})}\approx 1
$$

$$
R_{\mathrm{out,closed}}\approx\frac{1/g_{m5}}{1+g_{mN}(r_{ON}\parallel r_{OP})}\approx\frac{1}{g_{m5}\,g_{mN}(r_{ON}\parallel r_{OP})}
$$

**비교(단순 소스 폴로어 대비)**: (1) 무부하 이득은 둘 다 $g_mr_O\gg1$에서 $1$에 가깝지만, 몸체 효과나 유한 부하가 붙으면 단순 소스 폴로어($A_{v,\mathrm{SF}}$)는 이득이 떨어지는 반면 귀환 증폭기는 오차가 $1+A_{\mathrm{open}}$배 억제되어 $1$에 가깝게 유지돼요. (2) 출력 임피던스는 단순 소스 폴로어가 $R_{\mathrm{out,SF}}=\frac{1}{g_{m5}}\parallel r_{O5}\approx\frac{1}{g_{m5}}$인 데 비해, 귀환 증폭기는 루프 이득 $1+A_{\mathrm{open}}\approx g_{mN}(r_{ON}\parallel r_{OP})$배만큼 줄어들어 훨씬 낮아요.

**페이지 요약**

차동쌍과 소스 폴로어를 $K=1$ 부귀환으로 묶으면 개루프 이득의 근사 $1$배에 출력 임피던스가 $1+A_{\mathrm{open}}$배 줄어요.

#### 핵심 식과 비교

몸체 효과를 무시하고 $g_mr_O\gg1$을 쓰면 $A_{\mathrm{open}}\approx g_{mN}(r_{ON}\parallel r_{OP})$와 $R_{\mathrm{out,open}}\approx 1/g_{m5}$를 얻어요.

$$
A_{\mathrm{closed}}\approx\frac{A_{\mathrm{open}}}{1+A_{\mathrm{open}}}\approx 1
$$

$$
R_{\mathrm{out,closed}}\approx\frac{1/g_{m5}}{1+g_{mN}(r_{ON}\parallel r_{OP})}\approx\frac{1}{g_{m5}\,g_{mN}(r_{ON}\parallel r_{OP})}
$$

단순 소스 폴로어의 $R_{\mathrm{out,SF}}\approx 1/g_{m5}$보다 출력 임피던스가 $g_{mN}(r_{ON}\parallel r_{OP})$배 작아요.

---

<a id="p2"></a>

### P2. 트랜스임피던스 귀환의 극성과 이득

E12.18 · 예제 12.18 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1118_Feedback_Loading-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 가정: $\lambda = 0$, $R_F$가 매우 큼
- 소자 값은 주어지지 않음 (답은 $g_m$, 저항의 식으로)
- 식 (12.72): $\dfrac{V_{out}}{I_{in}} = \dfrac{R_0}{1 + KR_0}$

#### 구할 것

- (a) 귀환이 부귀환임을 증명
- (b) 개루프 이득
- (c) 폐루프 이득

![그림 E12.18](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1118_Feedback_Loading/b1113696292b6aa1-fig12-38-a.png)

<details><summary>원문 보기</summary>

그림 12.38(a)의 회로에서 $\lambda = 0$과 $R_F$가 매우 크다고 가정하고, (a) 귀환이 부귀환임을 증명하라. (b) 개루프 이득을 계산하라. (c) 폐루프 이득을 계산하라.

</details>

![M1은 소스로 i_in을 받는 공통 게이트이고 드레인 X가 R_D1과 M2 게이트에 연결돼요. M2 드레인은 R_D2가 달린 출력 v_out이에요. 출력에서 R_F가 M1 소스로 연결되고, 귀환 전류 i_F는 입력 노드에서 R_F로 빠지는 방향이 양이에요.](figures_문제설명_1118_Feedback_Loading/p2-fig-p2-closed.svg)

*공통 게이트 입력과 공통 소스 출력 사이를 귀환 저항이 연결해요. $i_F$의 양의 방향은 그림 12.38(a)의 $i_{RF}$와 반대예요.*

#### (a) 귀환의 극성

㉠ 입력 전류 $i_{in}$이 늘면 $M_1$의 소스 전압이 올라 드레인 전류 $I_{D1}$이 줄어요. ㉡ 드레인 $X$의 전압이 오르면 $M_2$가 더 많은 전류를 끌어 출력 전압 $v_{out}$은 내려가요.

$v_{out}$이 내려가면 $R_F$를 통해 입력 노드로 들어오는 전류 $i_{RF}$가 줄어 처음 $i_{in}$ 증가를 상쇄하므로 부귀환이에요.

#### (b) 개루프 이득 (트랜스임피던스)

$R_F\gg 1/g_{m1},\,R_{D2}$이므로 개루프 계산에서는 두 포트에 붙는 $R_F$의 로딩을 생략해요. $\lambda=0$이고 몸체 효과를 무시하면, 공통 게이트 단에 들어간 전류 $i_{in}$이 그대로 $R_{D1}$의 전압을 올리고 둘째 단은 반전해요. 원문 식 (12.72)의 순방향 트랜스임피던스 $R_0$가 개루프 전달비 $A_{\mathrm{open}}$이에요.

$$
A_{\mathrm{open}}=R_0=\frac{v_X}{i_{in}}\frac{v_{out}}{v_X}\ [\mathrm{V/A}]
$$

$$
\frac{v_X}{i_{in}}\approx R_{D1}
$$

$$
\frac{v_{out}}{v_X}\approx -g_{m2}R_{D2}
$$

$$
A_{\mathrm{open}}=R_0\approx -g_{m2}R_{D1}R_{D2}\ [\mathrm{V/A}]
$$

![출력에 시험전압 v_out을 걸면 R_F와 공통 게이트 소스 저항 1/g_m1이 직렬이에요. i_F는 입력 노드 v_s 쪽에서 출력 v_out 쪽으로 가는 오른쪽 화살표예요.](figures_문제설명_1118_Feedback_Loading/p2-svg2-p2-feedback-return-test.svg)

*독립 입력 전류원을 개방하고 출력에 시험전압을 걸었어요. 귀환 전류 $i_F$의 양의 방향은 입력에서 출력 쪽이에요.*

#### (c) 폐루프 이득 (트랜스임피던스)

㉢ 독립 입력 전류원을 열고 출력에 $v_{out}$을 걸면 $R_F$와 $M_1$의 소스 저항 $1/g_{m1}$이 직렬이에요. 귀환 전류 $i_F$는 입력 노드에서 $R_F$ 쪽으로 빠져나오는 방향(원 회로 그림 12.38(a)의 $i_{RF}$와 반대 방향이므로 $i_F=-i_{RF}$)을 양으로 잡으므로, 양의 $v_{out}$에 대해 음수예요.

$$
v_{out}=-i_F\left(R_F+\frac{1}{g_{m1}}\right)
$$

$$
K=\frac{i_F}{v_{out}}=-\frac{1}{R_F+1/g_{m1}}\approx-\frac{1}{R_F}\ [\mathrm{S}]
$$

(b)의 $A_{\mathrm{open}}=R_0\approx -g_{m2}R_{D1}R_{D2}$를 곱하면 $KA_{\mathrm{open}}\approx\frac{g_{m2}R_{D1}R_{D2}}{R_F}\gt0$이에요.

$$
A_{\mathrm{closed}}=\frac{v_{out}}{i_{in}}=\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\approx\frac{-g_{m2}R_{D1}R_{D2}}{1+g_{m2}R_{D1}R_{D2}/R_F}\ [\mathrm{V/A}]
$$

루프 이득 $g_{m2}R_{D1}R_{D2}/R_F\gg1$이면 $A_{\mathrm{closed}}\approx -R_F$로 귀환 저항만으로 정해져요.

**페이지 요약**

공통 게이트 단은 비반전, 공통 소스 단은 반전이어서 개루프 트랜스임피던스 $A_{\mathrm{open}}=R_0$는 음수예요.

입력에서 빠져나가는 전류를 $i_F$의 양으로 잡으면 $K\approx-1/R_F$도 음수여서 $KA_{\mathrm{open}}\gt0$인 부귀환이에요.

---

<a id="p3"></a>

### P3. 전류 반송으로 낮아지는 입력저항

E12.19 · 예제 12.19 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1118_Feedback_Loading-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 예제 12.18의 회로: Fig 12.38(a) ($M_1$ 공통 게이트 첫째 단(게이트 $V_b$, 드레인 $X$ – $R_{D1}$ – $V_{DD}$, 소스 = 입력 노드, 입력 전류원 $i_{in}$), $M_2$ 공통 소스 둘째 단(게이트 $X$, 드레인 $v_{out}$ – $R_{D2}$ – $V_{DD}$), $v_{out}$과 입력 노드 사이 귀환 저항 $R_F$)
- 예제 12.18의 가정을 이어받음: $\lambda = 0$, $R_F$가 매우 큼
- 소자 값은 주어지지 않음 (답은 $g_m$, 저항의 식으로)
- 식 (12.78): $\dfrac{V_X}{I_X} = \dfrac{R_{in}}{1 + KR_0}$
- 예제 12.18의 결과: $R_0 = R_{D1}(-g_{m2}R_{D2})$, $K = -1/R_F$, 폐루프 이득의 분모 $1 + KR_0 = 1 + \dfrac{g_{m2}R_{D1}R_{D2}}{R_F}$ (식 12.75)

#### 구할 것

- 회로의 폐루프 입력 임피던스

![그림 E12.19](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1118_Feedback_Loading/b1113696292b6aa1-fig12-38-a.png)

<details><summary>원문 보기</summary>

예제 12.18에서 배운 회로의 폐루프 입력 임피던스를 결정하라.

</details>

![입력 시험 전류원 i_t가 노드 v_s에 들어가 개루프 입력 저항 R_in,open과 반송 제어 전류원 K v_out으로 갈라져요. 출력은 R_0 i_e 전압원이에요.](figures_문제설명_1118_Feedback_Loading/p3-fig-p3-input-test.svg)

*큰 귀환 저항 $R_F$를 가정한 입력 시험 회로. 시험 전류 $i_t$는 순방향 입력과 반송 전류원으로 나뉘어요.*

#### 전류 반송이 있는 입력 포트

㉠ 그림 12.38(a)에서 $M_1$ 드레인 $X$와 구별해 $M_1$ 소스의 시험 전압과 전류를 $v_s$, $i_t$로 둬요(책 식 (12.78)의 $V_X$, $I_X$에 해당). 입력 노드에 시험 전류 $i_t$를 넣으면 순방향 입력으로 $i_e=v_s/R_{\mathrm{in,open}}$이 흐르고 반송 가지로 $i_F=Kv_{out}$이 빠져요. $v_{out}=A_{\mathrm{open}}i_e=R_0 i_e$를 대입해요.

$$
i_t=i_e+i_F=(1+KR_0)i_e=(1+KA_{\mathrm{open}})\frac{v_s}{R_{\mathrm{in,open}}}
$$

$\lambda=0$, 몸체 효과 무시, $R_F\gg 1/g_{m1},\,R_{D2}$이므로 개루프 입력 임피던스는 $M_1$ 소스에서 본 저항이고 루프 이득 $KA_{\mathrm{open}}=KR_0$은 P2(예제 12.18)의 값을 써요.

$$
R_{\mathrm{in,open}}\approx\frac{1}{g_{m1}}
$$

$$
KA_{\mathrm{open}}=KR_0\approx\frac{g_{m2}R_{D1}R_{D2}}{R_F}
$$

$$
R_{\mathrm{in,closed}}=\frac{v_s}{i_t}=\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}\approx\frac{1/g_{m1}}{1+g_{m2}R_{D1}R_{D2}/R_F}
$$

**페이지 요약**

병렬 전류 반송에서는 같은 입력 전압 $v_s$를 만들 때 시험원이 $1+KA_{\mathrm{open}}$배 더 큰 전류를 공급해요.

$$
R_{\mathrm{in,closed}}\approx\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}\approx\frac{1/g_{m1}}{1+g_{m2}R_{D1}R_{D2}/R_F}
$$

---

<a id="p4"></a>

### P4. 전압 출력의 폐루프 출력저항

E12.20 · 예제 12.20 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1118_Feedback_Loading-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 예제 12.18의 회로: Fig 12.38(a) ($M_1$ 공통 게이트 첫째 단(게이트 $V_b$, 드레인 $X$ – $R_{D1}$ – $V_{DD}$, 소스 = 입력 노드, 입력 전류원 $i_{in}$), $M_2$ 공통 소스 둘째 단(게이트 $X$, 드레인 $v_{out}$ – $R_{D2}$ – $V_{DD}$), $v_{out}$과 입력 노드 사이 귀환 저항 $R_F$)
- 예제 12.18의 가정을 이어받음: $\lambda = 0$, $R_F$가 매우 큼
- 소자 값은 주어지지 않음 (답은 $g_m$, 저항의 식으로)
- 식 (12.82): $\dfrac{V_X}{I_X} = \dfrac{R_{out}}{1 + KR_0}$
- 예제 12.18의 결과: $R_0 = R_{D1}(-g_{m2}R_{D2})$, $K = -1/R_F$, 폐루프 이득의 분모 $1 + KR_0 = 1 + \dfrac{g_{m2}R_{D1}R_{D2}}{R_F}$ (식 12.75)

#### 구할 것

- 회로의 폐루프 출력 임피던스

![그림 E12.20](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1118_Feedback_Loading/b1113696292b6aa1-fig12-38-a.png)

<details><summary>원문 보기</summary>

예제 12.18에서 배운 회로의 폐루프 출력 임피던스를 계산하라.

</details>

![입력 전류원을 개방해 i_in=0으로 두고 출력 맨 오른쪽 끝 단자에 시험전압 v_t(+)와 왼쪽으로 들어가는 시험전류 i_t를 건 회로. R_0 출력과 R_out,open 사이의 중간 노드 v_A가 있고 귀환 블록 K가 출력 전압을 감지해 입력 노드에서 i_F를 빼요.](figures_문제설명_1118_Feedback_Loading/p4-fig-p4-output-test.svg)

*입력 전류원을 개방($i_{in}=0$)하고 귀환을 연결한 출력 시험 회로*

#### 출력 전압 시험

㉠ 독립 입력 전류원을 열면($i_{in}=0$) 순방향 입력 전류는 $i_e=-i_F=-Kv_t$예요. 따라서 $R_{\mathrm{out,open}}$ 왼쪽의 무부하 전압은 $v_A=R_0 i_e=-KA_{\mathrm{open}}v_t$가 돼요.

㉡ $R_F$가 매우 커서 감지 가지로 빠져나가는 전류를 무시하면 시험전류 $i_t$가 모두 $R_{\mathrm{out,open}}$으로 흘러요(책 식 (12.82)).

$$
i_t=\frac{v_t-(-KA_{\mathrm{open}}v_t)}{R_{\mathrm{out,open}}}=\frac{1+KA_{\mathrm{open}}}{R_{\mathrm{out,open}}}v_t
$$

$\lambda=0$, $R_F\gg R_{D2},\,1/g_{m1}$이므로 $M_2$ 드레인에서 본 개루프 출력 임피던스와 P2(예제 12.18)의 루프 이득을 써요.

$$
R_{\mathrm{out,open}}\approx R_{D2}
$$

$$
KA_{\mathrm{open}}=KR_0\approx\frac{g_{m2}R_{D1}R_{D2}}{R_F}
$$

$$
R_{\mathrm{out,closed}}=\frac{v_t}{i_t}=\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}\approx\frac{R_{D2}}{1+g_{m2}R_{D1}R_{D2}/R_F}
$$

**페이지 요약**

출력 전압을 병렬로 감지하면 폐루프 출력 임피던스는 $R_{\mathrm{out,open}}/(1+KA_{\mathrm{open}})$로 줄어요.

$$
R_{\mathrm{out,closed}}\approx\frac{R_{D2}}{1+g_{m2}R_{D1}R_{D2}/R_F}
$$

---

<a id="p5"></a>

### P5. 능동 전류 반송의 이득과 두 임피던스

P12.33 · 장말문제 12.33 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1118_Feedback_Loading-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $R_1 + R_2$가 매우 큼
- $\lambda = 0$
- 소자 값은 주어지지 않음 (답은 $g_m$, 저항의 식으로)

#### 구할 것

- 폐루프 이득
- 입력 임피던스와 출력 임피던스 (I/O impedances)

![그림 P12.33](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1118_Feedback_Loading/f09b9bae52d6cde8-fig12-97.png)

<details><summary>원문 보기</summary>

The amplifier depicted in Fig. 12.97 consists of a common-gate stage ($M_1$ and $R_D$) and a feedback network ($R_1$, $R_2$, and $M_2$). Assuming $R_1 + R_2$ is very large and $\lambda = 0$, compute the closed-loop gain and I/O impedances.

</details>

![출력 분압기 R1, R2의 중간점 v_F가 M2 게이트를 구동하고, M2 드레인이 M1 소스의 입력 노드 v_s에서 전류 i_F를 빼고 M1 소스로 i_e가 들어가는 공통 게이트 증폭기.](figures_문제설명_1118_Feedback_Loading/p5-fig-p5-circuit.svg)

*분압기로 출력을 감지하고 $M_2$의 드레인으로 전류를 반송해요.*

#### 공통 게이트의 개루프 저항과 이득

㉠ $R_1\text{–}R_2$ 분압기가 출력 전압 $v_{out}$을 병렬로 감지하고, ㉡ $M_2$ 드레인이 $M_1$ 소스의 입력 노드 $v_s$에서 전류를 병렬로 빼는 전압–전류(V-C) 귀환이에요. $\lambda=0$이고 몸체 효과를 무시해요.

입력 전류원을 개방해 $M_1$ 소신호 전류를 0으로 두고 출력에서 보면 $R_D$와 분압기 $R_1+R_2$가 병렬인데, $R_1+R_2\gg R_D$를 가정하므로 감지 가지의 로딩을 생략해 $R_D$만 남아요.

$$
R_{\mathrm{out,open}}=R_D\parallel(R_1+R_2)\approx R_D
$$

$M_2$ 드레인의 출력 저항이 $\lambda=0$으로 무한대이므로 개루프 입력에서 $M_1$ 소스를 바라본 저항은 $1/g_{m1}$이에요.

$$
R_{\mathrm{in,open}}=\frac{1}{g_{m1}}
$$

$M_1$ 소스로 들어간 순방향 전류 $i_e$가 $\lambda=0$에서 그대로 드레인 부하 $R_{\mathrm{out,open}}$에 흘러 출력 전압을 올려요.

$$
A_{\mathrm{open}}=\frac{v_{out}}{i_e}=R_{\mathrm{out,open}}\approx R_D\ [\mathrm{V/A}]
$$

㉠ $M_2$ 게이트 전류가 0이므로 분압 전압은 $v_F=\frac{R_2}{R_1+R_2}v_{out}$이고, ㉡ 입력 노드 $v_s$에서 $M_2$ 드레인으로 빠져나가는 방향을 $i_F$의 양으로 잡으면 $i_F=g_{m2}v_F$예요($i_{in}=i_e+i_F$). 따라서 $KA_{\mathrm{open}}\gt0$인 부귀환이에요.

$$
K=\frac{i_F}{v_{out}}=g_{m2}\frac{R_2}{R_1+R_2}\ [\mathrm{S}]
$$

$$
KA_{\mathrm{open}}\approx g_{m2}R_D\frac{R_2}{R_1+R_2}
$$

$i_{in}=i_e+i_F=(1+KA_{\mathrm{open}})i_e$이고 V-C 귀환은 입력 병렬 반송·출력 병렬 감지이므로, 폐루프 이득과 두 임피던스 모두 $1+KA_{\mathrm{open}}$으로 나뉘어요($\lambda=0$, $R_1+R_2\gg R_D$, 몸체 효과 무시).

$$
A_{\mathrm{closed}}=\frac{v_{out}}{i_{in}}=\frac{A_{\mathrm{open}}}{1+KA_{\mathrm{open}}}\approx\frac{R_D}{1+g_{m2}R_D\dfrac{R_2}{R_1+R_2}}\ [\mathrm{V/A}]
$$

$$
R_{\mathrm{in,closed}}=\frac{R_{\mathrm{in,open}}}{1+KA_{\mathrm{open}}}\approx\frac{1/g_{m1}}{1+g_{m2}R_D\dfrac{R_2}{R_1+R_2}}
$$

$$
R_{\mathrm{out,closed}}=\frac{R_{\mathrm{out,open}}}{1+KA_{\mathrm{open}}}\approx\frac{R_D}{1+g_{m2}R_D\dfrac{R_2}{R_1+R_2}}
$$

**페이지 요약**

$R_1+R_2\gg R_D$이고 $\lambda=0$이므로 개루프 이득과 출력 저항은 모두 $R_D$로 근사돼요.

전류 반송과 전압 감지가 모두 병렬이므로 폐루프 이득·입력 저항·출력 저항을 각각 $1+g_{m2}R_D\frac{R_2}{R_1+R_2}$로 나눠요.

---

원 문제·정리노트·PDF는 보존해요.
