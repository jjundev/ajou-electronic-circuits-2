# 브리프 2: KHN 바이쿼드 중첩과 3출력 프로브

- **제목:** KHN 바이쿼드 중첩과 3출력 프로브
- **저장 파일명:** `KHN_바이쿼드_중첩과_3출력_프로브` (최종 `인터렉티브_02_KHN_바이쿼드_중첩과_3출력_프로브.html`)
- **아키타입:** `probe`
- **점수:** 7점 (+2 $R_5/R_4$, $R_6/R_3$, 주파수에 따른 $\omega_n, Q, \alpha$, 3출력 변화, +2 가산기 중첩 및 2단 적분기 루프 인과 추적, +2 $V_Y=0$일 때 $v_- \ne 0$ 가상 단락 오개념과 $R_5/R_4$ 독립 $Q$ 제어 해소, +1 기존 `widget-s2-khn`을 실제 회로 노드 전압·위상·가산기 중첩 실험으로 확장)

## 기존 위젯과의 관계 및 처리 계획
- **관련 위젯:** `s2-khn-outputs` 절의 `widget-s2-khn` (정규화 0 dB 보데 크기 곡선만 표시).
- **새로 할 수 있는 조작과 관찰:**
  1. `adder` 모드: KHN 첫 op amp 가산기만 떼어 내 $V_{in}, V_X, V_Y$ 입력을 하나씩 켜고 끄며 중첩의 원리와 $v_+ = v_- \ne 0$ 가상 단락을 실제 노드 전압 배지로 확인한다.
  2. `loop` 모드: 전체 3-op-amp KHN 회로를 MNA AC 해석으로 풀어 $V_{out}$(HPF), $V_X$(BPF, 반전), $V_Y$(LPF, 재반전) 세 노드의 실시간 크기·위상과 $R_5/R_4$ 변경 시 $\omega_n$ 불변·$Q$ 독립 변화를 확인한다.
- **예측 답 노출 여부 및 위젯 처리:** `widget-s2-khn`은 세 정규화 보데 곡선의 전체 모양을 빠르게 비교하는 용도로 남고, 본 실험의 예측 질문은 `adder` 모드의 가상 단락($V_Y=0$일 때 $v_-$ 전압)을 묻으므로 `widget-s2-khn`이 예측 답을 노출하지 않는다. 따라서 `widget-s2-khn`은 **유지**한다.

## 모드·조작 범위·대표 설정·인과 단계
- **모드 1 (`adder` — 가산기 중첩):**
  - `params`: `vin` (-2~2 V, def 1), `vx` (-2~2 V, def 1), `vy` (-2~2 V, def 1), `r5r4` ($R_5/R_4$, 0.5~5, step 0.5, def 1), `r6r3` ($R_6/R_3$, 0.5~4, step 0.5, def 1)
  - `ports`: `src` (`all`: 세 입력 모두, `vin_only`: $V_{in}$만 켜기, `vy_only`: $V_Y$만 켜기, `vx_only`: $V_X$만 켜기)
  - `causalSteps`: 1(활성 입력 인가) → 2(비반전 단자 $v_+$ 분압 및 가상 단락 $v_-=v_+$) → 3($R_3, R_6$ 전류와 출력 $V_{out}$ 결정)
- **모드 2 (`loop` — 3출력 전체 루프):**
  - 고정 소자: $R_1=R_2=10\text{ k}\Omega$, $C_1=C_2=10\text{ nF}$ ($\tau = 0.1\text{ ms}$, 기본 $\omega_n = 10^4\text{ rad/s}$, $f_n \approx 1.592\text{ kHz}$), $R_3=R_4=10\text{ k}\Omega$.
  - `params`: `r5r4` ($R_5/R_4$, 0.5~9, step 0.5, def 1), `r6r3` ($R_6/R_3$, 0.25~4, step 0.25, def 1), `freq` (시험 주파수, 0.2~16 kHz, log scale, def 1.592 kHz)
  - `causalSteps`: 1(입력 $V_{in}$이 $R_4$로 진입) → 2(가산기 출력 $V_{out}$ 고역 통과) → 3(첫 반전 적분기 출력 $V_X$ 대역 통과) → 4(둘째 반전 적분기 출력 $V_Y$ 저역 통과) → 5($R_5, R_3$ 귀환 합류)
- **대표 설정 (`presets`):**
  - `adder_vin`: $V_{in}$만 켜기 ($V_X=V_Y=0$, $R_5/R_4=1, R_6/R_3=1$) — $v_- = v_+ = 0.5\text{ V} \ne 0$ 확인
  - `adder_vy`: $V_Y$만 켜기 ($V_{in}=V_X=0$) — 가상 접지 $v_- = 0$, 반전 이득 $-R_6/R_3$
  - `adder_all`: 세 입력 동시 중첩 ($V_{in}=V_X=V_Y=1\text{ V}$) — $V_{out} = V_{in} + V_X - V_Y = 1\text{ V}$
  - `loop_q1`: 기본 $Q=1$ ($R_5/R_4=1, R_6/R_3=1, f=f_n$)
  - `loop_q5`: 높은 $Q=5$ ($R_5/R_4=9, R_6/R_3=1, f=f_n$) — $\omega_n$ 불변, $Q$만 5배
  - `loop_lowf`: 저주파 통과 확인 ($f=0.25\text{ kHz}$) — $V_Y$(LPF) 우세, $V_{out}$(HPF) 감쇠
  - `loop_highf`: 고주파 통과 확인 ($f=10\text{ kHz}$) — $V_{out}$(HPF) 우세, $V_Y$(LPF) 감쇠

## 예측 질문 및 오개념 3개
- **예측 질문 (`predict`, `mode: 'adder'`):** $R_3=R_6$, $R_4=R_5$이고 $V_{in}=1\text{ V}$만 켠 상태($V_X=V_Y=0$)에서 op amp의 반전 단자 전압 $v_-$는 얼마일까요?
  - 보기: `0 V (V_Y가 0이라 가상 접지)` / `0.5 V (가상 단락으로 v_+를 따라감)` / `1.0 V (V_in과 같음)`
  - 정답: `0.5 V (가상 단락으로 v_+를 따라감)`
  - `predict.check`: `after: { params: { vin: 1, vx: 1, vy: 1, r5r4: 1, r6r3: 1 }, ports: { src: 'vin_only' }, causalStep: 2 }`, `tiles: ['단자 전압 v_-', '가산기 출력 V_out']`
- **오개념 3개:**
  - `adder`: (1) $V_Y=0$이면 $v_-$도 접지(0 V)라는 착각, (2) $V_{in}$과 $V_X$의 분압 분자($R_5$ vs $R_4$)를 반대로 쓰는 실수, (3) $V_Y$ 기여에 비반전 이득 $1+R_6/R_3$를 곱하는 실수
  - `loop`: (1) 교재 식(15.103)처럼 $\omega_n/Q$에서 $(1+R_6/R_3)$ 인수를 빼먹는 실수, (2) $R_5/R_4$를 바꾸면 $\omega_n$도 바뀐다는 착각, (3) $V_X$와 $V_Y$의 부호(반전 1회 vs 2회) 혼동

## 모델 가정 및 근거
- **근거:** 1204 정리노트 `s2-khn-superposition`, `s2-khn-coeff`, `s2-khn-outputs` (강의노트 Lec7 s28–s30, Razavi 그림 15.36).
- **가정:** 이상적 op amp($A_0=10^6, R_{out}=1\ \Omega$ VCCS 모델), 선형 소신호 해석.
- **`(교과서 보충)` 여부:** 없음(교재 식(15.103) 오타 정정 포함 수업 내용 그대로).

## 정리노트 연결 계획
- **대상 HTML:** `c:\Users\Hyunjun\Desktop\현준대학\26-2\ajou-electronic-circuits-2\복습노트\1204\정리노트_1204_Biquad_Filters.html`
- **연결 절:** `sectionId: "s2-khn-superposition"` 및 `sectionId: "s2-khn-outputs"`
- **안내 문구:**
  - `s2-khn-superposition`: `before: "세 입력을 하나씩 켜며 가상 단락 $v_-=v_+$와 중첩 출력을 "`, `label: "KHN 바이쿼드 중첩과 3출력 프로브"`, `after: "에서 직접 확인해 보세요."`
  - `s2-khn-outputs`: `before: "실제 회로 노드 $V_{out}$, $V_X$, $V_Y$의 크기·위상과 $R_5/R_4$ 독립 $Q$ 변화를 "`, `label: "KHN 바이쿼드 중첩과 3출력 프로브"`, `after: "의 3출력 모드에서 추적해 보세요."`
