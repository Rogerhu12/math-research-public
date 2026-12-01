'use strict';

// Reconstruct one finite position family on the outer R395 band.
// The radial endpoint data are world-coordinate P, P_v and P_vv.
// Each shared knot has exactly one two-jet used by both adjacent pieces.
const original = require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');
const cases = {
  smooth: [.2843359982310234, .116, -.0006672400528878802, -.001294142493288639],
  reserve: [.28490058120329925, .14, -.004570347675294833, -.0008994122041100209],
  eight: [.28299025207188666, .095, .009000000000000001, -.005658129554574441,
    .0014793039303667203, -.0003153681606424698, .00005031339683680625, -.0000032165289184169584],
};

function meridian(v, p, s) {
  const g = original.metric(v, p, s);
  const z = original.basic(v);
  const amp = 1.12 ** 4;
  const bp = -1.25 * amp * z.Fv * p;
  const bpp = -1.25 * amp * (z.Fw * p + z.Fv * g.dp);
  const cp = 3 * amp * z.rv * p;
  const cpp = 3 * amp * (z.rw * p + z.rv * g.dp);
  const dw = (z.rv * z.rw + 1.25 ** 2 * z.Fv * z.Fw +
    (10 * bp * bpp + cp * cpp) / 320000) / g.w;
  return { ...g, dw };
}

function harmonics(n) {
  return Array.from({length:n / 2 + 1}, (_,k) => {
    const scale = k === 0 || k === n / 2 ? 1 / n : 2 / n;
    return Array.from({length:n}, (_,j) => {
      const angle = 2 * Math.PI * k * j / n;
      return [scale * Math.cos(angle), scale * Math.sin(angle)];
    });
  });
}

function spatialRow(v, state, n, table) {
  const g = meridian(v,state[0],state[1]);
  return Array.from({length:3}, (_,axis) => Array.from({length:3}, (_,order) => {
    const samples = new Float64Array(n);
    for (let j=0; j<n; j++) {
      const q = 2 + (2 + axis) * n + j;
      const vq = state[q + 3*n];
      const normal = state[q + 9*n];
      const m = state[2+j];
      const kqq = (g.K + m*m) / state[2+n+j];
      samples[j] = order === 0 ? state[q]
        : order === 1 ? g.w * vq : g.dw * vq + g.w ** 2 * kqq * normal;
    }
    return table.map((row,k) => {
      // D2 reflection makes X even and Y odd in the angle. Half-period
      // translation negates both horizontal components and preserves Z.
      if ((k % 2) !== (axis === 2 ? 0 : 1) || (axis === 1 && k === n/2)) return 0;
      if (v === 1 && axis === 2) {
        // The mathematical constants at this shared mirror seam are the
        // rationals 391/160 and 5/2. The signed arclength acceleration is
        // horizontal and its angular derivative has the correct parity.
        if (k !== 0 || order === 0) return 0;
        return order === 1 ? 391/160 : 5/2;
      }
      if (v === 1 && order === 1 && axis !== 2) return 0;
      let value = 0;
      for (let j=0; j<n; j++) value += samples[j] * row[j][axis === 1 ? 1 : 0];
      return value;
    });
  }));
}

const weights = [
  [1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
  [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]
];

function radialWeights(t, order, step) {
  return weights.map((poly,i) => {
    let value=0;
    for (let j=5; j>=order; j--) {
      let m=1;
      for (let l=0; l<order; l++) m*=j-l;
      value = value * t + m*poly[j];
    }
    return value * step ** (i % 3 - order);
  });
}

function build(c, n=96, panels=224, end=.54) {
  if (!Number.isInteger(n) || n < 16 || n % 4 || !Number.isInteger(panels) ||
      panels < 2 || !(end > .045 && end < 1)) throw Error('unsupported input');
  // The documented solver sets its inlet coefficient array before taking a
  // zero-length step. All genuine integration below uses the original RHS.
  original.solve({start:1,amplitudes:c,angles:16,panels:1,delta:0});
  const du=original.derivative(n), rate=original.field(n,du), table=harmonics(n);
  let state=original.initialize(n,...original.inletShooting(4096)), v=1;
  const knots=[], metricState=[], rows=[];
  for (let i=0; i<=panels; i++) {
    const next=i===panels ? end : 1+(end-1)*i/panels;
    if (i>0) state=original.rk(v,state,next-v,rate);
    v=next;
    knots.push(v);
    metricState.push([state[0],state[1]]);
    rows.push(spatialRow(v,state,n,table));
  }
  return {c,n,panels,end,knots,metricState,rows};
}

function spectrum(body, piece, t, axis, a) {
  const step=body.knots[piece+1]-body.knots[piece];
  const w=radialWeights(t,a,step);
  const prev=body.rows[piece][axis], next=body.rows[piece+1][axis];
  return prev[0].map((_,k) => {
    let sum=0;
    // Group the endpoint difference before multiplying by inverse widths.
    const pd=next[0][k]-prev[0][k];
    sum=(a===0 ? prev[0][k] : 0)+w[3]*pd;
    return sum+w[1]*prev[1][k]+w[2]*prev[2][k]+w[4]*next[1][k]+w[5]*next[2][k];
  });
}

function target(body, piece, t) {
  const v0=body.knots[piece], h=body.knots[piece+1]-v0;
  let ps=body.metricState[piece];
  if (t===1) ps=body.metricState[piece+1];
  else if (t!==0) ps=original.rk(v0,ps,t*h,(v,y) => {
    const g=original.metric(v,...y);
    return [g.dp,g.ds];
  });
  return original.metric(v0+t*h,...ps);
}

module.exports={cases,build,spectrum,radialWeights,target};
