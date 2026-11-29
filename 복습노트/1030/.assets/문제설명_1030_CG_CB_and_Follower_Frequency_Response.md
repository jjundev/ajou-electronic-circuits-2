# 전자회로2 복습 1030 문제설명

회로와 첫 식을 짚고 핵심 계산으로 답을 구해요.

문제의 첫 줄부터 검산까지 설명해요.

**목차**

- [문항별 설명](#problems)
  - [P1. 다이오드 부하 CG 단의 극점](#p1)
  - [P2. 세 가지 부하의 CG 단 전달함수](#p2)
  - [P3. 전류원 부하 팔로워의 입력 커패시턴스](#p3)
  - [P4. 다이오드 부하 팔로워의 입력 커패시턴스](#p4)

<a id="problems"></a>

## 문항별 설명

<a id="p1"></a>

### P1. 다이오드 부하 CG 단의 극점

E11.19 · 예제 11.19 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\lambda = 0$
- 소자 값은 주어지지 않음 (답은 기호로)

#### 구할 것

- 회로의 극점 계산

![그림 E11.19](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/2046c31ebf68d939-fig11-38-a.png)

<details><summary>원문 보기</summary>

그림 11.38(a)의 회로의 극점을 계산하라. $\lambda = 0$으로 가정한다.

</details>

![다이오드 접속 PMOS M2 부하를 둔 공통 게이트 NMOS M1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 입력 v in이 R S를 거쳐 M1 소스 노드 X로 들어가고, X에서 접지로 C SB1, X에서 M1 게이트 V b로 C GS1이 연결된다. 드레인 출력 노드 Y에는 V b로 향하는 C GD1, V DD로 향하는 M2의 C GS2, 접지로 향하는 C DB1+C DB2가 연결된다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p1-fig-p1-1.svg)

*다이오드 접속 PMOS 부하 CG 원 회로에 내부 기생 커패시터를 덧그린 그림이에요. ($V_b$·$V_{DD}$는 교류 접지)*


**다이오드 부하 CG · X는 입력 소스, Y는 출력 드레인**

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| $C_{GS}$ | 0–X | Y–0 |
| $C_{GD}$ | 0–Y | <s>Y–Y</s> |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | X–0 | <s>0–0</s> |

0은 교류 접지예요. 취소선은 두 단자의 소신호 전압이 같은 가지예요. $\lambda=0$에서 입력을 0으로 두고 커패시터를 열면 Y에는 다이오드 부하만 남아 $R_Y=1/g_{m2}$예요. $v_Y/v_X=+g_{m1}R_Y$이고, 신호원에서 X까지의 분압은 따로 곱해요.


㉠ 입력원을 0으로 두면 X에서 $R_S$와 공통 게이트 입력저항이 병렬이에요. 게이트·벌크는 교류 접지예요.

$$
R_X=R_S\parallel 1/g_{m1}
$$

$$
C_X=C_{GS1}+C_{SB1}
$$

㉡ 두 소자의 $\lambda=0$이고 몸체 효과를 생략하면 Y에서 다이오드 접속 $M_2$의 저항만 보여요. $C_{GD2}$는 양쪽이 Y예요.

$$
R_Y=1/g_{m2}
$$

$$
C_Y=C_{GD1}+C_{DB1}+C_{GS2}+C_{DB2}
$$

$$
p_X=-1/(R_XC_X)
$$

$$
p_Y=-1/(R_YC_Y)
$$

교재 식 (11.101)의 입력 용량 표기는 그림에서 소스 X와 접지 사이에 연결된 $C_{GS1}$로 읽어요.

**페이지 요약**

소스 X와 드레인 Y에서 접지로 이어진 용량과 저항을 각각 모아요.

---

<a id="p2"></a>

### P2. 세 가지 부하의 CG 단 전달함수

P11.46 · 장말문제 11.46 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $M_1$에 대해 $\lambda = 0$으로 가정

#### 구할 것

- (a), (b), (c) 각 회로의 전달 함수 $V_{out}/V_{in}$

![그림 P11.46](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/f67fe8bc75ae39f3-fig11-88.png)

<details><summary>원문 보기</summary>

Determine the transfer function of the circuits shown in Fig. 11.88. Assume $\lambda = 0$ for $M_1$.

</details>

![세 부하 (a)–(c)를 대표하는 공통 게이트 NMOS M1 원 회로에 내부 기생 커패시터를 직접 덧그린 회로. 입력 v in이 R S를 거쳐 소스 노드 X로 들어가고 C SB1(접지)과 C GS1(게이트 V b)이 붙는다. 드레인 노드 Y 위에는 부하 M2(a–c)가 V DD와 연결되고, Y에는 C GD1(V b)과 C DB1+C M2,k(접지)가 붙는다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p2-fig-p2-1.svg)

*공통 게이트 $M_1$ 원 회로에 기생 커패시터를 덧그린 그림이에요. 출력 $Y$ 위 부하 $M_2$가 (a)–(c)의 $R_{L,k}$와 $C_{M2,k}$를 정해요.*


**(a) 부하 접속 · X는 소스 입력, Y는 드레인 출력**

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| $C_{GS}$ | 0–X | 0–Y |
| $C_{GD}$ | 0–Y | <s>0–0</s> |
| $C_{DB}$ | Y–0 | <s>0–0</s> |
| $C_{SB}$ | X–0 | Y–0 |

0은 교류 접지예요. $R_Y=R_{L,a}=(1/g_{m2})\parallel r_{o2}$이고 $v_Y/v_X=+g_{m1}R_Y$예요.

**(b) 부하 접속 · X는 소스 입력, Y는 드레인 출력**

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| $C_{GS}$ | 0–X | <s>0–0</s> |
| $C_{GD}$ | 0–Y | 0–Y |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | X–0 | <s>0–0</s> |

0은 교류 접지예요. $R_Y=R_{L,b}=r_{o2}$이고 $v_Y/v_X=+g_{m1}R_Y$예요.

**(c) 부하 접속 · X는 소스 입력, Y는 드레인 출력**

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| $C_{GS}$ | 0–X | Y–0 |
| $C_{GD}$ | 0–Y | <s>Y–Y</s> |
| $C_{DB}$ | Y–0 | Y–0 |
| $C_{SB}$ | X–0 | <s>0–0</s> |

0은 교류 접지예요. $R_Y=R_{L,c}=(1/g_{m2})\parallel r_{o2}$이고 $v_Y/v_X=+g_{m1}R_Y$예요.


㉠ $M_1$의 $r_{o1}\to\infty$이고 게이트가 교류 접지라 Y의 부하가 X로 되먹임되지 않아요. 몸체 효과는 생략해요.

$$
H_k(s)=\frac{v_X}{v_{in}}\frac{v_Y}{v_X}
$$

$$
C_X=C_{GS1}+C_{SB1}
$$

$$
\frac{v_X}{v_{in}}=\frac{1}{1+R_S(g_{m1}+sC_X)}
$$

㉡ Y에서는 $g_{m1}v_X$가 $R_{L,k}\parallel 1/(sC_{Y,k})$로 흘러요. $M_2$의 유한 $r_{o2}$를 유지해요.

$$
\frac{v_Y}{v_X}=\frac{g_{m1}R_{L,k}}{1+sR_{L,k}C_{Y,k}}
$$

(a) Y가 $M_2$의 소스이고 게이트·드레인은 $V_{DD}$(교류 접지)라 $C_{GD2}$·$C_{DB2}$는 단락되어 빠져요.

$$
R_{L,a}=(1/g_{m2})\parallel r_{o2}
$$

$$
C_{Y,a}=C_{GD1}+C_{DB1}+C_{GS2}+C_{SB2}
$$

(b) Y가 $M_2$의 드레인이고 게이트와 소스는 모두 교류 접지라 $C_{GS2}$는 단락되어 빠져요.

$$
R_{L,b}=r_{o2}
$$

$$
C_{Y,b}=C_{GD1}+C_{DB1}+C_{GD2}+C_{DB2}
$$

(c) Y가 다이오드 접속 $M_2$의 게이트·드레인이라 양단이 같은 $C_{GD2}$는 단락되어 빠져요.

$$
R_{L,c}=(1/g_{m2})\parallel r_{o2}
$$

$$
C_{Y,c}=C_{GD1}+C_{DB1}+C_{GS2}+C_{DB2}
$$

각 회로 $k=a,b,c$에서

$$
H_k(s)=\frac{g_{m1}R_{L,k}}{[1+g_{m1}R_S+sR_SC_X](1+sR_{L,k}C_{Y,k})}
$$

**페이지 요약**

입력 분압은 세 회로에서 같고, 출력 저항과 용량은 M₂의 접속으로 정해져요.

---

<a id="p3"></a>

### P3. 전류원 부하 팔로워의 입력 커패시턴스

E11.23 · 예제 11.23 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- $\lambda \neq 0$
- 소자 값은 주어지지 않음 (답은 기호로)

#### 구할 것

- 폴로어의 입력 커패시턴스

![그림 E11.23](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/0698e985053ddeb7-fig11-45.png)

<details><summary>원문 보기</summary>

그림 11.45에 있는 폴로어의 입력 커패시턴스를 계산하라. $\lambda \neq 0$을 가정한다.

</details>

![전류원 NMOS M2로 바이어스된 소스 팔로워 NMOS M1 원 회로에 내부 기생 커패시터를 덧그린 회로. 입력 v in이 M1 게이트로 들어가고, 게이트에서 교류 접지 V DD로 C GD1, 게이트에서 M1 소스 노드 v s로 C GS1이 연결된다. M1 소스는 M2 드레인에 이어져 출력 노드 v s를 이루고, M2 게이트는 V b, 소스는 접지다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p3-fig-p3-1.svg)

*$X$는 입력 게이트, $Y$는 출력 소스예요. 그림에는 입력에 연결된 두 커패시터를 표시했어요.*

$V_{DD}$와 $V_b$, 두 벌크는 모두 교류 접지(0)예요. 각 칸에 두 단자의 노드를 적고, 양 끝이 같은 칸은 지워요.

| 기생 용량 | $M_1$ | $M_2$ |
|---|---|---|
| $C_{GS}$ | X–Y | 0–0 |
| $C_{GD}$ | X–0 | 0–Y |
| $C_{DB}$ | 0–0 | Y–0 |
| $C_{SB}$ | Y–0 | 0–0 |

㉠ 저주파에서 커패시터를 열고 $v_X=0$으로 두면, Y에서 위로 $(1/g_{m1})\parallel r_{o1}$, 아래로 $r_{o2}$가 보여요. 몸체 효과는 생략해요.

$$
R_Y=\frac{1}{g_{m1}}\parallel r_{o1}\parallel r_{o2}
$$

입력을 다시 걸면 $v_X$가 오를 때 소스 전압 $v_Y$도 올라가요.

$$
A_v=\frac{v_Y}{v_X}=+g_{m1}R_Y
$$

표에서 X에 닿는 두 칸을 읽어요. $C_{GD1}$에는 $v_X$가 그대로 걸리고, $C_{GS1}$에는 $v_X-v_Y=(1-A_v)v_X$가 걸려요.

$$
C_{in}\approx C_{GD1}+(1-g_{m1}R_Y)C_{GS1}
$$

**페이지 요약**

X–0의 용량은 그대로 더하고, X–Y의 용량에는 소스가 따라간 만큼을 뺀 $1-A_v$를 곱해요.

---

<a id="p4"></a>

### P4. 다이오드 부하 팔로워의 입력 커패시턴스

P11.47 · 장말문제 11.47 · [원 문제 보기](../%EB%B3%B5%EC%8A%B5%EB%AC%B8%EC%A0%9C_1030_CG_CB_and_Follower_Frequency_Response-%EB%AC%B8%EC%A0%9C.pdf)

#### 주어진 조건

- 커패시턴스는 $C_{GS1}$만 고려
- $\lambda \neq 0$으로 가정

#### 구할 것

- 회로의 입력 커패시턴스 $C_{in}$

![그림 P11.47](figures_%EB%AC%B8%EC%A0%9C%EC%84%A4%EB%AA%85_1030_CG_CB_and_Follower_Frequency_Response/35483282c4896f77-fig11-89.png)

<details><summary>원문 보기</summary>

Consider the source follower shown in Fig. 11.89, where the current source is mistakenly replaced with a diode-connected device. Taking into account only $C_{GS1}$, compute the input capacitance of the circuit. Assume $\lambda \neq 0$.

</details>

![다이오드 접속 NMOS M2 부하를 둔 소스 팔로워 NMOS M1 원 회로에 C GS1만 덧그린 회로. 입력 v in이 M1 게이트로 들어가고, 게이트와 소스 노드 v s 사이에 C GS1이 연결된다. M2는 게이트가 드레인(v s)에 묶인 다이오드 접속이고 소스는 접지다.](figures_문제설명_1030_CG_CB_and_Follower_Frequency_Response/p4-fig-p4-1.svg)

*다이오드 접속 부하 $M_2$를 둔 소스 팔로워 원 회로에 $C_{GS1}$만 덧그린 그림이에요.*


**다이오드 부하 팔로워 · X는 입력, Y는 소스 출력**

| 기생 용량 | M₁ | M₂ |
|---|---|---|
| $C_{GS}$ | X–Y | Y–0 |
| $C_{GD}$ | X–0 | <s>Y–Y</s> |
| $C_{DB}$ | <s>0–0</s> | Y–0 |
| $C_{SB}$ | Y–0 | <s>0–0</s> |

0은 교류 접지예요. 문제 조건에 따라 X–Y의 $C_{GS1}$만 계산에 넣어요.


㉠ 입력을 0으로 두고 커패시터를 열면, Y에서 위로 $1/g_{m1}\parallel r_{o1}$, 아래로 다이오드 저항 $1/g_{m2}\parallel r_{o2}$가 보여요. 몸체 효과는 생략해요.
$$
R_Y=(1/g_{m1})\parallel r_{o1}\parallel(1/g_{m2})\parallel r_{o2}
$$

$$
A_v=v_Y/v_X=+g_{m1}R_Y
$$

$C_{GS1}$ 양단에는 입력과 소스 전압의 차이만 걸려요.

$$
q_{in}=C_{GS1}(v_{in}-v_s)
$$

$$
C_{in}\approx (1-A_v)C_{GS1}=(1-g_{m1}R_Y)C_{GS1}
$$

**페이지 요약**

소스가 게이트를 따라갈수록 게이트–소스 전하 변화가 작아져요.

---

원 문제·정리노트·PDF는 보존해요.
