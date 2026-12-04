// KHN Biquad Superposition & 3-Output Probe (probe archetype)
// Based on 1204 lecture (Lec7 s28-s30, Razavi Fig. 15.36)
const KHN_ADDER_SVG = [
  '<svg viewBox="0 0 540 290" role="img" aria-label="KHN 바이쿼드 가산기 중첩 해석 회로도">',
  '  <!-- Source mode selector chip -->',
  '  <g data-port="src">',
  '    <g class="port-chip">',
  '      <rect class="port-chip-bg" x="18" y="242" width="136" height="28" rx="6"/>',
  '      <text class="port-chip" x="86" y="260" text-anchor="middle">세 입력 모두</text>',
  '    </g>',
  '    <g data-port-view="all"></g>',
  '    <g data-port-view="vin_only"></g>',
  '    <g data-port-view="vy_only"></g>',
  '    <g data-port-view="vx_only"></g>',
  '  </g>',
  '  <!-- Top branch: V_Y -> R3 -> v_minus -->',
  '  <g data-causal-step="1">',
  '    <circle class="fig-dot" data-node="vy" data-node-color="red" cx="56" cy="108" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vy" data-node-color="red" x="34" y="112" text-anchor="end">V<tspan baseline-shift="sub" font-size="78%">Y</tspan></text>',
  '    <line class="fig-ink" x1="56" y1="108" x2="96" y2="108"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M96 108h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="127" y="90" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">3</tspan></text>',
  '    <line class="fig-ink" data-branch="i_r3" x1="152" y1="108" x2="246" y2="108"/>',
  '    <!-- Middle branch: V_in -> R4 -> v_plus -->',
  '    <circle class="fig-dot" data-node="vin" data-node-color="blue" cx="56" cy="176" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vin" data-node-color="blue" x="34" y="180" text-anchor="end">V<tspan baseline-shift="sub" font-size="78%">in</tspan></text>',
  '    <line class="fig-ink" x1="56" y1="176" x2="96" y2="176"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M96 176h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="127" y="158" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">4</tspan></text>',
  '    <line class="fig-ink" data-branch="i_r4" x1="152" y1="176" x2="246" y2="176"/>',
  '    <!-- Bottom branch: V_X -> R5 -> v_plus -->',
  '    <circle class="fig-dot" data-node="vx" data-node-color="blue" cx="56" cy="222" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vx" data-node-color="blue" x="34" y="226" text-anchor="end">V<tspan baseline-shift="sub" font-size="78%">X</tspan></text>',
  '    <line class="fig-ink" x1="56" y1="222" x2="96" y2="222"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M96 222h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="127" y="206" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">5</tspan></text>',
  '    <polyline class="fig-ink" data-branch="i_r5" points="152,222 246,222 246,176"/>',
  '  </g>',
  '  <!-- Virtual short nodes v_plus and v_minus -->',
  '  <g data-causal-step="2">',
  '    <circle class="fig-dot" data-node="vm" data-node-color="red" cx="246" cy="108" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vm" data-node-color="red" x="224" y="136" text-anchor="end">v<tspan baseline-shift="sub" font-size="78%">−</tspan></text>',
  '    <line class="fig-ink" x1="246" y1="108" x2="294" y2="108"/>',
  '    <circle class="fig-dot" data-node="vp" data-node-color="blue" cx="246" cy="176" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vp" data-node-color="blue" x="224" y="204" text-anchor="end">v<tspan baseline-shift="sub" font-size="78%">+</tspan></text>',
  '    <line class="fig-ink" x1="246" y1="176" x2="294" y2="176"/>',
  '  </g>',
  '  <!-- Op-amp and feedback R6 -->',
  '  <g data-causal-step="3">',
  '    <g class="sym" data-symbol="opamp">',
  '      <polygon class="fig-ink" points="294,88 294,196 382,142"/>',
  '      <text class="fig-text" x="308" y="113" text-anchor="middle">−</text>',
  '      <text class="fig-text" x="308" y="180" text-anchor="middle">+</text>',
  '    </g>',
  '    <polyline class="fig-ink" points="246,108 246,56 306,56"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M306 56h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="337" y="40" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">6</tspan></text>',
  '    <polyline class="fig-ink" data-branch="i_r6" points="362,56 446,56 446,142"/>',
  '    <line class="fig-ink" x1="382" y1="142" x2="494" y2="142"/>',
  '    <circle class="fig-dot" data-node="vout" data-node-color="red" cx="446" cy="142" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vout" data-node-color="red" x="494" y="166" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">out</tspan></text>',
  '  </g>',
  '  <!-- Static badge slots -->',
  '  <g data-badges>',
  '    <g data-badge-for="vm" transform="translate(150, 22)"></g>',
  '    <g data-badge-for="vp" transform="translate(274, 248)"></g>',
  '    <g data-badge-for="vout" transform="translate(466, 22)"></g>',
  '  </g>',
  '</svg>',
].join('\n');

const KHN_LOOP_SVG = [
  '<svg viewBox="0 0 640 310" role="img" aria-label="KHN 바이쿼드 전체 3출력 회로도">',
  '  <!-- Input V_in -> R4 -> opamp1 (+) -->',
  '  <g data-causal-step="1">',
  '    <circle class="fig-dot" data-node="vin" data-node-color="blue" cx="30" cy="186" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vin" data-node-color="blue" x="30" y="210" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">in</tspan></text>',
  '    <line class="fig-ink" x1="30" y1="186" x2="48" y2="186"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M48 186h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="70" y="168" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">4</tspan></text>',
  '    <line class="fig-ink" data-branch="b_in" x1="92" y1="186" x2="128" y2="186"/>',
  '    <circle class="fig-dot" cx="110" cy="186" r="3.5"/>',
  '  </g>',
  '  <!-- Stage 1: Adder -> V_out (HPF) -->',
  '  <g data-causal-step="2">',
  '    <g class="sym" data-symbol="opamp">',
  '      <polygon class="fig-ink" points="128,144 128,200 182,172"/>',
  '      <text class="fig-text" x="138" y="163" text-anchor="middle">−</text>',
  '      <text class="fig-text" x="138" y="191" text-anchor="middle">+</text>',
  '    </g>',
  '    <polyline class="fig-ink" points="128,158 110,158 110,114 134,114"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M134 114h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="156" y="98" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">6</tspan></text>',
  '    <polyline class="fig-ink" points="178,114 206,114 206,172"/>',
  '    <line class="fig-ink" data-branch="b_hp" x1="182" y1="172" x2="226" y2="172"/>',
  '    <circle class="fig-dot" data-node="vout" data-node-color="red" cx="206" cy="172" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vout" data-node-color="red" x="206" y="198" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">out</tspan></text>',
  '  </g>',
  '  <!-- Stage 2: First inverting integrator -> V_X (BPF) -->',
  '  <g data-causal-step="3">',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M226 172h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="248" y="156" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '    <line class="fig-ink" x1="270" y1="172" x2="306" y2="172"/>',
  '    <circle class="fig-dot" cx="288" cy="172" r="3.5"/>',
  '    <polyline class="fig-ink" points="288,172 288,114 330,114"/>',
  '    <g class="sym" data-symbol="capacitor">',
  '      <line class="fig-ink" x1="330" y1="102" x2="330" y2="126"/>',
  '      <line class="fig-ink" x1="339" y1="102" x2="339" y2="126"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="334" y="94" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '    <polyline class="fig-ink" points="339,114 388,114 388,184"/>',
  '    <g class="sym" data-symbol="opamp">',
  '      <polygon class="fig-ink" points="306,158 306,210 360,184"/>',
  '      <text class="fig-text" x="316" y="176" text-anchor="middle">−</text>',
  '      <text class="fig-text" x="316" y="201" text-anchor="middle">+</text>',
  '    </g>',
  '    <polyline class="fig-ink" points="306,198 294,198 294,216"/>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="285" y1="216" x2="303" y2="216"/>',
  '      <line class="fig-ink" x1="288" y1="221" x2="300" y2="221"/>',
  '    </g>',
  '    <line class="fig-ink" data-branch="b_bp" x1="360" y1="184" x2="412" y2="184"/>',
  '    <circle class="fig-dot" data-node="vx" data-node-color="blue" cx="388" cy="184" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vx" data-node-color="blue" x="364" y="220" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">X</tspan></text>',
  '  </g>',
  '  <!-- Stage 3: Second inverting integrator -> V_Y (LPF) -->',
  '  <g data-causal-step="4">',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M412 184h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="434" y="168" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    <line class="fig-ink" x1="456" y1="184" x2="492" y2="184"/>',
  '    <circle class="fig-dot" cx="474" cy="184" r="3.5"/>',
  '    <polyline class="fig-ink" points="474,184 474,114 516,114"/>',
  '    <g class="sym" data-symbol="capacitor">',
  '      <line class="fig-ink" x1="516" y1="102" x2="516" y2="126"/>',
  '      <line class="fig-ink" x1="525" y1="102" x2="525" y2="126"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="520" y="94" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    <polyline class="fig-ink" points="525,114 576,114 576,196"/>',
  '    <g class="sym" data-symbol="opamp">',
  '      <polygon class="fig-ink" points="492,170 492,222 546,196"/>',
  '      <text class="fig-text" x="502" y="188" text-anchor="middle">−</text>',
  '      <text class="fig-text" x="502" y="213" text-anchor="middle">+</text>',
  '    </g>',
  '    <polyline class="fig-ink" points="492,210 480,210 480,228"/>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="471" y1="228" x2="489" y2="228"/>',
  '      <line class="fig-ink" x1="474" y1="233" x2="486" y2="233"/>',
  '    </g>',
  '    <line class="fig-ink" data-branch="b_lp" x1="546" y1="196" x2="612" y2="196"/>',
  '    <circle class="fig-dot" data-node="vy" data-node-color="red" cx="576" cy="196" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vy" data-node-color="red" x="606" y="218" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">Y</tspan></text>',
  '  </g>',
  '  <!-- Feedback paths R3 (top, Y to opamp1 -) and R5 (bottom, X to opamp1 +) -->',
  '  <g data-causal-step="5">',
  '    <polyline class="fig-ink" data-branch="b_fb_y" points="576,114 576,62 356,62"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M312 62h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="334" y="46" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">3</tspan></text>',
  '    <polyline class="fig-ink" points="312,62 110,62 110,114"/>',
  '    <polyline class="fig-ink" data-branch="b_fb_x" points="388,184 388,262 272,262"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M228 262h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="250" y="286" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">5</tspan></text>',
  '    <polyline class="fig-ink" points="228,262 110,262 110,186"/>',
  '  </g>',
  '  <!-- Static badge slots -->',
  '  <g data-badges>',
  '    <g data-badge-for="vin" transform="translate(64, 22)"></g>',
  '    <g data-badge-for="vout" transform="translate(206, 22)"></g>',
  '    <g data-badge-for="vx" transform="translate(432, 22)"></g>',
  '    <g data-badge-for="vy" transform="translate(566, 22)"></g>',
  '  </g>',
  '</svg>',
].join('\n');

function addOpAmp(elements, idPrefix, vp, vn, out) {
  elements.push(
    { id: `${idPrefix}_gm`, type: 'vccs', n1: '0', n2: out, cp: vp, cn: vn, gm: 1e6 },
    { id: `${idPrefix}_ro`, type: 'R', n1: out, n2: '0', value: 1 },
  );
}

const spec = {
  id: 'ec2-1204-khn-probe',
  title: 'KHN 바이쿼드 중첩과 3출력 프로브',
  archetype: 'probe',
  modes: [
    {
      key: 'adder',
      label: '가산기 중첩',
      svg: KHN_ADDER_SVG,
      ariaLabel: 'KHN 바이쿼드 가산기 중첩 해석 회로도',
      viewBox: '0 0 540 290',
    },
    {
      key: 'loop',
      label: '3출력 전체 루프',
      svg: KHN_LOOP_SVG,
      ariaLabel: 'KHN 바이쿼드 전체 3출력 회로도',
      viewBox: '0 0 640 310',
    },
  ],
  predict: {
    mode: 'adder',
    prompt: '$R_3=R_6$, $R_4=R_5$이고 $V_{\\text{in}} = 1\\text{ V}$만 켠 상태($V_X=V_Y=0$)에서 op amp의 반전 단자 전압 $v_-$는 얼마일까요?',
    options: [
      { id: 'zero', label: '0 V (V_Y가 0이라 가상 접지)' },
      { id: 'half', label: '0.5 V (가상 단락으로 v_+를 따라감)' },
      { id: 'one', label: '1.0 V (V_in과 같음)' },
    ],
    answerId: 'half',
    explain: '$V_Y=0$이어도 $0\\text{ V}$인 곳은 $R_3$의 왼쪽 끝뿐이에요. op amp 반전 단자 $v_-$는 가상 단락으로 $v_+ = \\frac{R_5}{R_4+R_5}V_{\\text{in}} = 0.5\\text{ V}$를 따라가요.',
    check: {
      after: { params: { vin: 1, vx: 1, vy: 1, r5r4: 1, r6r3: 1 }, ports: { src: 'vin_only' }, causalStep: 2 },
      tiles: ['vm_tile', 'vout_tile'],
    },
  },
  params: [
    { key: 'vin', label: '입력 V_in', min: -2, max: 2, step: 0.5, unit: 'V', def: 1, mode: 'adder' },
    { key: 'vx', label: '적분기1 출력 V_X', min: -2, max: 2, step: 0.5, unit: 'V', def: 1, mode: 'adder' },
    { key: 'vy', label: '적분기2 출력 V_Y', min: -2, max: 2, step: 0.5, unit: 'V', def: 1, mode: 'adder' },
    { key: 'r5r4', label: '저항비 R5/R4 (Q 조절)', min: 0.5, max: 9, step: 0.5, unit: '', def: 1 },
    { key: 'r6r3', label: '저항비 R6/R3 (ω_n 조절)', min: 0.25, max: 4, step: 0.25, unit: '', def: 1 },
    { key: 'freq', label: '시험 주파수 f', min: 0.2, max: 16, step: 0.01, unit: 'kHz', def: 1.59, scale: 'log', mode: 'loop', format: (v) => `${Number(v).toFixed(2)} kHz` },
  ],
  ports: [
    {
      id: 'src',
      label: '중첩 입력 선택',
      mode: 'adder',
      options: [
        { id: 'all', label: '세 입력 모두 켜기', shortLabel: '세 입력 모두' },
        { id: 'vin_only', label: 'V_in만 켜기 (V_X=V_Y=0)', shortLabel: 'V_in만 켜기' },
        { id: 'vy_only', label: 'V_Y만 켜기 (V_in=V_X=0)', shortLabel: 'V_Y만 켜기' },
        { id: 'vx_only', label: 'V_X만 켜기 (V_in=V_Y=0)', shortLabel: 'V_X만 켜기' },
      ],
      def: 'all',
      answer: 'all',
    },
  ],
  causalSteps: [
    { id: 1, label: '활성 입력 인가', detail: '선택된 입력이 R3·R4·R5로 들어옵니다.', mode: 'adder' },
    { id: 2, label: '분압과 가상 단락', detail: 'v_+가 R4–R5 분압으로 정해지고 v_-가 v_+를 따라갑니다.', mode: 'adder' },
    { id: 3, label: '가산기 출력 결정', detail: 'R3와 R6 전류가 같아져 V_out이 결정됩니다.', mode: 'adder' },
    { id: 1, label: '입력 V_in 인가', detail: 'V_in이 R4를 거쳐 가산기 (+) 단자로 들어옵니다.', mode: 'loop' },
    { id: 2, label: '고역 통과 V_out', detail: '가산기 출력 V_out은 분자가 s²인 고역 통과 신호입니다.', mode: 'loop' },
    { id: 3, label: '대역 통과 V_X', detail: '첫 반전 적분기를 지나 부호가 뒤집히고 s가 하나 줄어듭니다.', mode: 'loop' },
    { id: 4, label: '저역 통과 V_Y', detail: '둘째 반전 적분기를 지나 부호가 +로 돌아오고 상수 분자가 됩니다.', mode: 'loop' },
    { id: 5, label: 'R5·R3 귀환 합류', detail: 'V_X는 R5로, V_Y는 R3로 되돌아와 2차 공진 루프를 완성합니다.', mode: 'loop' },
  ],
  presets: [
    { id: 'adder_vin', label: 'V_in만 켜기', mode: 'adder', params: { vin: 1, vx: 1, vy: 1, r5r4: 1, r6r3: 1 }, ports: { src: 'vin_only' } },
    { id: 'adder_vy', label: 'V_Y만 켜기', mode: 'adder', params: { vin: 1, vx: 1, vy: 1, r5r4: 1, r6r3: 1 }, ports: { src: 'vy_only' } },
    { id: 'adder_all', label: '세 입력 중첩', mode: 'adder', params: { vin: 1, vx: 1, vy: 1, r5r4: 1, r6r3: 1 }, ports: { src: 'all' } },
    { id: 'loop_q1', label: '기본 Q=1 (f=f_n)', mode: 'loop', params: { r5r4: 1, r6r3: 1, freq: 1.59 } },
    { id: 'loop_q5', label: '높은 Q=5 (R5/R4=9)', mode: 'loop', params: { r5r4: 9, r6r3: 1, freq: 1.59 } },
    { id: 'loop_lowf', label: '저주파 (LPF 우세)', mode: 'loop', params: { r5r4: 1, r6r3: 1, freq: 0.25 } },
    { id: 'loop_highf', label: '고주파 (HPF 우세)', mode: 'loop', params: { r5r4: 1, r6r3: 1, freq: 10.0 } },
  ],
  toggles: [['labels', '노드 배지', true]],
  mistakes: {
    adder: [
      {
        title: 'V_Y=0일 때 반전 단자 v_-를 접지(0 V)로 착각',
        text: '0 V로 묶이는 곳은 $R_3$ 왼쪽 끝($V_Y$)이에요. $V_{\\text{in}}$이나 $V_X$가 켜져 있으면 가상 단락 때문에 $v_- = v_+ \\ne 0$이에요.',
      },
      {
        title: 'V_in과 V_X의 분압 분자를 반대로 쓰기',
        text: '$V_{\\text{in}}$은 $R_4$를 지나므로 분압이 $\\frac{R_5}{R_4+R_5}$이고, $V_X$는 $R_5$를 지나므로 $\\frac{R_4}{R_4+R_5}$예요.',
      },
      {
        title: 'V_Y 기여에 비반전 이득을 곱하는 실수',
        text: '$V_Y$는 $(-)$ 단자로 들어가고 $V_{\\text{in}}=V_X=0$일 때 $v_+=0$이므로 반전 이득 $-R_6/R_3$만 곱해요.',
      },
    ],
    loop: [
      {
        title: '교재 식(15.103)처럼 (1 + R6/R3) 인수를 빼먹기',
        text: '$\\frac{\\omega_n}{Q} = \\frac{R_4}{R_4+R_5}\\cdot\\frac{1}{R_1C_1}\\left(1+\\frac{R_6}{R_3}\\right)$예요. $V_X$가 비반전 이득을 받으므로 $(1+R_6/R_3)$가 반드시 붙어요.',
      },
      {
        title: 'R5/R4를 바꾸면 ω_n도 변한다고 오해',
        text: '$\\omega_n^2 = \\frac{R_6}{R_3}\\cdot\\frac{1}{R_1R_2C_1C_2}$에는 $R_4, R_5$가 없어요. 그래서 $R_5/R_4$로 $Q$만 독립적으로 조절해요.',
      },
      {
        title: 'V_X(BPF)와 V_Y(LPF)의 위상·부호 혼동',
        text: '반전 적분기를 한 번 지난 $V_X$는 $-$ 부호, 두 번 지난 $V_Y$는 다시 $+$ 부호예요.',
      },
    ],
  },
  evaluate(state, mna) {
    const r5r4 = Number(state.params.r5r4);
    const r6r3 = Number(state.params.r6r3);
    const R3 = 10e3;
    const R6 = r6r3 * R3;
    const R4 = 10e3;
    const R5 = r5r4 * R4;

    if (state.mode === 'adder') {
      const srcMode = state.ports.src || 'all';
      const vin = srcMode === 'all' || srcMode === 'vin_only' ? Number(state.params.vin) : 0;
      const vx = srcMode === 'all' || srcMode === 'vx_only' ? Number(state.params.vx) : 0;
      const vy = srcMode === 'all' || srcMode === 'vy_only' ? Number(state.params.vy) : 0;

      const elements = [
        { id: 'vs_in', type: 'vsrc', n1: 'vin', n2: '0', value: vin },
        { id: 'vs_x', type: 'vsrc', n1: 'vx', n2: '0', value: vx },
        { id: 'vs_y', type: 'vsrc', n1: 'vy', n2: '0', value: vy },
        { id: 'r4', type: 'R', n1: 'vin', n2: 'vp', value: R4 },
        { id: 'r5', type: 'R', n1: 'vx', n2: 'vp', value: R5 },
        { id: 'r3', type: 'R', n1: 'vy', n2: 'vm', value: R3 },
        { id: 'r6', type: 'R', n1: 'vm', n2: 'vout', value: R6 },
      ];
      addOpAmp(elements, 'oa1', 'vp', 'vm', 'vout');

      const solved = mna.solveCircuit({ ground: '0', elements }, { freqHz: 0 });
      if (!solved.ok) {
        return {
          tiles: [{ id: 'vout_tile', label: '상태', val: '오류' }],
          diagnosis: { kind: 'bad', title: '해석 오류', text: solved.reason },
        };
      }

      const vPlus = solved.nodes.vp.re;
      const vMinus = solved.nodes.vm.re;
      const vOut = solved.nodes.vout.re;
      const nonInvGain = 1 + r6r3;

      let diag;
      if (srcMode === 'vin_only') {
        diag = {
          kind: 'info',
          title: 'V_in만 켠 중첩 단계',
          text: `$V_Y=0$이지만 반전 단자 $v_- = ${vMinus.toFixed(2)}\\text{ V}$는 접지가 아니라 가상 단락으로 $v_+$를 따라가요. 분압 뒤 비반전 이득 $(1+R_6/R_3) = ${nonInvGain.toFixed(2)}$배가 곱해져요.`,
        };
      } else if (srcMode === 'vy_only') {
        diag = {
          kind: 'ok',
          title: 'V_Y만 켠 중첩 단계',
          text: `$V_{\\text{in}}=V_X=0$이라 $v_+ = v_- = 0\\text{ V}$(가상 접지)가 되고, 단순 반전 이득 $-R_6/R_3 = -${r6r3.toFixed(2)}$배가 걸려요.`,
        };
      } else if (srcMode === 'vx_only') {
        diag = {
          kind: 'info',
          title: 'V_X만 켠 중첩 단계',
          text: `$V_X$가 $R_5$–$R_4$로 분압되어 $v_+ = v_- = ${vMinus.toFixed(2)}\\text{ V}$가 되고 비반전 이득 ${nonInvGain.toFixed(2)}배를 받아요.`,
        };
      } else {
        diag = {
          kind: 'ok',
          title: '세 입력 중첩 합산',
          text: `세 입력의 개별 기여를 더한 결과 $V_{\\text{out}} = ${vOut.toFixed(2)}\\text{ V}$예요. 각 입력을 따로 켜서 합이 일치하는지 확인해 보세요.`,
        };
      }

      return {
        tiles: [
          { id: 'vm_tile', label: '단자 전압 v− (=v+)', val: `${vMinus.toFixed(2)} V` },
          { id: 'vout_tile', label: '가산기 출력 V_out', val: `${vOut.toFixed(2)} V` },
          { id: 'gain_tile', label: '비반전 이득 1+R6/R3', val: `${nonInvGain.toFixed(2)} V/V` },
        ],
        diagnosis: diag,
        formula: '$$\\begin{aligned}V_{\\text{out}} &= \\left(1+\\frac{R_6}{R_3}\\right)\\frac{R_5 V_{\\text{in}} + R_4 V_X}{R_4+R_5}\\\\ &\\quad - \\frac{R_6}{R_3}V_Y\\end{aligned}$$',
        summary: `현재 $V_{\\text{in}}=${vin.toFixed(1)}\\text{ V}$, $V_X=${vx.toFixed(1)}\\text{ V}$, $V_Y=${vy.toFixed(1)}\\text{ V}$일 때 $v_+ = v_- = ${vMinus.toFixed(2)}\\text{ V}$, 출력 $V_{\\text{out}} = ${vOut.toFixed(2)}\\text{ V}$예요.`,
        nodes: {
          vin: { v: Number(vin.toFixed(2)), unit: 'V', dim: srcMode !== 'all' && srcMode !== 'vin_only', hot: state.causalStep === 1 && (srcMode === 'all' || srcMode === 'vin_only') },
          vx: { v: Number(vx.toFixed(2)), unit: 'V', dim: srcMode !== 'all' && srcMode !== 'vx_only', hot: state.causalStep === 1 && (srcMode === 'all' || srcMode === 'vx_only') },
          vy: { v: Number(vy.toFixed(2)), unit: 'V', dim: srcMode !== 'all' && srcMode !== 'vy_only', hot: state.causalStep === 1 && (srcMode === 'all' || srcMode === 'vy_only') },
          vp: { v: Number(vPlus.toFixed(2)), unit: 'V', hot: state.causalStep === 2 },
          vm: { v: Number(vMinus.toFixed(2)), unit: 'V', hot: state.causalStep === 2 },
          vout: { v: Number(vOut.toFixed(2)), unit: 'V', hot: state.causalStep === 3 },
        },
        branches: {
          i_r3: { hot: state.causalStep === 1 || state.causalStep === 3, dim: srcMode !== 'all' && srcMode !== 'vy_only' && Math.abs(vMinus) < 1e-6 },
          i_r4: { hot: state.causalStep === 1, dim: srcMode === 'vy_only' },
          i_r5: { hot: state.causalStep === 1, dim: srcMode === 'vy_only' },
          i_r6: { hot: state.causalStep === 3 },
        },
        ports: {
          src: { hot: srcMode !== 'all' },
        },
      };
    }

    // Mode 2: Full 3-output KHN loop (AC MNA)
    const R1 = 10e3;
    const R2 = 10e3;
    const C1 = 10e-9;
    const C2 = 10e-9;
    const freqKHz = Number(state.params.freq);
    const freqHz = freqKHz * 1000;

    const elements = [
      { id: 'vs_in', type: 'vsrc', n1: 'vin', n2: '0', value: 1 },
      { id: 'r4', type: 'R', n1: 'vin', n2: 'vp1', value: R4 },
      { id: 'r5', type: 'R', n1: 'vx', n2: 'vp1', value: R5 },
      { id: 'r3', type: 'R', n1: 'vy', n2: 'vm1', value: R3 },
      { id: 'r6', type: 'R', n1: 'vm1', n2: 'vout', value: R6 },
      { id: 'r1', type: 'R', n1: 'vout', n2: 'vm2', value: R1 },
      { id: 'c1', type: 'C', n1: 'vm2', n2: 'vx', value: C1 },
      { id: 'r2', type: 'R', n1: 'vx', n2: 'vm3', value: R2 },
      { id: 'c2', type: 'C', n1: 'vm3', n2: 'vy', value: C2 },
    ];
    addOpAmp(elements, 'oa1', 'vp1', 'vm1', 'vout');
    addOpAmp(elements, 'oa2', '0', 'vm2', 'vx');
    addOpAmp(elements, 'oa3', '0', 'vm3', 'vy');

    const solved = mna.solveCircuit({ ground: '0', elements }, { freqHz });
    if (!solved.ok) {
      return {
        tiles: [{ id: 'wn_tile', label: '상태', val: '오류' }],
        diagnosis: { kind: 'bad', title: '해석 오류', text: solved.reason },
      };
    }

    const wn = Math.sqrt(r6r3) / (R1 * C1);
    const fnKHz = wn / (2 * Math.PI * 1000);
    const Q = ((1 + r5r4) * Math.sqrt(r6r3)) / (1 + r6r3);
    const alpha = (r5r4 / (1 + r5r4)) * (1 + r6r3);

    const hpMag = solved.nodes.vout.mag;
    const bpMag = solved.nodes.vx.mag;
    const lpMag = solved.nodes.vy.mag;

    let dominant;
    if (freqKHz < fnKHz * 0.6) {
      dominant = '저주파 구간이라 두 번 적분한 저역 통과 출력 $V_Y$가 우세하고 고역 통과 $V_{\\text{out}}$은 작아요.';
    } else if (freqKHz > fnKHz * 1.6) {
      dominant = '고주파 구간이라 가산기 출력 $V_{\\text{out}}$(고역 통과)이 통과대역 이득 $\\alpha$에 수렴하고 $V_Y$는 감쇠해요.';
    } else {
      dominant = '고유 주파수 $f_n$ 부근이라 대역 통과 $V_X$가 최대에 가까워지고, $Q$가 클수록 세 출력 모두 날카롭게 솟아요.';
    }

    return {
      tiles: [
        { id: 'wn_tile', label: '고유 주파수 f_n', val: `${fnKHz.toFixed(2)} kHz` },
        { id: 'q_tile', label: 'Q 계수', val: Q.toFixed(2) },
        { id: 'alpha_tile', label: 'HPF 통과대역 α', val: `${alpha.toFixed(2)} V/V` },
      ],
      diagnosis: {
        kind: 'ok',
        title: `세 출력 동시 관측 (f = ${freqKHz.toFixed(2)} kHz)`,
        text: `${dominant} $R_5/R_4$를 바꿔도 $f_n = ${fnKHz.toFixed(2)}\\text{ kHz}$는 변하지 않고 $Q$만 독립적으로 바뀌어요.`,
      },
      formula: '$$\\begin{aligned}\\omega_n^2 &= \\frac{R_6}{R_3}\\frac{1}{R_1R_2C_1C_2}\\\\ \\frac{\\omega_n}{Q} &= \\frac{R_4}{R_4+R_5}\\frac{1}{R_1C_1}\\left(1+\\frac{R_6}{R_3}\\right)\\end{aligned}$$',
      summary: `$|V_{\\text{out}}|$(HPF) $= ${hpMag.toFixed(2)}\\text{ V}$, $|V_X|$(BPF) $= ${bpMag.toFixed(2)}\\text{ V}$, $|V_Y|$(LPF) $= ${lpMag.toFixed(2)}\\text{ V}$예요(이상적 op amp 선형 소신호 모델).`,
      nodes: {
        vin: { v: 1.0, unit: 'V', hot: state.causalStep === 1 },
        vout: { v: Number(hpMag.toFixed(2)), unit: 'V', hot: state.causalStep === 2 },
        vx: { v: Number(bpMag.toFixed(2)), unit: 'V', hot: state.causalStep === 3 },
        vy: { v: Number(lpMag.toFixed(2)), unit: 'V', hot: state.causalStep === 4 },
      },
      branches: {
        b_in: { hot: state.causalStep === 1 },
        b_hp: { hot: state.causalStep === 2 },
        b_bp: { hot: state.causalStep === 3 },
        b_lp: { hot: state.causalStep === 4 },
        b_fb_x: { hot: state.causalStep === 5 },
        b_fb_y: { hot: state.causalStep === 5 },
      },
    };
  },
};

module.exports = spec;
