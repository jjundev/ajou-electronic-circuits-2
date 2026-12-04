# 주제 1 브리프: RLC 탱크 기생저항과 이상적 공진 비교

- **제목:** RLC 탱크 기생저항과 이상적 공진 비교
- **저장 파일명:** `RLC_탱크_기생저항과_이상적_공진_비교`
- **아키타입:** `approx`
- **선정 점수:** 6점 (+2 소자·주파수 변화에 따른 임피던스·Q 변화, +2 $L_1$/$C_1$ 어드미턴스 상쇄와 $R_1$ 전류 집중 인과 해석, +2 기생저항 $R_1$ 포함/제외 비교로 공진 임피던스 오개념 해소)
- **기존 `.widget` 관계:** `s1-lc-tank`, `s1-rlc-tank` 절에 기존 `.widget` 없음.
- **근거 절/쪽:** 정리노트 1202 `s1-lc-tank`, `s1-rlc-tank` (L07 s16–s17, Razavi 15장). `(교과서 보충)` 없음.

## 조작·모드·대표 설정
- **모드:** `rlc` (병렬 RLC 탱크)
- **조작 범위 (`params`):**
  - `freq`: 시험 주파수 $f$ (`50` ~ `300` kHz, 기본 `159.15` kHz $\approx \omega_n/(2\pi)$ for $L_1=1\text{ mH}, C_1=1\text{ nF}$ $\to \omega_n = 10^6\text{ rad/s}, f_n \approx 159.15\text{ kHz}$, 선형 또는 로그 스케일; 여기서는 `scale: 'log'`, `min: 50`, `max: 500`, `step: 1`, `def: 159` kHz로 두면 공진 주변을 넓게 관찰 가능. 또는 $\omega$ 단위가 노트와 일치하므로 각주파수 `w`를 `0.3` ~ `3.0` Mrad/s, `def: 1.0` Mrad/s로 쓰면 $L_1=1\text{ mH}, C_1=1\text{ nF}$에서 정확히 $\omega_n = 1.0\text{ Mrad/s}$가 되어 손계산과 100% 일치!)
    - 맞다! 정리노트 예시값이 정확히 $L_1 = 1\text{ mH}$, $C_1 = 1\text{ nF}$, $\omega_n = 10^6\text{ rad/s} = 1\text{ Mrad/s}$, $R_1 = 10\text{ k}\Omega$, $Q = 10$이다!
    - MNA의 `freqHz`에는 `w / (2 * Math.PI)`를 넘기면 $2\pi f = \omega$가 정확히 일치한다.
  - `w`: 각주파수 $\omega$ (`0.3` ~ `3.0`, step `0.02`, unit `Mrad/s`, def `1.0`, scale `log`)
  - `r1`: 병렬 등가 기생저항 $R_1$ (`1` ~ `30`, step `0.5`, unit `kΩ`, def `10`)
- **토글 소자 (`elems`):**
  - `r1`: 기생저항 $R_1$ (끄면 이상적 LC 탱크에 매우 가까운 초고저항 $100\text{ M}\Omega$ 모델로 근사하되 MNA 특이점 방지 및 상태 진단 표시 — 단, 공진점 $\omega = 1.0\text{ Mrad/s}$에서 정확히 $|Z_1| \to \infty$이므로 `r1` 비활성 시 `100 MΩ`로 모델링하여 `NaN/Infinity` 없이 이상적 LC 극한을 시연하고 진단에 명시)
- **대표 설정 (`presets`):**
  - `resonance`: 공진 주파수 ($\omega = 1.0\text{ Mrad/s}, R_1 = 10\text{ k}\Omega, Q = 10$)
  - `half_w`: 공진 절반 ($\omega = 0.5\text{ Mrad/s}, R_1 = 10\text{ k}\Omega$, 노트 예시 $|Z_1| \approx 666.7\,\Omega$)
  - `low_q`: 손실 큰 탱크 ($\omega = 1.0\text{ Mrad/s}, R_1 = 2\text{ k}\Omega, Q = 2$)
  - `high_q`: 높은 Q 탱크 ($\omega = 1.0\text{ Mrad/s}, R_1 = 20\text{ k}\Omega, Q = 20$, 노트 확인문제)
- **단계별 살펴보기 (`steps`):**
  1. 저주파 영역 ($\omega = 0.3\text{ Mrad/s}$): 인덕터 $L_1$이 단락에 가까워 임피던스가 작음
  2. 공진 주파수 ($\omega = 1.0\text{ Mrad/s}$): $L_1$·$C_1$ 어드미턴스 상쇄, $R_1$만 남아 $|Z_2| = R_1$
  3. 고주파 영역 ($\omega = 3.0\text{ Mrad/s}$): 커패시터 $C_1$이 단락에 가까워 임피던스가 작음
- **인과 단계 (`causalSteps`):**
  1. 시험 전류 $i_t = 1\text{ mA}$ 인가
  2. $L_1$·$C_1$ 가지 전류 분배 (공진에서 상호 상쇄)
  3. 기생저항 $R_1$ 전류와 단자 전압 $v_t = Z_2 i_t$ 결정

## 예측 질문 (`predict`) 및 오개념 (`mistakes`)
- **예측 질문:** `$L_1 = 1\text{ mH}$, $C_1 = 1\text{ nF}$ 탱크에 병렬 기생저항 $R_1 = 10\text{ k}\Omega$이 있을 때, 공진 주파수 $\omega_n = 1\text{ Mrad/s}$에서 임피던스 $|Z_2|$는 얼마일까요?`
  - 보기: `무한대 ($\infty$)` / `$R_1 = 10\text{ k}\Omega$` / `$0\,\Omega$`
  - 정답: `$R_1 = 10\text{ k}\Omega$`
  - `check`: `after: { params: { w: 1.0, r1: 10 }, disabledElems: [], causalStep: 3 }`, `tiles: ['공진/현재 임피던스', '양호도 Q']`
- **오개념 3개:**
  1. 공진 임피던스를 항상 무한대로 착각
  2. 병렬 등가 $R_1$과 인덕터 직렬 저항 $R_S$의 방향 혼동 ($R_S$가 커지면 $R_1$은 작아져 $Q$ 감소)
  3. $R_1$이 공진 주파수 $\omega_n$까지 바꾼다고 오해 ($\omega_n = 1/\sqrt{L_1 C_1}$은 $R_1$과 무관)

## 모델 가정
- 선형 소신호 정현파 정상상태(페이저) 해석. 시험 전류원 $I_t = 1\text{ mA}\angle 0^\circ$ 기준.
- $L_1 = 1\text{ mH}$, $C_1 = 1\text{ nF}$ 고정($\omega_n = 10^6\text{ rad/s}$).
- `plotData`: 실제 RLC 임피던스 $|Z_2(j\omega)|$ (dBΩ 또는 kΩ, 로그 x축) 실선(`exact`) vs 이상적 LC 임피던스 $|Z_1(j\omega)|$ 점선(`approx`, 그래프 상한 클리핑 표시), 현재 주파수에서의 오차율 `errPct`.

## 정리노트 연결 계획
- `noteHtml`: `c:\Users\Hyunjun\Desktop\현준대학\26-2\ajou-electronic-circuits-2\복습노트\1202\정리노트_1202_Active_Filters.html`
- 연결 절: `s1-rlc-tank`
- 안내 문구: `주파수와 기생저항 $R_1$을 바꾸며 실제 RLC 탱크 임피던스가 이상적 LC 공진과 어떻게 달라지는지 ` + `RLC 탱크 기생저항과 이상적 공진 비교` + `에서 확인해 보세요.` (일반 텍스트로 `$` 없이: `주파수와 기생저항 R1을 바꾸며 실제 RLC 탱크 임피던스가 이상적 LC 공진과 어떻게 달라지는지 ` + `RLC 탱크 기생저항과 이상적 공진 비교` + `에서 확인해 보세요.`)
