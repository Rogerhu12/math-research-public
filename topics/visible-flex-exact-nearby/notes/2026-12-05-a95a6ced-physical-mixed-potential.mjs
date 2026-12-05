// Floating diagnostic only. The physical angular variable has period 2*pi.
// Import solvePhysicalMixedCap for other true radial profiles or mixed inputs.
import { pathToFileURL } from "node:url";

function smoothStep(t) {
  if (t <= 0) return 0;
  if (t >= 1) return 1;
  return t ** 3 * (10 + t * (-15 + 6 * t));
}

// Use the un-mollified quintic from R395 for the floating diagnostic.
// R395's rigorous source uses the smooth width-1e-12 convolution.
function profileCurvature(y, amplitude) {
  const center = .325;
  const width = .2225;
  const blend = smoothStep((y - .015) / .16);
  const tail = 1 - smoothStep((y - center - 2.5 * width) / (.8 * width));
  const polynomial = 6.7 * y + 4 * y * y + 90 * y ** 3;
  const bump = .025 + amplitude * Math.exp(-(((y - center) / width) ** 2)) * tail;
  return (1 - blend) * polynomial + blend * bump;
}

function rk4(state, step, derivative) {
  const shifted = (weight, slopes) =>
    state.map((value, i) => value + weight * slopes[i]);
  const a = derivative(state);
  const b = derivative(shifted(step / 2, a));
  const c = derivative(shifted(step / 2, b));
  const d = derivative(shifted(step, c));
  return state.map((value, i) =>
    value + step * (a[i] + 2 * b[i] + 2 * c[i] + d[i]) / 6);
}

export function sampleR395Metric(rootRadius, rootSlope, cellCount, opticalLength) {
  const tailStart = 1.05930;
  function tailEnergy(amplitude) {
    let state = [rootRadius, rootSlope, 0];
    const subdivisions = 900;
    function derivative([a, v, y]) {
      return [v, -profileCurvature(y, amplitude) * a, 1];
    }
    for (let i = 0; i < subdivisions; i++) {
      state = rk4(state, tailStart / subdivisions, derivative);
    }
    return state[1] ** 2 + .025 * state[0] ** 2;
  }
  let low = 3.3660;
  let high = 3.3672;
  if (!(tailEnergy(low) < 1 && tailEnergy(high) > 1)) {
    throw Error("R395 regular-pole amplitude did not bracket.");
  }
  for (let i = 0; i < 35; i++) {
    const middle = (low + high) / 2;
    if (tailEnergy(middle) < 1) low = middle;
    else high = middle;
  }
  const amplitude = (low + high) / 2;
  let state = [rootRadius, rootSlope, 0];
  const step = opticalLength / cellCount;
  const samples = [];
  function opticalDerivative([a, v, y]) {
    return [a * v, -profileCurvature(y, amplitude) * a * a, a];
  }
  for (let i = 0; i <= cellCount; i++) {
    const [a, v, y] = state;
    const k = profileCurvature(y, amplitude);
    const d0 = y >= tailStart ? Math.sqrt(.025) : Math.sqrt(1 - v * v) / a;
    samples.push({a, v, y, d0, d: k / (d0 * d0)});
    state = rk4(state, step, opticalDerivative);
  }
  return {amplitude, samples};
}

// mixedSine[j-1] is the physical positive-outward B coefficient of
// sin(2*j*theta). metricSamples are uniform in x=int dy/a from the
// root toward the pole. Each sample supplies v=a_y, d0 and d=K/d0^2.
// Truncate the optical coordinate only on a regular spherical polar tail.
export function solvePhysicalMixedCap(mixedSine, metricSamples, opticalLength, options = {}) {
  const cells = metricSamples.length - 1;
  const modes = options.modes ?? 2 * mixedSine.length + 12;
  const angles = options.angles ?? 2 * (modes + 1);
  const iterations = options.iterations ?? 19;
  const damping = options.damping ?? .8;
  if (mixedSine.length > modes || angles <= 2 * modes || cells < 2) {
    throw Error("Invalid spectral or radial sampling dimensions.");
  }
  const step = opticalLength / cells;
  const row = () => new Float64Array(modes + 1);
  const cosine = [];
  const sine = [];
  for (let t = 0; t < angles; t++) {
    const theta = Math.PI * (t + .5) / angles;
    cosine[t] = row();
    sine[t] = row();
    for (let j = 0; j <= modes; j++) {
      cosine[t][j] = Math.cos(2 * j * theta);
      sine[t][j] = Math.sin(2 * j * theta);
    }
  }
  const U = Array.from({length: cells + 1}, row);
  const V = Array.from({length: cells + 1}, row);
  const source = Array.from({length: cells}, row);
  const slope = [];
  const response = [];
  const transfers = [];
  for (let j = 0; j <= modes; j++) {
    const frequency = 2 * j;
    const ratio = new Float64Array(cells + 1);
    const denominator = new Float64Array(cells);
    const transfer = [];
    // The bounded polar branch has V_n=n U_n for n>0. The n=2
    // branch may have a nonzero constant limit. The mean is treated below.
    ratio[cells] = frequency;
    for (let i = cells - 1; i >= 0; i--) {
      const v = (metricSamples[i].v + metricSamples[i + 1].v) / 2;
      const d = (metricSamples[i].d + metricSamples[i + 1].d) / 2;
      const aa = -2 * v;
      const ab = -d;
      const ba = -(frequency ** 2);
      const bb = -v * (d + 1);
      const h = step / 2;
      const det = (1-h*aa) * (1-h*bb) - h*h*ab*ba;
      const m11 = ((1-h*bb)*(1+h*aa) + h*h*ab*ba) / det;
      const m12 = step * ab / det;
      const m21 = step * ba / det;
      const m22 = ((1-h*aa)*(1+h*bb) + h*h*ab*ba) / det;
      const b1 = step * (1-h*bb + h*ab*v) / det;
      const b2 = step * (h*ba + (1-h*aa)*v) / det;
      denominator[i] = m22 - ratio[i+1] * m12;
      ratio[i] = (ratio[i+1] * m11 - m21) / denominator[i];
      transfer[i] = [m11, m12, b1, b2];
    }
    slope[j] = ratio;
    response[j] = denominator;
    transfers[j] = transfer;
  }
  const history = [];
  let polarMeanSource = 0;
  for (let iteration = 0; iteration < iterations; iteration++) {
    for (let j = 0; j <= modes; j++) {
      const shift = new Float64Array(cells + 1);
      // Vmean=Rmean/2 at the pole. Umean is additive-potential gauge:
      // the gauge regular there gives Umean=-Rmean/4. It affects neither
      // V, angular derivatives, nor the return. Set its root constant to 0.
      shift[cells] = j === 0 ? polarMeanSource / 2 : 0;
      for (let i = cells - 1; i >= 0; i--) {
        const [, , b1, b2] = transfers[j][i];
        shift[i] = (shift[i+1] + (slope[j][i+1]*b1 - b2)*source[i][j])
                 / response[j][i];
      }
      let u = j > 0 && j <= mixedSine.length ? mixedSine[j-1] / (2*j) : 0;
      for (let i = 0; i <= cells; i++) {
        U[i][j] = u;
        V[i][j] = slope[j][i] * u + shift[i];
        if (i < cells) {
          const [m11, m12, b1] = transfers[j][i];
          u = (m11 + m12*slope[j][i])*u + m12*shift[i] + b1*source[i][j];
        }
      }
    }
    let smallestC = Infinity;
    let largestSourceChange = 0;
    for (let i = 0; i < cells; i++) {
      const d = (metricSamples[i].d + metricSamples[i+1].d) / 2;
      const d0 = (metricSamples[i].d0 + metricSamples[i+1].d0) / 2;
      const derivative = row(), angular = row(), next = row();
      for (let j = 0; j <= modes; j++) {
        derivative[j] = -j * (U[i][j] + U[i+1][j]);
        angular[j] = (V[i][j] + V[i+1][j]) / 2;
      }
      for (let t = 0; t < angles; t++) {
        let uTheta = 0, v = 0;
        for (let j = 0; j <= modes; j++) {
          uTheta += derivative[j] * sine[t][j];
          v += angular[j] * cosine[t][j];
        }
        const normalCurvature = d0 + v;
        if (!(normalCurvature > 0)) throw Error("Nonpositive sampled angular row.");
        smallestC = Math.min(smallestC, normalCurvature);
        const r = (d*v*v + uTheta*uTheta) / normalCurvature;
        for (let j = 0; j <= modes; j++) next[j] += r*cosine[t][j];
      }
      for (let j = 0; j <= modes; j++) {
        next[j] *= (j === 0 ? 1 : 2) / angles;
        largestSourceChange = Math.max(largestSourceChange, Math.abs(next[j]-source[i][j]));
        source[i][j] = (1-damping)*source[i][j] + damping*next[j];
      }
      if (i === cells-1) {
        polarMeanSource = (1-damping)*polarMeanSource + damping*next[0];
      }
    }
    const d0 = metricSamples[0].d0;
    const firstAxis = V[0].reduce((sum, v) => sum + v, d0);
    const secondAxis = V[0].reduce((sum, v, j) => sum + (-1)**j*v, d0);
    history.push({iteration, firstAxis, secondAxis, smallestC, largestSourceChange});
  }
  return {rootAngularMean: metricSamples[0].d0 + V[0][0],
          rootAngularCosine: Array.from(V[0]).slice(1), history};
}

const frozenMixed = [
  -0.161229027357508, 0.011615877253642482, -0.0046919401661651905,
  -0.013345202504127013, 0.004278625201640941, -0.0031038913024428816,
  -0.004274966785925956, 0.0020721845557442418, -0.002255260639573163,
  -0.0018122378934278577, 0.0012412708514063701, -0.0017519141585891603,
  -0.0007658060201734677, 0.0007458146805150304, -0.0013878184218468533,
  -0.0002454926566964651, 0.0004132565624658895, -0.0010982099005289632,
  0.000029384476048661013, 0.00018094892545209408, -0.0008583093560374126,
  0.00017239489913491586, 0.00001648976744589766, -0.0006557149112637255,
  0.00023753395085639758, -0.0000980226203117792, -0.0004839154448048466,
  0.00025433814589429296, -0.00017381782084884765, -0.00033925365917235404,
  0.00024083279550287263, -0.00021888681951525262, -0.00021935794657591053,
  0.00020896322486313386, -0.00023950510423555806, -0.00012235715807398686,
  0.00016711606371537247, -0.00024095800440509586, -0.00004647587435557265,
  0.00012136951249044717, -0.00022788245542195327, 0.000010167993037151916,
  0.00007615176733119126, -0.00020441143846375797, 0.000049638557539152976,
  0.000034617031953103436, -0.00017421840036023337, 0.00007418392011569616,
];

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const rootRadius = 1.1498119348148144;
  const rootSlope = 0.5670942281529675;
  const opticalLength = 4.5;
  const {amplitude, samples} = sampleR395Metric(rootRadius, rootSlope, 750, opticalLength);
  const result = solvePhysicalMixedCap(frozenMixed, samples, opticalLength);
  console.log(JSON.stringify({amplitude, inputHarmonics: frozenMixed.length,
    responseHarmonics: result.rootAngularCosine.length,
    first: result.history[0], final: result.history.at(-1),
    rootAngularMean: result.rootAngularMean, rootAngularCosine: result.rootAngularCosine}));
}
