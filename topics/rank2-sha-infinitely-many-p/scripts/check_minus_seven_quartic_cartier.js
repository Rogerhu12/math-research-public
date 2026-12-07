"use strict";

// Exact coefficient tests for the quartic of the 11-twist of X0(49).
// J below is a test dlog divided by sqrt(-7), not the native degree-300 input.
const a = 231;
const b = 13552;

function mod(x, m) {
  return ((x % m) + m) % m;
}

function inverseUnit(x, m) {
  let u = mod(x, m), v = m;
  let r = 1, s = 0;
  while (v) {
    const quotient = Math.floor(u / v);
    [u, v] = [v, u - quotient * v];
    [r, s] = [s, r - quotient * s];
  }
  if (u !== 1) throw new Error("nonunit");
  return mod(r, m);
}

function multiply(left, right, n, m) {
  const out = Array(n + 1).fill(0);
  for (let i = 0; i < left.length && i <= n; i++) {
    if (!left[i]) continue;
    for (let j = 0; j < right.length && i + j <= n; j++) {
      out[i + j] = mod(out[i + j] + left[i] * right[j], m);
    }
  }
  return out;
}

function power(series, exponent, n, m) {
  let answer = [1], base = series;
  while (exponent) {
    if (exponent % 2) answer = multiply(answer, base, n, m);
    exponent = Math.floor(exponent / 2);
    if (exponent) base = multiply(base, base, n, m);
  }
  return answer;
}

function reciprocal(series, n, m) {
  const answer = [inverseUnit(series[0], m)];
  for (let i = 1; i <= n; i++) {
    let sum = 0;
    for (let j = 1; j <= i; j++) {
      sum = mod(sum + (series[j] || 0) * answer[i - j], m);
    }
    answer.push(mod(-sum * answer[0], m));
  }
  return answer;
}

// h^2 P=1, with constant term one. All divisions are by two.
function getH(n, m) {
  const pinv = reciprocal([1, 0, a, 0, b], n, m);
  const result = [1], half = inverseUnit(2, m);
  for (let i = 1; i <= n; i++) {
    let otherTerms = 0;
    for (let j = 1; j < i; j++) {
      otherTerms = mod(otherTerms + result[j] * result[i - j], m);
    }
    result.push(mod((pinv[i] - otherTerms) * half, m));
  }
  return result;
}

function check(p, test) {
  const q = p * p, n = q + p - 2;
  const h2 = getH(n, q);
  const h = h2.map(x => x % p);
  const capH = power([1, 0, a, 0, b], (p - 1) / 2, 2 * p - 2, p);
  if (capH[p - 1]) throw new Error("ordinary prime");
  const Bstar = h2.map((entry, i) => {
    if (i === q - 1) return 0;
    let divisor = i + 1;
    if (divisor % p === 0) {
      if (entry % p) throw new Error("unexpected denominator");
      entry /= p;
      divisor /= p;
    }
    return mod(entry * inverseUnit(divisor, p), p);
  });

  function testDerivative(degree, length, m) {
    const output = Array(length + 1).fill(0);
    let coefficient = mod(-2 * degree, m);
    for (let i = degree - 1; i <= length; i += 2 * degree) {
      output[i] = coefficient;
      coefficient = mod(-7 * coefficient, m);
    }
    return output;
  }
  let J, weights = null;
  if (test === "higher zero") {
    J = testDerivative(21, n, p);
  } else {
    // Signed products of two fixed units. Choose powers by the real
    // low moment so the correction from b_(q-1) is zero modulo p.
    const shortB = Array.from({length: p - 1},
      (_, i) => mod(h2[i] * inverseUnit(i + 1, q), q));
    const denom = power(reciprocal(shortB, p - 1, q), p, p - 1, q);
    const low = [3,5].map(degree =>
      multiply(testDerivative(degree, p - 1, q), denom, p - 1, q)[p - 1]);
    if (low.some(x => x % p)) throw new Error("Cartier low failure");
    weights = [low[1] / p, -low[0] / p];
    const J3 = testDerivative(3, n, p), J5 = testDerivative(5, n, p);
    J = J3.map((x, i) => mod(weights[0] * x + weights[1] * J5[i], p));
  }

  // The omitted term of B has zero net contribution by the low-moment check.
  const whole = multiply(J, power(reciprocal(Bstar, n, p), n + 1, n, p), n, p)[n];

  const hCubed = power(h, 3, p, p);
  const daH = Array.from({length: p + 1}, (_, i) =>
    i < 2 ? 0 : mod(-hCubed[i - 2] * inverseUnit(2, p), p));
  const daHasse = daH[p - 1];
  const w = mod(-inverseUnit(daHasse, p), p);
  if (mod(h2[q - 1] / p + 1, p)) throw new Error("wrong sign of Frobenius");

  let sum = Array(p + 1).fill(0);
  for (let r = 0; r < p - 1; r++) {
    const section = Array.from({length: p + 1},
      (_, i) => J[p - 2 - r + p * i] || 0);
    const divisor = inverseUnit(r + 1, p);
    const linear = [mod(capH[r] * divisor, p),
                    mod((capH[r + p] || 0) * divisor, p)];
    const term = multiply(multiply(section, linear, p, p), h, p, p);
    sum = sum.map((value, i) => mod(value + term[i], p));
  }
  const daB = Array.from({length: p - 2},
    (_, i) => mod(daH[i] * inverseUnit(i + 1, p), p));
  const correction = multiply(J, daB, p - 1, p);
  for (let i = 1; i <= p; i++) sum[i] = mod(sum[i] - w * correction[i - 1], p);
  const short = multiply(sum, reciprocal(Bstar, p, p), p, p)[p];
  if (whole !== short) throw new Error("coefficient mismatch at " + p);
  const correctionValue = mod(-w * multiply(correction, reciprocal(Bstar, p, p), p - 1, p)[p - 1], p);
  return {p, test, whole, short, correctionValue, weights, inverseHasseFactor: w};
}

for (const p of [13, 17, 19]) {
  for (const test of ["higher zero", "two units"]) console.log(check(p, test));
}
