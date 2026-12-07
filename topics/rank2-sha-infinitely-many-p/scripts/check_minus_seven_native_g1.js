"use strict";

// Actual signed tame divisor for the 11-twist of X0(49), p=307.
// Encode x+y*sqrt(-7) by two digits x+307*y.
const p = 307, q = p * p;
const mod = x => ((x % p) + p) % p;
const encode = (x, y = 0) => mod(x) + p * mod(y);
const real = x => x % p;
const imag = x => Math.floor(x / p);
const add = (x, y) => encode(real(x) + real(y), imag(x) + imag(y));
const neg = x => encode(-real(x), -imag(x));
const sub = (x, y) => add(x, neg(y));
const mul = (x, y) => encode(real(x) * real(y) - 7 * imag(x) * imag(y),
                             real(x) * imag(y) + imag(x) * real(y));
function power(x, n) {
  let out = 1;
  while (n) {
    if (n % 2) out = mul(out, x);
    n = Math.floor(n / 2);
    if (n) x = mul(x, x);
  }
  return out;
}
function inv(x) {
  if (!x) throw new Error("inverse of zero");
  return power(x, q - 2);
}
const div = (x, y) => mul(x, inv(y));
const delta = encode(0, 1);
const A = encode(-35 * 121), B = encode(-98 * 1331);
const cubic = x => add(mul(x, add(mul(x, x), A)), B);
const onCurve = pt => pt === null || mul(pt[1], pt[1]) === cubic(pt[0]);
const same = (a, b) => a === null ? b === null :
  b !== null && a[0] === b[0] && a[1] === b[1];
const minus = pt => pt === null ? null : [pt[0], neg(pt[1])];
const key = pt => pt === null ? -1 : pt[0] + q * pt[1];

function sum(left, right) {
  if (left === null) return right;
  if (right === null) return left;
  const [x,y] = left, [u,v] = right;
  let slope;
  if (x === u) {
    if (y === neg(v)) return null;
    slope = div(add(mul(3, mul(x, x)), A), add(y, y));
  } else {
    slope = div(sub(v, y), sub(u, x));
  }
  const z = sub(sub(mul(slope, slope), x), u);
  return [z, sub(mul(slope, sub(x,z)), y)];
}
function times(pt, n) {
  let out = null;
  while (n) {
    if (n % 2) out = sum(out, pt);
    n = Math.floor(n / 2);
    if (n) pt = sum(pt, pt);
  }
  return out;
}

// The oriented norm-two CM action. Quotient by one of the two nonreal
// 2-points by the ordinary degree-two isogeny, then scale back by alpha.
const alpha = div(add(1,delta), 2);
function cmMap(root) {
  const quadratic = add(mul(3, mul(root, root)), A);
  return pt => {
    if (pt === null || pt[0] === root) return null;
    const u = sub(pt[0], root);
    const newX = add(add(u, mul(3,root)), div(quadratic,u));
    const newY = mul(pt[1], sub(1, div(quadratic, mul(u,u))));
    return [div(sub(newX, add(root,root)), power(alpha,2)), div(newY,power(alpha,3))];
  };
}

const t44 = [84172,48256], t7 = [305,69075];
if (!onCurve(t44) || !onCurve(t7)) throw new Error("generator off curve");
const roots = [delta, neg(delta)].map(z => div(mul(11, add(encode(-7),z)), 2));
const candidates = roots.map(cmMap).filter(map => [t44,t7].every(pt =>
  onCurve(map(pt)) && same(sum(map(map(pt)), times(pt,2)), map(pt))));
if (candidates.length !== 1) throw new Error("CM orientation");
const cm = candidates[0];
if (!same(cm(t44), [62096,35988]) || !same(times(cm(t7),2), t7) ||
    times(t7,7) !== null || times(t44,44) !== null) {
  throw new Error("wrong tame generators");
}

function quadratic(n, ell) {
  n = ((n % ell) + ell) % ell;
  if (!n) return 0;
  for (let j = 1; j < ell; j++) if (j*j % ell === n) return 1;
  return -1;
}
const fibers = new Map(), full44 = new Set();
let positive = 0, negative = 0;
for (let d = 0; d < 44; d++) for (let c = 0; c < 44; c++) {
  const base = sum(times(t44,c), times(cm(t44),d));
  full44.add(key(base));
  const norm = c*c + c*d + 2*d*d;
  if (norm % 2 === 0 || norm % 11 === 0) continue;
  const chi44 = (norm % 4 === 1 ? 1 : -1) * quadratic(norm,11);
  for (let j = 1; j <= 6; j++) {
    const [x,y] = sum(base, times(t7,j)), X = sub(x,77);
    const beta = div(sub(mul(X,X), encode(112*121)), add(y,y));
    const sign = chi44 * quadratic(j,7);
    const fiber = fibers.get(beta) || {sign, count: 0};
    if (fiber.sign !== sign) throw new Error("mixed fiber");
    fiber.count++;
    fibers.set(beta,fiber);
    if (sign > 0) positive++; else negative++;
  }
}
if (full44.size !== 44*44 || fibers.size !== 600 || positive !== 1200 ||
    negative !== 1200 || [...fibers.values()].some(f => f.count !== 4)) {
  throw new Error("incomplete native divisor");
}

let H = [1];
for (let m = 0; m < (p-1)/2; m++) {
  const next = Array(H.length+4).fill(0);
  for (let i = 0; i < H.length; i++) {
    next[i] = mod(next[i]+H[i]);
    next[i+2] = mod(next[i+2]+231*H[i]);
    next[i+4] = mod(next[i+4]+13552*H[i]);
  }
  H = next;
}
if (H[p-1]) throw new Error("Hasse mass");
const T = [0, ...H.map((x,i) => i === p-1 ? 0 : div(x,encode(i+1)))];
function evaluate(coefficients,t) {
  let out = 0;
  for (let i = coefficients.length-1; i >= 0; i--) out = add(mul(out,t),coefficients[i]);
  return out;
}
let M1 = 0, g0 = 0, g1 = 0;
for (const [z, f] of fibers) {
  const zp = power(z,p);
  if (fibers.get(neg(z)).sign !== -f.sign || fibers.get(zp).sign !== -f.sign) {
    throw new Error("inversion or Frobenius sign");
  }
  const w = mul(encode(f.sign), mul(zp,evaluate(T,inv(z))));
  g0 = add(g0,w);
  g1 = add(g1,mul(w,zp));
  if (f.sign === 1) M1 = add(M1,z);
}
if (M1 || g0 || g1) throw new Error("native trace");
console.log({p, positive, negative, fibers: fibers.size, M1, g0, g1});
