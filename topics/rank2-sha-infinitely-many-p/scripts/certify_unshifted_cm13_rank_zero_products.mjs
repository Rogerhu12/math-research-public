// Exact polynomial certificate for the two unshifted degree-34 products.
// The arrays contain ascending powers of x. No external dependencies are used.
import assert from "node:assert/strict";

function trim(coefficients) {
  while (coefficients.length > 1 && coefficients.at(-1) === 0n) {
    coefficients.pop();
  }
  return coefficients;
}

function add(...polynomials) {
  const result = Array(Math.max(...polynomials.map(poly => poly.length))).fill(0n);
  for (const poly of polynomials) {
    poly.forEach((coefficient, i) => { result[i] += coefficient; });
  }
  return trim(result);
}

function multiply(left, right) {
  const result = Array(left.length + right.length - 1).fill(0n);
  left.forEach((a, i) => right.forEach((b, j) => { result[i + j] += a * b; }));
  return trim(result);
}

function scale(poly, multiplier) {
  return trim(poly.map(coefficient => coefficient * multiplier));
}

function derivative(poly) {
  return poly.length === 1 ? [0n] :
    trim(poly.slice(1).map((coefficient, i) => BigInt(i + 1) * coefficient));
}

const x = [0n, 1n];
const xSquared = multiply(x, x);
const X = multiply(x, xSquared);
const XPlusOne = add(X, [1n]);
const XMinusEight = add(X, [-8n]);
const auxiliaryQuadratic = add(scale(multiply(X, X), 7n), scale(X, -4n), [16n]);

// 13 Q_gamma/gamma = A + delta*B, directly from R297 (4), with b=1.
const A = add(scale(multiply(X, X), 13n), scale(X, 26n), [40n]);
const B = add(scale(X, 78n), [24n]);
const firstA = derivative(A), firstB = derivative(B);
const inner = add(multiply(derivative(firstA), B), multiply(derivative(firstB), A),
  scale(multiply(firstA, firstB), -2n));
const firstCross = add(multiply(firstA, B), multiply(firstB, A));

// This is 169/delta times (H(gamma*z)-H(bar(gamma)*z))/sigma(z)^26.
// Differentiate log Q_gamma twice as in R297 (7)-(8).
const difference = scale(add(scale(multiply(x, multiply(A, B)), 26n),
  scale(multiply(XPlusOne, inner), -4n), scale(multiply(xSquared, firstCross), -6n)), 2n);
const target = scale(multiply(x, multiply(XPlusOne, auxiliaryQuadratic)), -48n);
assert.deepEqual(difference, scale(target, 169n));

// H(2z)/sigma(z)^8 = x*(X-8). Multiply and use the actual quartic of R297 (2).
const quartic = add(scale(multiply(multiply(X, X), multiply(X, X)), 7n),
  scale(multiply(multiply(X, X), X), -53n), scale(multiply(X, X), -12n),
  scale(X, -80n), [-128n]);
assert.deepEqual(multiply(target, multiply(x, XMinusEight)),
  scale(multiply(xSquared, quartic), -48n));
console.log("Both exact polynomial identities passed.");
