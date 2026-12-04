// Tow-Thomas Biquad Feedback & Sign Assembly Bench (bench archetype)
// Based on 1204 lecture (Lec7 s31-s34, Razavi Fig. 15.37 / Ex. 15.20)
const TT_BENCH_SVG = [
  '<svg viewBox="0 0 640 320" role="img" aria-label="Tow-Thomas 바이쿼드 귀환 및 반전기 결선 회로도">',
  '  <!-- Top feedback wire X -> R4 -> virtual ground vm1 -->',
  '  <g data-causal-step="1">',
  '    <circle class="fig-dot" data-node="vin" data-node-color="blue" cx="28" cy="196" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vin" data-node-color="blue" x="28" y="220" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">in</tspan></text>',
  '    <line class="fig-ink" x1="28" y1="196" x2="48" y2="196"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M48 196h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="70" y="178" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '    <line class="fig-ink" data-branch="b_in" x1="92" y1="196" x2="140" y2="196"/>',
  '    <circle class="fig-dot" cx="116" cy="196" r="3.5"/>',
  '  </g>',
  '  <!-- Port 1: First op-amp feedback (fb1: R3||C1, R3 only, or open) -->',
  '  <g data-causal-step="2">',
  '    <polyline class="fig-ink" points="116,196 116,120 144,120"/>',
  '    <polyline class="fig-ink" points="236,120 260,120 260,208"/>',
  '    <g data-port="fb1">',
  '      <g class="port-chip">',
  '        <rect class="port-chip-bg" x="144" y="106" width="92" height="28" rx="6"/>',
  '        <text class="port-chip" x="190" y="124" text-anchor="middle">R3 ∥ C1</text>',
  '      </g>',
  '      <g data-port-view="rc_par"></g>',
  '      <g data-port-view="r_only"></g>',
  '      <g data-port-view="open"></g>',
  '    </g>',
  '    <g class="sym" data-symbol="opamp">',
  '      <polygon class="fig-ink" points="140,182 140,234 198,208"/>',
  '      <text class="fig-text" x="150" y="200" text-anchor="middle">−</text>',
  '      <text class="fig-text" x="150" y="225" text-anchor="middle">+</text>',
  '    </g>',
  '    <polyline class="fig-ink" points="140,222 126,222 126,244"/>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="117" y1="244" x2="135" y2="244"/>',
  '      <line class="fig-ink" x1="120" y1="249" x2="132" y2="249"/>',
  '    </g>',
  '    <line class="fig-ink" data-branch="b_bp" x1="198" y1="208" x2="284" y2="208"/>',
  '    <circle class="fig-dot" data-node="vout" data-node-color="blue" cx="260" cy="208" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vout" data-node-color="blue" x="260" y="234" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">out</tspan></text>',
  '  </g>',
  '  <!-- Stage 2: Second inverting integrator (R2, C2 -> Y) -->',
  '  <g data-causal-step="3">',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M284 208h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="306" y="190" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    <line class="fig-ink" x1="328" y1="208" x2="366" y2="208"/>',
  '    <circle class="fig-dot" cx="348" cy="208" r="3.5"/>',
  '    <polyline class="fig-ink" points="348,208 348,142 390,142"/>',
  '    <g class="sym" data-symbol="capacitor">',
  '      <line class="fig-ink" x1="390" y1="130" x2="390" y2="154"/>',
  '      <line class="fig-ink" x1="399" y1="130" x2="399" y2="154"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="394" y="122" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    <polyline class="fig-ink" points="399,142 446,142 446,220"/>',
  '    <g class="sym" data-symbol="opamp">',
  '      <polygon class="fig-ink" points="366,194 366,246 422,220"/>',
  '      <text class="fig-text" x="376" y="212" text-anchor="middle">−</text>',
  '      <text class="fig-text" x="376" y="237" text-anchor="middle">+</text>',
  '    </g>',
  '    <polyline class="fig-ink" points="366,234 352,234 352,256"/>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="343" y1="256" x2="361" y2="256"/>',
  '      <line class="fig-ink" x1="346" y1="261" x2="358" y2="261"/>',
  '    </g>',
  '    <line class="fig-ink" data-branch="b_lp" x1="422" y1="220" x2="482" y2="220"/>',
  '    <circle class="fig-dot" data-node="vy" data-node-color="blue" cx="446" cy="220" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vy" data-node-color="blue" x="446" y="246" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">Y</tspan></text>',
  '  </g>',
  '  <!-- Port 2: Return inverter (-1 inverter, direct wire, or open) & R4 feedback -->',
  '  <g data-causal-step="4">',
  '    <g data-port="inv">',
  '      <g class="port-chip">',
  '        <rect class="port-chip-bg" x="482" y="206" width="88" height="28" rx="6"/>',
  '        <text class="port-chip" x="526" y="224" text-anchor="middle">−1 반전기</text>',
  '      </g>',
  '      <g data-port-view="neg1"></g>',
  '      <g data-port-view="direct"></g>',
  '      <g data-port-view="open"></g>',
  '    </g>',
  '    <line class="fig-ink" x1="570" y1="220" x2="604" y2="220"/>',
  '    <circle class="fig-dot" data-node="vx" data-node-color="red" cx="604" cy="220" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="vx" data-node-color="red" x="604" y="246" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">X</tspan></text>',
  '    <polyline class="fig-ink" data-branch="b_fb" points="604,220 604,64 388,64"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M344 64h4l3-6 5 12 5-12 5 12 5-12 5 12 3-6h4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="366" y="48" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">4</tspan></text>',
  '    <polyline class="fig-ink" points="344,64 116,64 116,120"/>',
  '  </g>',
  '  <!-- Static badge slots -->',
  '  <g data-badges>',
  '    <g data-badge-for="vin" transform="translate(64, 22)"></g>',
  '    <g data-badge-for="vout" transform="translate(228, 22)"></g>',
  '    <g data-badge-for="vy" transform="translate(466, 22)"></g>',
  '    <g data-badge-for="vx" transform="translate(574, 286)"></g>',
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
  id: 'ec2-1204-tow-thomas-bench',
  title: 'Tow-Thomas 바이쿼드 귀환 결선 벤치',
  archetype: 'bench',
  modes: [
    {
      key: 'tt_bench',
      label: 'Tow-Thomas 결선',
      svg: TT_BENCH_SVG,
      ariaLabel: 'Tow-Thomas 바이쿼드 귀환 및 반전기 결선 회로도',
      viewBox: '0 0 640 320',
    },
  ],
  predict: {
    mode: 'tt_bench',
    prompt: '정상 Tow-Thomas 회로에서 다른 소자는 그대로 두고 $R_3$만 $20\\text{ k}\\Omega$에서 $40\\text{ k}\\Omega$으로 2배 키우면 $\\omega_n$과 $Q$는 어떻게 될까요?',
    options: [
      { id: 'q2', label: 'ω_n 그대로, Q가 2배' },
      { id: 'both2', label: 'ω_n과 Q 모두 2배' },
      { id: 'qhalf', label: 'ω_n 그대로, Q가 절반' },
    ],
    answerId: 'q2',
    explain: '$\\omega_n = \\frac{1}{\\sqrt{R_2R_4C_1C_2}}$에는 $R_3$가 없고, $Q = R_3\\sqrt{\\frac{C_1}{R_2R_4C_2}}$는 $R_3$에 비례해요. 그래서 $R_3$를 2배로 키우면 $f_n$은 그대로이고 $Q$만 2배가 돼요.',
    check: {
      before: { ports: { fb1: 'rc_par', inv: 'neg1' }, params: { r3: 20, r4: 10, freq: 1.59 } },
      after: { ports: { fb1: 'rc_par', inv: 'neg1' }, params: { r3: 40, r4: 10, freq: 1.59 } },
      tiles: ['fn_tile', 'q_tile'],
    },
  },
  params: [
    { key: 'r3', label: '귀환 저항 R3 (Q 조절)', min: 5, max: 50, step: 5, unit: 'kΩ', def: 20 },
    { key: 'r4', label: '되돌림 저항 R4 (ω_n 조절)', min: 5, max: 40, step: 5, unit: 'kΩ', def: 10 },
    { key: 'freq', label: '시험 주파수 f', min: 0.2, max: 16, step: 0.01, unit: 'kHz', def: 1.59, scale: 'log', format: (v) => `${Number(v).toFixed(2)} kHz` },
  ],
  ports: [
    {
      id: 'fb1',
      label: '첫 op amp 귀환 소자',
      options: [
        { id: 'rc_par', label: 'R3 ∥ C1 (손실 적분기)', shortLabel: 'R3 ∥ C1' },
        { id: 'r_only', label: 'R3만 연결 (단순 가산기)', shortLabel: 'R3만 연결' },
        { id: 'open', label: '개방 (귀환 끊김)', shortLabel: '개방' },
      ],
      def: 'rc_par',
      answer: 'rc_par',
      badOption: 'open',
    },
    {
      id: 'inv',
      label: '되돌림 경로 반전기',
      options: [
        { id: 'neg1', label: '−1 반전기 (반전 총 2회)', shortLabel: '−1 반전기' },
        { id: 'direct', label: '반전기 생략 (직결, 반전 1회)', shortLabel: '직결 (생략)' },
        { id: 'open', label: '되돌림 경로 개방', shortLabel: '경로 개방' },
      ],
      def: 'neg1',
      answer: 'neg1',
      badOption: 'direct',
    },
  ],
  causalSteps: [
    { id: 1, label: '가상 접지 전류 합류', detail: 'V_in/R1과 V_X/R4가 첫 op amp 반전 단자에서 모입니다.' },
    { id: 2, label: '손실 적분기 V_out (BPF)', detail: 'R3∥C1 귀환이 더하기와 적분을 함께 해 대역 통과 출력을 만듭니다.' },
    { id: 3, label: '둘째 적분기 V_Y (LPF)', detail: 'R2·C2 반전 적분기를 한 번 더 지나 저역 통과 출력이 됩니다.' },
    { id: 4, label: '−1 반전기 귀환', detail: 'V_X = −V_Y로 부호를 맞춰 R4로 음귀환을 완성합니다.' },
  ],
  presets: [
    { id: 'correct', label: '정상 결선 (Q=2)', ports: { fb1: 'rc_par', inv: 'neg1' }, params: { r3: 20, r4: 10, freq: 1.59 } },
    { id: 'tune_q', label: 'R3=40 kΩ (Q만 2배)', ports: { fb1: 'rc_par', inv: 'neg1' }, params: { r3: 40, r4: 10, freq: 1.59 } },
    { id: 'no_inv', label: '오조립: 반전기 생략', ports: { fb1: 'rc_par', inv: 'direct' }, params: { r3: 20, r4: 10, freq: 1.59 } },
    { id: 'open_fb', label: '오조립: 첫 단 귀환 개방', ports: { fb1: 'open', inv: 'neg1' }, params: { r3: 20, r4: 10, freq: 1.59 } },
  ],
  toggles: [['labels', '노드 배지', true]],
  mistakes: {
    tt_bench: [
      {
        title: '−1 반전기를 생략해도 op amp만 아끼고 동작한다는 착각',
        text: '반전기를 빼면 루프 반전이 1번으로 줄어 분모 상수항 부호가 $-\\omega_n^2$로 뒤집혀요. 양귀환 우반면 실수 극점이 생겨 필터가 아니라 발산(래치업)해요.',
      },
      {
        title: 'R3를 바꾸면 ω_n도 바뀐다고 오해',
        text: '$\\omega_n = 1/\\sqrt{R_2R_4C_1C_2}$에는 $R_3$가 없어요. $R_2$나 $R_4$로 $\\omega_n$을 먼저 맞추고 $R_3$로 $Q$만 독립적으로 조절해요.',
      },
      {
        title: 'Tow-Thomas에서도 고역 통과 출력을 뽑을 수 있다고 생각',
        text: '가산기와 첫 적분기를 합치면서 중간 노드가 사라져 고역 통과 출력은 없어요. $V_{\\text{out}}$은 대역 통과, $V_Y$는 저역 통과예요.',
      },
    ],
  },
  evaluate(state, mna) {
    const fb1 = state.ports.fb1 || 'rc_par';
    const inv = state.ports.inv || 'neg1';
    const R1 = 10e3;
    const R2 = 10e3;
    const R3 = Number(state.params.r3) * 1000;
    const R4 = Number(state.params.r4) * 1000;
    const C1 = 10e-9;
    const C2 = 10e-9;
    const freqKHz = Number(state.params.freq);
    const freqHz = freqKHz * 1000;

    // If fb1 is open, the first ideal op-amp has no local feedback (singular/rail saturation).
    if (fb1 === 'open') {
      return {
        tiles: [
          { id: 'fn_tile', label: '고유 주파수 f_n', val: '해석 불가' },
          { id: 'q_tile', label: 'Q 계수', val: '귀환 끊김' },
          { id: 'gain_tile', label: '루프 상태', val: '특이 (개방)' },
        ],
        diagnosis: {
          kind: 'bad',
          singular: true,
          title: '오조립: 첫 op amp 귀환 개방 (특이 회로)',
          text: '첫 단의 $R_3\\parallel C_1$ 귀환이 열리면 이상적 op amp의 반전 입력에 음귀환 경로가 사라져 가상 접지가 성립하지 않고 출력이 전원 레일로 포화해요.',
        },
        formula: '$$\\begin{aligned}Z_{\\text{fb1}} &\\to \\infty\\\\ &\\implies \\text{가상 접지 붕괴}\\end{aligned}$$',
        summary: '첫 단 귀환 포트에서 `R3 ∥ C1`을 선택해 손실 적분기 귀환을 복구해 보세요.',
        nodes: {
          vin: { v: 1.0, unit: 'V', hot: state.causalStep === 1 },
          vout: { text: '포화', bad: true },
          vy: { text: '포화', bad: true },
          vx: { text: '포화', bad: true },
        },
        branches: {
          b_in: { bad: true },
          b_bp: { bad: true },
          b_lp: { dim: true },
          b_fb: { dim: true },
        },
        ports: {
          fb1: { bad: true },
          inv: { ok: inv === 'neg1', bad: inv === 'direct' },
        },
      };
    }

    const elements = [
      { id: 'vs_in', type: 'vsrc', n1: 'vin', n2: '0', value: 1 },
      { id: 'r1', type: 'R', n1: 'vin', n2: 'vm1', value: R1 },
      { id: 'r3', type: 'R', n1: 'vm1', n2: 'vout', value: R3 },
      fb1 === 'rc_par'
        ? { id: 'c1', type: 'C', n1: 'vm1', n2: 'vout', value: C1 }
        : { id: 'c1', type: 'open', n1: 'vm1', n2: 'vout' },
      { id: 'r2', type: 'R', n1: 'vout', n2: 'vm2', value: R2 },
      { id: 'c2', type: 'C', n1: 'vm2', n2: 'vy', value: C2 },
    ];
    addOpAmp(elements, 'oa1', '0', 'vm1', 'vout');
    addOpAmp(elements, 'oa2', '0', 'vm2', 'vy');

    if (inv === 'neg1') {
      // -1 inverter: R_inv = 10k, R_inv_f = 10k around oa3
      elements.push(
        { id: 'ri1', type: 'R', n1: 'vy', n2: 'vm3', value: 10e3 },
        { id: 'ri2', type: 'R', n1: 'vm3', n2: 'vx', value: 10e3 },
        { id: 'r4', type: 'R', n1: 'vx', n2: 'vm1', value: R4 },
      );
      addOpAmp(elements, 'oa3', '0', 'vm3', 'vx');
    } else if (inv === 'direct') {
      // Direct wire: V_X = V_Y (only 1 inversion -> positive feedback!)
      elements.push(
        { id: 'inv_wire', type: 'short', n1: 'vy', n2: 'vx' },
        { id: 'r4', type: 'R', n1: 'vx', n2: 'vm1', value: R4 },
      );
    } else {
      // Open return path: vx tied to 0 via high R or open r4
      elements.push(
        { id: 'inv_open', type: 'R', n1: 'vx', n2: '0', value: 1e9 },
        { id: 'r4', type: 'open', n1: 'vx', n2: 'vm1' },
      );
    }

    const solved = mna.solveCircuit({ ground: '0', elements }, { freqHz });
    if (!solved.ok) {
      return {
        tiles: [{ id: 'fn_tile', label: '상태', val: '오류' }],
        diagnosis: { kind: 'bad', singular: true, title: '회로 해석 실패', text: solved.reason },
      };
    }

    const vOutMag = solved.nodes.vout.mag;
    const vYMag = solved.nodes.vy.mag;
    const vXMag = solved.nodes.vx.mag;
    const wn = 1 / Math.sqrt(R2 * R4 * C1 * C2);
    const fnKHz = wn / (2 * Math.PI * 1000);
    const Q = R3 * Math.sqrt(C1 / (R2 * R4 * C2));
    const dcGainLP = R4 / R1;

    if (inv === 'direct') {
      return {
        tiles: [
          { id: 'fn_tile', label: '고유 주파수 f_n', val: '불안정 (RHP)' },
          { id: 'q_tile', label: '루프 반전 횟수', val: '1회 (양귀환)' },
          { id: 'gain_tile', label: '정상 상태 응답', val: '발산 (래치업)' },
        ],
        diagnosis: {
          kind: 'bad',
          title: '오조립: −1 반전기 생략 → 우반면 극점 불안정',
          text: '반전기를 빼고 $V_Y$를 바로 $R_4$에 이으면 $V_X = -V_{\\text{out}}/(R_2C_2s)$가 되어 분모가 $s^2 + \\frac{1}{R_3C_1}s - \\omega_n^2$로 바뀌어요. 양의 실수 극점이 생겨 실제 회로는 즉시 포화·발산해요.',
        },
        formula: '$$\\begin{aligned}D(s) &= s^2 + \\frac{1}{R_3C_1}s - \\omega_n^2\\\\ &\\implies p_1 > 0\\ (\\text{우반면})\\end{aligned}$$',
        summary: '싱글엔디드 Tow-Thomas에서는 반드시 $-1$ 반전기로 총 반전 횟수를 2회로 맞춰야 음귀환이 성립해요.',
        nodes: {
          vin: { v: 1.0, unit: 'V', hot: state.causalStep === 1 },
          vout: { v: Number(vOutMag.toFixed(2)), unit: 'V', bad: true },
          vy: { v: Number(vYMag.toFixed(2)), unit: 'V', bad: true },
          vx: { v: Number(vXMag.toFixed(2)), unit: 'V', bad: true },
        },
        branches: {
          b_in: { hot: state.causalStep === 1 },
          b_bp: { bad: true },
          b_lp: { bad: true },
          b_fb: { bad: true },
        },
        ports: {
          fb1: { ok: fb1 === 'rc_par', bad: fb1 !== 'rc_par' },
          inv: { bad: true },
        },
      };
    }

    if (inv === 'open') {
      return {
        tiles: [
          { id: 'fn_tile', label: '고유 주파수 f_n', val: '공진 소실' },
          { id: 'q_tile', label: 'Q 계수', val: '루프 끊김' },
          { id: 'gain_tile', label: '|V_out| / |V_Y|', val: `${vOutMag.toFixed(2)} / ${vYMag.toFixed(2)}` },
        ],
        diagnosis: {
          kind: 'warn',
          title: '되돌림 경로 개방 — 2차 공진 루프 소실',
          text: '$R_4$ 귀환이 끊어져 2차 바이쿼드가 아니라 단순 1차 손실 적분기와 적분기의 직렬 연결로 동작해요.',
        },
        formula: '$$\\frac{V_{\\text{out}}}{V_{\\text{in}}} = -\\frac{R_3/R_1}{1 + sR_3C_1}\\quad (R_4\\text{ 귀환 없음})$$',
        summary: `되돌림 경로가 열려 $f = ${freqKHz.toFixed(2)}\\text{ kHz}$에서 $|V_{\\text{out}}| = ${vOutMag.toFixed(2)}\\text{ V}$, $|V_Y| = ${vYMag.toFixed(2)}\\text{ V}$예요.`,
        nodes: {
          vin: { v: 1.0, unit: 'V', hot: state.causalStep === 1 },
          vout: { v: Number(vOutMag.toFixed(2)), unit: 'V', hot: state.causalStep === 2 },
          vy: { v: Number(vYMag.toFixed(2)), unit: 'V', hot: state.causalStep === 3 },
          vx: { v: 0, unit: 'V', dim: true },
        },
        branches: {
          b_in: { hot: state.causalStep === 1 },
          b_bp: { hot: state.causalStep === 2 },
          b_lp: { hot: state.causalStep === 3 },
          b_fb: { dim: true },
        },
        ports: {
          fb1: { ok: fb1 === 'rc_par', bad: fb1 !== 'rc_par' },
          inv: { bad: true },
        },
      };
    }

    if (fb1 === 'r_only') {
      return {
        tiles: [
          { id: 'fn_tile', label: '차수', val: '1차 퇴화' },
          { id: 'q_tile', label: 'BPF |V_out|', val: `${vOutMag.toFixed(2)} V` },
          { id: 'gain_tile', label: 'LPF |V_Y|', val: `${vYMag.toFixed(2)} V` },
        ],
        diagnosis: {
          kind: 'warn',
          title: 'C1 누락 — 1차 필터로 퇴화',
          text: '첫 단 귀환에 $C_1$이 없으면 첫 op amp가 단순 반전 가산기가 되어 $s^2$ 항이 사라지고 1차 필터로 줄어들어요.',
        },
        formula: '$$\\frac{V_Y}{V_{\\text{in}}} = \\frac{R_4/R_1}{1 + s(R_2R_4C_2/R_3)}$$',
        summary: `$C_1$이 없어 2차 공진이 사라졌어요. 첫 단 귀환을 \`R3 ∥ C1\`으로 맞춰 보세요.`,
        nodes: {
          vin: { v: 1.0, unit: 'V', hot: state.causalStep === 1 },
          vout: { v: Number(vOutMag.toFixed(2)), unit: 'V', hot: state.causalStep === 2 },
          vy: { v: Number(vYMag.toFixed(2)), unit: 'V', hot: state.causalStep === 3 },
          vx: { v: Number(vXMag.toFixed(2)), unit: 'V', hot: state.causalStep === 4 },
        },
        branches: {
          b_in: { hot: state.causalStep === 1 },
          b_bp: { hot: state.causalStep === 2 },
          b_lp: { hot: state.causalStep === 3 },
          b_fb: { hot: state.causalStep === 4 },
        },
        ports: {
          fb1: { bad: true },
          inv: { ok: true },
        },
      };
    }

    // Fully correct Tow-Thomas biquad
    return {
      tiles: [
        { id: 'fn_tile', label: '고유 주파수 f_n', val: `${fnKHz.toFixed(2)} kHz` },
        { id: 'q_tile', label: 'Q 계수', val: Q.toFixed(2) },
        { id: 'gain_tile', label: 'LPF DC 이득 R4/R1', val: `${dcGainLP.toFixed(2)} V/V` },
      ],
      diagnosis: {
        kind: 'ok',
        title: '정상 Tow-Thomas 2차 바이쿼드 결선',
        text: `$R_3\\parallel C_1$ 손실 적분기와 $-1$ 반전기가 모두 올바르게 연결되어 음귀환 2차 필터로 동작해요. $R_3$를 바꾸면 $f_n = ${fnKHz.toFixed(2)}\\text{ kHz}$는 고정되고 $Q = ${Q.toFixed(2)}$만 바뀌어요.`,
      },
      formula: '$$\\begin{aligned}\\omega_n &= \\frac{1}{\\sqrt{R_2R_4C_1C_2}}\\\\ Q &= R_3\\sqrt{\\frac{C_1}{R_2R_4C_2}}\\end{aligned}$$',
      summary: `$f = ${freqKHz.toFixed(2)}\\text{ kHz}$에서 대역 통과 $|V_{\\text{out}}| = ${vOutMag.toFixed(2)}\\text{ V}$, 저역 통과 $|V_Y| = ${vYMag.toFixed(2)}\\text{ V}$예요(이상적 op amp 선형 소신호 모델).`,
      nodes: {
        vin: { v: 1.0, unit: 'V', hot: state.causalStep === 1 },
        vout: { v: Number(vOutMag.toFixed(2)), unit: 'V', hot: state.causalStep === 2 },
        vy: { v: Number(vYMag.toFixed(2)), unit: 'V', hot: state.causalStep === 3 },
        vx: { v: Number(vXMag.toFixed(2)), unit: 'V', hot: state.causalStep === 4 },
      },
      branches: {
        b_in: { hot: state.causalStep === 1 },
        b_bp: { hot: state.causalStep === 2 },
        b_lp: { hot: state.causalStep === 3 },
        b_fb: { hot: state.causalStep === 4 },
      },
      ports: {
        fb1: { ok: true },
        inv: { ok: true },
      },
    };
  },
};

module.exports = spec;
