// Virtual-ground KCL at the two inverting inputs, with X = -Y.
// Each reduced equation is stamped at its corresponding output node.
const resistance = 10000;
const centerMHz = 10;
const capacitance = 1 / (2 * Math.PI * centerMHz * 1e6 * resistance);

function response(mna, frequencyMHz, r1, r3) {
  const elements = [
    { id: 'source', type: 'vsrc', n1: 'in', n2: '0', value: 1 },
    { id: 'input', type: 'vccs', n1: 'bp', n2: '0', cp: 'in', cn: '0', gm: 1 / r1 },
    { id: 'r3', type: 'R', n1: 'bp', n2: '0', value: r3 },
    { id: 'c1', type: 'C', n1: 'bp', n2: '0', value: capacitance },
    { id: 'feedback', type: 'vccs', n1: '0', n2: 'bp', cp: 'lp', cn: '0', gm: 1 / resistance },
    { id: 'second', type: 'vccs', n1: 'lp', n2: '0', cp: 'bp', cn: '0', gm: 1 / resistance },
    { id: 'c2', type: 'C', n1: 'lp', n2: '0', value: capacitance },
  ];
  const result = mna.solveCircuit({ elements }, { freqHz: frequencyMHz * 1e6 });
  if (!result.ok) throw new Error(result.reason);
  return result.nodes;
}

const circuit = `<svg viewBox="-12 -47 366 299" role="img" aria-label="Tow–Thomas 바이쿼드의 두 출력과 반전 귀환 경로">
<path class="fig-ink" d="M16 182H28M64 182H82M70 182V40H178M214 40H318V202M70 88H85M121 88H136M70 136H100M106 136H158M136 88V192M120 192H146M182 192H202M190 192V150H220M226 150H256V202M240 202H276M304 202H318M82 202H76V220M202 212H196V228"/>
<g data-symbol="resistor" data-causal-step="1" data-branch="r1">
<path class="fig-ink" d="M28 182l3 -6 6 12 6 -12 6 12 6 -12 6 12 3 -6"/>
</g>
<g data-symbol="resistor">
<path class="fig-ink" d="M178 40l3 -6 6 12 6 -12 6 12 6 -12 6 12 3 -6"/>
</g>
<g data-symbol="resistor" data-causal-step="2" data-branch="r3">
<path class="fig-ink" d="M85 88l3 -6 6 12 6 -12 6 12 6 -12 6 12 3 -6"/>
</g>
<g data-symbol="capacitor">
<path class="fig-ink" d="M100 129V143M106 129V143"/>
</g>
<g data-symbol="resistor">
<path class="fig-accent" d="M146 192l3 -6 6 12 6 -12 6 12 6 -12 6 12 3 -6"/>
</g>
<g data-symbol="capacitor">
<path class="fig-accent" d="M220 143V157M226 143V157"/>
</g>
<g data-symbol="amp" data-causal-step="3" data-branch="oa1">
<path class="fig-ink" d="M82 170L120 192L82 214Z"/>
<path class="fig-ink" d="M85 182h7M85 202h7M88.5 198.5v7"/>
</g>
<g data-symbol="amp">
<path class="fig-ink" d="M202 180L240 202L202 224Z"/>
<path class="fig-ink" d="M205 192h7M205 212h7M208.5 208.5v7"/>
</g>
<g data-symbol="inverter">
<path class="fig-ink" d="M276 186L304 202L276 218Z"/>
<path class="fig-ink" d="M280 202h5M288 198v8M286 199l2 -1"/>
</g>
<g data-symbol="ground">
<path class="fig-ink" d="M66 220H86M70 225H82M73 230H79"/>
</g>
<g data-symbol="ground">
<path class="fig-ink" d="M186 228H206M190 233H202M193 238H199"/>
</g>
<circle class="fig-dot" data-node-color="blue" cx="16" cy="182" r="3.5"/>
<circle class="fig-dot" data-node-color="red" cx="70" cy="182" r="3.5"/>
<circle class="fig-dot" data-node-color="red" cx="70" cy="88" r="3.5"/>
<circle class="fig-dot" data-node-color="red" cx="70" cy="136" r="3.5"/>
<circle class="fig-dot" data-node="vout" data-node-color="blue" cx="136" cy="136" r="3.5"/>
<circle class="fig-dot" data-node="vout" data-node-color="blue" cx="136" cy="192" r="3.5"/>
<circle class="fig-dot" data-node="vout" data-node-color="blue" cx="158" cy="136" r="3.5"/>
<circle class="fig-dot" data-node-color="red" cx="190" cy="192" r="3.5"/>
<circle class="fig-dot" data-node="y" data-node-color="blue" cx="256" cy="202" r="3.5"/>
<circle class="fig-dot" data-node-color="red" cx="318" cy="202" r="3.5"/>
<text class="fig-text fig-math" data-node-color="blue" x="16" y="158" text-anchor="middle">V<tspan baseline-shift="sub" font-size="78%">in</tspan>
</text>
<text class="fig-text fig-math" x="46" y="208" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">1</tspan>
</text>
<text class="fig-text fig-math" x="196" y="20" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">4</tspan>
</text>
<text class="fig-text fig-math" x="103" y="68" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">3</tspan>
</text>
<text class="fig-text fig-math" x="103" y="114" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">1</tspan>
</text>
<text class="fig-text fig-math" x="164" y="218" text-anchor="middle">R<tspan baseline-shift="sub" font-size="78%">2</tspan>
</text>
<text class="fig-text fig-math" x="223" y="128" text-anchor="middle">C<tspan baseline-shift="sub" font-size="78%">2</tspan>
</text>
<text class="fig-text fig-math" data-node="vout" data-node-color="blue" x="146" y="119">V<tspan baseline-shift="sub" font-size="78%">out</tspan>
</text>
<text class="fig-text fig-math" data-node="y" data-node-color="blue" x="256" y="228" text-anchor="middle">Y</text>
<text class="fig-text fig-math" data-node-color="red" x="329" y="207">X</text>
<g data-badges><g data-badge-for="vout" transform="translate(92,-24)"></g><g data-badge-for="y" transform="translate(250,-24)"></g></g>
</svg>`;

const spec = {
  "id": "tt-1209-2",
  "title": "대역폭과 중심 이득 조정",
  "archetype": "probe",
  "modes": [
    {
      "key": "tt",
      "label": "Tow–Thomas",
      "svg": circuit,
      "ariaLabel": "Tow–Thomas 바이쿼드"
    }
  ],
  "params": [
    {
      "key": "r1",
      "label": "입력 저항 R₁",
      "min": 1,
      "max": 10,
      "step": 0.5,
      "unit": "kΩ",
      "def": 2
    },
    {
      "key": "r3",
      "label": "귀환 저항 R₃",
      "min": 5,
      "max": 40,
      "step": 1,
      "unit": "kΩ",
      "def": 20
    }
  ],
  "predict": {
    "prompt": "귀환 저항을 고정하고 입력 저항만 두 배로 키우면 대역폭과 중심 이득은 어떻게 될까요?",
    "options": [
      {
        "id": "0",
        "label": "폭은 그대로, 이득은 절반"
      },
      {
        "id": "1",
        "label": "폭과 이득 모두 절반"
      }
    ],
    "answerId": "0",
    "explain": "입력 저항을 키우면 입력 전류가 줄어 전달함수 분자의 크기가 작아집니다. 분모는 그대로이고 중심에서의 출력 크기가 절반이 됩니다.",
    "check": {
      "before": {
        "params": {
          "r1": 2,
          "r3": 20
        }
      },
      "after": {
        "params": {
          "r1": 4,
          "r3": 20
        }
      },
      "tiles": [
        "대역폭",
        "중심 이득"
      ]
    }
  },
  "causalSteps": [
    {
      "id": 1,
      "label": "입력 저항",
      "detail": "입력 저항이 합산점에 들어가는 전류를 정합니다."
    },
    {
      "id": 2,
      "label": "귀환 저항",
      "detail": "귀환 저항과 첫 커패시터가 감쇠와 대역폭을 정합니다."
    },
    {
      "id": 3,
      "label": "중심 이득",
      "detail": "중심에서는 두 리액턴스 항이 상쇄되어 저항비가 남습니다."
    }
  ],
  "presets": [
    {
      "id": "target",
      "label": "강의 설계값",
      "params": {
        "r1": 2,
        "r3": 20
      }
    },
    {
      "id": "narrow",
      "label": "폭을 절반으로",
      "params": {
        "r1": 2,
        "r3": 40
      }
    },
    {
      "id": "restore",
      "label": "폭을 유지하고 이득 복원",
      "params": {
        "r1": 4,
        "r3": 40
      }
    }
  ],
  "steps": [
    {
      "title": "강의 설계값",
      "text": "10 MHz에서 이득 10배, 폭 5 MHz를 확인하세요.",
      "params": {
        "r1": 2,
        "r3": 20
      }
    },
    {
      "title": "폭을 절반으로",
      "text": "R₃를 40 kΩ으로 키우면 폭은 2.5 MHz로 줄고 이득은 20배로 커집니다.",
      "params": {
        "r1": 2,
        "r3": 40
      }
    },
    {
      "title": "폭을 유지하고 이득 복원",
      "text": "R₁을 4 kΩ으로 키우면 폭 2.5 MHz에서 이득이 10배로 돌아옵니다.",
      "params": {
        "r1": 4,
        "r3": 40
      }
    }
  ],
  "toggles": [
    [
      "labels",
      "출력 크기 배지",
      true
    ]
  ],
  "mistakes": {
    "tt": [
      {
        "title": "10배와 10 dB",
        "text": "전압 이득 10배는 20 dB입니다."
      },
      {
        "title": "폭과 중심",
        "text": "R₃를 키우면 폭이 좁아지고 중심 주파수는 유지됩니다."
      },
      {
        "title": "조정 순서",
        "text": "R₃는 중심 이득에도 들어갑니다. 폭을 먼저 맞춘 뒤 R₁으로 높이를 조정하세요."
      }
    ]
  }
};

spec.evaluate = function evaluate(state, mna) {
  const f = centerMHz, r1 = state.params.r1 * 1000, r3 = state.params.r3 * 1000;
  const { bp, lp } = response(mna, f, r1, r3);
  const band = [], low = [];
  for (let index = 0; index <= 100; index++) {
    const x = 10 ** (index / 50);
    const sample = response(mna, x, r1, r3);
    band.push([x, sample.bp.mag]);
    low.push([x, sample.lp.mag]);
  }
  const tiles = [
    { label: '중심 주파수', val: centerMHz + ' MHz' },
    { label: '대역폭', val: (1 / (2 * Math.PI * r3 * capacitance * 1e6)).toFixed(3) + ' MHz' },
    { label: '중심 이득', val: bp.mag.toFixed(3) + ' V/V' },
  ];
  return {
    tiles,
    nodes: {
      vout: { badge: '첫 출력 ' + bp.mag.toFixed(2) + ' V' },
      y: { badge: 'Y ' + lp.mag.toFixed(2) + ' V' },
    },
    plotData: { xScale: 'log', xLabel: '주파수 (MHz)', yLabel: '크기 (V/V)',
      exact: band, exactLabel: '대역통과', marker: [f, bp.mag], },
    diagnosis: { kind: 'info', title: '예제 회로 조건', text: '이상적 연산증폭기와 −1배 반전기, 입력 진폭 1 V. R₂ = R₄ = 10 kΩ, C₁ = C₂ ≈ 1.592 pF. 배지는 중심 주파수에서 읽은 전압 크기입니다.' },
    formula: "$$B=\\frac{1}{2\\pi R_3 C_1},\\quad |H(f_0)|=\\frac{R_3}{R_1}$$",
    summary: '봉우리보다 3 dB 낮은 두 주파수의 간격은 ' + tiles[1].val + '입니다. 중심에서의 전압 이득은 ' + (20 * Math.log10(bp.mag)).toFixed(2) + ' dB입니다.',
    branches: { r1: { hot: state.causalStep === 1 }, r3: { hot: state.causalStep === 2 }, oa1: { hot: state.causalStep === 3 } },
  };
};

module.exports = spec;
