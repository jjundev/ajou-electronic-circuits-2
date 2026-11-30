# 1차 회로 구동점 임피던스의 극한·시정수 공식 개정

기록일: 2026-11-30 (Asia/Seoul).
근거 보관용이며 규칙 원본은 [개인 풀이 명세](../../../.claude/skills/ec2-review-pack/references/solution-style.md)다.

## 입력·시작 상태

- 이번 입력은 사용자의 명시적 선호와 `/grill-yourself` 설계 확정이다. 새 손풀이 PDF·이미지 입력은 없다.
- 맥락: 1104 문제설명 P1(E11.24), P2(X11.24), P3(P11.48) 출력 임피던스 풀이 비교 대화.
- 사용자 요청: 1·2번 해설 HTML을 $Z_{out}(0)$, $Z_{out}(\infty)$, $\tau_z$ 및 비율식 $\tau_p=\tau_z\cdot Z_{out}(0)/Z_{out}(\infty)$의 1차 공식으로 간소화하고, 앞으로 1차 회로에서는 이 방식으로 해설하도록 `solution-style.md`에 반영.
- 확정 선택(기본값 확정):
  - `#1`: 기존 `FREQ-01`을 개정·확장해 1차 극한·시정수 공식을 주 경로로 통합(기존 $(R_SCs+B)/(Cs+A)$ 꼴은 $r_o$ 없는 팔로워의 동치 특수형·검산용으로 통합).
  - `#2`: 적용 범위는 독립 커패시터가 1개이고 $Z(0)$·$Z(\infty)$가 모두 유한·비영인 모든 1차 회로의 구동점 임피던스($Z_{out}, Z_{in}$).
  - `#3`: 1104 P2(유한 $r_{o3}$)는 1차 공식을 직접 적용해 정리한 뒤 $r_{o3}\parallel\cdots$ 동치형을 함께 병기.
- 변경 전 명세 SHA-256: `94075542b7d5125edec0ae9aefcadae7ea749f0f6a887f4058a4294472e446e9`.

## 비교표

| 후보 ID | 파일·영역 | 관찰 | 기존 규칙 ID | 분류 | 해석·범위 | 제안·근거 |
|---|---|---|---|---|---|---|
| F1 | 사용자 대화 | $Z(0), Z(\infty), \tau_z, \tau_p=\tau_z\cdot Z(0)/Z(\infty)$ 1차 임피던스 공식 | `FREQ-01` | 변경 후보(사용자 확정) | 커패시터 1개 & 유한·비영 극한인 모든 1차 구동점 임피던스 | `FREQ-01` 개정·확장, 기존 $B/A$ 꼴은 $r_o$ 없는 팔로워 특수형으로 통합 |
| F2 | 1104 P2 ($r_{o3}$ 포함) | 유한 $r_{o3}$가 있어도 1차 공식이 동일하게 성립 | `FREQ-01` | 변경 후보(사용자 확정) | 기존 "$r_o$ 있으면 KCL 유지" 제한 해제 | 1차 공식 직접 적용 후 $r_{o3}\parallel\cdots$ 동치형 병기 |
| F3 | 1104 P3 ($C_\pi, C_\mu$) | 커패시터 2개(2차)이며 $Z_{out}(\infty)=0$ | `FREQ-01` | 예외 확인 | 2차 이상·퇴화 극한에서는 1차 공식 불성립 | 예외 절에 명시(임피던스 합성·KCL 유지) |

## 내부 검산 (SymPy)

- 1104 P1: $Z_{out}(0)=1/g_{m3}$, $Z_{out}(\infty)=R_G$, $\tau_z=R_GC_{GS3}$, $\tau_p=C_{GS3}/g_{m3}$ 대입 결과와 KCL 기준식 $(1+sR_GC_{GS3})/(g_{m3}+sC_{GS3})$의 차가 `0`.
- 1104 P2: $Z_{out}(0)=r_{o3}\parallel(1/g_{m3})$, $Z_{out}(\infty)=r_{o3}\parallel R_G$, $\tau_z=R_GC_{GS3}$, $\tau_p=\frac{r_{o3}+R_G}{1+g_{m3}r_{o3}}C_{GS3}$ 대입 결과와 $r_{o3}\parallel\frac{1+sR_GC_{GS3}}{g_{m3}+sC_{GS3}}$의 차가 `0`.

## 반영 내용

- `FREQ-01` 본문, 문서 상단 버전 기준일, 하단 변경 이력을 갱신했다.
- 기존 14규칙 ID(`UNIT-01`–`FREQ-02`) 집합과 순서는 그대로 유지했다.

## 검증

- 변경 후 명세 SHA-256: `4531ebf23b0862af97aa04cbe926582e83715fa4d0a49148f2064311ef0bc608`.
- `workbook.learning_style.read_style(Path(REPO))`: 14규칙 ID 정상 확인.
- `python -m pytest workbook/tests/test_learning_style.py -q`: 29 passed.
- 명세 바이트 변경으로 1104 문제설명 재발행 시 새 snapshot 기준으로 개인화 감사를 다시 수행한다.
