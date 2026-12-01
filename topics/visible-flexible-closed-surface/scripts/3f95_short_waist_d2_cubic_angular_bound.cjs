'use strict';

// Half-circle samples of a real symmetric matrix of trigonometric polynomials.
// Reflection across u=0 preserves the diagonal entries and negates the off diagonal.
const I = require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const {up, down, c, constant, add, sub, neg, scale, abs, ua, um, sqrtUp} = I;

function directional(matrix) {
  const a = matrix[0][1], d = matrix[2][1], b = abs(matrix[1]);
  const diff = abs(sub(c(a), c(d)));
  const root = sqrtUp(ua(um(diff, diff), um(4, um(b, b))));
  return um(.5, ua(ua(a, d), root));
}

function cubicAngularBound(nodes, degree) {
  const half = nodes.length - 1, n = 2 * half;
  if (!Number.isSafeInteger(degree) || degree < 0 || half < 3) throw Error('invalid angular size or degree');
  const step = up(um(2 * degree, constant(Math.PI)[1]) / n);
  const step2 = um(step, step), loss = um(9 / 384, um(step2, step2));
  if (!(loss < 1)) throw Error('fourth derivative norming does not close');
  function reflected(i) {
    if (i >= 0 && i <= half) return nodes[i];
    const row = nodes[i < 0 ? -i : n - i];
    return [row[0], neg(row[1]), row[2]];
  }
  let maximum = -Infinity, fullNorm = 0, difference = 0, fourthDifference = 0;
  for (let i = 0; i <= half; i++) {
    const row = nodes[i], plus = directional(row), minus = directional(row.map(neg));
    maximum = Math.max(maximum, plus);
    fullNorm = Math.max(fullNorm, plus, minus);
    const left = reflected(i - 1), right = reflected(i + 1);
    const second = row.map((value, j) => sub(add(left[j], right[j]), scale(2, value)));
    difference = Math.max(difference, directional(second), directional(second.map(neg)));
    const l2 = reflected(i-2), r2 = reflected(i+2);
    const fourth = row.map((value,j) => sub(add(add(l2[j],r2[j]),scale(6,value)),scale(4,add(left[j],right[j]))));
    fourthDifference = Math.max(fourthDifference, directional(fourth), directional(fourth.map(neg)));
  }
  const secondTerm = um(.125, difference);
  const wholeNorm = up(ua(fullNorm, secondTerm) / down(1 - loss));
  const d2Node = down(1-up(step2/8)), d2Average = down(1-up(step2/6));
  let remainder = um(loss,wholeNorm);
  if (d2Node>0 && d2Average>0) {
    const averaged = up(up(fourthDifference/d2Node)/d2Average);
    remainder = Math.min(remainder,um(9/384,averaged));
  }
  return {upper:ua(ua(maximum,secondTerm),remainder),wholeNorm,maximum,difference,fourthDifference,remainder,loss};
}

module.exports = {cubicAngularBound, directional};

if (require.main === module) {
  const n = 128, d = 13, half = n / 2;
  function sample(u) {
    return [(1 - Math.cos(13*u))*.0003, .03*Math.sin(9*u), -.9 + .009*Math.cos(4*u)].map(c);
  }
  const nodes = Array.from({length: half + 1}, (_, i) => sample(i * 2*Math.PI/n));
  const result = cubicAngularBound(nodes, d);
  let dense = 0, denseNorm = 0;
  for (let i = 0; i < 16*n; i++) {
    const a = sample(2*Math.PI*(i+.319)/(16*n));
    dense = Math.max(dense, directional(a)); denseNorm = Math.max(denseNorm, directional(a), directional(a.map(neg)));
  }
  if (!(result.upper >= dense && result.wholeNorm >= denseNorm && result.upper < .02)) throw Error('independent signed spectrum');
  console.log(JSON.stringify({nodes:n, degree:d, dense, denseNorm, ...result}));
}

