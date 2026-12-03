# 복습팩 라벨-소자 기계 판정·기준 제안 큐·계약 정합성 설계

## 배경

1202 복습팩 실행 분석(대화 기록)에서 확인한 코드 근거:

- explain-author/blind가 bind 전에 `build-receipt`에 도달하면 실패한다(`pack_approvals.py:498`, `pack_parallel.py:671`). `delegation.md:9`는 실행 전에 bind하라고 적어 실제로 불가능한 순서를 지시한다.
- 작성자·선발자가 읽는 문서가 레거시 부모 RUN 경로를 지시한다(`content-rules.md:40-41`, `execution-guide.md:84,108`, `problem-selection.md:9,50`). 병렬 브리프의 쓰기 범위는 attempt 폴더뿐이다(`pack_parallel.py:240`).
- `worker-prompt.md:24,29`의 "author만"은 `explain-author`와 구분되지 않는다. content-review·browser-qa의 done에 `reviews`가 필수라는 요건이 지시문에 없다(`pack_receipts.py:278-279`).
- `.widget svg { width:100% }`가 KaTeX 근호 SVG를 깨뜨린다(두 템플릿 모두).
- `next`는 슬롯을 생략하면 준비된 작업을 전부 내고, 문서는 한 메시지에서 모두 띄우라고만 한다.
- `layout_probe.py`는 `[data-symbol]`을 측정에서 뺀다(`:55`). CIRCUIT-02는 라벨-도선 0.6em만 정한다. 11개 노트 실측: 라벨-도선 위반 3/1193, 라벨-소자 0.6em 미만 392, 겹침 38(1106 화면으로 실제 접촉 확인).
- 병렬 수정 요청은 waiver를 받지 않는다(`pack_findings.py:368`). 메인이 기준을 혼자 정할 공식 경로가 없었다.

## 결정

| # | 결정 | 값 |
|---|---|---|
| N1 | 범위 | A3 + 문서·계약 정합성. A5(보충 원문)는 다음 라운드 |
| N2 | 라벨-소자 기준 | C안: 자기 소자 ≥0.3em, 화살표 계열(`arrow`,`look`,`zarrow`) 자기 ≥0.15em, 다른 소자 ≥0.6em, 겹침(<0.05em) 금지, 소유 모호(두 소자 차 <0.1em)면 `data-label-for` 필요 |
| N3 | 미결 제안 | 발행 차단, defer는 결정으로 인정 |
| N4 | 소급 | 1202만 수정. 11개 기존 노트는 그대로 |
| 1 | 기계 판정 위치 | 기존 `structural-precheck`에 브라우저 측정 추가(새 그래프 노드 없음) |
| 2 | 호환 | 병렬 새 RUN에 `layout_contract=1`, `layout_policy`를 시작 시점에 고정. 플래그 없는 RUN은 이전 동작 |
| 3 | 기계 결함 규칙 | `LAYOUT-label-wire`, `LAYOUT-label-symbol`만 장부에 올린다. 넘침·회로 가시성은 작성자 probe와 browser-qa가 그대로 맡는다 |
| 4 | 결함 식별 | defect 문자열에는 수치를 넣지 않는다(`<svg_id> '<text>' <relation>`). 재측정마다 키가 바뀌어 실패 횟수가 초기화되는 것을 막는다. 수치는 evidence |
| 5 | 사람 결함 보호 | 사람 리뷰가 `LAYOUT-*` 규칙으로 결함을 올리면 거부한다 |
| 6 | 브라우저 실패 | `structural-precheck` 실패(`layout_unavailable`), 통과로 처리하지 않는다 |
| 7 | 제안 | 리뷰 역할만 `proposals` 제출. `(kind, rule, metric)`으로 병합. 차단·예산과 무관 |
| 8 | 결정 기록 | `authorize-fix`와 같은 정확한 필드 집합·불변 사본. adopt+run은 측정 중인 metric만, value 0<v≤2 |
| 9 | bind 경쟁 | 실행기는 bind 전 오류를 `awaiting bind:` 접두사로 통일하고, 작업자 지시문이 30초 간격 최대 10회 재시도한다 |
| 10 | 경로 | 문서는 부모 RUN 경로 대신 브리프 필드(`allowed_output_roots[0]`, `candidates`)를 가리킨다. 테스트가 리터럴 재발을 막는다 |

## 동작

- 작성자 `task probe`가 라벨-소자 관계까지 재고 위반이면 제출이 막힌다.
- `structural-precheck`가 조립 노트를 1280·375 × light·dark로 재서 위반을 기계 결함(`author-<sid>` 담당)으로 올리고, 재실행 시 통과한 결함을 자동 해결한다.
- 리뷰어는 수치 간격을 손으로 재지 않는다. 측정 목록 밖 수치나 측정 결과에 대한 이의는 `proposals`와 보고서 `## Proposal` 절로 낸다.
- 메인은 `criterion list`로 미결 제안을 보고 사용자에게 묻고, 사용자 답만 `criterion decide`로 기록한다. adopt+run이면 RUN policy가 바뀌고 `structural-precheck`가 stale이 된다.
- 미결 제안이 있으면 `publish-pack`이 `undecided criterion proposals: …`로 차단된다.

## 범위 밖

A1(신원 검사를 accept로 이동), A5, 답안 PDF 라벨-소자 검사, RUN 간 결정 기억, 기존 11개 노트 소급, `data-symbol` 종류 이름 통일, 넘침·회로 가시성의 장부화.

## 1202 수정 경로(실행 시 선택)

1202 RUN은 `complete`라 수정 요청을 받지 않는다. 발행된 확인문제 `.pack/자료_확인문제_1202_Active_Filters/binding.json`의 `logical_inputs`가 노트 HTML·MD·회로 SVG 해시를 고정한다.

- **P(직접 수정):** 노트 HTML과 `.assets/figures_1202/fig-circuit-s2-divider.svg`의 Z_S 라벨만 옮긴다. 싸지만 확인문제 binding이 현재 바이트와 어긋난다.
- **R(새 RUN):** 구현 완료 뒤 1202를 병렬 RUN으로 다시 만든다. 출처 기록은 온전하지만 작업자 30여 명 규모 비용이 든다.
