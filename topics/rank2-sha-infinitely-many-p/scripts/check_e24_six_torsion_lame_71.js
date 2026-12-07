// Run with Node. Coefficients [a,b] represent a+b*w, w^2+w+1=0.
"use strict";

const p = 71n;
const precision = 74;
const modulus = p ** BigInt(precision);
const lowModulus = p ** 3n;
const mod = n => ((n % modulus) + modulus) % modulus;
const elem = (a, b = 0) => [mod(BigInt(a)), mod(BigInt(b))];
const add = (z, w) => elem(z[0] + w[0], z[1] + w[1]);
const sub = (z, w) => elem(z[0] - w[0], z[1] - w[1]);
const mul = (z, w) => elem(z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0] - z[1]*w[1]);
const scale = (z, n) => elem(z[0]*BigInt(n), z[1]*BigInt(n));
const equal = (z, w) => z[0] === w[0] && z[1] === w[1];
const zero = elem(0);
const one = elem(1);
const omega = elem(0, 1);
const omegaPower = [one, omega, mul(omega, omega)];
const beta = elem(2, 4);
const D = [elem(-1), zero];
const R = [zero, one];

function check(condition, message) {
  if (!condition) throw new Error(message);
}

function inverseScalar(x) {
  let a = modulus, b = mod(x), s = 0n, t = 1n;
  while (b !== 0n) {
    const q = a / b;
    [a, b] = [b, a - q*b];
    [s, t] = [t, s - q*t];
  }
  check(a === 1n, "inversion of a nonunit");
  return mod(s);
}

function inverse(z) {
  const norm = z[0]*z[0] - z[0]*z[1] + z[1]*z[1];
  return scale(elem(z[0]-z[1], -z[1]), inverseScalar(norm));
}

const div = (z, w) => mul(z, inverse(w));

function power(z, n) {
  let result = one;
  while (n > 0) {
    if (n % 2 === 1) result = mul(result, z);
    z = mul(z, z);
    n = Math.floor(n/2);
  }
  return result;
}

const negatePoint = P => P && [P[0], scale(P[1], -1)];

function addPoints(P, Q) {
  if (!P || !Q) return P || Q;
  let slope;
  if (equal(P[0], Q[0])) {
    if (equal(add(P[1], Q[1]), zero)) return null;
    slope = div(scale(power(P[0], 2), 3), scale(P[1], 2));
  } else {
    slope = div(sub(Q[1], P[1]), sub(Q[0], P[0]));
  }
  const x = sub(sub(power(slope, 2), P[0]), Q[0]);
  return [x, sub(mul(slope, sub(P[0], x)), P[1])];
}

function times(P, n) {
  if (n < 0) return times(negatePoint(P), -n);
  let result = null;
  while (n > 0) {
    if (n % 2 === 1) result = addPoints(result, P);
    n = Math.floor(n/2);
    if (n > 0) P = addPoints(P, P);
  }
  return result;
}

const cm = (P, a, b) => addPoints(times(P, a), times([mul(omega, P[0]), P[1]], b));
const samePoint = (P, Q) => (!P || !Q) ? P === Q : equal(P[0], Q[0]) && equal(P[1], Q[1]);

function liftY(x, y) {
  for (let i = 0; i < 7; i++) {
    y = sub(y, div(sub(power(y, 2), add(power(x, 3), one)), scale(y, 2)));
  }
  return y;
}

function division(n, x, y) {
  const memo = [
    zero, one, scale(y, 2), add(scale(power(x, 4), 3), scale(x, 12)),
    mul(scale(y, 4), sub(add(power(x, 6), scale(power(x, 3), 20)), elem(8)))
  ];
  function psi(i) {
    if (memo[i]) return memo[i];
    const k = Math.floor(i/2);
    if (i % 2 === 1) {
      memo[i] = sub(mul(psi(k+2), power(psi(k), 3)), mul(psi(k-1), power(psi(k+1), 3)));
    } else {
      const diff = sub(mul(psi(k+2), power(psi(k-1), 2)), mul(psi(k-2), power(psi(k+1), 2)));
      memo[i] = mul(div(psi(k), scale(y, 2)), diff);
    }
    return memo[i];
  }
  return psi(n);
}

function liftTorsion(x0, y0, n) {
  let x = elem(...x0);
  const y = elem(...y0);
  const f = xx => division(n, xx, liftY(xx, y));
  const diff = sub(f(add(x, elem(p))), f(x));
  check(diff.every(v => v % p === 0n), "invalid difference quotient");
  const inverseDerivative = inverse(elem(diff[0]/p, diff[1]/p));
  for (let i = 0; i < precision; i++) x = sub(x, mul(inverseDerivative, f(x)));
  check(equal(f(x), zero), "division polynomial failed");
  return [x, liftY(x, y)];
}

const P8 = liftTorsion([272270, 0], [61918, 123836], 8);
const P9 = liftTorsion([86756, 0], [331103, 304295], 9);
check(samePoint(times(P8, 4), D) && samePoint(cm(P9, -3, -6), R), "incompatible top marks");

const dyadic = [[1, 0], [3, 0], [1, 2], [3, 2]];
const sign = [1, 1, 1, -1];
const cubic = [[0, 0, 1], [0, 0, 0], [2, 1, 2]];
const signedDyadicKernel = ([x,y]) => div(sub(sub(elem(2), power(x, 2)), scale(x, 2)), y);

// K'(s)/K(s) = 1 + (y+3)/(x-2). Expand by the invariant derivation.
function kernelJet([x, y], value, n) {
  const xs = [x], ys = [y], jet = [value], h = [];
  const inverseDenominator = inverse(sub(x, elem(2)));
  for (let i = 0; i < n; i++) {
    let hi = i === 0 ? add(y, elem(3)) : ys[i];
    for (let a = 1; a <= i; a++) hi = sub(hi, mul(xs[a], h[i-a]));
    h.push(mul(hi, inverseDenominator));
    let kj = jet[i], xSquared = zero;
    for (let a = 0; a <= i; a++) {
      kj = add(kj, mul(h[a], jet[i-a]));
      xSquared = add(xSquared, mul(xs[a], xs[i-a]));
    }
    const inverseIndex = inverseScalar(BigInt(i+1));
    jet.push(scale(kj, inverseIndex));
    xs.push(scale(ys[i], 2n*inverseIndex));
    ys.push(scale(xSquared, 3n*inverseIndex));
  }
  return jet;
}

let constant = zero, lowKernel = zero;
const primitiveMarks = [];
const bottomMarks = [];
for (let i = 0; i < 4; i++) {
  for (let a = 0; a < 3; a++) {
    for (let b = 0; b < 3; b++) {
      const X = addPoints(cm(P8, ...dyadic[i]), cm(P9, 1+a-2*b, 2*a-b));
      const Y = cm(X, 2, 4);
      const top = [X, addPoints(X,R), addPoints(X,negatePoint(R))];
      let K = zero;
      for (let j = 0; j < 3; j++) K = add(K, mul(omegaPower[j], signedDyadicKernel(top[j])));
      K = div(K, beta);
      const [x, y] = Y;
      const miller = div(power(sub(power(add(x,one),2),scale(y,3)),2), add(x,one));
      check(equal(power(K,6), miller), "Miller evaluation");
      const weight = scale(omegaPower[cubic[a][b]], -sign[i]);
      bottomMarks.push({X, Y, i, a, b, weight});
      constant = add(constant, mul(weight, K));
      lowKernel = add(lowKernel, mul(weight, kernelJet(Y,K,70)[70]));
      for (let s = 0; s < 2; s++) for (let t = 0; t < 2; t++) for (let j = 0; j < 3; j++) {
        const T = addPoints(top[j], cm(D,s,t));
        const wt = scale(mul(weight,omegaPower[j]), t === 0 ? 1 : -1);
        primitiveMarks.push([T[0],power(T[0],3),mul(wt,T[1])]);
      }
    }
  }
}
check(equal(constant,zero) && primitiveMarks.length === 432, "constant or primitive orbit size");
lowKernel = scale(mul(power(beta,71),lowKernel),6);

// D^(k-2)x=y*x^(s mod 3)*P_s(x^3), s=(k-3)/2; D^2 advances s.
function zetaCoefficient(k) {
  const s = (k-3)/2;
  let polynomial = [2n];
  for (let i = 0; i < s; i++) {
    const next = Array(Math.floor((i+1)/3)+1).fill(0n);
    const remainder = i%3, nextRemainder = (i+1)%3;
    for (let j = 0; j < polynomial.length; j++) {
      const r = remainder+3*j, upper = (r+1-nextRemainder)/3;
      next[upper] += BigInt(2*(2*r+3)*(r+2))*polynomial[j];
      if (r >= 2) next[upper-1] += BigInt(4*r*(r-1))*polynomial[j];
    }
    polynomial = next.map(mod);
  }
  let sum = zero;
  for (const [x,xCube,weightedY] of primitiveMarks) {
    let value = zero;
    for (let j = polynomial.length-1; j >= 0; j--) value = add(mul(value,xCube),elem(polynomial[j]));
    sum = add(sum, mul(mul(power(x,s%3),weightedY),value));
  }
  let factorialUnit = 1n, valuation = 0;
  for (let j = 1n; j < BigInt(k); j++) {
    let n = j;
    while (n % p === 0n) { n /= p; valuation++; }
    factorialUnit = mod(factorialUnit*n);
  }
  sum = scale(sum,-6);
  const pPower = p ** BigInt(valuation);
  check(sum.every(n => n % pPower === 0n), "nonintegral coefficient");
  return {valuation, value: elem(...sum.map(n => (n/pPower)*inverseScalar(factorialUnit)))};
}

const low = zetaCoefficient(71);
const high = zetaCoefficient(5111);
check(equal(lowKernel,low.value), "independent low-coefficient computations disagree");
check(high.valuation === 72 && high.value.every(n => n % p === 0n), "high digit");
const F1 = scale(low.value, 25n + 5n**71n);
const F2 = scale(high.value, 25n + 5n**5111n);
const native = add(scale(F1,1n-p),scale(F2,p*p*inverseScalar(5111n)));
const digit = native.map(n => Number((n%lowModulus)/(p*p)));
check(native.every(n => n % (p*p) === 0n), "lower digits");
check(digit[0] === 29 && digit[1] === 58, "native third digit");
// The opposite sixth powers distinguish all 36 old fibres. The six lifts
// checked below differ from j*A by possible magnetic deck translations.
const oppositeValues = new Set();
for (const {Y:[x,y]} of bottomMarks) {
  const f = div(power(add(power(add(x,one),2),scale(y,3)),2),add(x,one));
  oppositeValues.add(f.map(n => String(n % lowModulus)).join("/"));
}
check(oppositeValues.size === 36, "old fibres do not separate");
const conjugate = ([a,b]) => elem(a-b,-b);
const oppositeMasses = Array(6).fill(zero);
for (const h of bottomMarks) {
  let alpha = zero;
  for (let j = 0; j < 3; j++) {
    alpha = add(alpha,mul(omegaPower[(3-j)%3],signedDyadicKernel(addPoints(h.X,times(R,j)))));
  }
  alpha = div(alpha,beta);
  const dyadicValue = add(h.Y[0],one);
  const ternary = Y => sub(one,addPoints(Y,D)[1]);
  const product = mul(ternary(h.Y),mul(ternary(addPoints(h.Y,R)),ternary(addPoints(h.Y,negatePoint(R)))));
  check(equal(product,elem(-8)), "ternary orbit norm");
  check(equal(power(alpha,6),mul(power(dyadicValue,3),power(ternary(h.Y),2))), "two spectral factors");
  const twist = scale(omegaPower[(6-h.a-h.b)%3],h.i<2 ? 1 : -1);
  for (let j = 0; j < 6; j++) {
    oppositeMasses[j] = add(oppositeMasses[j],mul(conjugate(h.weight),mul(power(twist,j),alpha)));
  }
}
const oppositeDigits = oppositeMasses.map(z => z.map(n => Number(n%p)));
check(JSON.stringify(oppositeDigits) === "[[0,0],[10,0],[27,0],[12,0],[4,0],[32,0]]", "opposite masses");
const slopes = [];
for (const mark of bottomMarks) {
  if (mark.i > 1 || (mark.a+mark.b)%3 !== 0) continue;
  const shift = addPoints(mark.X,negatePoint(bottomMarks[0].X));
  let value = zero, slope = zero;
  for (const h of bottomMarks) {
    const point = addPoints(h.X,negatePoint(shift));
    const [x,y] = cm(point,2,4);
    let K = zero;
    for (let j = 0; j < 3; j++) {
      K = add(K,mul(omegaPower[j],signedDyadicKernel(addPoints(point,times(R,j)))));
    }
    const term = mul(h.weight,div(K,beta));
    value = add(value,term);
    slope = sub(slope,mul(term,add(one,div(add(y,elem(3)),sub(x,elem(2))))));
  }
  check(equal(value,zero), "nonzero marked branch value");
  slopes.push(slope.map(n => Number(n % p)));
}
check(JSON.stringify(slopes) === "[[28,0],[70,0],[0,31],[68,0],[33,0],[0,55]]", "branch slopes");
console.log(JSON.stringify({p:71, bottom:36, marks:432, low:low.value.map(n=>Number(n%lowModulus)),
  highFactorialValuation:high.valuation, highMod71:high.value.map(n=>Number(n%p)), nativeThirdDigit:digit}));