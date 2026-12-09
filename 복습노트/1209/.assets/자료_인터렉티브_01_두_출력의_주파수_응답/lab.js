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
<g data-symbol="resistor">
<path class="fig-ink" d="M85 88l3 -6 6 12 6 -12 6 12 6 -12 6 12 3 -6"/>
</g>
<g data-symbol="capacitor">
<path class="fig-ink" d="M100 129V143M106 129V143"/>
</g>
<g data-symbol="resistor">
<path class="fig-accent" d="M146 192l3 -6 6 12 6 -12 6 12 6 -12 6 12 3 -6"/>
</g>
<g data-symbol="capacitor" data-causal-step="3" data-branch="c2">
<path class="fig-accent" d="M220 143V157M226 143V157"/>
</g>
<g data-symbol="amp" data-causal-step="2" data-branch="oa1">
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
  "id": "tt-1209-1",
  "title": "두 출력의 주파수 응답",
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
      "key": "f",
      "label": "입력 주파수",
      "min": 1,
      "max": 40,
      "step": 0.5,
      "unit": "MHz",
      "def": 10
    }
  ],
  "predict": {
    "prompt": "입력을 10 MHz에서 20 MHz로 올리면 둘째 출력 Y는 첫 출력에 비해 얼마나 클까요?",
    "options": [
      {
        "id": "0",
        "label": "첫 출력의 절반"
      },
      {
        "id": "1",
        "label": "첫 출력의 두 배"
      }
    ],
    "answerId": "0",
    "explain": "같은 두 출력 사이에서 둘째 적분기의 크기 비는 주파수에 반비례합니다.",
    "check": {
      "before": {
        "params": {
          "f": 10
        }
      },
      "after": {
        "params": {
          "f": 20
        }
      },
      "tiles": [
        "두 출력의 비",
        "Y 크기"
      ]
    }
  },
  "causalSteps": [
    {
      "id": 1,
      "label": "첫 합산점",
      "detail": "입력 전류와 귀환 전류가 첫 적분기의 합산점에 모입니다."
    },
    {
      "id": 2,
      "label": "첫 출력",
      "detail": "첫 단의 출력 전압이 두 번째 적분기의 입력 저항에 걸립니다."
    },
    {
      "id": 3,
      "label": "둘째 적분기",
      "detail": "두 번째 적분기는 주파수가 높을수록 첫 출력의 크기를 더 작게 전달합니다."
    }
  ],
  "presets": [
    {
      "id": "low",
      "label": "낮은 주파수",
      "params": {
        "f": 1
      }
    },
    {
      "id": "center",
      "label": "중심 주파수",
      "params": {
        "f": 10
      }
    },
    {
      "id": "high",
      "label": "높은 주파수",
      "params": {
        "f": 40
      }
    }
  ],
  "steps": [
    {
      "title": "낮은 주파수",
      "text": "1 MHz에서는 Y의 크기가 첫 출력의 10배입니다.",
      "params": {
        "f": 1
      }
    },
    {
      "title": "중심 주파수",
      "text": "10 MHz에서는 두 출력의 크기가 같습니다.",
      "params": {
        "f": 10
      }
    },
    {
      "title": "높은 주파수",
      "text": "40 MHz에서는 Y의 크기가 첫 출력의 1/4입니다.",
      "params": {
        "f": 40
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
        "title": "출력 위치",
        "text": "첫 단자는 대역통과, 둘째 단자 Y는 저역통과입니다."
      },
      {
        "title": "같은 분모",
        "text": "두 출력은 극점을 공유하지만 두 번째 적분 때문에 분자의 주파수 의존성이 다릅니다."
      },
      {
        "title": "크기와 부호",
        "text": "그래프는 크기만 표시합니다. 중심에서 첫 출력의 전압 이득은 −10입니다."
      }
    ]
  }
};

spec.evaluate = function evaluate(state, mna) {
  const f = state.params.f, r1 = 2000, r3 = 20000;
  const { bp, lp } = response(mna, f, r1, r3);
  const band = [], low = [];
  for (let index = 0; index <= 100; index++) {
    const x = 10 ** (index / 50);
    const sample = response(mna, x, r1, r3);
    band.push([x, sample.bp.mag]);
    low.push([x, sample.lp.mag]);
  }
  const tiles = [
    { label: '첫 출력 크기', val: bp.mag.toFixed(3) + ' V' },
    { label: 'Y 크기', val: lp.mag.toFixed(3) + ' V' },
    { label: '두 출력의 비', val: (lp.mag / bp.mag).toFixed(3) + ' 배' },
  ];
  return {
    tiles,
    nodes: {
      vout: { badge: '첫 출력 ' + bp.mag.toFixed(2) + ' V' },
      y: { badge: 'Y ' + lp.mag.toFixed(2) + ' V' },
    },
    plotData: { xScale: 'log', xLabel: '주파수 (MHz)', yLabel: '크기 (V/V)',
      exact: band, exactLabel: '대역통과', marker: [f, bp.mag], approx: low, approxLabel: '저역통과', approxMarker: [f, lp.mag], },
    diagnosis: { kind: 'info', title: '예제 회로 조건', text: '이상적 연산증폭기와 −1배 반전기, 입력 진폭 1 V. R₂ = R₄ = 10 kΩ, C₁ = C₂ ≈ 1.592 pF. R₁ = 2 kΩ, R₃ = 20 kΩ.' },
    formula: "$$\\frac{Y}{V_{out}}=-\\frac{1}{sR_2 C_2}$$",
    summary: '현재 Y의 크기는 첫 출력의 ' + (lp.mag / bp.mag).toFixed(2) + '배입니다. 그래프에서 같은 주파수의 두 점을 비교하세요.',
    branches: { r1: { hot: state.causalStep === 1 }, oa1: { hot: state.causalStep === 2 }, c2: { hot: state.causalStep === 3 } },
  };
};

module.exports = spec;
