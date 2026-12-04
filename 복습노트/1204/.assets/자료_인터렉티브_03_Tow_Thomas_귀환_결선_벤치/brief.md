# 브리프 3: Tow-Thomas 바이쿼드 귀환 결선 벤치

- **제목:** Tow-Thomas 바이쿼드 귀환 결선 벤치
- **저장 파일명:** `Tow_Thomas_귀환_결선_벤치` (최종 `인터렉티브_03_Tow_Thomas_귀환_결선_벤치.html`)
- **아키타입:** `bench`
- **점수:** 6점 (+2 $R_3, R_4$, 주파수 변화에 따른 $\omega_n, Q$, BPF/LPF 응답 변화, +2 가상 접지 KCL → 손실 적분기 → 둘째 적분기 → 반전기 인과 구조, +2 첫 단 귀환 $R_3 \parallel C_1$과 $-1$ 반전기 결선 오조립 진단을 통해 반전 횟수와 손실 적분기 필요성 체득)

## 기존 위젯과의 관계 및 처리 계획
- **관련 위젯:** `s3` 절(`s3-tt-structure`, `s3-tt-transfer`, `s3-tt-design`)에는 기존 위젯이 없음.

## 모드·조작 범위·대표 설정·인과 단계
- **모드:** `tt_bench` (Tow-Thomas 결선 벤치)
- **포트 조립 (`ports`):**
  1. `fb1` (첫 op amp 귀환 소자):
     - `rc_par` (정답, `answer`): `$R_3 \parallel C_1$` (손실 적분기 — 가산과 적분 동시 수행)
     - `r_only`: `$R_3$만 연결` (단순 반전 가산기 — 1차 루프로 퇴화)
     - `open` (`badOption`): `개방 (귀환 끊김)` — 첫 op amp 귀환 소실로 부유/발산 (`singular: true` 진단!)
  2. `inv` (되돌림 경로 반전기):
     - `neg1` (정답, `answer`): `$-1$ 반전기` ($V_X = -V_Y$, 총 2회 반전 → 음귀환 안정)
     - `direct` (`badOption`): `반전기 생략 (직결)` ($V_X = +V_Y$, 총 1회 반전 → 양귀환 우반면 극점 불안정!)
     - `open`: `귀환 경로 개방` ($R_4$로 전류 0 → 2차 공진 소실, 1차 필터 직렬)
- **파라미터 (`params`):**
  - 고정 소자: $R_1 = 10\text{ k}\Omega$, $R_2 = 10\text{ k}\Omega$, $C_1 = C_2 = 10\text{ nF}$ (기본 $R_4=10\text{ k}\Omega$일 때 $\omega_n = 10^4\text{ rad/s}$, $f_n \approx 1.592\text{ kHz}$).
  - `r3`: 감쇠 저항 $R_3$ (`5`–`50` kΩ, step `5`, def `20` kΩ → 기본 $Q = 2$)
  - `r4`: 되돌림 저항 $R_4$ (`5`–`40` kΩ, step `5`, def `10` kΩ → $\omega_n$ 및 LPF DC 이득 $R_4/R_1$ 조절)
  - `freq`: 시험 주파수 $f$ (`0.2`–`16` kHz, log scale, def `1.592` kHz)
- **대표 설정 (`presets`):**
  - `correct`: 정상 Tow-Thomas (`fb1: 'rc_par', inv: 'neg1', r3: 20, r4: 10, freq: 1.592`) — $Q=2$, $V_{out}$ BPF 피크, $V_Y$ LPF
  - `tune_q`: $R_3$로 $Q$만 2배 (`fb1: 'rc_par', inv: 'neg1', r3: 40, r4: 10, freq: 1.592`) — $\omega_n$ 불변, $Q=4$
  - `no_inv`: 반전기 생략 오조립 (`fb1: 'rc_par', inv: 'direct', r3: 20, r4: 10`) — 총 반전 1회, 우반면 실수 극점 발생(불안정)
  - `open_fb`: 첫 단 귀환 개방 (`fb1: 'open', inv: 'neg1'`) — op amp 귀환 끊김(`singular: true` 진단)
- **인과 단계 (`causalSteps`):**
  1. 입력 $V_{in}$($R_1$)과 귀환 $V_X$($R_4$) 전류가 가상 접지로 합류
  2. 첫 단 손실 적분기($R_3 \parallel C_1$)가 $V_{out}$(대역 통과) 출력
  3. 둘째 반전 적분기($R_2, C_2$)가 $V_Y$(저역 통과) 출력
  4. $-1$ 반전기가 $V_X = -V_Y$로 부호를 맞춰 $R_4$로 되돌림

## 예측 질문 및 오개념 3개
- **예측 질문 (`predict`):** 정상 Tow-Thomas 회로에서 다른 소자는 그대로 두고 $R_3$만 $20\text{ k}\Omega$에서 $40\text{ k}\Omega$으로 2배 키우면 $\omega_n$과 $Q$는 어떻게 될까요?
  - 보기: `ω_n 그대로, Q가 2배` / `ω_n과 Q 모두 2배` / `ω_n 그대로, Q가 절반`
  - 정답: `ω_n 그대로, Q가 2배`
  - `predict.check`: `before: { ports: { fb1: 'rc_par', inv: 'neg1' }, params: { r3: 20, r4: 10, freq: 1.592 } }`, `after: { ports: { fb1: 'rc_par', inv: 'neg1' }, params: { r3: 40, r4: 10, freq: 1.592 } }`, `tiles: ['고유 주파수 f_n', 'Q 계수']`
- **오개념 3개 (`mistakes.tt_bench`):**
  1. $-1$ 반전기를 생략해도 op amp만 아끼고 필터가 동작한다는 착각
  2. $R_3$를 바꾸면 $\omega_n$도 같이 이동한다는 착각
  3. Tow-Thomas에서도 KHN처럼 고역 통과(HPF) 출력을 뽑을 수 있다는 착각

## 모델 가정 및 근거
- **근거:** 1204 정리노트 `s3-tt-structure`, `s3-tt-transfer`, `s3-tt-design` (강의노트 Lec7 s31–s34, Razavi 그림 15.37 / 예제 15.20).
- **가정:** 이상적 op amp($A_0=10^6, R_{out}=1\ \Omega$ VCCS 모델; `fb1 === 'open'`에서는 귀환 경로 개방으로 이상적 op amp 해석 불가 → `singular: true` 진단). 선형 소신호 AC 해석(포화·클리핑 미포함).
- **`(교과서 보충)` 여부:** 없음(수업 범위 식 그대로 사용).

## 정리노트 연결 계획
- **대상 HTML:** `c:\Users\Hyunjun\Desktop\현준대학\26-2\ajou-electronic-circuits-2\복습노트\1204\정리노트_1204_Biquad_Filters.html`
- **연결 절:** `sectionId: "s3-tt-structure"` 및 `sectionId: "s3-tt-design"`
- **안내 문구:**
  - `s3-tt-structure`: `before: "첫 단 $R_3\\parallel C_1$ 귀환과 $-1$ 반전기 결선을 직접 조립해 보고 오조립 결과를 "`, `label: "Tow-Thomas 바이쿼드 귀환 결선 벤치"`, `after: "에서 확인해 보세요."`
  - `s3-tt-design`: `before: "$R_3$와 $R_4$를 바꿔 $\\omega_n$과 $Q$의 독립 조절 및 대역·저역 통과 출력을 "`, `label: "Tow-Thomas 바이쿼드 귀환 결선 벤치"`, `after: "에서 실험해 보세요."`
