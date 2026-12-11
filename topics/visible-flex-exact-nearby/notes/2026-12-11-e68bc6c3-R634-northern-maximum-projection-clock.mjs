import { readFileSync } from 'node:fs';
import { I, U, add, sub, mul, div, exp, sqrt } from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import { directedR487Metric } from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';

function checkNorth(data, parameters) {
  const models = [-1, 1].map(sign => directedR487Metric(data, {
    eta: parameters.eta + sign * 1.34e-10,
    lambda: parameters.lambdaMetric,
    order: 1,
  }));
  function physicalSlope(milli) {
    const t = div(I(milli), I(1000));
    const boxes = models.map(model => {
      const v = model.evaluate(t, U, t);
      return [v.u[0][0] - v.uError[1], v.u[0][1] + v.uError[1]];
    });
    return [
      boxes.reduce((a, b) => a < b[0] ? a : b[0], boxes[0][0]),
      boxes.reduce((a, b) => a > b[1] ? a : b[1], boxes[0][1]),
    ];
  }
  // Material t increases from the northern turn toward the northern pole.
  // Its slope is decreasing throughout this entire positive region.
  let lower = 0n;
  let upper = I('.391')[1]; // extra interval of at most one milli from the turn
  for (let j = 1600; j <= 1836; j++) {
    const a = physicalSlope(j);
    if (1600 < j && j <= 1834) lower += a[0];
    upper += a[1] > 0n ? a[1] : 0n;
  }
  const ratio = exp(div([lower, upper], I(1000)));
  if (ratio[0] <= I('1.0782')[1] || ratio[1] >= I('1.07914')[0])
    throw Error('northern radius-ratio test');
  const end = physicalSlope(1834);
  if (end[0] <= 0n || end[1] >= I('.01980')[0] ||
      physicalSlope(1836)[0] <= 0n || physicalSlope(1837)[1] >= 0n)
    throw Error('northern maximum or endpoint slope');
  const rootLower = sub(I('6.23092033107525'), models[0].southJoin);
  const rootUpper = sub(I('6.23092033108071'), models[0].southJoin);
  if (rootLower[0] <= I('1.599')[1] || rootUpper[1] >= I('1.5992')[0])
    throw Error('clock placement of the true turn');

  const step = I('.001');
  let il = 0n, iu = I('.000391')[1];
  let lengthLo = I('.0008')[0], lengthHi = mul(step,exp([iu,iu]))[1];
  for (let j=1600; j<1834; j++) {
    lengthLo += mul(step,exp([il,il]))[0];
    il += mul(step,physicalSlope(j+1))[0];
    iu += mul(step,physicalSlope(j))[1];
    lengthHi += mul(step,exp([iu,iu]))[1];
  }
  if (lengthLo <= I('.24513')[1] || lengthHi >= I('.24554')[0])
    throw Error('remaining physical length');
  let c0 = I(0), c1 = I(0);
  const N = 1024;
  for (let j = 1; j <= N; j++) {
    const n = 3*j, den = BigInt(n*n-1);
    const a = div(I(2), I(den*den));
    c0 = add(c0, a);
    c1 = add(c1, mul(I(n*n), a));
  }
  c0 = sqrt(add(c0, div(U, I(96n*BigInt(N)**3n))));
  c1 = sqrt(add(c1, div(I(9), I(32*N))));
  if (c0[1] >= I('.183')[0] || c1[1] >= I('.656')[0])
    throw Error('projected support inverse');
  return {ratioQ160: ratio.map(String), endpointSlopeQ160:end.map(String),
          remainingLengthQ160:[lengthLo,lengthHi].map(String), maximumMilliBracket:[1836,1837], c0UpperQ160:String(c0[1]),
          c1UpperQ160:String(c1[1]), bits:160};
}
const read = p => JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const data = read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const parameters = read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
console.log(JSON.stringify(checkNorth(data,parameters)));