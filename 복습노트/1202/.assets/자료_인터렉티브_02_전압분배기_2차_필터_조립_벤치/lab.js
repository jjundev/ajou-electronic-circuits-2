// 1202 Interactive Lab 2: 전압분배기 2차 필터 조립 벤치 (bench)
const DIVIDER_BENCH_SVG = [
  '<svg viewBox="0 0 460 250" role="img" aria-label="직렬 Zs와 접지 쪽 Zp 포트로 조립하는 2차 전압분배기 필터 회로도">',
  '  <line class="fig-ink" x1="64" y1="84" x2="64" y2="116"/>',
  '  <line class="fig-ink" x1="64" y1="154" x2="64" y2="202"/>',
  '  <g class="sym" data-symbol="vsrc">',
  '    <circle class="fig-ink" cx="64" cy="135" r="19"/>',
  '    <path class="fig-ink" d="M59 128h10M64 123v10M59 143h10"/>',
  '  </g>',
  '  <g class="sym" data-symbol="gnd">',
  '    <line class="fig-ink" x1="52" y1="202" x2="76" y2="202"/>',
  '    <line class="fig-ink" x1="56" y1="208" x2="72" y2="208"/>',
  '    <line class="fig-ink" x1="60" y1="214" x2="68" y2="214"/>',
  '  </g>',
  '  <text class="fig-text fig-math" data-node="in" data-node-color="blue" x="26" y="139" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">in</tspan></text>',
  '  <circle class="fig-dot" data-node="in" data-node-color="blue" cx="64" cy="84" r="4"/>',
  '  <line class="fig-ink" data-branch="i_s" x1="64" y1="84" x2="128" y2="84"/>',
  '  <g data-port="zs">',
  '    <g class="port-chip">',
  '      <rect class="port-chip-bg" x="128" y="68" width="114" height="32" rx="6"/>',
  '      <text class="port-chip" x="185" y="88" text-anchor="middle">Z<tspan baseline-shift="sub" font-size="78%">S</tspan></text>',
  '    </g>',
  '    <g data-port-view="L"><text class="fig-muted" x="185" y="118" text-anchor="middle">직렬 L<tspan baseline-shift="sub" font-size="78%">1</tspan></text></g>',
  '    <g data-port-view="C"><text class="fig-muted" x="185" y="118" text-anchor="middle">직렬 C<tspan baseline-shift="sub" font-size="78%">1</tspan></text></g>',
  '    <g data-port-view="R"><text class="fig-muted" x="185" y="118" text-anchor="middle">직렬 R<tspan baseline-shift="sub" font-size="78%">1</tspan></text></g>',
  '    <g data-port-view="short"><text class="fig-muted" x="185" y="118" text-anchor="middle">도선 단락</text></g>',
  '  </g>',
  '  <line class="fig-ink" x1="242" y1="84" x2="310" y2="84"/>',
  '  <line class="fig-ink" x1="310" y1="84" x2="394" y2="84"/>',
  '  <circle class="fig-dot" data-node="out" data-node-color="red" cx="310" cy="84" r="4"/>',
  '  <circle class="fig-dot" data-node="out" data-node-color="red" cx="394" cy="84" r="4"/>',
  '  <text class="fig-text fig-math" data-node="out" data-node-color="red" x="424" y="88" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">out</tspan></text>',
  '  <line class="fig-ink" data-branch="i_p" x1="310" y1="84" x2="310" y2="122"/>',
  '  <g data-port="zp">',
  '    <g class="port-chip">',
  '      <rect class="port-chip-bg" x="253" y="122" width="114" height="32" rx="6"/>',
  '      <text class="port-chip" x="310" y="142" text-anchor="middle">Z<tspan baseline-shift="sub" font-size="78%">P</tspan></text>',
  '    </g>',
  '    <g data-port-view="RC"><text class="fig-muted" x="394" y="142" text-anchor="start">R<tspan baseline-shift="sub" font-size="78%">1</tspan> ‖ C<tspan baseline-shift="sub" font-size="78%">1</tspan></text></g>',
  '    <g data-port-view="RL"><text class="fig-muted" x="394" y="142" text-anchor="start">R<tspan baseline-shift="sub" font-size="78%">1</tspan> ‖ L<tspan baseline-shift="sub" font-size="78%">1</tspan></text></g>',
  '    <g data-port-view="LC"><text class="fig-muted" x="394" y="142" text-anchor="start">L<tspan baseline-shift="sub" font-size="78%">1</tspan> ‖ C<tspan baseline-shift="sub" font-size="78%">1</tspan></text></g>',
  '    <g data-port-view="short"><text class="fig-muted" x="394" y="142" text-anchor="start">접지 단락</text></g>',
  '  </g>',
  '  <line class="fig-ink" x1="310" y1="154" x2="310" y2="202"/>',
  '  <g class="sym" data-symbol="gnd">',
  '    <line class="fig-ink" x1="298" y1="202" x2="322" y2="202"/>',
  '    <line class="fig-ink" x1="302" y1="208" x2="318" y2="208"/>',
  '    <line class="fig-ink" x1="306" y1="214" x2="314" y2="214"/>',
  '  </g>',
  '  <text class="fig-muted" x="230" y="236" text-anchor="middle">L<tspan baseline-shift="sub" font-size="78%">1</tspan> = 1 μH · C<tspan baseline-shift="sub" font-size="78%">1</tspan> = 100 pF · ω<tspan baseline-shift="sub" font-size="78%">n</tspan> = 100 Mrad/s</text>',
  '  <g data-badges>',
  '    <g data-badge-for="in" transform="translate(64, 28)"></g>',
  '    <g data-badge-for="out" transform="translate(310, 28)"></g>',
  '  </g>',
  '</svg>',
].join('\n');

const L1 = 1e-6;
const C1 = 100e-12;

function buildNetlist(zs, zp, r1Ohm) {
  const elements = [{ id: 'vs', type: 'vsrc', n1: 'in', n2: '0', value: 1 }];
  if (zs === 'L') elements.push({ id: 'zs_e', type: 'L', n1: 'in', n2: 'out', value: L1 });
  else if (zs === 'C') elements.push({ id: 'zs_e', type: 'C', n1: 'in', n2: 'out', value: C1 });
  else if (zs === 'R') elements.push({ id: 'zs_e', type: 'R', n1: 'in', n2: 'out', value: r1Ohm });
  else elements.push({ id: 'zs_e', type: 'short', n1: 'in', n2: 'out' });

  if (zp === 'RC') {
    elements.push({ id: 'zp_r', type: 'R', n1: 'out', n2: '0', value: r1Ohm });
    elements.push({ id: 'zp_c', type: 'C', n1: 'out', n2: '0', value: C1 });
  } else if (zp === 'RL') {
    elements.push({ id: 'zp_r', type: 'R', n1: 'out', n2: '0', value: r1Ohm });
    elements.push({ id: 'zp_l', type: 'L', n1: 'out', n2: '0', value: L1 });
  } else if (zp === 'LC') {
    elements.push({ id: 'zp_l', type: 'L', n1: 'out', n2: '0', value: L1 });
    elements.push({ id: 'zp_c', type: 'C', n1: 'out', n2: '0', value: C1 });
  } else {
    elements.push({ id: 'zp_s', type: 'short', n1: 'out', n2: '0' });
  }
  return elements;
}

const ZS_OPTIONS = [
  { id: 'L', label: '인덕터 L1 (1 μH)', shortLabel: 'L1' },
  { id: 'C', label: '커패시터 C1 (100 pF)', shortLabel: 'C1' },
  { id: 'R', label: '저항 R1', shortLabel: 'R1' },
  { id: 'short', label: '도선 단락 (직결)', shortLabel: '단락' },
];

const ZP_OPTIONS = [
  { id: 'RC', label: 'R1 ‖ C1', shortLabel: 'R1 ‖ C1' },
  { id: 'RL', label: 'R1 ‖ L1', shortLabel: 'R1 ‖ L1' },
  { id: 'LC', label: 'LC 탱크 (L1 ‖ C1)', shortLabel: 'L1 ‖ C1' },
  { id: 'short', label: '접지 단락', shortLabel: '단락' },
];

const TARGET_MAP = {
  lpf: { zs: 'L', zp: 'RC', name: '2차 저역 통과(LPF)' },
  hpf: { zs: 'C', zp: 'RL', name: '2차 고역 통과(HPF)' },
  bpf: { zs: 'R', zp: 'LC', name: '2차 대역 통과(BPF)' },
};

function classifyCombo(zs, zp) {
  if (zs === 'short' && zp === 'short') return '전압원 단락(특이)';
  if (zp === 'short') return '출력 0 V (접지 단락)';
  if (zs === 'short') return '전대역 통과 (|H|=1)';
  if (zs === 'L' && zp === 'RC') return '2차 저역 통과(LPF)';
  if (zs === 'C' && zp === 'RL') return '2차 고역 통과(HPF)';
  if (zs === 'R' && zp === 'LC') return '2차 대역 통과(BPF)';
  return '목표 외 조합';
}

const spec = {
  id: 'ec2-1202-divider-filter-bench',
  title: '전압분배기 2차 필터 조립 벤치',
  archetype: 'bench',
  modes: [
    {
      key: 'lpf',
      label: 'LPF 조립',
      svg: DIVIDER_BENCH_SVG,
      ariaLabel: '2차 저역 통과 전압분배기 조립 회로도',
      ports: [
        { id: 'zs', label: '직렬 자리 Zs', options: ZS_OPTIONS, def: 'L', answer: 'L', badOption: 'C' },
        { id: 'zp', label: '접지 쪽 자리 Zp', options: ZP_OPTIONS, def: 'RC', answer: 'RC', badOption: 'RL' },
      ],
      presets: [
        { id: 'lpf_ok', label: 'LPF 정답 (Q=1)', params: { w: 100, r1: 100 }, ports: { zs: 'L', zp: 'RC' } },
        { id: 'lpf_dc', label: '저주파 통과 확인', params: { w: 10, r1: 100 }, ports: { zs: 'L', zp: 'RC' } },
        { id: 'lpf_swap', label: '오조립: L·C 자리 바꿈', params: { w: 10, r1: 100 }, ports: { zs: 'C', zp: 'RL' } },
      ],
    },
    {
      key: 'hpf',
      label: 'HPF 조립',
      svg: DIVIDER_BENCH_SVG,
      ariaLabel: '2차 고역 통과 전압분배기 조립 회로도',
      ports: [
        { id: 'zs', label: '직렬 자리 Zs', options: ZS_OPTIONS, def: 'C', answer: 'C', badOption: 'L' },
        { id: 'zp', label: '접지 쪽 자리 Zp', options: ZP_OPTIONS, def: 'RL', answer: 'RL', badOption: 'RC' },
      ],
      presets: [
        { id: 'hpf_ok', label: 'HPF 정답 (Q=1)', params: { w: 100, r1: 100 }, ports: { zs: 'C', zp: 'RL' } },
        { id: 'hpf_hi', label: '고주파 통과 확인', params: { w: 1000, r1: 100 }, ports: { zs: 'C', zp: 'RL' } },
        { id: 'hpf_lowq', label: '피킹 없음 (Q=0.5)', params: { w: 100, r1: 50 }, ports: { zs: 'C', zp: 'RL' } },
      ],
    },
    {
      key: 'bpf',
      label: 'BPF 조립',
      svg: DIVIDER_BENCH_SVG,
      ariaLabel: '2차 대역 통과 전압분배기 조립 회로도',
      ports: [
        { id: 'zs', label: '직렬 자리 Zs', options: ZS_OPTIONS, def: 'R', answer: 'R', badOption: 'short' },
        { id: 'zp', label: '접지 쪽 자리 Zp', options: ZP_OPTIONS, def: 'LC', answer: 'LC', badOption: 'short' },
      ],
      presets: [
        { id: 'bpf_ok', label: 'BPF 정답 (Q=10)', params: { w: 100, r1: 1000 }, ports: { zs: 'R', zp: 'LC' } },
        { id: 'bpf_short_s', label: '오조립: 직렬 단락', params: { w: 20, r1: 1000 }, ports: { zs: 'short', zp: 'LC' } },
        { id: 'bpf_singular', label: '오조립: 전압원 단락', params: { w: 100, r1: 1000 }, ports: { zs: 'short', zp: 'short' } },
      ],
    },
  ],
  predict: {
    mode: 'bpf',
    prompt: '대역 통과 필터를 만들 때 직렬 자리 $Z_S$에 $R_1$ 대신 도선(단락)을 꽂고 접지 쪽에 $L_1 \\parallel C_1$ 탱크를 두면 $\\omega = 20\\text{ Mrad/s}$에서 출력 $|V_{\\text{out}}/V_{\\text{in}}|$은 어떻게 될까요?',
    options: [
      { id: 'bp', label: '공진 주파수만 통과해 거의 $0$이 된다' },
      { id: 'all', label: '모든 주파수가 이득 $1$로 그대로 통과한다' },
      { id: 'zero', label: '출력이 항상 $0\\text{ V}$가 된다' },
    ],
    answerId: 'all',
    explain: '직렬 $Z_S$가 단락되면 $V_{\\text{out}}$이 입력 전압원 $V_{\\text{in}}$에 직접 묶여 탱크 임피던스와 상관없이 모든 주파수에서 $|H| = 1$이 됩니다.',
    check: {
      before: { ports: { zs: 'R', zp: 'LC' }, params: { w: 20, r1: 1000 } },
      after: { ports: { zs: 'short', zp: 'LC' }, params: { w: 20, r1: 1000 } },
      tiles: ['gain_mag', 'filter_type'],
    },
  },
  params: [
    { key: 'w', label: '시험 각주파수 ω', min: 10, max: 1000, step: 5, unit: 'Mrad/s', def: 100, scale: 'log' },
    { key: 'r1', label: '저항 R1', min: 50, max: 1000, step: 10, unit: 'Ω', def: 100 },
  ],
  steps: [
    {
      mode: 'lpf',
      title: '직렬 L1과 접지 쪽 R1‖C1으로 LPF 조립',
      text: '고주파에서 직렬 $L_1$은 개방되고 접지 쪽 $C_1$은 단락되어 높은 주파수를 막습니다.',
      params: { w: 100, r1: 100 },
      ports: { zs: 'L', zp: 'RC' },
    },
    {
      mode: 'hpf',
      title: 'L1과 C1 자리만 바꿔 HPF 조립',
      text: '$R_1$은 접지 쪽에 그대로 두고 $L_1$과 $C_1$만 바꾸면 분모는 그대로인 채 분자만 $s^2$이 됩니다.',
      params: { w: 100, r1: 100 },
      ports: { zs: 'C', zp: 'RL' },
    },
    {
      mode: 'bpf',
      title: '직렬 R1과 접지 쪽 LC 탱크로 BPF 조립',
      text: '공진 주파수 $\\omega_n = 100\\text{ Mrad/s}$에서 탱크 임피던스가 무한대가 되어 이득이 정확히 $1$입니다.',
      params: { w: 100, r1: 1000 },
      ports: { zs: 'R', zp: 'LC' },
    },
  ],
  toggles: [['labels', '노드 배지', true]],
  mistakes: {
    lpf: [
      {
        title: '직렬 커패시터로 저역 통과를 만들려 함',
        text: '커패시터는 저주파에서 개방($1/(sC)\\to\\infty$)이므로 직렬에 두면 저주파가 막혀 고역 통과가 됩니다.',
      },
      {
        title: '수동 LPF의 DC 이득을 1보다 크게 착각',
        text: '수동 전압분배기는 통과대역 DC 이득이 $1$이며, $Q > 1/\\sqrt{2}$일 때만 공진 근처에서 피킹으로 잠깐 $1$을 넘습니다.',
      },
      {
        title: 'R1이 고유 주파수를 바꾼다고 오해',
        text: '$\\omega_n = 1/\\sqrt{L_1 C_1}$은 $L_1$과 $C_1$만 정하고, $R_1$은 $Q = R_1\\sqrt{C_1/L_1}$만 조절합니다.',
      },
    ],
    hpf: [
      {
        title: 'HPF를 만들 때 R1까지 직렬로 옮김',
        text: 'LPF에서 자리를 바꾸는 것은 $L_1$과 $C_1$뿐이며, $R_1$은 접지 쪽에 남아 같은 분모와 $Q$ 식을 유지합니다.',
      },
      {
        title: 'RC 2단으로 피킹을 만들 수 있다고 오해',
        text: '수동 RC만으로는 실수 극점($Q \\le 1/2$)만 나오므로 피킹($Q > 1/\\sqrt{2}$)에는 인덕터가 필요합니다.',
      },
      {
        title: '복소 극점 경계와 피킹 경계 혼동',
        text: '$Q = 1/2$는 복소 극점 경계이고, $Q = 1/\\sqrt{2} \\approx 0.707$이 피킹이 시작되는 경계입니다.',
      },
    ],
    bpf: [
      {
        title: 'R1을 직렬이 아닌 탱크와 병렬로 배치',
        text: '직렬 $Z_S$ 없이 입력을 탱크에 바로 걸면 $V_{\\text{out}} = V_{\\text{in}}$이 되어 모든 주파수가 통과합니다.',
      },
      {
        title: 'R1이 클수록 대역폭이 넓어진다고 반대로 오해',
        text: '대역폭은 $\\omega_n / Q = 1/(R_1 C_1)$이므로 $R_1$을 키울수록 $Q$가 커지고 대역폭은 좁아집니다.',
      },
      {
        title: '공진 이득이 Q배라고 착각',
        text: '분자 계수 $1/(R_1 C_1)$이 분모 $s$ 계수와 같아 공진 주파수 $\\omega_n$에서 이득은 정확히 $1$입니다.',
      },
    ],
  },
  evaluate(state, mna) {
    const mode = state.mode;
    const target = TARGET_MAP[mode];
    const zs = state.ports.zs;
    const zp = state.ports.zp;
    const wMrad = Number(state.params.w);
    const wRad = wMrad * 1e6;
    const r1Ohm = Number(state.params.r1);
    const freqHz = wRad / (2 * Math.PI);

    const solved = mna.solveCircuit({ elements: buildNetlist(zs, zp, r1Ohm) }, { freqHz });
    const actualType = classifyCombo(zs, zp);

    if (!solved.ok) {
      return {
        tiles: [
          { id: 'gain_mag', label: '전압 이득 |H|', val: '정의 불가' },
          { id: 'filter_type', label: '필터 판정', val: actualType },
          { id: 'q_val', label: '양호도 Q', val: '—' },
        ],
        diagnosis: {
          kind: 'bad',
          singular: true,
          title: '전압원 단락 오류 (Singular)',
          text: '직렬 $Z_S$와 접지 쪽 $Z_P$가 모두 단락되어 이상적 전압원 $V_{\\text{in}} = 1\\text{ V}$가 접지로 직접 단락되었습니다($V_{\\text{in}} = 0\\text{ V}$ 모순).',
        },
        formula: '$$V_{\\text{in}} = 1\\text{ V} \\neq 0\\text{ V} \\quad (\\text{KVL 모순})$$',
        summary: '두 포트가 모두 단락되면 무한 전류가 흐르는 특이 회로가 됩니다. 최소 한 포트에는 유한 임피던스 소자를 배치해야 합니다.',
        nodes: {
          in: { badge: '1.00 V', bad: true },
          out: { badge: '단락 오류', bad: true },
        },
        branches: {
          i_s: { bad: true },
          i_p: { bad: true },
        },
        ports: {
          zs: { bad: true },
          zp: { bad: true },
        },
      };
    }

    const vOut = solved.nodes.out;
    const gain = vOut.mag;
    const gainDb = 20 * Math.log10(Math.max(gain, 1e-6));
    const qVal = r1Ohm * Math.sqrt(C1 / L1);
    const isCorrect = zs === target.zs && zp === target.zp;

    let diagnosis;
    if (isCorrect) {
      diagnosis = {
        kind: 'ok',
        title: `${target.name} 정답 조립`,
        text: `$Z_S$와 $Z_P$가 올바르게 배치되었습니다. 현재 $\\omega = ${wMrad}\\text{ Mrad/s}$, $Q = ${qVal.toFixed(2)}$에서 $|H| = ${gain.toFixed(3)}$(${gainDb.toFixed(1)} dB)입니다.`,
      };
    } else if (zs === 'short') {
      diagnosis = {
        kind: 'bad',
        title: '오조립: 직렬 자리 단락',
        text: '직렬 $Z_S$가 단락되어 $V_{\\text{out}} = V_{\\text{in}}$으로 묶였습니다. 주파수 선택 없이 모든 주파수가 이득 $1$로 통과합니다.',
      };
    } else if (zp === 'short') {
      diagnosis = {
        kind: 'bad',
        title: '오조립: 출력 접지 단락',
        text: '출력 노드가 접지로 직접 단락되어 모든 주파수에서 $V_{\\text{out}} = 0\\text{ V}$입니다.',
      };
    } else {
      diagnosis = {
        kind: 'warn',
        title: `오조립: ${actualType}`,
        text: `현재 조합은 목표인 ${target.name}과 다릅니다. 직렬 $Z_S$와 접지 쪽 $Z_P$의 극한 거동을 다시 맞춰 보세요.`,
      };
    }

    const exactPts = [];
    const nPts = 60;
    for (let i = 0; i <= nPts; i += 1) {
      const fW = 10 * Math.pow(1000 / 10, i / nPts);
      const sPt = mna.solveCircuit({ elements: buildNetlist(zs, zp, r1Ohm) }, { freqHz: (fW * 1e6) / (2 * Math.PI) });
      const dbPt = sPt.ok ? Math.min(24, Math.max(-40, 20 * Math.log10(Math.max(sPt.nodes.out.mag, 1e-6)))) : -40;
      exactPts.push([Number(fW.toFixed(2)), Number(dbPt.toFixed(2))]);
    }

    let formula = '$$\\frac{V_{\\text{out}}}{V_{\\text{in}}} = \\frac{Z_P}{Z_S + Z_P}$$';
    if (isCorrect && mode === 'lpf') {
      formula = '$$\\begin{aligned}\\frac{V_{\\text{out}}}{V_{\\text{in}}} &= \\frac{1/(L_1 C_1)}{s^2 + \\frac{1}{R_1 C_1}s + \\frac{1}{L_1 C_1}} \\\\ Q &= R_1\\sqrt{\\frac{C_1}{L_1}}\\end{aligned}$$';
    } else if (isCorrect && mode === 'hpf') {
      formula = '$$\\begin{aligned}\\frac{V_{\\text{out}}}{V_{\\text{in}}} &= \\frac{s^2}{s^2 + \\frac{1}{R_1 C_1}s + \\frac{1}{L_1 C_1}} \\\\ Q &= R_1\\sqrt{\\frac{C_1}{L_1}}\\end{aligned}$$';
    } else if (isCorrect && mode === 'bpf') {
      formula = '$$\\begin{aligned}\\frac{V_{\\text{out}}}{V_{\\text{in}}} &= \\frac{\\frac{1}{R_1 C_1}s}{s^2 + \\frac{1}{R_1 C_1}s + \\frac{1}{L_1 C_1}} \\\\ \\text{BW} &= \\frac{1}{R_1 C_1}\\end{aligned}$$';
    }

    return {
      tiles: [
        { id: 'gain_mag', label: '전압 이득 |H|', val: `${gain.toFixed(3)} (${gainDb.toFixed(1)} dB)` },
        { id: 'filter_type', label: '필터 판정', val: actualType },
        { id: 'q_val', label: '양호도 Q', val: isCorrect ? qVal.toFixed(2) : '—' },
      ],
      diagnosis,
      formula,
      summary: `$\\omega = ${wMrad}\\text{ Mrad/s}$에서 출력 전압은 $|V_{\\text{out}}| = ${gain.toFixed(3)}\\text{ V}$(위상 $${vOut.phaseDeg.toFixed(1)}^\\circ$)입니다. ${isCorrect ? `세 2차 분배기 필터는 모두 같은 분모($\\omega_n = 100\\text{ Mrad/s}$, $Q = ${qVal.toFixed(2)}$)를 공유합니다.` : '포트를 클릭해 소자를 바꾸고 주파수 응답 변화를 비교해 보세요.'}`,
      nodes: {
        in: { badge: '1.00 V', hot: true },
        out: { badge: `${gain.toFixed(2)} V`, hot: isCorrect, bad: !isCorrect && (zs === 'short' || zp === 'short') },
      },
      branches: {
        i_s: { hot: isCorrect, bad: zs === 'short' },
        i_p: { hot: isCorrect, bad: zp === 'short' },
      },
      ports: {
        zs: { ok: zs === target.zs, bad: zs !== target.zs },
        zp: { ok: zp === target.zp, bad: zp !== target.zp },
      },
      plotData: {
        title: '조립한 회로의 크기 응답 |H(jω)| (dB)',
        ariaLabel: '현재 조립된 전압분배기 회로의 주파수별 크기 응답 그래프',
        xLabel: 'ω (Mrad/s)',
        yLabel: '|H| (dB)',
        xScale: 'log',
        xMin: 10,
        xMax: 1000,
        yMin: -40,
        yMax: 24,
        exact: exactPts,
        exactLabel: actualType,
        marker: [wMrad, Number(Math.min(24, Math.max(-40, gainDb)).toFixed(2))],
      },
    };
  },
};

module.exports = spec;
