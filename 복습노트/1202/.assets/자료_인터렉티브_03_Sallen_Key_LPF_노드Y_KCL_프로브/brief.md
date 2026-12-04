# 주제 3 브리프: Sallen-Key LPF 노드 Y KCL 프로브

- **제목:** Sallen-Key LPF 노드 Y KCL 프로브
- **저장 파일명:** `Sallen_Key_LPF_노드Y_KCL_프로브`
- **아키타입:** `probe`
- **선정 점수:** 6점 (+2 주파수·$C_1/C_2$ 비율에 따른 노드 전압·이득·$Q$ 변화, +2 $V_{in} \to V_Y$(KCL) $\to V_X \to V_{out}$(가상 단락·$C_1$ 귀환) 인과 경로, +2 $C_1$ 귀환 커패시터 토글로 인덕터 없는 복소 극점 생성 원리 이해)
- **기존 `.widget` 관계:** `s3-sk-intuition`, `s3-sk-kcl` 절에 기존 `.widget` 없음.
- **근거 절/쪽:** 정리노트 1202 `s3-sk-intuition`, `s3-sk-kcl` (L07 s23–s24, Razavi 15장). `(교과서 보충)` 없음.

## 조작·모드·대표 설정
- **모드:** `sk` (Sallen-Key 2차 LPF)
- **소자값 (노트 `s3-sk-kcl` 확인문제 기준):**
  - $R_1 = R_2 = 10\text{ k}\Omega$, $C_2 = 1\text{ nF}$ 고정
  - `c1`: 귀환 커패시터 $C_1$ (`0.5` ~ `16`, step `0.5`, unit `nF`, def `4` — 기본값에서 $R_1=R_2=10\text{ k}\Omega, C_1=4\text{ nF}, C_2=1\text{ nF} \Rightarrow \omega_n = 50\text{ krad/s}, Q = \frac{1}{2}\sqrt{4} = 1.0$)
  - `w`: 시험 각주파수 $\omega$ (`5` ~ `500`, step `1`, unit `krad/s`, def `50`, scale `log`)
- **토글 소자 (`elems`):**
  - `c1`: 귀환 커패시터 $C_1$ (끄면 $R_1$–$R_2$–$C_2$ 직렬 1차 RC LPF가 되어 $Q$ 피킹과 복소 극점이 사라짐!)
- **인과 단계 (`causalSteps`):**
  1. 입력 $V_{in}$ 인가 ($1\text{ V}\angle 0^\circ$)
  2. 노드 $Y$ KCL 분기 ($R_1$, $R_2$, $C_1$ 세 전류 합 0)
  3. $R_2$–$C_2$ 통과 및 노드 $X$ 전압 결정 ($I_+ = 0$이므로 $I_{R2} = I_{C2}$)
  4. 단위이득 버퍼 가상 단락 ($V_{out} = V_X$) 및 $C_1$으로 노드 $Y$ 귀환
- **대표 설정 (`presets`):**
  - `butterworth`: 평탄 응답 ($C_1 = 2\text{ nF} \Rightarrow Q = 1/\sqrt2 \approx 0.707$, $\omega = 70.7\text{ krad/s}$)
  - `note_ex`: 노트 확인문제 기본 ($C_1 = 4\text{ nF} \Rightarrow \omega_n = 50\text{ krad/s}, Q = 1.0$, $\omega = 50\text{ krad/s}$)
  - `peaking`: 강한 피킹 ($C_1 = 16\text{ nF} \Rightarrow \omega_n = 25\text{ krad/s}, Q = 2.0$, $\omega = 25\text{ krad/s}$)
  - `dc_limit`: 직류 극한 ($\omega = 5\text{ krad/s}$, $V_{out} \approx V_X \approx V_Y \approx V_{in}$)
- **단계별 살펴보기 (`steps`):**
  1. 저주파 극한: 커패시터 개방처럼 동작해 $V_{out} \approx V_X \approx V_Y \approx V_{in}$
  2. 공진 근처 ($Q=1$): $C_1$ 귀환 덕분에 노드 $Y$ 전압이 입력보다 커지며 2차 응답 형성
  3. 고주파 극한: $C_2$ 단락으로 노드 $X$가 접지에 묶여 $V_{out} \to 0$
  4. $C_1$ 제거 비교: $C_1$을 끄면 1차 RC LPF로 바뀌어 피킹이 사라짐

## 예측 질문 (`predict`) 및 오개념 (`mistakes`)
- **예측 질문:** `$R_1 = R_2 = 10\text{ k}\Omega$, $C_2 = 1\text{ nF}$인 Sallen-Key 필터에서 귀환 커패시터 $C_1$을 떼어 내(개방)면 고주파 감쇠와 피킹은 어떻게 될까요?`
  - 보기: `여전히 2차 필터이며 피킹만 커진다` / `1차 RC 저역 통과 필터가 되어 피킹이 사라진다` / `출력이 모든 주파수에서 0 V가 된다`
  - 정답: `1차 RC 저역 통과 필터가 되어 피킹이 사라진다`
  - `check`: `before: { params: { w: 25, c1: 16 }, disabledElems: [] }`, `after: { params: { w: 25, c1: 16 }, disabledElems: ['c1'], causalStep: 2 }`, `tiles: ['출력 크기 |H|', '노드 Y 크기 |VY|']`
- **오개념 3개:**
  1. $R_2$ 전류와 $C_2$ 전류가 다르다고 착각 (이상적 op amp는 $I_+=0$이므로 $I_{R2} = I_{C2} = sC_2 V_{out}$)
  2. R과 C만 쓰면 절대 복소 극점을 못 만든다고 오해 (수동 RC만으로는 $Q \le 1/2$이지만, op amp 버퍼 + $C_1$ 귀환으로 $Q > 1/2$ 가능)
  3. 저주파와 고주파에서 커패시터 개방·단락 방향을 반대로 적용

## 모델 가정
- 선형 소신호 정현파 정상상태 해석. $V_{in} = 1\text{ V}\angle 0^\circ$.
- 단위이득 버퍼 op amp: MNA에서 매우 큰 개루프 이득($A_0 = 10^6$, 출력 저항 $R_o = 1\,\Omega$, 즉 `vccs` $g_m = 10^6\text{ S}$ + 출력-접지 $1\,\Omega$)으로 모델링하여 $V_{out} = V_X$ 및 $I_+ = 0$을 수치 오차 $10^{-6}$ 이내로 구현.
- `plotData`: 주파수 응답 $|H(j\omega)|$ (dB) 실선(현재 회로)과 비교용 $C_1$ 개방 1차 RC 점선(선택) 또는 현재 회로 Bode 크기 곡선 표시.

## 정리노트 연결 계획
- `noteHtml`: `c:\Users\Hyunjun\Desktop\현준대학\26-2\ajou-electronic-circuits-2\복습노트\1202\정리노트_1202_Active_Filters.html`
- 연결 절: `s3-sk-kcl`
- 안내 문구: `주파수와 귀환 커패시터 C1을 바꾸며 노드 Y의 KCL 전류 분배와 단위이득 버퍼 출력이 어떻게 이어지는지 ` + `Sallen-Key LPF 노드 Y KCL 프로브` + `에서 따라가 보세요.`
