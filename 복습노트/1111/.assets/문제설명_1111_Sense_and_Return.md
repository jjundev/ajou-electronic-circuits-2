# 전자회로2 복습 1111 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 개루프 이득 20% 변화에 폐루프 변화 1% 미만 최소 루프 이득](#p1)
  - [P2. 공통 소스 단 공정 편차에서 폐루프 ±5%를 보장하는 루프 이득](#p2)
  - [P3. 공통 소스 단에서 폐루프 −3 dB 대역폭 B를 얻는 귀환율 K](#p3)
  - [P4. NMOS 캐스코드의 R_in·R_out과 전달 컨덕턴스 모델](#p4)
  - [P5. 전류 이득이 1인 공통 게이트 전류 증폭기의 극점 이동 이점](#p5)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 개루프 이득 20% 변화에 폐루프 변화 1% 미만 최소 루프 이득

P12.07 · 장말문제 12.7 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1111_Sense_and_Return-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 개루프 이득 $A_1$이 20% 변함
- 식 (12.2): $\dfrac{Y}{X} = \dfrac{A_1}{1 + KA_1}$, 루프 이득은 $KA_1$
- $K$는 변하지 않는다고 봄

#### 구할 것

- 폐루프 이득의 변화가 1% 미만이 되도록 하는 최소 루프 이득

![그림 P12.07](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1111_Sense_and_Return/108489bed7a9ce94-fig12-01.png)

<details><summary>원문 보기</summary>

Suppose the open-loop gain $A_1$ in Fig. 12.1 changes by 20%. Determine the minimum loop gain necessary to ensure the closed-loop gain changes by less than 1%.

</details>

#### 공칭 루프 이득의 하한

귀환율 $K$가 일정할 때 공칭 폐루프 이득을 $A_{\mathrm{closed}}=Y/X=A_1/(1+KA_1)$, 공칭 루프 이득을 $T=KA_1$, 개루프 상대 변화율을 $\delta=(A_1^*-A_1)/A_1$로 둬요. 변한 뒤 개루프 이득 $A_1^*=(1+\delta)A_1$을 대입해 변화 전후의 폐루프 이득비와 상대 변화율을 구해요.

$$
\frac{A_{\mathrm{closed}}^*}{A_{\mathrm{closed}}}=\frac{(1+\delta)A_1}{1+(1+\delta)KA_1}\cdot\frac{1+KA_1}{A_1}=\frac{(1+\delta)(1+T)}{1+(1+\delta)T}
$$

$$
\frac{A_{\mathrm{closed}}^*-A_{\mathrm{closed}}}{A_{\mathrm{closed}}}=\frac{(1+\delta)(1+T)-[1+(1+\delta)T]}{1+(1+\delta)T}=\frac{\delta}{1+(1+\delta)T}
$$

개루프 이득이 $20\,\%$ 변할 수 있으므로 $\delta=\pm0.2$이고, 두 경우 모두 분자의 크기 $\lvert\delta\rvert=0.2$는 같아요. 음귀환($T>0$)에서는 $A_1$이 감소하는 $\delta=-0.2$일 때 변한 뒤 루프 이득이 $0.8T$로 더 작아 분모가 최소가 되므로 폐루프 이득의 변화가 더 커요.

$$
\frac{0.2}{1+0.8T}\lt 0.01\implies T>\frac{95}{4}=23.75
$$

증가 방향($\delta=+0.2$) 조건은 더 약하므로 감소 조건을 만족하면 함께 성립해요. (미소 변화 근사 $\frac{\lvert\delta\rvert}{1+T}\lt 0.01$은 $T>19$를 주지만, $20\,\%$처럼 큰 변동에는 변한 뒤 루프 이득 $(1+\delta)T$를 반영해야 양방향 모두 $1\,\%$ 미만을 보장해요.)

$$
\frac{0.2}{1+1.2T}\lt 0.01\implies T>\frac{95}{6}\approx15.83
$$

음귀환($T=KA_1>0$)과 일정한 귀환율 $K$ 조건에서 경계 $T=23.75$일 때 변화율이 정확히 $1\,\%$이므로, $1\,\%$ 미만을 보장하려면 최소 공칭 루프 이득이 경계보다 커야 해요.

$$
T=KA_1>23.75
$$

[정리노트: 루프 이득이 크면 이득은 1/K가 돼요](../%EC%A0%95%EB%A6%AC%EB%85%B8%ED%8A%B8_1111_Sense_and_Return.html#s1-desensitization)에서 이득 둔감화와 [1/K 대비 오차 기준](../%EC%A0%95%EB%A6%AC%EB%85%B8%ED%8A%B8_1111_Sense_and_Return.html#s1-large-loop-gain)의 차이를 함께 볼 수 있어요.

**페이지 요약**

폐루프 변화율의 분모에는 공칭이 아니라 변한 뒤 루프 이득 $(1+\delta)T$가 들어가요.

개루프 이득의 증가와 감소 크기가 같을 때는 이득이 줄어드는 $\delta=-0.2$가 최소 루프 이득 하한을 결정해요.

음귀환에서 $T=KA_1>23.75$여야 개루프 $\pm20\,\%$ 변동에도 폐루프 변동이 $1\,\%$ 미만이에요.

---

<a id="p2"></a>

### P2. 공통 소스 단 공정 편차에서 폐루프 ±5%를 보장하는 루프 이득

P12.08 · 장말문제 12.8 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1111_Sense_and_Return-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\mu_n C_{ox}$는 $\pm 10\%$, $\lambda$는 $\pm 20\%$까지 변할 수 있음
- 식 (12.2): $\dfrac{Y}{X} = \dfrac{A_1}{1 + KA_1}$, 루프 이득은 $KA_1$
- 전류원은 이상적 전류원이고 바이어스 전류는 변하지 않는다고 봄

#### 구할 것

- 폐루프 이득의 변동을 $\pm 5\%$ 미만으로 보장하는 최소 루프 이득

![그림 P12.08](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1111_Sense_and_Return/007941a57f940883-fig12-81.png)

<details><summary>원문 보기</summary>

Consider the feedback system shown in Fig. 12.81, where the common-source stage serves as the feedforward network. Assume $\mu_n C_{ox}$ may vary by $\pm 10\%$ and $\lambda$ by $\pm 20\%$. What is the minimum loop gain necessary to guarantee that the closed-loop gain varies by less than $\pm 5\%$?

</details>

![공통 소스 단의 저주파 소신호 모델. 왼쪽 게이트 입력 v g가 열린 판에 연결되고, 가운데에 아래쪽을 향한 제어 전류원 g m v g가 있으며, 그 오른쪽에 유한 출력저항 r O가 드레인과 교류 접지 사이에 병렬로 놓여 맨 오른쪽 출력 단자 v out으로 이어져요.](figures_문제설명_1111_Sense_and_Return/p2-fig-p2-cs-model.svg)

*이상적 바이어스 전류원을 AC 개방한 공통 소스 순방향 단의 저주파 소신호 회로예요.*

#### 두 공정 변동이 겹치는 최악 조건

㉠ 이상적 바이어스 전류원을 AC 개방하면 드레인이 보는 부하는 $r_O=1/(\lambda I_D)$뿐이며, 고정된 $I_D$와 $W/L$에서 $g_m$과 $r_O$의 공정 의존성이 정해져요. 공통 소스 단은 반전($A_1\lt 0$)이므로 그림 12.81의 감산기($v_g=v_{in}-Kv_{out}$)에서 음귀환이 되려면 공칭 루프 이득 $T=KA_1>0$($K\lt 0$)이어야 해요.

$$
A_1=-g_mr_O
$$

$$
g_m=\sqrt{2\mu_nC_{ox}\frac{W}{L}I_D}
$$

$$
r_O=\frac{1}{\lambda I_D}
$$

$$
\lvert A_1\rvert\propto\frac{\sqrt{\mu_nC_{ox}}}{\lambda}
$$

공정 편차 후 개루프 이득의 비 $q=A_1^*/A_1=\lvert A_1^*\rvert/\lvert A_1\rvert$는 $\mu_nC_{ox}$가 $-10\,\%$로 가장 작고 $\lambda$가 $+20\,\%$로 가장 클 때 최소가 되며, 반대 조합에서 최대가 돼요.

$$
q_{\min}=\frac{\sqrt{0.9}}{1.2}\approx0.79
$$

$$
q_{\max}=\frac{\sqrt{1.1}}{0.8}\approx1.31
$$

귀환율 $K$를 고정하면 폐루프 이득 $A_{\mathrm{closed}}=A_1/(1+KA_1)$의 상대 변화율은 $(q-1)/(1+qT)$예요. $T>0$에서 이 값은 $q$에 대해 단조 증가하므로 반올림 전의 $q_{\min}$과 $q_{\max}$를 그대로 써서 양 끝에서 각각 $\pm5\,\%$ 조건을 검사해요.

$$
\frac{1-q_{\min}}{1+q_{\min}T}\lt 0.05\implies T>\frac{19}{q_{\min}}-20=\frac{22.8}{\sqrt{0.9}}-20\approx4.03
$$

$$
\frac{q_{\max}-1}{1+q_{\max}T}\lt 0.05\implies T>20-\frac{21}{q_{\max}}=20-\frac{16.8}{\sqrt{1.1}}\approx3.98
$$

증가 폭($+31.10\,\%$)이 감소 폭($-20.94\,\%$)보다 크지만, 감소 쪽은 분모의 변한 뒤 루프 이득 $q_{\min}T$가 더 작아 더 큰 공칭 루프 이득을 요구해요. 이상적 전류원이 $I_D$를 고정하고 감산기에서 음귀환($T=KA_1>0$, $K\lt 0$)을 만족하는 조건 아래, 엄밀한 경계는 근호 식이고 소수는 둘째 자리 반올림값이에요.

$$
T=KA_1>\frac{22.8}{\sqrt{0.9}}-20\approx4.03
$$

[정리노트: 증폭기 이득은 흔들리고 저항의 비는 정확해요](../%EC%A0%95%EB%A6%AC%EB%85%B8%ED%8A%B8_1111_Sense_and_Return.html#s1-precise-k)에서 공정 편차와 이득 둔감화의 관계를 볼 수 있어요.

**페이지 요약**

이상적 전류원 부하에서 $I_D$가 고정되므로 개루프 이득 크기는 $\sqrt{\mu_nC_{ox}}/\lambda$에 비례해요.

두 파라미터가 겹치는 최악 배율 $q_{\min}=\sqrt{0.9}/1.2$와 $q_{\max}=\sqrt{1.1}/0.8$ 양 끝에서 폐루프 $\pm5\,\%$ 조건을 비교해야 해요.

변동률 분모에 변한 뒤 루프 이득이 들어가 이득 감소 쪽이 하한을 결정하며, 최소 공칭 루프 이득은 $T=KA_1>4.03$이에요.

---

<a id="p3"></a>

### P3. 공통 소스 단에서 폐루프 −3 dB 대역폭 B를 얻는 귀환율 K

P12.10 · 장말문제 12.10 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1111_Sense_and_Return-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 폐루프 $-3$ dB 대역폭이 $B$가 되어야 함
- $C_L$ 외의 다른 커패시턴스는 무시
- $\lambda > 0$
- 전류원은 이상적 전류원으로 봄
- 답은 $B$, $C_L$, $g_m$, $r_O$ 등 기호로 나타냄

#### 구할 것

- 필요한 $K$ 값

![그림 P12.10](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1111_Sense_and_Return/50d780e64753c614-fig12-82.png)

<details><summary>원문 보기</summary>

The circuit of Fig. 12.82 must achieve a closed-loop $-3$ dB bandwidth of $B$. Determine the required value of $K$. Neglect other capacitances and assume $\lambda > 0$.

</details>

![공통 소스 단의 고주파 소신호 모델. 왼쪽 게이트 입력 v g가 열린 판에 연결되고, 가운데에 아래쪽을 향한 제어 전류원 g m v g가 있으며, 그 오른쪽에 출력저항 r O와 부하 커패시턴스 C L이 드레인과 교류 접지 사이에 병렬로 놓여 맨 오른쪽 출력 단자 v out으로 이어져요.](figures_문제설명_1111_Sense_and_Return/p3-fig-p3-cs-cl.svg)

*이상적 바이어스 전류원을 AC 개방한 드레인 출력에서 $r_O$와 부하 커패시턴스 $C_L$이 병렬로 걸린 회로예요.*

#### 목표 대역폭에서 귀환율 역산

㉠ 이상적 바이어스 전류원을 AC 개방하면 드레인 노드 $v_{out}$에서 교류 접지까지 $r_O$와 $C_L$이 병렬로 걸려요. 게이트 전압 $v_g$가 오르면 드레인으로 끌어가는 전류 $g_mv_g$가 늘어 $v_{out}$이 내려가므로 개루프 전달함수는 음의 부호를 가져요.

$$
A_1(s)=-g_m\left(r_O\parallel\frac{1}{sC_L}\right)=\frac{-g_mr_O}{1+sr_OC_L}
$$

그림 12.82의 감산기가 $v_g=v_{in}-Kv_{out}$으로 빼므로 폐루프 전달함수는 $A_1(s)/[1+KA_1(s)]$예요. 저주파 개루프 이득 $A_1(0)=-g_mr_O$가 음수이므로 음귀환이 되어 대역폭을 넓히려면 루프 이득 $KA_1(0)=-Kg_mr_O>0$, 즉 $K\lt 0$이어야 해요.

$$
A_{\mathrm{closed}}(s)=\frac{V_{out}}{V_{in}}(s)=\frac{-g_mr_O}{1-Kg_mr_O+sr_OC_L}=\frac{\dfrac{-g_mr_O}{1-Kg_mr_O}}{1+s\dfrac{r_OC_L}{1-Kg_mr_O}}
$$

$$
\omega_{-3\mathrm{dB}}=B=\frac{1-Kg_mr_O}{r_OC_L}
$$

목표 $-3\ \mathrm{dB}$ 대역폭 $B$는 각주파수($\mathrm{rad/s}$)예요. $\lambda>0$, 이상적 바이어스 전류원, $C_L$ 외 기생 커패시턴스 무시 조건에서 대역폭을 개루프 극점 $\frac{1}{r_OC_L}$보다 넓히는 경우($B>\frac{1}{r_OC_L}$) $K$는 음수예요. (만약 $B$를 헤르츠 단위 주파수 $f_{-3\mathrm{dB}}$로 보면 $B$ 자리에 $2\pi B$를 넣어 $K=\frac{1-2\pi Br_OC_L}{g_mr_O}$가 돼요.)

$$
K=\frac{1-Br_OC_L}{g_mr_O}=-\frac{Br_OC_L-1}{g_mr_O}\ [\mathrm{V/V}]
$$

[정리노트: 극점이 (1+루프 이득)배 높아져요](../%EC%A0%95%EB%A6%AC%EB%85%B8%ED%8A%B8_1111_Sense_and_Return.html#s2-pole-shift)에서 단일 극점의 대역폭 확장 식을 다시 확인할 수 있어요.

**페이지 요약**

출력 노드에서 $r_O$와 $C_L$이 병렬을 이뤄 개루프 극점 $\omega_0=1/(r_OC_L)$을 정해요.

공통 소스 단이 반전($A_1(0)=-g_mr_O$)이고 감산기가 귀환 신호를 빼므로 음귀환으로 대역폭을 넓히려면 $K\lt 0$이어야 해요.

각주파수 목표 대역폭 $B$에 필요한 귀환율은 $K=(1-Br_OC_L)/(g_mr_O)$예요.

---

<a id="p4"></a>

### P4. NMOS 캐스코드의 R_in·R_out과 전달 컨덕턴스 모델

P12.16 · 장말문제 12.16 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1111_Sense_and_Return-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\lambda > 0$
- 증폭기 모델: 본문 Fig 12.18처럼 입력 저항 $R_{in}$, 출력 저항 $R_{out}$, 종속 전원 이득($A_0$, $R_0$, $G_m$, $A_I$ 중 해당하는 것)으로 나타낸 모델

#### 구할 것

- Fig 12.84 회로의 증폭기 모델

![그림 P12.16](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1111_Sense_and_Return/e218fdfac8763885-fig12-84.png)

<details><summary>원문 보기</summary>

Determine the amplifier model for the circuit depicted in Fig. 12.84. Assume $\lambda > 0$.

</details>

![NMOS 캐스코드의 Gm 측정 소신호 회로. 왼쪽에 아래쪽을 향한 제어 전류원 gm1 vin, 그 오른쪽에 rO1이 노드 X와 접지 사이에 병렬로 있어요. X에서 오른쪽으로 M2를 대신한 저항 1/gm2 병렬 rO2를 지나 맨 오른쪽 출력 노드로 가고, 출력 노드는 단락선으로 접지에 이어져 vout은 0이에요. 출력 단락점 왼쪽 도선에 왼쪽을 향한 iout 화살표가 있어요.](figures_문제설명_1111_Sense_and_Return/p4-fig-p4-gm.svg)

*$V_b$를 교류 접지하고 출력을 단락($v_{out}=0$)한 상태에서 위 소자 $M_2$의 소스 저항을 묶은 소신호 회로예요.*

#### 캐스코드의 전달 컨덕턴스 모델

입력 $v_{in}$이 $M_1$의 게이트로 들어가고 출력은 $M_2$의 드레인 유입 전류 $i_{out}$이므로, 그림 12.18(e)에 해당하는 전달 컨덕턴스 증폭기(transconductance amplifier)예요. 저주파에서는 게이트가 개방되어 입력 저항이 무한대예요.

$$
R_{in}=\infty
$$

㉠ 출력을 단락($v_{out}=0$)하고 $V_b$를 교류 접지로 두면, 내부 노드 $X$에서 $M_2$의 소스를 올려다본 저항 $R_{up}$과 $r_{O1}$이 병렬로 놓여요. $M_1$의 제어 전류 $g_{m1}v_{in}$ 중 $R_{up}$ 쪽으로 나뉘어 들어가는 몫이 그대로 드레인 유입 단락 전류 $i_{out,sc}$가 되며, $g_{m2}r_{O1}\gg1$이면 $R_{up}\ll r_{O1}$이라 거의 전부 전달돼요.

$$
R_{up}=\frac{1}{g_{m2}}\parallel r_{O2}
$$

$$
G_m=\frac{i_{out,sc}}{v_{in}}=g_{m1}\frac{r_{O1}}{r_{O1}+R_{up}}\approx g_{m1}
$$

그림 12.84의 원 회로에서 게이트 입력을 영으로 두고($v_{in}=0$) $V_b$를 교류 접지한 뒤 $M_2$ 드레인을 개방해 들여다보면, $M_1$의 제어 전류가 $g_{m1}v_{in}=0$이 되어 $M_2$의 소스 아래에 축퇴 저항 $R_s^*=r_{O1}$이 남아요. $g_{m2}r_{O1}\gg1$, $g_{m2}r_{O2}\gg1$ 조건에서 캐스코드 출력저항 주항에는 위 소자의 $g_{m2}r_{O2}$가 곱해져요.

$$
R_s^*=r_{O1}
$$

$$
R_{out}\approx g_{m2}r_{O2}r_{O1}
$$

몸체효과를 무시하고 $g_{m2}r_{O1}\gg1$, $g_{m2}r_{O2}\gg1$을 만족하는 저주파 소신호 모델이에요. (몸체효과를 고려하면 $R_{up}$과 $R_{out}$의 $g_{m2}$ 자리에 $g_{m2}+g_{mb2}$가 들어가요.)

$$
R_{in}=\infty
$$

$$
G_m\approx g_{m1}
$$

$$
R_{out}\approx g_{m2}r_{O2}r_{O1}
$$

![NMOS 캐스코드의 전달 컨덕턴스 증폭기 모델. 왼쪽 입력 단자 v in에서 R in이 접지로 내려가고 값은 무한대예요. 오른쪽에는 아래쪽을 향한 종속 전류원 G m v in이 왼쪽에, 출력 저항 R out이 그 오른쪽에 출력 노드와 접지 사이에 병렬로 있어요. 맨 오른쪽이 출력 단자이고, 그 왼쪽 도선에 왼쪽을 향한 i out 화살표가 있어요.](figures_문제설명_1111_Sense_and_Return/p4-svg2-fig-p4-norton.svg)

*캐스코드의 전달 컨덕턴스 증폭기(노턴) 모델. 출력 전류 $i_{out}$은 드레인으로 들어가는 방향이에요.*

[정리노트: 네 형태를 트랜지스터로 만들면](../%EC%A0%95%EB%A6%AC%EB%85%B8%ED%8A%B8_1111_Sense_and_Return.html#s4-examples)에서 네 가지 증폭기 모델의 입출력 포트 구성을 볼 수 있어요.

**페이지 요약**

NMOS 캐스코드는 게이트 전압 입력과 드레인 전류 출력을 갖는 전달 컨덕턴스 증폭기($R_{in}=\infty$)예요.

단락 출력에서는 $M_2$ 소스 저항 $R_{up}\ll r_{O1}$ 덕분에 $G_m\approx g_{m1}$이 거의 전부 전달돼요.

입력을 영으로 두면 $M_2$가 $r_{O1}$을 축퇴로 키워 출력저항이 $R_{out}\approx g_{m2}r_{O2}r_{O1}$이 돼요.

---

<a id="p5"></a>

### P5. 전류 이득이 1인 공통 게이트 전류 증폭기의 극점 이동 이점

E12.09 · 예제 12.9 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1111_Sense_and_Return-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 이 토폴로지의 전류 이득 $A_I = 1$ (입력 전류가 그대로 출력으로 흐름)
- 그림에 인쇄된 입출력 임피던스: $R_{in} = 1/g_{m1}$, $R_{out} = \infty$
- 소자 값은 주어지지 않음 (답은 정성적 설명)

#### 구할 것

- 전류 이득이 1인데도 이 회로(전선 한 조각 대신 CG 단)를 쓰는 장점

![그림 E12.09](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1111_Sense_and_Return/19705a27b8a852ec-fig12-19-d.png)

<details><summary>원문 보기</summary>

전류 이득이 1인 그림 12.19(d)의 토폴로지는 한 조각의 전선보다 조금도 좋아 보이지 않는다. 이 회로의 장점은 무엇인가?

</details>

![두 회로를 나란히 그린 그림. 왼쪽 (a)는 위쪽을 향한 전류원 i in, 커패시터 C p, 저항 R D가 같은 위쪽 도선에 왼쪽부터 매달려 각각 접지로 가고, 오른쪽 끝이 출력 v out이에요. 오른쪽 (b)는 i in과 C p가 공통 게이트 트랜지스터 M1의 소스 노드 v s에 연결되고, M1의 게이트는 교류 접지 V b(0)에, 드레인은 V DD(0)로 이어진 R D와 오른쪽 출력 단자 v out에 연결돼요. 소스 쪽을 들여다보는 화살표에 입력저항 1/g m1이 표시돼 있어요.](figures_문제설명_1111_Sense_and_Return/p5-fig-p5-cg-buffer.svg)

*(a) 부하 저항 $R_D$에 전류원을 직접 연결한 회로와 (b) 바이어스 $V_{DD}$·$V_b$를 AC 접지(0)하고 바이어스 전류원을 개방한 공통 게이트 버퍼 회로예요.*

#### 입력 기생 커패시턴스가 보는 저항과 극점 이동

㉠ 큰 기생 커패시턴스 $C_p$를 가진 입력 전류원 $i_{in}$을 부하 저항 $R_D$에 직접 연결하면 $C_p$와 $R_D$가 같은 출력 노드 $v_{out}$에 병렬로 걸려요. 고주파에서는 $i_{in}$이 $R_D$로 전달되지 못하고 $C_p$를 통해 빠지므로 대역폭이 $R_D$에 의해 낮게 제한돼요.

$$
\omega_{p,a}=\frac{1}{R_DC_p}
$$

㉡ 그림 12.19(d)처럼 공통 게이트 단 $M_1$을 사이에 두면, 저주파에서는 $A_I=1$이라 입력 전류가 그대로 $R_D$로 넘어가면서도 $C_p$가 걸린 소스 노드 $v_s$가 출력 $v_{out}$과 분리돼요. $\lambda=0$($R_{out}=\infty$)이고 몸체효과와 $M_1$ 내부 기생 커패시턴스를 무시하면 $C_p$가 보는 입력 저항이 $R_{in}=1/g_{m1}$로 작아져 입력 극점이 높아져요.

$$
\omega_{p,b}=\frac{g_{m1}}{C_p}
$$

공통 게이트 단은 $A_I=1$인 전선 한 조각과 달리 **낮은 입력 임피던스($R_{in}=1/g_{m1}$)와 높은 출력 임피던스($R_{out}=\infty$)로 입출력 노드를 분리하는 전류 버퍼(current buffer)**예요. $1/g_{m1}\ll R_D$($g_{m1}R_D\gg1$)이면 입력 극점이 $g_{m1}R_D$배 높은 주파수로 옮겨져 큰 $C_p$를 가진 전류원도 고주파에서 전류 손실 없이 부하를 구동할 수 있으며, 동작 범위 안에서 입출력 직류 전압도 독립적으로 잡을 수 있어요.

$$
\frac{\omega_{p,b}}{\omega_{p,a}}=g_{m1}R_D
$$

[정리노트: 네 형태를 트랜지스터로 만들면](../%EC%A0%95%EB%A6%AC%EB%85%B8%ED%8A%B8_1111_Sense_and_Return.html#s4-examples)에서 공통 게이트 단의 낮은 입력 임피던스($1/g_{m1}$)와 높은 출력 임피던스 특성을 함께 볼 수 있어요.

**페이지 요약**

공통 게이트 단은 $A_I=1$인 전선과 달리 낮은 $R_{in}=1/g_{m1}$과 높은 $R_{out}=\infty$로 입출력을 분리하는 전류 버퍼예요.

부하 $R_D$에 직접 연결하면 입력 극점이 $\omega_{p,a}=1/(R_DC_p)$에 묶이지만, CG 단을 쓰면 $\omega_{p,b}=g_{m1}/C_p$로 $g_{m1}R_D$배 높아져요.

큰 기생 커패시턴스 $C_p$를 가진 전류원도 고주파에서 전류가 $C_p$로 새지 않고 부하를 구동할 수 있어요.

---

원 문제·정리노트·PDF는 보존해요.
