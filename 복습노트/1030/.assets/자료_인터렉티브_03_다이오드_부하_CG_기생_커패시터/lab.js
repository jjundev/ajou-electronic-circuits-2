// 다이오드 부하 CG 단의 기생 커패시터 분류와 극점 (1030 · E11.19)
const CAPS = {
  cgs1: 120e-15,
  csb1: 80e-15,
  cgd1: 40e-15,
  cdb1: 60e-15,
  cgs2: 150e-15,
  cdb2: 50e-15,
};

const F_TEST_HZ = 1e9; // 1 GHz AC 관측 주파수 (노드 전압 크기 표시용)
const VSIG_V = 0.01;   // 10 mV 소신호 입력

const CG_DIODE_SVG = [
  '<svg id="cg-diode-svg" viewBox="0 0 680 300" role="img" aria-label="다이오드 접속 PMOS M2 부하를 둔 공통 게이트 NMOS M1 회로와 6개 유효 기생 커패시터 및 2개 단락 소거 커패시터">',
  '  <style>',
  '    @media (max-width: 639px) {',
  '      #cg-diode-svg .fig-math { font-size: 16px; }',
  '      #cg-diode-svg .fig-muted, #cg-diode-svg .lab-badge-text { font-size: 14px; }',
  '    }',
  '  </style>',

  // 1단계: 입력원, R_S, AC 접지(V_b, V_DD)
  '  <g data-causal-step="1">',
  '    <line class="fig-ink" x1="40" y1="210" x2="64" y2="210"/>',
  '    <circle class="fig-dot" data-node="sig" data-node-color="blue" cx="40" cy="210" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="sig" data-node-color="blue" x="40" y="188" text-anchor="middle">v<tspan baseline-shift="sub" font-size="78%">in</tspan></text>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M64 210h6l4-8 6 16 6-16 6 16 6-16 6 16 4-8h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="94" y="188" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">S</tspan></text>',
  '    <g class="sym" data-symbol="vdd">',
  '      <line class="fig-ink" x1="238" y1="48" x2="262" y2="48"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="224" y="52" text-anchor="end">V<tspan baseline-shift="sub" font-size="78%">DD</tspan></text>',
  '    <line class="fig-ink" x1="274" y1="168" x2="304" y2="168"/>',
  '    <circle class="fig-dot" cx="304" cy="168" r="3"/>',
  '    <text class="fig-text fig-math" x="306" y="142" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">b</tspan></text>',
  '  </g>',

  // 노드 X 레일 및 브랜치 ix
  '  <line class="fig-ink" data-branch="ix" data-causal-step="4" x1="124" y1="210" x2="250" y2="210"/>',
  '  <circle class="fig-dot" data-node="x" data-node-color="blue" cx="180" cy="210" r="4"/>',
  '  <text class="fig-text fig-math" data-node="x" data-node-color="blue" x="180" y="188" text-anchor="middle">X</text>',

  // M1 NMOS (2단계)
  '  <g data-causal-step="2">',
  '    <line class="fig-ink" x1="250" y1="190" x2="250" y2="210"/>',
  '    <g class="sym" data-symbol="nmos">',
  '      <path class="fig-ink" d="M274 168h-6m0-12v24m-5-27v30m0-26h-13v-5m13 27h-13v5m8-8.5-5.5 3.5 5.5 3.5"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="234" y="172" text-anchor="end">M<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '  </g>',

  // M1 드레인 가지 id1
  '  <line class="fig-ink" data-branch="id1" data-causal-step="4" x1="250" y1="114" x2="250" y2="146"/>',

  // 노드 Y 레일 및 브랜치 iy
  '  <line class="fig-ink" data-branch="iy" data-causal-step="4" x1="250" y1="114" x2="628" y2="114"/>',
  '  <circle class="fig-dot" data-node="y" data-node-color="red" cx="250" cy="114" r="3.5"/>',
  '  <circle class="fig-dot" data-node="y" data-node-color="red" cx="628" cy="114" r="4"/>',
  '  <text class="fig-text fig-math" data-node="y" data-node-color="red" x="628" y="92" text-anchor="middle">Y</text>',

  // 포트: M2 부하 접속 (3단계)
  '  <g data-port="load" data-causal-step="3">',
  '    <g class="port-chip">',
  '      <rect class="port-chip-bg" x="94" y="68" width="104" height="26" rx="6"/>',
  '      <text class="port-chip" x="146" y="85" text-anchor="middle">M₂ 다이오드</text>',
  '    </g>',
  '    <g data-port-view="diode">',
  '      <line class="fig-ink" x1="250" y1="48" x2="250" y2="62"/>',
  '      <line class="fig-ink" x1="250" y1="102" x2="250" y2="114"/>',
  '      <path class="fig-ink" d="M226 82h-12v32h36"/>',
  '      <g class="sym" data-symbol="pmos">',
  '        <path class="fig-ink" d="M226 82h6m0-12v24m5-27v30m0-26h13v-5m-13 27h13v5m-5-30.5-5.5 3.5 5.5 3.5"/>',
  '      </g>',
  '      <text class="fig-text fig-math" x="272" y="86" text-anchor="start">M<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    </g>',
  '    <g data-port-view="resistor">',
  '      <line class="fig-ink" x1="250" y1="48" x2="250" y2="57"/>',
  '      <line class="fig-ink" x1="250" y1="107" x2="250" y2="114"/>',
  '      <g class="sym" data-symbol="resistor">',
  '        <path class="fig-ink" d="M250 57v5l-7 4 14 6-14 6 14 6-14 6 14 6-7 4v7"/>',
  '      </g>',
  '      <text class="fig-text fig-math" x="272" y="86" text-anchor="start">R<tspan baseline-shift="sub" font-size="78%">D</tspan></text>',
  '    </g>',
  '  </g>',

  // 노드 X 기생 커패시터 2개 (M1: C_SB1, C_GS1)
  '  <g data-elem="csb1" data-causal-step="2" aria-label="M1 소스-벌크 커패시터 전환">',
  '    <line class="fig-ink" x1="150" y1="210" x2="150" y2="236"/>',
  '    <line class="fig-ink" x1="150" y1="246" x2="150" y2="270"/>',
  '    <g class="sym" data-symbol="cap">',
  '      <line class="fig-accent" x1="139" y1="236" x2="161" y2="236"/>',
  '      <line class="fig-accent" x1="139" y1="246" x2="161" y2="246"/>',
  '    </g>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="140" y1="270" x2="160" y2="270"/>',
  '      <line class="fig-ink" x1="144" y1="275" x2="156" y2="275"/>',
  '      <line class="fig-ink" x1="147" y1="280" x2="153" y2="280"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="128" y="246" text-anchor="end">C<tspan baseline-shift="sub" font-size="78%">SB1</tspan></text>',
  '  </g>',

  '  <g data-elem="cgs1" data-causal-step="2" aria-label="M1 게이트-소스 커패시터 전환">',
  '    <line class="fig-ink" x1="214" y1="210" x2="214" y2="236"/>',
  '    <line class="fig-ink" x1="214" y1="246" x2="214" y2="270"/>',
  '    <g class="sym" data-symbol="cap">',
  '      <line class="fig-accent" x1="203" y1="236" x2="225" y2="236"/>',
  '      <line class="fig-accent" x1="203" y1="246" x2="225" y2="246"/>',
  '    </g>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="204" y1="270" x2="224" y2="270"/>',
  '      <line class="fig-ink" x1="208" y1="275" x2="220" y2="275"/>',
  '      <line class="fig-ink" x1="211" y1="280" x2="217" y2="280"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="236" y="246" text-anchor="start">C<tspan baseline-shift="sub" font-size="78%">GS1</tspan></text>',
  '  </g>',

  // 노드 Y 기생 커패시터 4개 (M1: C_GD1, C_DB1 / M2: C_GS2, C_DB2)
  '  <g data-elem="cgd1" data-causal-step="2" aria-label="M1 게이트-드레인 커패시터 전환">',
  '    <circle class="fig-dot" cx="370" cy="114" r="3"/>',
  '    <line class="fig-ink" x1="370" y1="114" x2="370" y2="160"/>',
  '    <line class="fig-ink" x1="370" y1="170" x2="370" y2="206"/>',
  '    <g class="sym" data-symbol="cap">',
  '      <line class="fig-accent" x1="359" y1="160" x2="381" y2="160"/>',
  '      <line class="fig-accent" x1="359" y1="170" x2="381" y2="170"/>',
  '    </g>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="360" y1="206" x2="380" y2="206"/>',
  '      <line class="fig-ink" x1="364" y1="211" x2="376" y2="211"/>',
  '      <line class="fig-ink" x1="367" y1="216" x2="373" y2="216"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="370" y="238" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">GD1</tspan></text>',
  '  </g>',

  '  <g data-elem="cdb1" data-causal-step="2" aria-label="M1 드레인-벌크 커패시터 전환">',
  '    <circle class="fig-dot" cx="445" cy="114" r="3"/>',
  '    <line class="fig-ink" x1="445" y1="114" x2="445" y2="160"/>',
  '    <line class="fig-ink" x1="445" y1="170" x2="445" y2="206"/>',
  '    <g class="sym" data-symbol="cap">',
  '      <line class="fig-accent" x1="434" y1="160" x2="456" y2="160"/>',
  '      <line class="fig-accent" x1="434" y1="170" x2="456" y2="170"/>',
  '    </g>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="435" y1="206" x2="455" y2="206"/>',
  '      <line class="fig-ink" x1="439" y1="211" x2="451" y2="211"/>',
  '      <line class="fig-ink" x1="442" y1="216" x2="448" y2="216"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="445" y="238" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">DB1</tspan></text>',
  '  </g>',

  '  <g data-elem="cgs2" data-causal-step="3" aria-label="M2 게이트-소스 커패시터 전환">',
  '    <circle class="fig-dot" cx="520" cy="114" r="3"/>',
  '    <line class="fig-ink" x1="520" y1="114" x2="520" y2="160"/>',
  '    <line class="fig-ink" x1="520" y1="170" x2="520" y2="206"/>',
  '    <g class="sym" data-symbol="cap">',
  '      <line class="fig-accent" x1="509" y1="160" x2="531" y2="160"/>',
  '      <line class="fig-accent" x1="509" y1="170" x2="531" y2="170"/>',
  '    </g>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="510" y1="206" x2="530" y2="206"/>',
  '      <line class="fig-ink" x1="514" y1="211" x2="526" y2="211"/>',
  '      <line class="fig-ink" x1="517" y1="216" x2="523" y2="216"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="520" y="238" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">GS2</tspan></text>',
  '  </g>',

  '  <g data-elem="cdb2" data-causal-step="3" aria-label="M2 드레인-벌크 커패시터 전환">',
  '    <circle class="fig-dot" cx="595" cy="114" r="3"/>',
  '    <line class="fig-ink" x1="595" y1="114" x2="595" y2="160"/>',
  '    <line class="fig-ink" x1="595" y1="170" x2="595" y2="206"/>',
  '    <g class="sym" data-symbol="cap">',
  '      <line class="fig-accent" x1="584" y1="160" x2="606" y2="160"/>',
  '      <line class="fig-accent" x1="584" y1="170" x2="606" y2="170"/>',
  '    </g>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="585" y1="206" x2="605" y2="206"/>',
  '      <line class="fig-ink" x1="589" y1="211" x2="601" y2="211"/>',
  '      <line class="fig-ink" x1="592" y1="216" x2="598" y2="216"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="595" y="238" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">DB2</tspan></text>',
  '  </g>',

  // 단락 소거 안내 (3단계)
  '  <text class="fig-muted" data-causal-step="3" x="482" y="276" text-anchor="middle">단락 소거: C<tspan baseline-shift="sub" font-size="78%">GD2</tspan> (Y–Y), C<tspan baseline-shift="sub" font-size="78%">SB2</tspan> (접지–접지) → 0 F</text>',

  // 상단 정적 노드 배지 슬롯
  '  <g data-badges>',
  '    <g data-badge-for="x" transform="translate(150, 24)"></g>',
  '    <g data-badge-for="y" transform="translate(480, 24)"></g>',
  '  </g>',
  '</svg>',
].join('\n');

function fmtFreq(hz) {
  if (!Number.isFinite(hz)) return '극점 없음';
  if (hz >= 1e9) return `${(hz / 1e9).toFixed(2)} GHz`;
  return `${(hz / 1e6).toFixed(1)} MHz`;
}

const spec = {
  id: 'ec2-1030-cg-diode-parasitics',
  title: '다이오드 부하 CG의 기생 커패시터와 극점',
  archetype: 'probe',
  modes: [
    {
      key: 'cg_diode',
      label: '다이오드 부하 CG',
      svg: CG_DIODE_SVG + "<style>.lab-stage:has(.lab-terminal-map){flex-direction:column}.lab-terminal-map{box-sizing:border-box;width:100%;max-width:620px;font-size:.9rem}.lab-terminal-map table{width:100%;border-collapse:collapse}.lab-terminal-map th,.lab-terminal-map td{text-align:center;padding:.15rem .45rem;border-bottom:1px solid var(--line)}.lab-terminal-map caption{text-align:left;font-weight:600;padding-bottom:.3rem}</style><div class=\"lab-terminal-map\" style=\"overflow-x:auto;padding:.7em 1em;text-align:left\"><div class=\"table-wrap\"><table><caption>다이오드 부하 CG · X는 입력 소스, Y는 출력 드레인</caption><thead><tr><th scope=\"col\">기생 용량</th><th scope=\"col\">M₁</th><th scope=\"col\">M₂</th></tr></thead><tbody><tr><th scope=\"row\">C<sub>GS</sub></th><td>0–X</td><td>Y–0</td></tr><tr><th scope=\"row\">C<sub>GD</sub></th><td>0–Y</td><td><s>Y–Y</s></td></tr><tr><th scope=\"row\">C<sub>DB</sub></th><td>Y–0</td><td>Y–0</td></tr><tr><th scope=\"row\">C<sub>SB</sub></th><td>X–0</td><td><s>0–0</s></td></tr></tbody></table></div><p>0은 교류 접지예요. 다이오드 부하에서 R<sub>Y</sub> = 1/gₘ₂이고 v<sub>Y</sub>/v<sub>X</sub> = +gₘ₁R<sub>Y</sub>예요. 저항 부하로 바꾸면 R<sub>Y</sub> = R<sub>D</sub>이고 M₂ 열 전체가 빠져요.</p></div>",
      ariaLabel: '다이오드 접속 PMOS M2 부하를 둔 공통 게이트 NMOS M1 기생 커패시터 회로',
    },
  ],
  predict: {
    prompt: '다이오드 접속 $M_2$에서 $C_{GD2}$는 출력 합성 용량 $C_Y$에 얼마나 더해질까요?',
    options: [
      { id: 'zero', label: '0 F (게이트와 드레인이 모두 Y라 단락)' },
      { id: 'add', label: '$C_{GD2}$만큼 그대로 더해진다' },
    ],
    answerId: 'zero',
    explain: '다이오드 접속 $M_2$는 게이트와 드레인이 같은 노드 Y에 묶여 $v_{GD2}=0$이므로 $C_{GD2}$에 전류가 흐르지 않아요. 대신 $M_2$의 $C_{GS2}$와 $C_{DB2}$가 Y에 더해져 동일 저항 $R_D$ 부하보다 $C_Y$가 커집니다.',
    check: {
      before: { ports: { load: 'resistor' }, params: { rs: 200, gm1: 5, gm2: 2 }, disabledElems: [] },
      after: { ports: { load: 'diode' }, causalStep: 3 },
      tiles: ['cy', 'fpy'],
    },
  },
  params: [
    { key: 'rs', label: '신호원 저항 Rₛ', min: 50, max: 1000, step: 10, unit: 'Ω', def: 200 },
    { key: 'gm1', label: 'M₁ 트랜스컨덕턴스 gₘ₁', min: 2, max: 15, step: 0.5, unit: 'mS', def: 5 },
    { key: 'gm2', label: 'M₂ 트랜스컨덕턴스 gₘ₂', min: 0.5, max: 10, step: 0.5, unit: 'mS', def: 2 },
  ],
  ports: [
    {
      id: 'load',
      label: '출력 부하 M₂ 접속',
      options: [
        { id: 'diode', label: '다이오드 접속 M₂ (G₂=Y, E11.19)', shortLabel: 'M₂ 다이오드' },
        { id: 'resistor', label: '동일 저항 R_D = 1/gₘ₂ (M₂ 캡 없음)', shortLabel: '저항 R_D' },
      ],
      def: 'diode',
      answer: 'diode',
    },
  ],
  elems: [
    { id: 'cgs1', label: 'M₁: C_GS1 (120 fF · X)' },
    { id: 'csb1', label: 'M₁: C_SB1 (80 fF · X)' },
    { id: 'cgd1', label: 'M₁: C_GD1 (40 fF · Y)' },
    { id: 'cdb1', label: 'M₁: C_DB1 (60 fF · Y)' },
    { id: 'cgs2', label: 'M₂: C_GS2 (150 fF · Y)' },
    { id: 'cdb2', label: 'M₂: C_DB2 (50 fF · Y)' },
  ],
  causalSteps: [
    { id: 1, label: 'AC 접지와 신호 노드 분리', detail: 'V_b, V_DD, 두 벌크를 AC 접지로 묶으면 신호 노드는 X와 Y만 남아요.' },
    { id: 2, label: 'M₁의 4개 기생 캡 배치', detail: 'G₁·B₁이 AC 접지이므로 C_GS1·C_SB1은 X에, C_GD1·C_DB1은 Y에 붙어요.' },
    { id: 3, label: 'M₂의 4개 중 2개 단락 소거', detail: 'C_GD2(Y–Y)와 C_SB2(접지–접지)는 양단이 같아 0 F로 사라지고, C_GS2·C_DB2만 Y에 남아요.' },
    { id: 4, label: '노드별 합산과 두 극점', detail: 'X–Y 사이 부유 캡이 없어 두 노드가 분리되며 각 RC 곱으로 f_pX, f_pY를 구해요.' },
  ],
  presets: [
    { id: 'default', label: 'E11.19 기본 (전체 캡 ON)', params: { rs: 200, gm1: 5, gm2: 2 }, ports: { load: 'diode' }, disabledElems: [] },
    { id: 'resistor_cmp', label: '동일 저항 R_D 부하와 비교', params: { rs: 200, gm1: 5, gm2: 2 }, ports: { load: 'resistor' }, disabledElems: [] },
    { id: 'fast_m2', label: 'gₘ₂ 키워 출력 극점 높이기', params: { rs: 200, gm1: 5, gm2: 8 }, ports: { load: 'diode' }, disabledElems: [] },
  ],
  steps: [
    {
      title: '1단계 · AC 접지와 신호 노드 분리',
      text: 'V_b, V_DD, 벌크를 모두 AC 접지로 묶으면 신호 노드는 소스 X와 드레인 Y 두 개뿐이에요.',
      params: { rs: 200, gm1: 5, gm2: 2 },
      ports: { load: 'diode' },
      disabledElems: [],
      causalStep: 1,
    },
    {
      title: '2단계 · M₁의 4개 캡 배치',
      text: 'M₁의 게이트와 벌크가 모두 AC 접지이므로 C_GS1·C_SB1은 X로, C_GD1·C_DB1은 Y로 깔끔하게 갈라져요.',
      params: { rs: 200, gm1: 5, gm2: 2 },
      ports: { load: 'diode' },
      disabledElems: [],
      causalStep: 2,
    },
    {
      title: '3단계 · M₂의 4개 중 2개 단락 소거',
      text: 'C_GD2는 양쪽이 Y, C_SB2는 양쪽이 AC 접지라 사라지고 C_GS2와 C_DB2만 Y에 더해져요.',
      params: { rs: 200, gm1: 5, gm2: 2 },
      ports: { load: 'diode' },
      disabledElems: [],
      causalStep: 3,
    },
    {
      title: '4단계 · 저항 부하와 비교하기',
      text: '같은 출력 저항 1/gₘ₂의 저항 부하로 바꾸면 M₂의 C_GS2·C_DB2가 빠져 출력 극점이 3배 빨라져요.',
      params: { rs: 200, gm1: 5, gm2: 2 },
      ports: { load: 'resistor' },
      disabledElems: [],
      causalStep: 4,
    },
  ],
  toggles: [['labels', '노드 배지 (1 GHz 크기)', true]],
  mistakes: {
    cg_diode: [
      {
        title: '다이오드 접속 M₂의 C_GD2를 출력에 더하기',
        text: 'M₂는 게이트와 드레인이 모두 노드 Y에 묶여 $v_{GD2}=0$이므로 $C_{GD2}$에 전류가 흐르지 않아 $C_Y$에서 빠집니다.',
      },
      {
        title: 'M₂의 C_GS2를 빠뜨리기',
        text: 'M₂의 게이트는 Y, 소스는 $V_{DD}$(AC 접지)이므로 $C_{GS2}$는 출력 노드 Y의 접지 커패시터로 그대로 더해집니다.',
      },
      {
        title: '벌크 접합 용량(C_SB1, C_DB1, C_DB2) 누락하기',
        text: 'MOSFET 1개당 $C_{GS}, C_{GD}, C_{SB}, C_{DB}$ 4개를 기계적으로 적고 양쪽이 같은 노드인 것만 지우면 빠뜨리지 않아요.',
      },
    ],
  },
  evaluate(state, mna) {
    const rs = Number(state.params.rs);
    const gm1 = Number(state.params.gm1) * 1e-3;
    const gm2 = Number(state.params.gm2) * 1e-3;
    const isDiode = state.ports.load !== 'resistor';

    const on = (id) => !state.disabledElems.includes(id);
    const cgs1On = on('cgs1');
    const csb1On = on('csb1');
    const cgd1On = on('cgd1');
    const cdb1On = on('cdb1');
    const cgs2On = isDiode && on('cgs2');
    const cdb2On = isDiode && on('cdb2');

    const elements = [
      { id: 'vs', type: 'vsrc', n1: 'sig', n2: '0', value: VSIG_V },
      { id: 'rs', type: 'R', n1: 'sig', n2: 'x', value: rs },
      { id: 'gm1', type: 'vccs', n1: 'y', n2: 'x', cp: '0', cn: 'x', gm: gm1 },
      isDiode
        ? { id: 'gm2', type: 'vccs', n1: 'y', n2: '0', cp: 'y', cn: '0', gm: gm2 }
        : { id: 'rd', type: 'R', n1: 'y', n2: '0', value: 1 / gm2 },
      cgs1On ? { id: 'cgs1', type: 'C', n1: 'x', n2: '0', value: CAPS.cgs1 } : { id: 'cgs1', type: 'open', n1: 'x', n2: '0' },
      csb1On ? { id: 'csb1', type: 'C', n1: 'x', n2: '0', value: CAPS.csb1 } : { id: 'csb1', type: 'open', n1: 'x', n2: '0' },
      cgd1On ? { id: 'cgd1', type: 'C', n1: 'y', n2: '0', value: CAPS.cgd1 } : { id: 'cgd1', type: 'open', n1: 'y', n2: '0' },
      cdb1On ? { id: 'cdb1', type: 'C', n1: 'y', n2: '0', value: CAPS.cdb1 } : { id: 'cdb1', type: 'open', n1: 'y', n2: '0' },
      cgs2On ? { id: 'cgs2', type: 'C', n1: 'y', n2: '0', value: CAPS.cgs2 } : { id: 'cgs2', type: 'open', n1: 'y', n2: '0' },
      cdb2On ? { id: 'cdb2', type: 'C', n1: 'y', n2: '0', value: CAPS.cdb2 } : { id: 'cdb2', type: 'open', n1: 'y', n2: '0' },
    ];

    const dc = mna.solveCircuit({ elements }, { freqHz: 0 });
    const ac = mna.solveCircuit({ elements }, { freqHz: F_TEST_HZ });

    if (!dc.ok || !ac.ok) {
      return {
        tiles: [{ id: 'fpx', label: '상태', val: '오류' }],
        diagnosis: { kind: 'bad', title: '회로 해석 실패', text: (dc.reason || ac.reason || '해석 오류') },
      };
    }

    const rx = (rs * (1 / gm1)) / (rs + 1 / gm1);
    const ry = 1 / gm2;
    const cx = (cgs1On ? CAPS.cgs1 : 0) + (csb1On ? CAPS.csb1 : 0);
    const cy = (cgd1On ? CAPS.cgd1 : 0) + (cdb1On ? CAPS.cdb1 : 0) + (cgs2On ? CAPS.cgs2 : 0) + (cdb2On ? CAPS.cdb2 : 0);
    const fpx = cx > 0 ? 1 / (2 * Math.PI * rx * cx) : Infinity;
    const fpy = cy > 0 ? 1 / (2 * Math.PI * ry * cy) : Infinity;

    const a0 = dc.nodes.y.mag / VSIG_V;
    const vxMv = ac.nodes.x.mag * 1000;
    const vyMv = ac.nodes.y.mag * 1000;
    const cxFf = cx * 1e15;
    const cyFf = cy * 1e15;

    const cxTerms = [cgs1On ? 'C_{GS1}' : null, csb1On ? 'C_{SB1}' : null].filter(Boolean);
    const cyTerms = [
      cgd1On ? 'C_{GD1}' : null,
      cdb1On ? 'C_{DB1}' : null,
      cgs2On ? 'C_{GS2}' : null,
      cdb2On ? 'C_{DB2}' : null,
    ].filter(Boolean);

    const cxTex = cxTerms.length ? cxTerms.join(' + ') : '0';
    const cyTex = cyTerms.length > 2
      ? `${cyTerms.slice(0, 2).join(' + ')} \\\\ &\\quad + ${cyTerms.slice(2).join(' + ')}`
      : (cyTerms.length ? cyTerms.join(' + ') : '0');

    let diagnosis;
    if (!isDiode) {
      diagnosis = {
        kind: 'info',
        title: '동일 저항 R_D 부하 비교',
        text: `$R_D = 1/g_{m2} = ${ry.toFixed(0)}\\,\\Omega$로 저항은 같지만 $M_2$의 $C_{GS2}, C_{DB2}$가 빠져 $C_Y = ${cyFf.toFixed(0)}\\text{ fF}$로 줄었어요.`,
      };
    } else if (cy === 0 && cx === 0) {
      diagnosis = {
        kind: 'warn',
        title: '모든 기생 커패시터 비활성',
        text: '유효 기생 커패시터를 모두 꺼 두어 X·Y 노드에 극점이 나타나지 않아요.',
      };
    } else if (fpy <= fpx) {
      diagnosis = {
        kind: 'ok',
        title: '출력 노드 Y가 지배적 극점',
        text: `$C_{GD2}, C_{SB2}$는 단락 소거되어 0이고, 남은 4개 용량 $C_Y = ${cyFf.toFixed(0)}\\text{ fF}$와 $R_Y = ${ry.toFixed(0)}\\,\\Omega$가 출력 극점 ${fmtFreq(fpy)}를 정해요.`,
      };
    } else {
      diagnosis = {
        kind: 'warn',
        title: '입력 노드 X가 더 낮은 극점',
        text: `$g_{m2}$가 커져 출력 저항 $R_Y = ${ry.toFixed(0)}\\,\\Omega$가 작아지면서 입력 극점(${fmtFreq(fpx)})이 출력 극점(${fmtFreq(fpy)})보다 낮아졌어요.`,
      };
    }

    const cs = state.causalStep;

    return {
      tiles: [
        { id: 'fpx', label: '입력 극점 (X)', val: fmtFreq(fpx) },
        { id: 'cy', label: '출력 용량 (Y)', val: `${cyFf.toFixed(0)} fF` },
        { id: 'fpy', label: '출력 극점 (Y)', val: fmtFreq(fpy) },
      ],
      diagnosis,
      equations: [
        {
          name: '노드별 합성 용량과 저항 (λ = 0, 몸체 효과 무시)',
          tex: `$$\\begin{aligned}C_X &= ${cxTex} = ${cxFf.toFixed(0)}\\text{ fF} \\\\ R_X &= R_S \\parallel (1/g_{m1}) = ${rx.toFixed(1)}\\,\\Omega \\\\ C_Y &= ${cyTex} = ${cyFf.toFixed(0)}\\text{ fF} \\\\ R_Y &= 1/g_{m2} = ${ry.toFixed(1)}\\,\\Omega\\end{aligned}$$`,
        },
        {
          name: '저주파 이득과 두 극점',
          tex: `$$\\begin{aligned}A_0 &= \\frac{g_{m1}/g_{m2}}{1+g_{m1}R_S} = ${a0.toFixed(2)}\\text{ V/V} \\\\ f_{pX} &= \\frac{1}{2\\pi R_X C_X},\\; f_{pY} = \\frac{1}{2\\pi R_Y C_Y}\\end{aligned}$$`,
        },
      ],
      summary: `소신호 모델($\\lambda=0$, $C_{GB}\\approx 0$)에서 1 GHz 입력 $10\\text{ mV}$를 넣으면 $|v_X|=${vxMv.toFixed(2)}\\text{ mV}$, $|v_Y|=${vyMv.toFixed(2)}\\text{ mV}$예요. 총 8개 기생 캡 중 $C_{GD2}, C_{SB2}$는 양단이 같아 단락 소거돼요.`,
      nodes: {
        sig: { hot: cs === 1 },
        x: { text: `${vxMv.toFixed(2)} mV`, hot: cs === 2 || cs === 4 },
        y: { text: `${vyMv.toFixed(2)} mV`, hot: cs === 3 || cs === 4 },
      },
      branches: {
        ix: { hot: cs === 4, dir: 'fwd' },
        id1: { hot: cs === 2 || cs === 4, dir: 'fwd' },
        iy: { hot: cs === 4, dir: 'fwd' },
      },
      elems: {
        cgs1: { hot: cgs1On && cs === 2, dim: !cgs1On },
        csb1: { hot: csb1On && cs === 2, dim: !csb1On },
        cgd1: { hot: cgd1On && cs === 2, dim: !cgd1On },
        cdb1: { hot: cdb1On && cs === 2, dim: !cdb1On },
        cgs2: { hot: cgs2On && cs === 3, dim: !cgs2On },
        cdb2: { hot: cdb2On && cs === 3, dim: !cdb2On },
      },
      ports: {
        load: { hot: cs === 3, ok: isDiode },
      },
    };
  },
};

module.exports = spec;
