# 귀환율 K 유도 시험 회로 SVG 및 소자·부호 근거 규칙 반영

기록일은 2026-12-18(Asia/Seoul)이다. 반영 규칙은 [개인 풀이 명세의 NOTATION-01](../../../.claude/skills/ec2-review-pack/references/solution-style.md) 하위 서브카드 `notation-01-feedback`에 둔다.

## 입력과 배경

- **명시적 요청**: [기말고사대비 v2 Q3](../../../기말고사대비/v2/.assets/md/Q3.md) 귀환율 $K$ 풀이 논의 중 확정된 선호를 개인 풀이 명세와 v2 해설 HTML(Q2·Q3)에 반영한다.
  - 4대 비이상 귀환 토폴로지(V–V, V–C, C–V, C–C)의 $K$ 유도에서 시험원·반송 포트 종단(개방/단락)·반송량 방향을 표시한 귀환망 시험 회로 SVG를 함께 두고, 반송 단자–접지(또는 단락 경로) 전압·전류를 결정하는 소자, 부호($\pm$) 근거, 직렬 부하 등 무관 소자 배제 이유를 1~2줄로 명시한다.
- **참고 필기**: 사용자 Q3 $K$ 풀이 스케치(대화 첨부, 저장소 미복사)에서 전류원 $I_{out}$과 직렬인 부하 $R_L$ 때문에 $K=-R_L$로 오인할 수 있는 지점을 확인함(수학적 오류는 선호로 채택하지 않고 직렬 무관 소자 배제·극성 확인 규칙으로 반영).
- 변경 전 명세(`solution-style.md`) SHA-256: `7d2ca474f4f1e3c55d4d8caf08db8aa3245fa08c7913fa98723d17966ec8010f`
- 변경 전 `registry.json` SHA-256: `dd32940615e339fb3641e54ec04de24f041f859895170e8f421900c5d53d9b4b`

## 확정된 적용 범위와 규칙

| 항목 | 확정 내용 |
|---|---|
| `notation-01-feedback` | 4대 귀환 $K$ 유도 시 시험원·종단·방향 포함 귀환망 시험 회로 SVG 병기 + 반송량 결정 소자·부호($\pm$)·무관 소자 배제 근거 1~2줄 명시 |
| 동시 반영 산출물 | `기말고사대비/v2/.assets/fragments/p3.html`(`fig-q3-k` SVG, 직렬 $R_L$ 흐림 대비 + 3단계 설명), `기말고사대비/v2/.assets/fragments/p2.html`(`fig-q2-k` SVG + 분압·부호 설명), `기말고사대비/v2/문제해설_기말고사대비_v2.html` |

## 검증

- 변경 후 명세(`solution-style.md`) SHA-256: `3dd6a79985508d973c277f154ed7ced6a89bae734375a605674867600c3df76b` (크기 `51,977 B < 52,000 B`)
- `python workbook/learning_style.py build --repo .` 및 `lint --repo .`: `style lint PASS`
- `python -B -m pytest -p no:cacheprovider workbook/tests/test_learning_style.py -q`: `80 passed`
- `python 기말고사대비/v2/build_explain_html.py`: `문제해설_기말고사대비_v2.html` 재생성 성공 (`217,317 bytes`, 6 problems, SVG XML·스타일·ID 검증 통과)
