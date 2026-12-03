"use strict";

// node check-r25-weight-four.mjs
// All inequalities and all sums use integers. There is no floating-point
// approximation to a character, an exponential, pi, or an L-value.

const limit = 16000;
const scale = 10n ** 52n;
const piRatioNumerator = 111072073453959156175n;
const piRatioDenominator = 10n ** 20n;

function check(condition, message) {
  if (!condition) throw new Error(message);
}

function integerFactorial(n) {
  let value = 1n;
  for (let i = 2n; i <= n; i++) value *= i;
  return value;
}

// Return outward bounds in units of 1/scale, from 48 alternating terms.
function atanInverseBounds(q) {
  let lower = 0n;
  let upper = 0n;
  for (let k = 0n; k < 48n; k++) {
    const exponent = 2n * k + 1n;
    const tick = scale / (exponent * q ** exponent);
    if (k % 2n === 0n) {
      lower += tick;
      upper += tick + 1n;
    } else {
      lower -= tick + 1n;
      upper -= tick;
    }
  }
  upper += scale / (97n * q ** 97n) + 1n;
  return [lower, upper];
}

function checkConstants() {
  const [a, b] = atanInverseBounds(5n);
  const [c, d] = atanInverseBounds(239n);
  const piLower = 16n * a - 4n * d;
  const piUpper = 16n * b - 4n * c;
  const A = piRatioNumerator;
  const D = piRatioDenominator;
  check(8n * (A * scale) ** 2n < (piLower * D) ** 2n,
        "lower bound for pi/sqrt(8)");
  check((piUpper * D) ** 2n < 8n * ((A + 1n) * scale) ** 2n,
        "upper bound for pi/sqrt(8)");
  check(6n ** 64n * scale < 5n ** 64n * integerFactorial(64n),
        "alternating exponential remainder");
  check(A * BigInt(limit) > 80n * 219n * D && 200n * A > 219n * D,
        "minimum scaled truncation and minimum decay");
  check(5n * (A + 1n) < 6n * D, "maximum decay rate");

  // Integral from 80 to infinity of exp(-x) times sum_{k=0}^4 x^k/k!.
  let integralPolynomialTimes24 = 0n;
  for (let k = 0n; k <= 4n; k++) {
    integralPolynomialTimes24 +=
      (5n - k) * 80n ** k * (24n / integerFactorial(k));
  }
  check(800n * integralPolynomialTimes24 * 3n ** 80n * 10n ** 23n <
        24n * 8n ** 80n, "series tail below 1e-23");

  const N = BigInt(limit);
  const sumN = N * (N + 1n) / 2n;
  const maxX = 20000n;
  let polynomialTimes24 = 0n;
  for (let k = 0n; k <= 4n; k++) {
    polynomialTimes24 += maxX ** k * (24n / integerFactorial(k));
  }
  check(6n * N < 5n * maxX &&
        polynomialTimes24 < 24n * 2n * 10n ** 16n,
        "bound on the finite polynomial factor");
  check((N + 4n * 66n * sumN * 2n * 10n ** 16n) * 10n ** 22n < scale,
        "fixed-point rounding below 1e-22");
  check(4n * sumN * 10n ** 11n < D, "decay-parameter error below 1e-11");
}

// Exactly one primary x+iy for each odd Gaussian ideal.
// Taking the real part is valid since conjugate ideals have the same norm.
function primaryCoefficients() {
  const coefficients = Array(limit + 1).fill(0n);
  const factors = [1n, -36n, 126n, -84n, 9n];
  const box = 126;
  check(box * box <= limit && (box + 1) ** 2 > limit, "Gaussian norm box");
  for (let x = -box; x <= box; x++) {
    if (x % 2 === 0) continue;
    for (let y = -box; y <= box; y += 2) {
      if ((x + y - 1) % 4 !== 0) continue;
      const norm = x * x + y * y;
      if (norm > limit) continue;
      for (let k = 0; k <= 4; k++) {
        coefficients[norm] += factors[k] *
          BigInt(x) ** BigInt(9 - 2 * k) * BigInt(y) ** BigInt(2 * k);
      }
    }
  }
  return coefficients;
}

function quadraticTable(q) {
  const values = Array(q).fill(-1);
  values[0] = 0;
  for (let n = 1; n < q; n++) values[(n * n) % q] = 1;
  return values;
}

function exponentialTick(A, D) {
  let tick = 0n;
  let numeratorPower = 1n;
  let denominatorPower = 1n;
  let factorial = 1n;
  for (let k = 0; k < 64; k++) {
    if (k > 0) {
      numeratorPower *= A;
      denominatorPower *= D;
      factorial *= BigInt(k);
    }
    const term = scale * numeratorPower / (factorial * denominatorPower);
    tick += (k % 2 === 0 ? term : -term);
  }
  check(0n < tick && tick < scale, "fixed-point exponential lies in (0,1)");
  return tick;
}

function centralTick(d, primeFactors, coefficients) {
  const chars = primeFactors.map(quadraticTable);
  const A = piRatioNumerator;
  const D = BigInt(d) * piRatioDenominator;
  const multiplier = exponentialTick(A, D);
  let power = scale;
  let total = 0n;
  for (let n = 1; n <= limit; n++) {
    power = power * multiplier / scale;
    if (coefficients[n] === 0n) continue;
    const sign = chars.reduce((v, row) => v * row[n % row.length], 1);
    if (sign === 0) continue;
    const N = BigInt(n);
    const x = A * N;
    const numerator = 24n * D ** 4n + 24n * x * D ** 3n +
      12n * x ** 2n * D ** 2n + 4n * x ** 3n * D + x ** 4n;
    total += (2n * BigInt(sign) * coefficients[n] * power * numerator) /
             (24n * N ** 5n * D ** 4n);
  }
  return total;
}

function verify() {
  checkConstants();
  const coefficients = primaryCoefficients();
  const cases = [
    [1, [], 25059n, 25060n],
    [3, [3], 6430n, 6431n],
    [137, [137], 1618n, 1619n],
    [219, [3, 73], 97n, 98n],
  ];
  const rows = [];
  for (const [d, primes, lower, upper] of cases) {
    const tick = centralTick(d, primes, coefficients);
    const error = scale / (10n ** 10n);
    check(lower * scale < 10000n * (tick - error) &&
          10000n * (tick + error) < upper * scale,
          "certified rational interval for d=" + d);
    rows.push("d=" + d + "   10^52 approximation tick=" + tick.toString() +
              "   strict endpoints over 10000: " + lower + ", " + upper);
  }
  return rows;
}

for (const row of verify()) console.log(row);
