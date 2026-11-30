#### notation-01-svg-font: 회로 SVG 라벨의 글꼴과 실제 첨자
- **조건:** 생성 SVG의 모든 라벨(HTML, MD가 참조하는 독립 SVG, 답안 PDF).
- **규칙:** 라벨은 Pretendard 600(SemiBold) 정체로 통일한다(변수도 정체, 본문 LaTeX는 그대로).
  - 첨자는 native `<text class="fig-text fig-math">`와 `<tspan baseline-shift="sub" font-size="78%">`(위첨자 `super`)로 쓰고 겹치면 크기·좌표·viewBox를 조정한다.
  - Times New Roman·세리프·italic 지정, `vCM`·`gm`·`R_D` 같은 평문, 가짜 첨자(`ₘ`, `₃`), `<text>` 안 `$...$`·`foreignObject` KaTeX를 쓰지 않는다. Ω·π처럼 600 face에 있는 기호만 쓰고 ∥·⋅ 대신 ‖·중점(·)을 쓴다. 복잡한 분수는 회로 밖 수식으로 두고 원본 그림·원문 인용은 보존한다.
  - HTML은 600 face를 로드하고, 독립 SVG는 vendored WOFF2를 data URL `@font-face`로 라이선스와 함께 넣으며, PDF는 렌더 전 face 로드를 확인한다. 합성 굵기·family 선언만으로 성공이라 하지 않는다.
- **패턴:**
  - ❌ `<text font-style="italic">gm·vCM</text>`
  - ✅ `<text class="fig-text fig-math">g<tspan baseline-shift="sub" font-size="78%">m</tspan></text>`
- **검수:** 모든 SVG의 HTML·독립 SVG·PDF에서 computed weight 600·정체·첨자·겹침을 라이트/다크로 확인했는가?
