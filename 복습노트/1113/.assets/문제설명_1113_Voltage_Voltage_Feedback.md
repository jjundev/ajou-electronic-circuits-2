# 전자회로2 복습 1113 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 소스 폴로어를 PMOS CS 단으로 바꾼 귀환 증폭기의 정궤환 증명과 루프 이득](#p1)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 소스 폴로어를 PMOS CS 단으로 바꾼 귀환 증폭기의 정궤환 증명과 루프 이득

P12.28 · 장말문제 12.28 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1113_Voltage_Voltage_Feedback-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 참고 회로 (문제 12.27의 Fig 12.92): 같은 차동 쌍·전류 거울 부하 뒤에 NMOS 소스 폴로어 $M_5$ (드레인 $V_{DD}$, 게이트 = $M_4$ 드레인, 소스 = $V_{out}$, 전류원 부하)
- 이 증폭기는 잘 동작하지 않음
- 소자 값은 주어지지 않음 (답은 $g_m$, $r_O$의 식으로)

#### 구할 것

- (a) 귀환이 정귀환임을 관찰로 증명
- (b) $M_2$의 게이트에서 루프를 끊고 루프 이득을 구해 귀환이 정귀환임을 증명

![그림 P12.28](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1113_Voltage_Voltage_Feedback/d9240b3677090ce1-fig12-93.png)

<details><summary>원문 보기</summary>

An adventurous student replaces the NMOS source follower in Fig. 12.92 with a PMOS common-source stage (Fig. 12.93). Unfortunately, the amplifier does not operate well.

(a) Prove by inspection that the feedback is positive.

(b) Breaking the loop at the gate of $M_2$, determine the loop gain and prove that the feedback is positive.

</details>

![Fig. 12.93 폐루프 원 회로: 전류 거울 M3-M4를 부하로 갖는 NMOS 차동쌍 M1-M2의 출력 노드 X가 반전 PMOS 공통 소스 출력단 M5의 게이트를 구동하고, 출력 Vout이 반전 입력 M2의 게이트로 직접 귀환한다.](figures_문제설명_1113_Voltage_Voltage_Feedback/explain-fig-1.svg)

*(a) 폐루프 원 회로 ($V_{in}\to M_1$ 입력, $M_3$–$M_4$ 거울, 반전 PMOS CS $M_5$, $V_{out}\to M_2$ 단위 귀환)*

![M2 게이트에서 루프를 절단한 소신호 시험 회로: Vin과 VDD를 소신호 접지로 두고 M2 게이트의 주입 노드 M에 Vtest를 인가하며, 개방된 M5 드레인 관측 노드 N에서 VN을 측정한다.](figures_문제설명_1113_Voltage_Voltage_Feedback/explain-fig-2.svg)

*(b) $M_2$ 게이트 루프 절단 시험 회로 ($V_{in}=0$ 접지, $M$에 $V_{\mathrm{test}}$ 인가, 개방된 $N$에서 $V_N$ 관측)*

#### (a) 관찰(inspection)을 통한 정귀환 증명

모든 트랜지스터는 포화 영역에서 동작하며 꼬리 전류원 $I_{SS}$와 출력단 정전류원은 일정한 직류 전류를 흘린다고 두어요. 입력 $V_{in}$은 $M_1$ 게이트에, 출력 $V_{out}$은 귀환선㉢을 통해 $M_2$ 게이트에 연결돼요.

$V_{in}$을 고정한 채 잡음 등으로 $M_2$ 게이트 전압이 $\Delta V_{G2} \gt 0$만큼 올라갔다고 두어요.

$V_{G2}\uparrow$이면 $M_2$ 드레인 전류 $I_{D2}\uparrow$가 되고, 꼬리 전류 합 $I_{D1}+I_{D2}=I_{SS}$가 일정하므로 $I_{D1}\downarrow$가 돼요. 전류 거울 $M_3$–$M_4$가 $I_{D1}\downarrow$를 복사해 $|I_{D4}|\downarrow$로 줄어들고 $M_2$는 더 많이 끌어내리므로, 차동쌍 출력 노드 $X$㉠에서 전류가 빠져나가 $V_X\downarrow$로 내려가요.

PMOS 공통 소스(CS) 출력단 $M_5$㉡에서 $V_{SG5}=V_{DD}-V_X$이므로 $V_X\downarrow$는 $V_{SG5}\uparrow$와 $|I_{D5}|\uparrow$를 만들어요. 아래쪽 정전류원이 일정한 전류를 뽑아가므로 남은 여분 전류가 출력 노드를 충전해 $V_{out}\uparrow$로 올라가요.

출력 $V_{out}$이 귀환선㉢으로 $M_2$ 게이트에 직접 묶여 있으므로, 되돌아온 변화 $V_{out}\uparrow$가 처음 변동 $\Delta V_{G2}\uparrow$와 같은 방향으로 작용해 변동을 증폭해요.

신호 반전 수로 세어도 $M_2$ 게이트 $\to X$ (1회 반전)와 $X\to V_{out}$ (PMOS CS $M_5$, 1회 반전)를 합쳐 루프 안에 반전이 총 2회(짝수 번) 있어서 일주 위상이 $360^\circ$ 동상이 돼요. 입력 $V_{in}\uparrow$에서 출발해 비교하면 $V_X\uparrow$까지는 비반전 출력단(NMOS 소스 팔로워 $M_5$)을 쓴 경우와 같지만, 여기서는 반전 PMOS CS $M_5$㉡ 때문에 $V_{out}\downarrow$가 되므로 $M_2$ 게이트㉢로 돌아온 $V_{out}\downarrow$가 차동 입력 $V_{in}-V_{G2}$를 줄이지 않고 오히려 더 벌려 변화를 부추겨요.

$M_2$ 게이트의 증가분($\Delta V_{G2}\gt 0$)이 노드 $X$㉠와 반전 PMOS 공통 소스단 $M_5$㉡를 거쳐 두 번 반전된 뒤 귀환선㉢을 통해 같은 부호($\Delta V_{out}\gt 0$)로 되돌아와 초기 변동을 강화하므로, 이 회로는 **정귀환(positive feedback)**이에요.

#### (b) $M_2$ 게이트 루프 절단과 소신호 루프 이득

회로 해석에 필요한 소신호 가정을 먼저 고정해요. 모든 트랜지스터는 포화 영역에 있고 채널 길이 변조가 존재한다고 두며($\lambda \gt 0$, $r_{ON},r_{OP}\lt\infty$, 참고로 $\lambda=0$이면 루프 이득이 $\infty$로 발산), 대칭 차동쌍 $M_1, M_2$에 $g_{m1}=g_{m2}=g_{mN}$·$r_{O1}=r_{O2}=r_{ON}$을, 대칭 전류 거울 $M_3, M_4$에 $g_{m3}=g_{m4}=g_{mP}$·$r_{O3}=r_{O4}=r_{OP}$를 둬요. 꼬리 전류원 $I_{SS}$와 출력단 정전류원은 이상적이므로 소신호 개방이고, $g_{mP}r_{OP}\gg 1$ 기본 근사를 적용하되 먼저 정확한 비근사 식부터 유도해요.

입력 $V_{in}=0$ 소신호 접지로 두고 $M_2$ 게이트에서 루프를 절단해요㉣. 저주파에서 MOS 게이트 전류는 $0$($R_{in,M2}=\infty$)이므로 레플리카 부하(replica loading) 없이 절단해도 출력단 부하 조건이 변하지 않아요. 주입 노드 $M$($M_2$ 게이트)에 시험 전압 $V_{\mathrm{test}}$를 인가하고 개방된 관측 노드 $N$($M_5$ 드레인)의 전압 $V_N$을 구해요.

그림 (b)의 화살표 방향대로 $M_1, M_2$ 드레인으로 흘러 들어가는 소신호 전류 $i_{d1}, i_{d2}$를 적어요($v_{G1}=0$, $v_{G2}=V_{\mathrm{test}}$).

$$
i_{d1}=-g_{mN}v_P+\frac{v_{n1}-v_P}{r_{ON}}
$$

$$
i_{d2}=g_{mN}(V_{\mathrm{test}}-v_P)+\frac{v_X-v_P}{r_{ON}}
$$

이상적 꼬리 전류원 $I_{SS}$는 소신호 개방이므로 꼬리 노드 $P$의 KCL을 세우고, 위 두 식의 차에서 $v_P$를 소거해요.

$$
i_{d1}+i_{d2}=0
$$

$$
i_{d1}-i_{d2}=-g_{mN}V_{\mathrm{test}}+\frac{v_{n1}-v_X}{r_{ON}}
$$

전류 거울 PMOS $M_3, M_4$의 소스는 $V_{DD}=0$ 소신호 접지이고 게이트가 공통으로 노드 $n_1$에 묶여 있으므로 제어 전압은 같고, 각 트랜지스터의 소스에서 드레인으로 흐르는 가지 전류 $i_{sd3}, i_{sd4}$는 다음과 같아요.

$$
v_{sg3}=v_{sg4}=0-v_{n1}=-v_{n1}
$$

$$
i_{sd3}=g_{mP}v_{sg3}-\frac{v_{n1}}{r_{OP}}=-\left(g_{mP}+\frac{1}{r_{OP}}\right)v_{n1}
$$

$$
i_{sd4}=g_{mP}v_{sg4}-\frac{v_X}{r_{OP}}=-g_{mP}v_{n1}-\frac{v_X}{r_{OP}}
$$

거울 노드 $n_1$의 KCL ($i_{d1}-i_{sd3}=0$)과 차동쌍 출력 노드 $X$㉠의 KCL ($i_{d2}-i_{sd4}=0$)을 각각 적어요.

$$
i_{d1}+\left(g_{mP}+\frac{1}{r_{OP}}\right)v_{n1}=0
$$

$$
i_{d2}+g_{mP}v_{n1}+\frac{v_X}{r_{OP}}=0
$$

$n_1$과 $X$의 두 KCL 식을 더하면 $i_{d1}+i_{d2}=0$이 소거돼 $v_{n1}$을 $v_X$로 풀 수 있어요.

$$
\left(2g_{mP}+\frac{1}{r_{OP}}\right)v_{n1}+\frac{v_X}{r_{OP}}=0
$$

$$
v_{n1}=-\frac{v_X}{2g_{mP}r_{OP}+1}
$$

$i_{d1}=-i_{d2}$이므로 $i_{d1}-i_{d2}=-2i_{d2}$이고, 여기에 $X$ 노드 KCL의 $i_{d2}=-g_{mP}v_{n1}-v_X/r_{OP}$를 대입해요.

$$
\begin{aligned} 2g_{mP}v_{n1}+\frac{2v_X}{r_{OP}} &= -g_{mN}V_{\mathrm{test}} \\ &\quad +\frac{v_{n1}-v_X}{r_{ON}} \end{aligned}
$$

위 식에 $v_{n1}=-\dfrac{v_X}{2g_{mP}r_{OP}+1}$을 넣고 $v_X$ 항을 왼쪽으로 모아요.

$$
\begin{aligned} \Bigl(&-\frac{2g_{mP}}{2g_{mP}r_{OP}+1}+\frac{2}{r_{OP}} \\ &+\frac{1}{(2g_{mP}r_{OP}+1)r_{ON}}+\frac{1}{r_{ON}}\Bigr)v_X \\ &= -g_{mN}V_{\mathrm{test}} \end{aligned}
$$

앞의 두 항과 뒤의 두 항을 각각 통분해요.

$$
\begin{aligned} \Bigl[&\frac{2(g_{mP}r_{OP}+1)}{r_{OP}(2g_{mP}r_{OP}+1)} \\ &+\frac{2(g_{mP}r_{OP}+1)}{r_{ON}(2g_{mP}r_{OP}+1)}\Bigr]v_X \\ &= -g_{mN}V_{\mathrm{test}} \end{aligned}
$$

$\dfrac{1}{r_{OP}}+\dfrac{1}{r_{ON}}=\dfrac{1}{{(r_{ON}\parallel r_{OP})}}$로 묶어요.

$$
\frac{2(g_{mP}r_{OP}+1)}{2g_{mP}r_{OP}+1}\cdot\frac{v_X}{{(r_{ON}\parallel r_{OP})}}=-g_{mN}V_{\mathrm{test}}
$$

양변을 나눠 1단($M\to X$) 정확한 전압비를 얻어요.

$$
\begin{aligned} \frac{v_X}{V_{\mathrm{test}}} &= -g_{mN}{(r_{ON}\parallel r_{OP})} \\ &\quad\times \frac{2g_{mP}r_{OP}+1}{2(g_{mP}r_{OP}+1)}\lt 0 \end{aligned}
$$

이제 기본 근사 $g_{mP}r_{OP}\gg 1$을 적용하면 $\dfrac{2g_{mP}r_{OP}+1}{2(g_{mP}r_{OP}+1)}\approx 1$이 돼요.

$$
\frac{v_X}{V_{\mathrm{test}}}\approx -g_{mN}{(r_{ON}\parallel r_{OP})}\lt 0
$$

출력단 PMOS 공통 소스 $M_5$㉡의 소스는 $V_{DD}=0$ 소신호 접지이므로 제어 전압은 $v_{sg5}=-v_X$이고, 출력 정전류원과 개방 단자 $N$으로는 전류가 흐르지 않으므로 $M_5$ 가지 전류와 노드 $N$의 KCL을 세워요.

$$
i_{sd5}=g_{m5}v_{sg5}-\frac{V_N}{r_{O5}}=-g_{m5}v_X-\frac{V_N}{r_{O5}}=0
$$

$$
g_{m5}v_X+\frac{V_N}{r_{O5}}=0
$$

2단($X\to N$) 전압비를 구하면 음의 부호를 가져요.

$$
\frac{V_N}{v_X}=-g_{m5}r_{O5}\lt 0
$$

음귀환 기준 루프 이득 $LG=-V_N/V_{\mathrm{test}}$를 $M$에서 $N$까지 부호 있는 두 노드 전압비의 곱으로 먼저 쓰고, 정의의 마이너스를 곱 앞에 한 번 붙여요.

$$
LG=-\frac{V_N}{V_{\mathrm{test}}}=-\left(\frac{v_X}{V_{\mathrm{test}}}\right)\left(\frac{V_N}{v_X}\right)
$$

앞에서 구한 두 음의 전압비를 대입해요.

$$
\begin{aligned} LG &= -\Bigl(-g_{mN}{(r_{ON}\parallel r_{OP})}\Bigr) \\ &\quad\times \frac{2g_{mP}r_{OP}+1}{2(g_{mP}r_{OP}+1)} \\ &\quad\times (-g_{m5}r_{O5}) \end{aligned}
$$

부호를 정리하면 전체 루프 이득의 정확한 비근사 식이 음수가 돼요.

$$
\begin{aligned} LG &= -g_{mN}{(r_{ON}\parallel r_{OP})}\,g_{m5}r_{O5} \\ &\quad\times \frac{2g_{mP}r_{OP}+1}{2(g_{mP}r_{OP}+1)}\lt 0 \end{aligned}
$$

$g_{mP}r_{OP}\gg 1$ 기본 근사를 적용하면 다음 식이 돼요.

$$
LG\approx -g_{mN}{(r_{ON}\parallel r_{OP})}\,g_{m5}r_{O5}\lt 0
$$

마이너스를 뺀 일주 전압 전달비 자체는 두 음수 비의 곱이므로 양수예요.

$$
\begin{aligned} \frac{V_N}{V_{\mathrm{test}}} &= \left(\frac{v_X}{V_{\mathrm{test}}}\right)\left(\frac{V_N}{v_X}\right) \\ &\approx +g_{mN}{(r_{ON}\parallel r_{OP})}\,g_{m5}r_{O5}\gt 0 \end{aligned}
$$

따라서 $LG \lt 0$($V_N/V_{\mathrm{test}} \gt 0$)이므로 루프 전달함수 분모 $1+LG=1-V_N/V_{\mathrm{test}}$의 귀환 신호가 $V_{\mathrm{test}}$와 동상으로 더해져 정귀환이 증명돼요.

$M_2$ 게이트에서 루프를 끊은 소신호 루프 이득은 $g_{mP}r_{OP}\gg 1$ 근사 아래 $LG=-\frac{V_N}{V_{\mathrm{test}}}$ $\approx -g_{mN}{(r_{ON}\parallel r_{OP})}\,g_{m5}r_{O5}\lt 0$ (비근사 식은 $-g_{mN}{(r_{ON}\parallel r_{OP})}\,g_{m5}r_{O5}$ $\times\frac{2g_{mP}r_{OP}+1}{2(g_{mP}r_{OP}+1)}\lt 0$, 일주 전달비 $\frac{V_N}{V_{\mathrm{test}}}\gt 0$)이므로, **루프 이득이 음수(귀환 전압이 동상)인 정귀환**임을 증명해요.

**페이지 요약**

Fig. 12.93은 반전 PMOS 공통 소스 출력단 $M_5$ 때문에 루프 반전이 두 번 일어나 정귀환이 되는 회로예요.

*핵심 식*

- 1단 전압비 ($M\to X$, 근사 전)

  $$
  \begin{aligned} \frac{v_X}{V_{\mathrm{test}}} &= -g_{mN}{(r_{ON}\parallel r_{OP})} \\ &\quad\times \frac{2g_{mP}r_{OP}+1}{2(g_{mP}r_{OP}+1)} \end{aligned}
  $$
- 1단 전압비 ($g_{mP}r_{OP}\gg 1$)

  $$
  \frac{v_X}{V_{\mathrm{test}}}\approx -g_{mN}{(r_{ON}\parallel r_{OP})}
  $$
- 2단 전압비 ($X\to N$)

  $$
  \frac{V_N}{v_X}=-g_{m5}r_{O5}
  $$
- 루프 이득 ($M_2$ 절단, $g_{mP}r_{OP}\gg 1$)

  $$
  \begin{aligned} LG &= -\frac{V_N}{V_{\mathrm{test}}} \\ &\approx -g_{mN}{(r_{ON}\parallel r_{OP})} \\ &\quad\times g_{m5}r_{O5}\lt 0 \end{aligned}
  $$

$M_2$ 게이트가 올라가면 노드 $X$가 내려가고 PMOS $M_5$가 출력을 다시 올려 동상 귀환을 만들어요.

$M_2$ 게이트는 저주파 전류가 $0$이므로 레플리카 부하 없이 절단할 수 있어요.

두 반전 단의 곱으로 $V_N/V_{\mathrm{test}}\gt 0$이 되어 루프 이득 $LG=-V_N/V_{\mathrm{test}}\lt 0$인 정귀환이 성립해요.

---

원 문제·정리노트·PDF는 보존해요.
