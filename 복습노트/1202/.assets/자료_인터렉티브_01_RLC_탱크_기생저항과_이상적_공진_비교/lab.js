// 1202 Interactive Lab 1: RLC 탱크 기생저항과 이상적 공진 비교 (approx)
const RLC_TANK_SVG = [
  '<svg viewBox="0 0 460 250" role="img" aria-label="병렬 RLC 탱크와 시험 전류원 회로도">',
  '  <g data-causal-step="1">',
  '    <line class="fig-ink" x1="70" y1="80" x2="70" y2="116"/>',
  '    <line class="fig-ink" x1="70" y1="154" x2="70" y2="200"/>',
  '    <g class="sym" data-symbol="isrc">',
  '      <circle class="fig-ink" cx="70" cy="135" r="19"/>',
  '      <path class="fig-ink" d="M70 146v-20m-5 6 5-6 5 6"/>',
  '    </g>',
  '    <g class="sym" data-symbol="gnd">',
  '      <line class="fig-ink" x1="58" y1="200" x2="82" y2="200"/>',
  '      <line class="fig-ink" x1="62" y1="206" x2="78" y2="206"/>',
  '      <line class="fig-ink" x1="66" y1="212" x2="74" y2="212"/>',
  '    </g>',
  '    <text class="fig-text fig-math" x="30" y="139" text-anchor="middle">i<tspan baseline-shift="sub" font-size="78%">t</tspan></text>',
  '  </g>',
  '  <line class="fig-ink" data-branch="i_in" data-causal-step="1" x1="70" y1="80" x2="170" y2="80"/>',
  '  <line class="fig-ink" x1="170" y1="80" x2="370" y2="80"/>',
  '  <line class="fig-ink" x1="70" y1="200" x2="370" y2="200"/>',
  '  <circle class="fig-dot" data-node="tank" data-node-color="blue" cx="170" cy="80" r="4"/>',
  '  <text class="fig-text fig-math" data-node="tank" data-node-color="blue" x="120" y="54" text-anchor="middle">v<tspan baseline-shift="sub" font-size="78%">t</tspan></text>',
  '  <g data-causal-step="2">',
  '    <line class="fig-ink" data-branch="i_L" x1="170" y1="80" x2="170" y2="108"/>',
  '    <g class="sym" data-symbol="inductor">',
  '      <path class="fig-ink" d="M170 108c11 0 11 13 0 13c11 0 11 13 0 13c11 0 11 13 0 13c11 0 11 13 0 13"/>',
  '    </g>',
  '    <line class="fig-ink" x1="170" y1="160" x2="170" y2="200"/>',
  '    <text class="fig-text fig-math" x="136" y="139" text-anchor="end">L<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '    <circle class="fig-dot" cx="270" cy="80" r="3.5"/>',
  '    <line class="fig-ink" data-branch="i_C" x1="270" y1="80" x2="270" y2="128"/>',
  '    <g class="sym" data-symbol="capacitor">',
  '      <line class="fig-ink" x1="254" y1="128" x2="286" y2="128"/>',
  '      <line class="fig-ink" x1="254" y1="142" x2="286" y2="142"/>',
  '    </g>',
  '    <line class="fig-ink" x1="270" y1="142" x2="270" y2="200"/>',
  '    <text class="fig-text fig-math" x="234" y="139" text-anchor="end">C<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '  </g>',
  '  <g data-elem="r1" data-causal-step="3">',
  '    <line class="fig-ink" data-branch="i_R" x1="370" y1="80" x2="370" y2="106"/>',
  '    <g class="sym" data-symbol="resistor">',
  '      <path class="fig-ink" d="M370 106v6l-7 4 14 6-14 6 14 6-14 6 14 6-7 4v6"/>',
  '    </g>',
  '    <line class="fig-ink" x1="370" y1="156" x2="370" y2="200"/>',
  '    <text class="fig-text fig-math" x="404" y="139" text-anchor="start">R<tspan baseline-shift="sub" font-size="78%">1</tspan></text>',
  '  </g>',
  '  <g class="sym" data-symbol="gnd">',
  '    <line class="fig-ink" x1="258" y1="200" x2="282" y2="200"/>',
  '    <line class="fig-ink" x1="262" y1="206" x2="278" y2="206"/>',
  '    <line class="fig-ink" x1="266" y1="212" x2="274" y2="212"/>',
  '  </g>',
  '  <text class="fig-muted" x="230" y="236" text-anchor="middle">L<tspan baseline-shift="sub" font-size="78%">1</tspan> = 1 mH · C<tspan baseline-shift="sub" font-size="78%">1</tspan> = 1 nF · ω<tspan baseline-shift="sub" font-size="78%">n</tspan> = 1.00 Mrad/s</text>',
  '  <g data-badges>',
  '    <g data-badge-for="tank" transform="translate(170, 28)"></g>',
  '  </g>',
  '</svg>',
].join('\n');

const L1 = 1e-3;
const C1 = 1e-9;
const WN = 1 / Math.sqrt(L1 * C1); // 1e6 rad/s
const R_IDEAL = 1e8; // 100 MΩ to avoid singularity at exact resonance

function solveTank(mna, wRad, r1Ohm, r1Active) {
  const freqHz = wRad / (2 * Math.PI);
  return mna.solveCircuit({
    elements: [
      { id: 'it', type: 'isrc', n1: '0', n2: 'tank', value: 1e-3 }, // 1 mA into tank
      { id: 'l1', type: 'L', n1: 'tank', n2: '0', value: L1 },
      { id: 'c1', type: 'C', n1: 'tank', n2: '0', value: C1 },
      { id: 'r1', type: 'R', n1: 'tank', n2: '0', value: r1Active ? r1Ohm : R_IDEAL },
    ],
  }, { freqHz });
}

function fmtOhm(val) {
  if (val >= 1e6) return `${(val / 1e6).toFixed(2)} MΩ`;
  if (val >= 1e3) return `${(val / 1e3).toFixed(2)} kΩ`;
  return `${val.toFixed(1)} Ω`;
}

const spec = {
  id: 'ec2-1202-rlc-tank-approx',
  title: 'RLC 탱크 기생저항과 이상적 공진 비교',
  archetype: 'approx',
  modes: [
    {
      key: 'rlc',
      label: 'RLC 탱크',
      svg: RLC_TANK_SVG,
      ariaLabel: '병렬 RLC 탱크와 시험 전류원 회로도',
    },
  ],
  predict: {
    mode: 'rlc',
    prompt: '$L_1 = 1\\text{ mH}$, $C_1 = 1\\text{ nF}$ 탱크에 병렬 기생저항 $R_1 = 10\\text{ k}\\Omega$이 있을 때, 공진 주파수 $\\omega_n = 1\\text{ Mrad/s}$에서 임피던스 $|Z_2|$는 얼마일까요?',
    options: [
      { id: 'inf', label: '무한대 ($\\infty$)' },
      { id: 'r1', label: '$R_1 = 10\\text{ k}\\Omega$' },
      { id: 'zero', label: '$0\\,\\Omega$' },
    ],
    answerId: 'r1',
    explain: '공진 주파수에서는 $L_1$과 $C_1$의 어드미턴스가 서로 상쇄되어 $0$이 되므로, 병렬 등가 기생저항 $R_1 = 10\\text{ k}\\Omega$만 남습니다.',
    check: {
      after: { params: { w: 1.0, r1: 10 }, disabledElems: [], causalStep: 3 },
      tiles: ['z_mag', 'q_val'],
    },
  },
  params: [
    { key: 'w', label: '각주파수 ω', min: 0.3, max: 3.0, step: 0.02, unit: 'Mrad/s', def: 1.0, scale: 'log' },
    { key: 'r1', label: '기생저항 R1', min: 1, max: 30, step: 0.5, unit: 'kΩ', def: 10 },
  ],
  elems: [
    { id: 'r1', label: '기생저항 R1 포함 (끄면 이상적 LC)' },
  ],
  causalSteps: [
    { id: 1, label: '시험 전류 인가', detail: '$1\\text{ mA}$ 정현파 시험 전류가 탱크 단자로 들어옵니다.' },
    { id: 2, label: 'L1·C1 어드미턴스 상쇄', detail: '공진에 가까워질수록 $L_1$과 $C_1$ 전류는 크기가 같고 위상이 반대입니다.' },
    { id: 3, label: 'R1 전류와 임피던스 결정', detail: '상쇄되고 남은 외부 전류가 $R_1$으로 흘러 공진 임피던스가 $R_1$에서 멈춥니다.' },
  ],
  presets: [
    { id: 'res', label: '공진 (Q=10)', params: { w: 1.0, r1: 10 }, disabledElems: [] },
    { id: 'half', label: '공진 절반 (ω=0.5)', params: { w: 0.5, r1: 10 }, disabledElems: [] },
    { id: 'lowq', label: '큰 손실 (Q=2)', params: { w: 1.0, r1: 2 }, disabledElems: [] },
    { id: 'highq', label: '높은 Q (Q=20)', params: { w: 1.0, r1: 20 }, disabledElems: [] },
  ],
  steps: [
    {
      title: '저주파에서는 인덕터가 단락이에요',
      text: '$\\omega = 0.3\\text{ Mrad/s}$에서는 $L_1$의 임피던스가 작아 전류가 대부분 $L_1$으로 빠져나가고 $|Z_2|$가 작습니다.',
      params: { w: 0.3, r1: 10 },
      disabledElems: [],
      causalStep: 2,
    },
    {
      title: '공진에서는 R1만 남아요',
      text: '$\\omega = 1.0\\text{ Mrad/s}$에서 $L_1$과 $C_1$ 어드미턴스가 정확히 지워져 $|Z_2| = R_1 = 10\\text{ k}\\Omega$이 됩니다.',
      params: { w: 1.0, r1: 10 },
      disabledElems: [],
      causalStep: 3,
    },
    {
      title: '고주파에서는 커패시터가 단락이에요',
      text: '$\\omega = 3.0\\text{ Mrad/s}$에서는 $C_1$의 임피던스가 작아 전류가 $C_1$으로 빠져나가고 $|Z_2|$가 다시 떨어집니다.',
      params: { w: 3.0, r1: 10 },
      disabledElems: [],
      causalStep: 2,
    },
  ],
  toggles: [['labels', '노드 배지', true]],
  mistakes: {
    rlc: [
      {
        title: '실제 탱크의 공진 임피던스를 무한대로 착각',
        text: '병렬 등가 기생저항 $R_1$이 유한하면 극점이 허수축을 떠나므로 공진에서 $|Z_2| = R_1$으로 유한합니다.',
      },
      {
        title: '직렬 손실 저항과 병렬 등가 R1의 방향 혼동',
        text: '인덕터 도선의 직렬 저항이 커질수록 병렬 등가 $R_1$은 오히려 작아지고 $Q = R_1\\sqrt{C_1/L_1}$도 작아집니다.',
      },
      {
        title: 'R1이 공진 주파수까지 바꾼다고 오해',
        text: '공진 주파수는 $\\omega_n = 1/\\sqrt{L_1 C_1}$로 $L_1$과 $C_1$만 정하며, $R_1$은 공진 높이와 $Q$만 바꿉니다.',
      },
    ],
  },
  evaluate(state, mna) {
    const wMrad = Number(state.params.w);
    const wRad = wMrad * 1e6;
    const r1Ohm = Number(state.params.r1) * 1000;
    const r1Active = !state.disabledElems.includes('r1');

    const solved = solveTank(mna, wRad, r1Ohm, r1Active);
    const vTank = solved.nodes.tank;
    const zMag = vTank.mag / 1e-3; // Ohm
    const zDb = 20 * Math.log10(Math.max(zMag, 1e-3));
    const iLMag = solved.branches.l1.mag * 1e3; // mA
    const iCMag = solved.branches.c1.mag * 1e3; // mA
    const iRMag = solved.branches.r1.mag * 1e3; // mA
    const qVal = r1Active ? r1Ohm * Math.sqrt(C1 / L1) : R_IDEAL * Math.sqrt(C1 / L1);

    // Ideal LC impedance for comparison (capped at 120 dBΩ = 1 MΩ for plotting/error)
    const denomIdeal = Math.abs(1 - (wRad * wRad * L1 * C1));
    const zIdealRaw = denomIdeal > 1e-6 ? (wRad * L1) / denomIdeal : 1e6;
    const zIdealCapped = Math.min(zIdealRaw, 1e6);
    const zIdealDb = 20 * Math.log10(Math.max(zIdealCapped, 1e-3));

    const errPct = r1Active
      ? (denomIdeal < 1e-3 ? 100 : Math.min(999, (Math.abs(zIdealRaw - zMag) / Math.max(zMag, 1e-9)) * 100))
      : 0;

    // Build Bode magnitude plot (dBΩ vs Mrad/s, log x)
    const exactPts = [];
    const approxPts = [];
    const nPts = 65;
    for (let i = 0; i <= nPts; i += 1) {
      const fW = 0.3 * Math.pow(3.0 / 0.3, i / nPts);
      const wPt = fW * 1e6;
      const sPt = solveTank(mna, wPt, r1Ohm, r1Active);
      const zPt = sPt.nodes.tank.mag / 1e-3;
      const dbPt = Math.min(110, Math.max(40, 20 * Math.log10(Math.max(zPt, 1e-3))));
      exactPts.push([Number(fW.toFixed(4)), Number(dbPt.toFixed(2))]);

      const dId = Math.abs(1 - wPt * wPt * L1 * C1);
      const zId = dId > 1e-5 ? Math.min(1e6, (wPt * L1) / dId) : 1e6;
      const dbId = Math.min(110, Math.max(40, 20 * Math.log10(Math.max(zId, 1e-3))));
      approxPts.push([Number(fW.toFixed(4)), Number(dbId.toFixed(2))]);
    }

    const nearRes = Math.abs(wMrad - 1.0) <= 0.08;
    let diagnosis;
    if (!r1Active) {
      diagnosis = {
        kind: 'info',
        title: '이상적 LC 탱크 근사 (R1 제거)',
        text: '기생저항을 떼어 내면 극점이 허수축에 붙어 공진에서 임피던스가 매우 크게 솟습니다(수치 안정용 $100\\text{ M}\\Omega$ 적용).',
      };
    } else if (nearRes) {
      diagnosis = {
        kind: 'warn',
        title: '공진 근처: 이상적 근사 붕괴',
        text: `$L_1$($${iLMag.toFixed(2)}\\text{ mA}$)과 $C_1$($${iCMag.toFixed(2)}\\text{ mA}$) 전류가 상쇄되어 $R_1$($${iRMag.toFixed(2)}\\text{ mA}$)이 공진 높이를 $|Z_2| \\approx ${fmtOhm(zMag)}$로 제한합니다.`,
      };
    } else if (errPct < 10) {
      diagnosis = {
        kind: 'ok',
        title: '공진 밖: 이상적 LC 근사 성립',
        text: `공진에서 떨어져 있어 ${wMrad < 1 ? '$L_1$' : '$C_1$'} 가지가 임피던스를 지배하므로 이상적 LC 식과 오차가 작습니다.`,
      };
    } else {
      diagnosis = {
        kind: 'warn',
        title: '전이 구간: 기생저항 영향 증가',
        text: '공진에 가까워지면서 $R_1$ 손실 때문에 실제 임피던스가 이상적 곡선 아래로 눌립니다.',
      };
    }

    return {
      tiles: [
        { id: 'z_mag', label: '탱크 임피던스 |Z2|', val: fmtOhm(zMag) },
        { id: 'q_val', label: '양호도 Q', val: r1Active ? qVal.toFixed(1) : '∞ (이상적)' },
        { id: 'z_phase', label: '임피던스 위상', val: `${vTank.phaseDeg.toFixed(1)}°` },
      ],
      diagnosis,
      formula: '$$\\begin{aligned}Z_2(j\\omega) &= \\frac{1}{\\frac{1}{R_1} + j\\left(\\omega C_1 - \\frac{1}{\\omega L_1}\\right)} \\\\ Q &= R_1\\sqrt{\\frac{C_1}{L_1}}\\end{aligned}$$',
      summary: `현재 $\\omega = ${wMrad.toFixed(2)}\\text{ Mrad/s}$에서 $|Z_2| = ${fmtOhm(zMag)}$(${zDb.toFixed(1)} dBΩ)입니다. $i_L = ${iLMag.toFixed(2)}\\text{ mA}$, $i_C = ${iCMag.toFixed(2)}\\text{ mA}$, $i_R = ${iRMag.toFixed(2)}\\text{ mA}$로 나뉘며, ${nearRes && r1Active ? '공진에서 $L_1$·$C_1$ 전류가 상쇄되어 외부 전류 $1\\text{ mA}$가 $R_1$에 집중됩니다.' : '공진 밖에서는 임피던스가 작은 가지로 전류가 몰립니다.'}`,
      nodes: {
        tank: {
          badge: fmtOhm(zMag),
          hot: state.causalStep === 1 || state.causalStep === 3 || nearRes,
        },
      },
      branches: {
        i_in: { hot: state.causalStep === 1 },
        i_L: { hot: state.causalStep === 2 || wMrad < 0.85 },
        i_C: { hot: state.causalStep === 2 || wMrad > 1.15 },
        i_R: { hot: r1Active && (state.causalStep === 3 || nearRes), dim: !r1Active },
      },
      elems: {
        r1: { hot: r1Active && (state.causalStep === 3 || nearRes) },
      },
      plotData: {
        title: '주파수별 임피던스 크기 비교 (dBΩ)',
        ariaLabel: '실제 RLC 탱크와 이상적 LC 탱크의 주파수별 임피던스 크기 비교 그래프',
        xLabel: 'ω (Mrad/s)',
        yLabel: '|Z| (dBΩ)',
        xScale: 'log',
        xMin: 0.3,
        xMax: 3.0,
        yMin: 40,
        yMax: 110,
        exact: exactPts,
        approx: approxPts,
        exactLabel: r1Active ? '실제 RLC |Z2|' : 'R1 제거 |Z|',
        approxLabel: '이상적 LC |Z1|',
        marker: [wMrad, Number(Math.min(110, Math.max(40, zDb)).toFixed(2))],
        approxMarker: [wMrad, Number(Math.min(110, Math.max(40, zIdealDb)).toFixed(2))],
        errPct: Number(errPct.toFixed(1)),
        thresholdPct: 10,
      },
    };
  },
};

module.exports = spec;
