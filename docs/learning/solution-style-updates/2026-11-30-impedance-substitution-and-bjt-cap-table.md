# 2차 팔로워 DC 공식 가지 임피던스 치환 및 BJT 기생 용량 표 반영

기록일: 2026-11-30 (Asia/Seoul).
근거 보관용이며 규칙 원본은 [개인 풀이 명세](../../../.claude/skills/ec2-review-pack/references/solution-style.md)다.

## 입력·시작 상태

- 입력 자료: 1104 P3(P11.48) 사용자 손풀이 이미지 1장 (`media_1796050420716_e4191c74.jpg`, SHA-256: `c1cf91c3ff5df3e750b5366e6a99fd5db9d6f97f8713fee5d42fb448725c4b9b`, 1쪽 시각 검토 완료) 및 `/grill-yourself` 대화 확정.
- 맥락: 1104 P3(P11.48, $C_\pi$·$C_\mu$ 포함 이미터 팔로워 출력 임피던스)에서 1차 극한·시정수 공식이 불성립하는 이유와 DC 공식의 가지 임피던스 치환 풀이 확인.
- 사용자 확정 선택:
  - `#1=A` (기본값 확정): 기존 `FREQ-01` 안에 1차 극한·시정수 공식(경로 A)과 2차/퇴화 극한 팔로워의 DC 공식 가지 임피던스 치환(경로 B)을 통합(기존 14규칙 ID 유지).
  - `#2=A` (기본값 확정): `FREQ-02`를 MOS·BJT 공통 기생 용량 단자 표 규칙으로 확장(`C_π, C_μ, C_CS`).
  - `#3=B` (확정): 1104 P3 및 이미터 팔로워에서 $R_{out}\approx 1/g_m + R_B/(\beta+1)$에서 출발해 $1/g_m=r_\pi/\beta$, $\beta=g_m r_\pi$로 정확식 $R_{out}=(r_\pi+R_B)/(1+g_m r_\pi)$를 세운 뒤 치환.
  - 추가 확정: $Z_B, Z_\pi$가 특정 노드 전체 임피던스가 아니라 **두 노드 사이에 병렬로 걸린 소자들만 묶은 가지 임피던스**(B–AC 접지, B–E)임을 본문과 명세에 명시.
- 변경 전 명세 SHA-256: `4531ebf23b0862af97aa04cbe926582e83715fa4d0a49148f2064311ef0bc608`.

## 비교표

| 후보 ID | 파일·영역 | 관찰 | 기존 규칙 ID | 분류 | 해석·범위 | 제안·근거 |
|---|---|---|---|---|---|---|
| S1 | 손풀이 상단 회로·표 | BJT `Q1`에 X(베이스)·Y(이미터)·0(AC 접지) 노드 표기 및 `C_π: X-Y`, `C_μ: X-0`, `C_CS: 0-0` 단자 표 작성 | `FREQ-02` | 변경 후보(사용자 확정 `#2=A`) | MOS 전용 단자 표를 BJT 고주파 회로까지 확장 | `FREQ-02`를 MOS·BJT 공통 규칙으로 확장, 1104 P3에 표 추가 |
| S2 | 손풀이 본문 1–4줄 | 커패시터 개방 시 $R_{out}\approx 1/g_m+R_B/(\beta+1)$에서 $1/g_m=r_\pi/\beta$, $\beta=g_mr_\pi$로 $(r_\pi+R_B)/(1+g_mr_\pi)$ 정리 | `FREQ-01` | 변경 후보(사용자 확정 `#3=B`) | 이미터 팔로워 DC 출발식 표기 흐름 | 경로 B 출발 단계에 근사 꼴→정확식 연결 명시 |
| S3 | 손풀이 본문 5–7줄 & 대화 | $R_B\to Z_B=R_B\parallel(1/sC_\mu)$, $r_\pi\to Z_\pi=r_\pi\parallel(1/sC_\pi)$ 대입(분모 $\beta\to g_m Z_\pi$)으로 KCL 없이 $Z_{out}(s)=(Z_\pi+Z_B)/(1+g_m Z_\pi)$ 도출; $Z_B, Z_\pi$ 가지 의미 명시 요청 | `FREQ-01` | 변경 후보(사용자 확정 `#1=A`) | 2차 이상·퇴화 극한($Z(\infty)=0$) 팔로워의 구동점 임피던스 | `FREQ-01` 경로 B로 통합, $Z_B$(B–GND)·$Z_\pi$(B–E) 의미 명시 필수화 |
| S4 | 손풀이 마지막 줄 첨자 | 분자에 `r_{\pi 1}`, 중간에 `g_{m1}`과 `r_\pi, g_m` 혼용 | `NOTATION-01` | 문제에 따른 선택(표기 통일) | 단일 소자 문항의 사소한 첨자 불일치 | 본문 생성 시 `r_\pi, g_m`으로 일관 표기 |

## 내부 검산 (SymPy)

- 1104 P3: $Z_B = R_B/(1+sR_BC_\mu)$, $Z_\pi = r_\pi/(1+sr_\pi C_\pi)$, $\beta = g_m r_\pi$일 때:
  - $Z_{\mathrm{sub}} = (Z_\pi + Z_B)/(1 + g_m Z_\pi)$와 최종 유리함수 $Z_{\mathrm{final}} = \dfrac{r_\pi + R_B + s r_\pi R_B (C_\pi + C_\mu)}{(1 + s R_B C_\mu)(\beta + 1 + s r_\pi C_\pi)}$의 차가 `0`.
  - 저주파 극한: $Z_{out}(0) = (R_B + r_\pi)/(1 + g_m r_\pi)$.
  - 고주파 극한: $\lim_{s\to\infty} Z_{out}(s) = 0$.

## 반영 내용

- `solution-style.md`의 상단 버전 기준일, `FREQ-01`, `FREQ-02`, 하단 변경 이력을 갱신했다.
- 기존 14규칙 ID(`UNIT-01`–`FREQ-02`) 집합과 순서는 그대로 유지했다.

## 검증

- 변경 후 명세 SHA-256: `12e8c1c65b2457371ae4ad752150fedce5a965eb8d0d5073df250bc07d119de3`.
- `workbook.learning_style.read_style(Path(REPO))`: 14규칙 ID 정상 확인.
- `python -m pytest workbook/tests/test_learning_style.py -q`: 통과 확인.
- 명세 바이트 변경으로 1104 문제설명 재발행 시 새 snapshot 기준으로 5문항 전체 개인화 감사를 다시 수행한다.
