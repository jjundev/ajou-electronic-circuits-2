// 1202 Interactive Lab 3: Sallen-Key LPF 노드 Y KCL 프로브 (probe)
const SK_LPF_SVG = [
  '<svg viewBox="0 0 500 280" role="img" aria-label="Sallen-Key 2차 능동 저역 통과 필터 회로도">',
  '  <g data-causal-step="1">',
  '    <circle class="fig-dot" data-node="in" data-node-color="blue" cx="46" cy="144" r="4"/>',
  '    <text class="fig-text fig-math" data-node="in" data-node-color="blue" x="22" y="148" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">in</tspan></text>',
  '    <line class="fig-ink" data-branch="i_r1" x1="46" y1="144" x2="74" y2="144"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M74 144h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="101" y="176" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '    <line class="fig-ink" x1="128" y1="144" x2="156" y2="144"/>',
  '  </g>',
  '  <g data-causal-step="2">',
  '    <circle class="fig-dot" data-node="y" data-node-color="red" cx="156" cy="144" r="4.5"/>',
  '    <text class="fig-text fig-math" data-node="y" data-node-color="red" x="156" y="176" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">Y</tspan></text>',
  '    <line class="fig-ink" data-branch="i_r2" x1="156" y1="144" x2="188" y2="144"/>',
  '  </g>',
  '  <g data-causal-step="3">',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M188 144h6l4-7 6 14 6-14 6 14 6-14 6 14 4-7h6"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="215" y="176" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    <line class="fig-ink" x1="242" y1="144" x2="276" y2="144"/>',
  '    <circle class="fig-dot" data-node="x" data-node-color="blue" cx="276" cy="144" r="4"/>',
  '    <text class="fig-text fig-math" data-node="x" data-node-color="blue" x="276" y="124" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">X</tspan></text>',
  '    <line class="fig-ink" data-branch="i_c2" x1="276" y1="144" x2="276" y2="184"/>',
  '    <g class="sym" data-symbol="capacitor">',
  '      <line class="fig-ink" x1="260" y1="184" x2="292" y2="184"/>',
  '      <line class="fig-ink" x1="260" y1="196" x2="292" y2="196"/>',
  '    </g>',
  '    <line class="fig-ink" x1="276" y1="196" x2="276" y2="232"/>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="264" y1="232" x2="288" y2="232"/>',
  '      <line class="fig-ink" x1="268" y1="238" x2="284" y2="238"/>',
  '      <line class="fig-ink" x1="272" y1="244" x2="280" y2="244"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="242" y="194" text-anchor="end">C<tspan baseline-shift="sub" font-size="78%">2</tspan></text>',
  '    <line class="fig-ink" x1="276" y1="144" x2="328" y2="144"/>',
  '  </g>',
  '  <g data-causal-step="4">',
  '    <g class="sym" data-symbol="opamp">',
  '      <polygon class="fig-ink" points="328,122 328,198 394,160"/>',
  '      <text class="fig-text" x="340" y="148" text-anchor="middle">+</text>',
  '      <text class="fig-text" x="340" y="182" text-anchor="middle">−</text>',
  '    </g>',
  '    <line class="fig-ink" x1="394" y1="160" x2="438" y2="160"/>',
  '    <circle class="fig-dot" data-node="out" data-node-color="red" cx="438" cy="160" r="4"/>',
  '    <text class="fig-text fig-math" data-node="out" data-node-color="red" x="470" y="164" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">out</tspan></text>',
  '    <polyline class="fig-ink" points="420,160 420,224 306,224 306,176 328,176"/>',
  '  </g>',
  '  <g data-elem="c1" data-causal-step="2,4">',
  '    <polyline class="fig-ink" data-branch="i_c1" points="156,144 156,78 272,78"/>',
  '    <g class="sym" data-symbol="capacitor">',
  '      <line class="fig-ink" x1="272" y1="62" x2="272" y2="94"/>',
  '      <line class="fig-ink" x1="284" y1="62" x2="284" y2="94"/>',
  '    </g>',
  '    <polyline class="fig-ink" points="284,78 438,78 438,160"/>',
  '    <text class="fig-text fig-math" x="278" y="114" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '  </g>',
  '  <text class="fig-muted" x="250" y="268" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">1</tspan> = R<tspan baseline-shift="sub" font-size="78%">2</tspan> = 10 kΩ · C<tspan baseline-shift="sub" font-size="78%">2</tspan> = 1 nF · 단위이득 버퍼</text>',
  '  <g data-badges>',
  '    <g data-badge-for="in" transform="translate(46, 28)"></g>',
  '    <g data-badge-for="y" transform="translate(156, 28)"></g>',
  '    <g data-badge-for="x" transform="translate(310, 28)"></g>',
  '    <g data-badge-for="out" transform="translate(438, 28)"></g>',
  '  </g>',
  '</svg>',
].join('\n');

const R1 = 10e3;
const R2 = 10e3;
const C2 = 1e-9;

function solveSK(mna, wRad, c1F, c1Active) {
  const freqHz = wRad / (2 * Math.PI);
  const elements = [
    { id: 'vs', type: 'vsrc', n1: 'in', n2: '0', value: 1 },
    { id: 'r1', type: 'R', n1: 'in', n2: 'y', value: R1 },
    { id: 'r2', type: 'R', n1: 'y', n2: 'x', value: R2 },
    { id: 'c2', type: 'C', n1: 'x', n2: '0', value: C2 },
    c1Active
      ? { id: 'c1', type: 'C', n1: 'y', n2: 'out', value: c1F }
      : { id: 'c1', type: 'open', n1: 'y', n2: 'out' },
    // Ideal unity-gain op-amp buffer: A0 = 1e6, Ro = 1 Ohm (Vout = A0*(Vx - Vout))
    // vccs current from 0 -> out = gm * (Vx - Vout), R_out = 1 Ohm => Vout = gm*(Vx - Vout)
    { id: 'op_gm', type: 'vccs', n1: '0', n2: 'out', cp: 'x', cn: 'out', gm: 1e6 },
    { id: 'op_ro', type: 'R', n1: 'out', n2: '0', value: 1 },
  ];
  return mna.solveCircuit({ elements }, { freqHz });
}

const spec = {
  id: 'ec2-1202-sallen-key-lpf-probe',
  title: 'Sallen-Key LPF 노드 Y KCL 프로브',
  archetype: 'probe',
  modes: [
    {
      key: 'sk',
      label: 'Sallen-Key LPF',
      svg: SK_LPF_SVG,
      ariaLabel: 'Sallen-Key 2차 능동 저역 통과 필터 회로도',
    },
  ],
  predict: {
    mode: 'sk',
    prompt: '$R_1 = R_2 = 10\\text{ k}\\Omega$, $C_1 = 16\\text{ nF}$, $C_2 = 1\\text{ nF}$($Q = 2$)인 Sallen-Key 필터에서 귀환 커패시터 $C_1$을 떼어 내(개방)면 $\\omega = 25\\text{ krad/s}$에서 출력 크기 $|H|$와 피킹은 어떻게 될까요?',
    options: [
      { id: 'peak', label: '여전히 2차 필터이며 피킹이 더 커진다' },
      { id: 'first', label: '1차 RC 저역 통과 필터가 되어 피킹이 사라진다' },
      { id: 'zero', label: '출력이 모든 주파수에서 $0\\text{ V}$가 된다' },
    ],
    answerId: 'first',
    explain: '$C_1$을 개방하면 $R_1 + R_2$와 $C_2$로 된 1차 RC 저역 통과 필터만 남아 복소 극점과 피킹이 사라지고 출력 크기가 $1$ 아래로 내려갑니다.',
    check: {
      before: { params: { w: 25, c1: 16 }, disabledElems: [] },
      after: { params: { w: 25, c1: 16 }, disabledElems: ['c1'], causalStep: 2 },
      tiles: ['h_mag', 'vy_mag'],
    },
  },
  params: [
    { key: 'w', label: '각주파수 ω', min: 5, max: 500, step: 1, unit: 'krad/s', def: 50, scale: 'log' },
    { key: 'c1', label: '귀환 커패시터 C1', min: 0.5, max: 16, step: 0.5, unit: 'nF', def: 4 },
  ],
  elems: [
    { id: 'c1', label: '귀환 커패시터 C1 (끄면 1차 RC)' },
  ],
  causalSteps: [
    { id: 1, label: '입력 Vin 인가', detail: '$V_{\\text{in}} = 1\\text{ V}\\angle 0^\\circ$가 $R_1$을 통해 노드 $Y$를 구동합니다.' },
    { id: 2, label: '노드 Y KCL 분기', detail: '노드 $Y$에서 $R_1$, $R_2$, $C_1$으로 나가는 세 전류의 합이 $0$입니다.' },
    { id: 3, label: 'R2·C2와 노드 X', detail: '이상적 op amp는 $I_+ = 0$이므로 $R_2$ 전류가 모두 $C_2$로 흘러 $V_X$를 정합니다.' },
    { id: 4, label: '버퍼 출력과 C1 귀환', detail: '가상 단락으로 $V_{\\text{out}} = V_X$가 되고, $C_1$이 출력을 노드 $Y$로 되먹여 복소 극점을 만듭니다.' },
  ],
  presets: [
    { id: 'note_ex', label: '노트 예시 (Q=1.0)', params: { w: 50, c1: 4 }, disabledElems: [] },
    { id: 'butter', label: '버터워스 (Q≈0.71)', params: { w: 71, c1: 2 }, disabledElems: [] },
    { id: 'peaking', label: '강한 피킹 (Q=2.0)', params: { w: 25, c1: 16 }, disabledElems: [] },
    { id: 'dc_like', label: '저주파 극한', params: { w: 5, c1: 4 }, disabledElems: [] },
  ],
  steps: [
    {
      title: '저주파 극한: 커패시터 개방',
      text: '$\\omega = 5\\text{ krad/s}$에서는 커패시터 전류가 작아 $V_{\\text{out}} \\approx V_X \\approx V_Y \\approx V_{\\text{in}}$입니다.',
      params: { w: 5, c1: 4 },
      disabledElems: [],
      causalStep: 1,
    },
    {
      title: '공진 근처: C1 귀환이 노드 Y를 밀어 올려요',
      text: '$C_1 = 4\\text{ nF}$($Q=1$), $\\omega = 50\\text{ krad/s}$에서 $V_Y = (1 + j\\omega R_2 C_2) V_{\\text{out}}$ 관계가 성립합니다.',
      params: { w: 50, c1: 4 },
      disabledElems: [],
      causalStep: 2,
    },
    {
      title: '고주파 극한: C2 단락으로 출력 0',
      text: '$\\omega = 500\\text{ krad/s}$에서는 $C_2$가 노드 $X$를 접지에 가깝게 붙여 $V_{\\text{out}}$이 크게 줄어듭니다.',
      params: { w: 500, c1: 4 },
      disabledElems: [],
      causalStep: 3,
    },
    {
      title: 'C1을 떼어 내면 1차 RC로 바뀌어요',
      text: '$C_1$을 끄면 op amp의 정귀환 경로가 사라져 피킹 없는 1차 RC 저역 통과 필터가 됩니다.',
      params: { w: 25, c1: 16 },
      disabledElems: ['c1'],
      causalStep: 4,
    },
  ],
  toggles: [['labels', '노드 배지', true]],
  mistakes: {
    sk: [
      {
        title: 'R2 전류와 C2 전류가 다르다고 착각',
        text: '이상적 op amp의 (+) 입력 전류가 $0$이므로 $R_2$를 지난 전류는 빠짐없이 $C_2$로 흐릅니다($I_{R2} = sC_2 V_{\\text{out}}$).',
      },
      {
        title: 'R과 C만 쓰면 복소 극점이 절대 안 된다고 오해',
        text: '수동 RC만으로는 $Q \\le 1/2$이지만, op amp 버퍼와 $C_1$ 정귀환을 더하면 인덕터 없이도 $Q > 1/2$인 복소 극점을 만듭니다.',
      },
      {
        title: '저주파·고주파 커패시터 극한을 반대로 적용',
        text: '저주파($s\\to 0$)에서 커패시터는 개방이라 $V_{\\text{out}} = V_{\\text{in}}$이고, 고주파($s\\to\\infty$)에서 $C_2$가 단락되어 $V_{\\text{out}} = 0$입니다.',
      },
    ],
  },
  evaluate(state, mna) {
    const wKrad = Number(state.params.w);
    const wRad = wKrad * 1e3;
    const c1Nf = Number(state.params.c1);
    const c1F = c1Nf * 1e-9;
    const c1Active = !state.disabledElems.includes('c1');

    const solved = solveSK(mna, wRad, c1F, c1Active);
    const vIn = solved.nodes.in;
    const vY = solved.nodes.y;
    const vX = solved.nodes.x;
    const vOut = solved.nodes.out;

    const hMag = vOut.mag;
    const hDb = 20 * Math.log10(Math.max(hMag, 1e-6));
    const wnKrad = c1Active ? (1 / Math.sqrt(R1 * R2 * c1F * C2)) / 1e3 : (1 / ((R1 + R2) * C2)) / 1e3;
    const qVal = c1Active ? (1 / (R1 + R2)) * Math.sqrt((R1 * R2 * c1F) / C2) : 0;

    const iR1uA = solved.branches.r1.mag * 1e6;
    const iR2uA = solved.branches.r2.mag * 1e6;
    const iC1uA = c1Active ? solved.branches.c1.mag * 1e6 : 0;

    let diagnosis;
    if (!c1Active) {
      diagnosis = {
        kind: 'warn',
        title: 'C1 개방: 1차 RC 저역 통과로 퇴화',
        text: `귀환 경로 $C_1$이 끊어져 차단 주파수 $\\omega_p = 1/((R_1+R_2)C_2) = ${wnKrad.toFixed(1)}\\text{ krad/s}$인 1차 RC LPF로 동작합니다.`,
      };
    } else if (qVal > 1 / Math.SQRT2 + 0.02) {
      diagnosis = {
        kind: 'ok',
        title: `2차 복소 극점 · 피킹 영역 (Q = ${qVal.toFixed(2)})`,
        text: `$C_1$ 정귀환 덕분에 인덕터 없이 $Q > 1/\\sqrt{2}$인 복소 극점을 만들었습니다. $\\omega_n = ${wnKrad.toFixed(1)}\\text{ krad/s}$입니다.`,
      };
    } else if (qVal > 0.5) {
      diagnosis = {
        kind: 'ok',
        title: `2차 복소 극점 · 평탄 영역 (Q = ${qVal.toFixed(2)})`,
        text: `복소 극점이지만 $Q \\le 1/\\sqrt{2}$이므로 피킹 없이 매끄럽게 떨어집니다($\\omega_n = ${wnKrad.toFixed(1)}\\text{ krad/s}$).`,
      };
    } else {
      diagnosis = {
        kind: 'info',
        title: `2차 실수 극점 영역 (Q = ${qVal.toFixed(2)})`,
        text: `$C_1$이 작아 $Q \\le 0.5$이므로 실수 극점 둘로 나뉘어 완만하게 감소합니다.`,
      };
    }

    const exactPts = [];
    const nPts = 60;
    for (let i = 0; i <= nPts; i += 1) {
      const fW = 5 * Math.pow(500 / 5, i / nPts);
      const sPt = solveSK(mna, fW * 1e3, c1F, c1Active);
      const dbPt = Math.min(18, Math.max(-44, 20 * Math.log10(Math.max(sPt.nodes.out.mag, 1e-6))));
      exactPts.push([Number(fW.toFixed(2)), Number(dbPt.toFixed(2))]);
    }

    return {
      tiles: [
        { id: 'h_mag', label: '출력 크기 |H|', val: `${hMag.toFixed(3)} (${hDb.toFixed(1)} dB)` },
        { id: 'vy_mag', label: '노드 Y 크기 |VY|', val: `${vY.mag.toFixed(3)} V` },
        { id: 'q_val', label: c1Active ? '양호도 Q' : '필터 차수', val: c1Active ? `${qVal.toFixed(2)} (ωn=${wnKrad.toFixed(1)})` : '1차 RC' },
      ],
      diagnosis,
      formula: c1Active
        ? '$$\\begin{aligned}H(s) &= \\frac{\\omega_n^2}{s^2 + \\frac{\\omega_n}{Q}s + \\omega_n^2} \\\\ \\omega_n &= \\frac{1}{\\sqrt{R_1 R_2 C_1 C_2}} \\\\ V_Y &= (1 + s R_2 C_2)V_{\\text{out}}\\end{aligned}$$'
        : '$$\\begin{aligned}H(s) &= \\frac{1}{(R_1 + R_2)C_2 s + 1} \\\\ &(C_1\\text{ 개방})\\end{aligned}$$',
      summary: `$\\omega = ${wKrad.toFixed(1)}\\text{ krad/s}$에서 $|V_Y| = ${vY.mag.toFixed(3)}\\text{ V}$, $|V_X| = |V_{\\text{out}}| = ${vOut.mag.toFixed(3)}\\text{ V}$(위상 $${vOut.phaseDeg.toFixed(1)}^\\circ$)입니다. 노드 $Y$ 가지 전류 크기는 $I_{R1} = ${iR1uA.toFixed(1)}\\,\\mu\\text{A}$, $I_{R2} = I_{C2} = ${iR2uA.toFixed(1)}\\,\\mu\\text{A}$, $I_{C1} = ${iC1uA.toFixed(1)}\\,\\mu\\text{A}$입니다.`,
      nodes: {
        in: { badge: `${vIn.mag.toFixed(2)} V`, hot: state.causalStep === 1 },
        y: { badge: `${vY.mag.toFixed(2)} V`, hot: state.causalStep === 2 },
        x: { badge: `${vX.mag.toFixed(2)} V`, hot: state.causalStep === 3 },
        out: { badge: `${vOut.mag.toFixed(2)} V`, hot: state.causalStep === 4 },
      },
      branches: {
        i_r1: { hot: state.causalStep === 1 },
        i_r2: { hot: state.causalStep === 2 || state.causalStep === 3 },
        i_c2: { hot: state.causalStep === 3 },
        i_c1: { hot: c1Active && (state.causalStep === 2 || state.causalStep === 4), dim: !c1Active },
      },
      elems: {
        c1: { hot: c1Active && (state.causalStep === 2 || state.causalStep === 4) },
      },
      plotData: {
        title: 'Sallen-Key 크기 응답 |H(jω)| (dB)',
        ariaLabel: 'Sallen-Key 저역 통과 필터의 주파수별 크기 응답 그래프',
        xLabel: 'ω (krad/s)',
        yLabel: '|H| (dB)',
        xScale: 'log',
        xMin: 5,
        xMax: 500,
        yMin: -44,
        yMax: 18,
        exact: exactPts,
        exactLabel: c1Active ? `2차 SK (Q=${qVal.toFixed(2)})` : '1차 RC (C1 개방)',
        marker: [wKrad, Number(Math.min(18, Math.max(-44, hDb)).toFixed(2))],
      },
    };
  },
};

module.exports = spec;
