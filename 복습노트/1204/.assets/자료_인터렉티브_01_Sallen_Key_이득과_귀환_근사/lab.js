// Sallen-Key Passband Gain & Feedback Approximation Lab (approx archetype)
// Based on 1204 lecture (Lec7 s25, Razavi Fig. 15.34 / Ex. 15.16)
const SK_GAIN_SVG = [
  '<svg viewBox="0 0 560 310" role="img" aria-label="통과대역 이득을 갖는 Sallen-Key 저역 통과 필터 회로도">',
  '  <!-- Top feedback path C1 (Y to Vout) -->',
  '  <g data-elem="c1" data-causal-step="4">',
  '    <polyline class="fig-ink" data-branch="i_c1" points="160,120 160,64 292,64"/>',
  '    <g class="sym" data-symbol="capacitor">',
  '      <line class="fig-ink" x1="292" y1="50" x2="292" y2="78"/>',
  '      <line class="fig-ink" x1="302" y1="50" x2="302" y2="78"/>',
  '    </g>',
  '    <polyline class="fig-ink" points="302,64 470,64 470,135"/>',
  '    <text class="fig-text fig-math" x="297" y="42" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '  </g>',
  '  <!-- Input Vin & R1 -->',
  '  <g data-causal-step="1">',
  '    <line class="fig-ink" x1="48" y1="120" x2="72" y2="120"/>',
  '    <circle class="fig-dot" data-node="in" data-node-color="blue" cx="48" cy="120" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="in" data-node-color="blue" x="48" y="144" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">in</tspan></text>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M72 120h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="103" y="100" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '    <line class="fig-ink" data-branch="i_r1" x1="128" y1="120" x2="160" y2="120"/>',
  '    <circle class="fig-dot" data-node="y" data-node-color="red" cx="160" cy="120" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="y" data-node-color="red" x="144" y="144" text-anchor="middle">Y</text>',
  '  </g>',
  '  <!-- R2 & C2 to node X -->',
  '  <g data-causal-step="2">',
  '    <line class="fig-ink" x1="160" y1="120" x2="188" y2="120"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M188 120h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="219" y="100" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    <line class="fig-ink" data-branch="i_r2" x1="244" y1="120" x2="290" y2="120"/>',
  '    <circle class="fig-dot" data-node="x" data-node-color="blue" cx="290" cy="120" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="x" data-node-color="blue" x="274" y="100" text-anchor="middle">X</text>',
  '    <line class="fig-ink" x1="290" y1="120" x2="290" y2="162"/>',
  '    <g class="sym" data-symbol="capacitor">',
  '      <line class="fig-ink" x1="276" y1="162" x2="304" y2="162"/>',
  '      <line class="fig-ink" x1="276" y1="172" x2="304" y2="172"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="260" y="172" text-anchor="end">C<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    <line class="fig-ink" x1="290" y1="172" x2="290" y2="210"/>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="278" y1="210" x2="302" y2="210"/>',
  '      <line class="fig-ink" x1="282" y1="216" x2="298" y2="216"/>',
  '      <line class="fig-ink" x1="286" y1="222" x2="294" y2="222"/>',
  '    </g>',
  '    <line class="fig-ink" x1="290" y1="120" x2="352" y2="120"/>',
  '  </g>',
  '  <!-- Op-amp and R3/R4 non-inverting gain stage -->',
  '  <g data-causal-step="3">',
  '    <g class="sym" data-symbol="opamp">',
  '      <polygon class="fig-ink" points="352,96 352,174 426,135"/>',
  '      <text class="fig-text" x="364" y="124" text-anchor="middle">+</text>',
  '      <text class="fig-text" x="364" y="155" text-anchor="middle">−</text>',
  '    </g>',
  '    <line class="fig-ink" data-branch="i_out" x1="426" y1="135" x2="516" y2="135"/>',
  '    <circle class="fig-dot" data-node="out" data-node-color="red" cx="470" cy="135" r="3.5"/>',
  '    <text class="fig-text fig-math" data-node="out" data-node-color="red" x="516" y="158" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">out</tspan></text>',
  '    <!-- Inverting input divider R3, R4 -->',
  '    <polyline class="fig-ink" points="352,150 330,150 330,214 374,214"/>',
  '    <circle class="fig-dot" cx="374" cy="214" r="3.5"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M396 214h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <line class="fig-ink" x1="374" y1="214" x2="396" y2="214"/>',
  '    <polyline class="fig-ink" points="452,214 470,214 470,135"/>',
  '    <text class="fig-text fig-math" x="424" y="196" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">3</tspan></text>',
  '    <line class="fig-ink" x1="374" y1="214" x2="374" y2="228"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M374 228v4l-6 3 12 5-12 5 12 5-12 5 12 5-6 3v4"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="352" y="252" text-anchor="end">R<tspan baseline-shift="sub" font-size="78%">4</tspan></text>',
  '    <line class="fig-ink" x1="374" y1="267" x2="374" y2="278"/>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="362" y1="278" x2="386" y2="278"/>',
  '      <line class="fig-ink" x1="366" y1="284" x2="382" y2="284"/>',
  '      <line class="fig-ink" x1="370" y1="290" x2="378" y2="290"/>',
  '    </g>',
  '  </g>',
  '  <!-- Static node badge slots -->',
  '  <g data-badges>',
  '    <g data-badge-for="in" transform="translate(56, 22)"></g>',
  '    <g data-badge-for="y" transform="translate(172, 22)"></g>',
  '    <g data-badge-for="x" transform="translate(360, 22)"></g>',
  '    <g data-badge-for="out" transform="translate(496, 22)"></g>',
  '  </g>',
  '</svg>',
].join('\n');

function solveSK(mna, freqHz, r3r4, c1c2, c1On) {
  const R1 = 10e3;
  const R2 = 10e3;
  const C2 = 1e-9;
  const C1 = c1c2 * C2;
  const R4 = 10e3;
  const R3 = r3r4 * R4;
  const elements = [
    { id: 'vs', type: 'vsrc', n1: 'in', n2: '0', value: 1 },
    { id: 'r1', type: 'R', n1: 'in', n2: 'y', value: R1 },
    { id: 'r2', type: 'R', n1: 'y', n2: 'x', value: R2 },
    { id: 'c2', type: 'C', n1: 'x', n2: '0', value: C2 },
    c1On
      ? { id: 'c1', type: 'C', n1: 'y', n2: 'out', value: C1 }
      : { id: 'c1', type: 'open', n1: 'y', n2: 'out' },
    { id: 'r4', type: 'R', n1: 'vn', n2: '0', value: R4 },
    R3 > 1e-6
      ? { id: 'r3', type: 'R', n1: 'out', n2: 'vn', value: R3 }
      : { id: 'r3', type: 'short', n1: 'out', n2: 'vn' },
    { id: 'oa_gm', type: 'vccs', n1: '0', n2: 'out', cp: 'x', cn: 'vn', gm: 1e6 },
    { id: 'oa_ro', type: 'R', n1: 'out', n2: '0', value: 1 },
  ];
  return mna.solveCircuit({ ground: '0', elements }, { freqHz });
}

const spec = {
  id: 'ec2-1204-sallen-key-gain-approx',
  title: 'Sallen-Key 이득과 귀환 근사 비교',
  archetype: 'approx',
  modes: [
    {
      key: 'sk_gain',
      label: '통과대역 이득 SK',
      svg: SK_GAIN_SVG,
      ariaLabel: '통과대역 이득을 갖는 Sallen-Key 저역 통과 필터 회로도',
      viewBox: '0 0 560 310',
    },
  ],
  predict: {
    mode: 'sk_gain',
    prompt: '$R_1=R_2=10\\text{ k}\\Omega$, $C_1=C_2=1\\text{ nF}$이고 $f \\approx f_n$($15.92\\text{ kHz}$)일 때 $R_3/R_4$를 $0$($K=1$)에서 $1$($K=2$)로 키우면 $|V_{\\text{out}}/V_{\\text{in}}|$은 어떻게 될까요?',
    options: [
      { id: 'x2', label: '2배로 커진다 (0.5 → 1.0)' },
      { id: 'x4', label: '4배로 커진다 (0.5 → 2.0)' },
      { id: 'same', label: '변하지 않는다' },
    ],
    answerId: 'x4',
    explain: '$C_1$이 증폭된 출력 $V_{\\text{out}}$을 노드 $Y$로 되돌려 분모 $s$ 계수를 $(3-K)RC$로 줄이기 때문이에요. 그래서 $K$가 2배 될 때 $Q$도 $0.5\\to 1$로 2배 커져 $\\omega_n$에서의 크기 $|H|=KQ$가 4배($0.5\\to 2.0$)가 돼요.',
    check: {
      before: { params: { r3r4: 0, c1c2: 1, freq: 15.92 }, disabledElems: [] },
      after: { params: { r3r4: 1, c1c2: 1, freq: 15.92 }, disabledElems: [] },
      tiles: ['exact_gain', 'q_val'],
    },
  },
  params: [
    { key: 'r3r4', label: '이득 저항비 R3/R4', min: 0, max: 1.9, step: 0.1, unit: '', def: 1.0, format: (v) => `${Number(v).toFixed(1)} (K=${(1 + Number(v)).toFixed(1)})` },
    { key: 'c1c2', label: '커패시터 비 C1/C2', min: 0.5, max: 1.0, step: 0.1, unit: '', def: 1.0, format: (v) => Number(v).toFixed(1) },
    { key: 'freq', label: '시험 주파수 f', min: 1, max: 100, step: 0.01, unit: 'kHz', def: 15.92, scale: 'log', format: (v) => `${Number(v).toFixed(2)} kHz` },
  ],
  elems: [
    { id: 'c1', label: '귀환 커패시터 C1' },
  ],
  causalSteps: [
    { id: 1, label: '입력 V_in 인가', detail: '입력 신호가 R1을 지나 노드 Y로 들어갑니다.' },
    { id: 2, label: 'R2–C2 저역 분압', detail: '노드 Y의 신호가 R2와 C2를 거쳐 op amp (+) 입력 X에 걸립니다.' },
    { id: 3, label: '비반전 증폭 K배', detail: '가상 단락으로 V_out = (1 + R3/R4) V_X가 출력됩니다.' },
    { id: 4, label: 'C1 귀환과 피킹', detail: '커진 V_out이 C1으로 되돌아와 s 계수를 줄이고 Q를 키웁니다.' },
  ],
  presets: [
    { id: 'unit', label: '기본 버퍼 (K=1)', params: { r3r4: 0, c1c2: 1.0, freq: 15.92 }, disabledElems: [] },
    { id: 'gain2', label: '이득 K=2 (Q=1)', params: { r3r4: 1.0, c1c2: 1.0, freq: 15.92 }, disabledElems: [] },
    { id: 'near_osc', label: '발진 경계 접근 (K=2.8)', params: { r3r4: 1.8, c1c2: 1.0, freq: 15.92 }, disabledElems: [] },
    { id: 'no_c1', label: 'C1 귀환 제거', params: { r3r4: 1.0, c1c2: 1.0, freq: 15.92 }, disabledElems: ['c1'] },
  ],
  toggles: [['labels', '노드 배지', true]],
  mistakes: {
    sk_gain: [
      {
        title: '증폭기를 필터 뒤에 따로 붙인 것처럼 생각하기',
        text: '$C_1$이 $V_{\\text{out}}$에서 노드 $Y$로 되돌아가므로 $K$가 분자뿐 아니라 분모의 $s$ 계수 $(1-K)R_1C_1$도 바꿔요. 그래서 단순 $K$배 근사는 $\\omega_n$ 근처에서 크게 빗나가요.',
      },
      {
        title: '이득 K를 키우면 고유 주파수도 이동한다고 오해',
        text: '분모의 $s^2$ 계수 $R_1R_2C_1C_2$와 상수항 $1$에는 $K$가 없어요. $K$를 바꿔도 $\\omega_n = 1/\\sqrt{R_1R_2C_1C_2}$는 그대로이고 $Q$만 커져요.',
      },
      {
        title: 'R3와 R4의 자리를 반대로 대입',
        text: '$R_3$가 출력과 $(-)$ 입력 사이, $R_4$가 $(-)$ 입력과 접지 사이예요. 비반전 이득은 $K = 1 + R_3/R_4$이고 $1 + R_4/R_3$가 아니에요.',
      },
    ],
  },
  evaluate(state, mna) {
    const r3r4 = Number(state.params.r3r4);
    const c1c2 = Number(state.params.c1c2);
    const freqKHz = Number(state.params.freq);
    const freqHz = freqKHz * 1000;
    const c1On = !state.disabledElems.includes('c1');

    const R1 = 10e3;
    const R2 = 10e3;
    const C2 = 1e-9;
    const C1 = c1c2 * C2;
    const K = 1 + r3r4;
    const wn = c1On ? 1 / Math.sqrt(R1 * R2 * C1 * C2) : 1 / (R1 * C2);
    const fnKHz = wn / (2 * Math.PI * 1000);
    const bCoeff = c1On ? (R1 + R2) * C2 + (1 - K) * R1 * C1 : (R1 + R2) * C2;
    const Q = c1On ? Math.sqrt(R1 * R2 * C1 * C2) / bCoeff : 0.5;
    const Kosc = 1 + ((R1 + R2) * C2) / (R1 * C1);

    const solved = solveSK(mna, freqHz, r3r4, c1c2, c1On);
    const solvedRef = solveSK(mna, freqHz, 0, c1c2, c1On);
    if (!solved.ok || !solvedRef.ok) {
      return {
        tiles: [{ id: 'exact_gain', label: '상태', val: '오류' }],
        diagnosis: { kind: 'bad', title: '해석 오류', text: solved.reason || solvedRef.reason },
      };
    }

    const vInMag = solved.nodes.in.mag;
    const vYMag = solved.nodes.y.mag;
    const vXMag = solved.nodes.x.mag;
    const vOutMag = solved.nodes.out.mag;
    const approxMag = K * solvedRef.nodes.out.mag;
    const errPct = vOutMag > 1e-12 ? (Math.abs(vOutMag - approxMag) / vOutMag) * 100 : 0;

    // Build Bode magnitude plot (linear gain |H| vs log frequency f in kHz)
    const exactPts = [];
    const approxPts = [];
    const nPts = 41;
    for (let i = 0; i < nPts; i++) {
      const fK = Math.pow(10, 0 + (2 * i) / (nPts - 1)); // 1 to 100 kHz
      const sEx = solveSK(mna, fK * 1000, r3r4, c1c2, c1On);
      const sAp = solveSK(mna, fK * 1000, 0, c1c2, c1On);
      if (sEx.ok && sAp.ok) {
        exactPts.push([Number(fK.toFixed(3)), Number(sEx.nodes.out.mag.toFixed(4))]);
        approxPts.push([Number(fK.toFixed(3)), Number((K * sAp.nodes.out.mag).toFixed(4))]);
      }
    }

    let diag;
    if (!c1On) {
      diag = {
        kind: 'info',
        title: 'C1 귀환 제거 상태',
        text: '$C_1$을 끄면 앞단이 1차 RC 저역 통과로 바뀌고 귀환 결합이 사라져 정확식과 단순 $K$배 근사가 완전히 일치해요(오차 $0\\%$).',
      };
    } else if (Kosc - K <= 0.35) {
      diag = {
        kind: 'bad',
        title: '발진 경계 접근 — 단순 K배 근사 붕괴',
        text: `$K = ${K.toFixed(1)}$이 발진 경계 $K_{\\text{osc}} = ${Kosc.toFixed(2)}$에 가까워져 $Q = ${Q.toFixed(2)}$로 치솟아요. 선형 소신호 모델 기준이며 실제 회로에서는 출력 포화가 먼저 나타나요.`,
      };
    } else if (errPct >= 10) {
      diag = {
        kind: 'warn',
        title: 'C1 정귀환으로 근사 오차 확대',
        text: `현재 주파수에서 정확 이득 $|H| = ${vOutMag.toFixed(2)}$는 단순 $K$배 근사(${approxMag.toFixed(2)})와 ${errPct.toFixed(1)}% 차이가 나요. $C_1$ 귀환이 분모 $s$ 계수를 줄였기 때문이에요.`,
      };
    } else {
      diag = {
        kind: 'ok',
        title: '근사 일치 구간',
        text: `현재 설정에서는 정확 이득과 단순 $K$배 근사의 차이가 ${errPct.toFixed(1)}% 이내예요. $R_3/R_4$를 키우고 $f \\approx f_n$으로 맞추면 근사가 크게 어긋나요.`,
      };
    }

    return {
      tiles: [
        { id: 'exact_gain', label: '정확 이득 |H|', val: `${vOutMag.toFixed(2)} V/V` },
        { id: 'q_val', label: 'Q 계수', val: c1On ? Q.toFixed(2) : '1차 (귀환 없음)' },
        { id: 'err_pct', label: '단순 K배 오차', val: `${errPct.toFixed(1)} %` },
      ],
      diagnosis: diag,
      formula: c1On
        ? `$$\\begin{aligned}\\frac{V_{\\text{out}}}{V_{\\text{in}}} &= \\frac{K}{R_1R_2C_1C_2s^2 + bs + 1}\\\\ b &= (R_1+R_2)C_2\\\\ &\\quad + (1-K)R_1C_1\\end{aligned}$$`
        : '$$\\frac{V_{\\text{out}}}{V_{\\text{in}}} = \\frac{K}{1 + s(R_1+R_2)C_2}$$',
      summary: c1On
        ? `$K = ${K.toFixed(1)}$, $f_n = ${fnKHz.toFixed(2)}\\text{ kHz}$, 발진 경계 $K_{\\text{osc}} = ${Kosc.toFixed(2)}$예요. $f = ${freqKHz.toFixed(2)}\\text{ kHz}$에서 정확 크기 $|V_{\\text{out}}| = ${vOutMag.toFixed(2)}\\text{ V}$(단순 $K$배 근사 ${approxMag.toFixed(2)}\\text{ V}$)예요.`
        : `$C_1$이 꺼져 $K = ${K.toFixed(1)}$이 단순 곱셈으로만 작용해요. $f = ${freqKHz.toFixed(2)}\\text{ kHz}$에서 $|V_{\\text{out}}| = ${vOutMag.toFixed(2)}\\text{ V}$예요.`,
      nodes: {
        in: { v: Number(vInMag.toFixed(2)), unit: 'V', hot: state.causalStep === 1 },
        y: { v: Number(vYMag.toFixed(2)), unit: 'V', hot: state.causalStep === 1 || state.causalStep === 4 },
        x: { v: Number(vXMag.toFixed(2)), unit: 'V', hot: state.causalStep === 2 },
        out: { v: Number(vOutMag.toFixed(2)), unit: 'V', hot: state.causalStep === 3, bad: c1On && Kosc - K <= 0.35 },
      },
      branches: {
        i_r1: { hot: state.causalStep === 1 },
        i_r2: { hot: state.causalStep === 2 },
        i_out: { hot: state.causalStep === 3 },
        i_c1: { hot: c1On && state.causalStep === 4, dim: !c1On },
      },
      elems: {
        c1: { hot: c1On && state.causalStep === 4, dim: !c1On },
      },
      plotData: {
        title: '주파수 크기 응답: 정확 SK (실선) vs 단순 K배 근사 (점선)',
        ariaLabel: '주파수에 따른 Sallen-Key 정확 크기 응답과 단순 K배 근사 비교 그래프',
        xLabel: '주파수 f (kHz)',
        yLabel: '|H(jf)| (V/V)',
        xScale: 'log',
        xMin: 1,
        xMax: 100,
        exact: exactPts,
        approx: approxPts,
        exactLabel: '정확 SK (C1 귀환 포함)',
        approxLabel: '단순 K배 근사 (K·H_K=1)',
        marker: [Number(freqKHz.toFixed(3)), Number(vOutMag.toFixed(4))],
        approxMarker: [Number(freqKHz.toFixed(3)), Number(approxMag.toFixed(4))],
        errPct: Number(errPct.toFixed(1)),
        thresholdPct: 10,
      },
    };
  },
};

module.exports = spec;
