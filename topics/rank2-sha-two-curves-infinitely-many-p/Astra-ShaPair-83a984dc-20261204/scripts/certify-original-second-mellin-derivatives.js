// Run with Node.js. All interval bounds and signed sums use integer arithmetic.
"use strict";

function ceiling(numerator, denominator) {
  return (numerator + denominator - 1n) / denominator;
}

function gaussianCoefficients(d, cutoff) {
  const primes = d === 137 ? [137] : [3, 73];
  const legendre = primes.map((p) => {
    const table = Array(p).fill(-1);
    table[0] = 0;
    for (let j = 1; j < p; j++) table[(j * j) % p] = 1;
    return table;
  });
  const coefficients = new Int32Array(cutoff + 1);
  const radius = Math.floor(Math.sqrt(cutoff));
  for (let a = -radius; a <= radius; a++) {
    for (let b = -radius; b <= radius; b++) {
      const n = a * a + b * b;
      if (n === 0 || n > cutoff || a % 2 === 0 || b % 2 !== 0) continue;
      if (((a + b) % 4 + 4) % 4 !== 1) continue;
      let character = 1;
      for (let k = 0; k < primes.length; k++) character *= legendre[k][n % primes[k]];
      coefficients[n] += character * a;
    }
  }
  return coefficients;
}

function certificate(d) {
  const cutoff = 6000;
  const scale = 1000000000000n;
  const subdivisions = 4096n;
  const coefficients = gaussianCoefficients(d, cutoff);
  const positive = Array.from(coefficients, (n) => BigInt(Math.max(0, n)) * scale);
  const negative = Array.from(coefficients, (n) => BigInt(Math.max(0, -n)) * scale);
  let lowerEndpoint = scale;
  let upperEndpoint = scale;
  let signedSum = 0n;

  for (let j = 0; j < 837; j++) {
    const nextLower = (101n * lowerEndpoint) / 100n;
    const nextUpper = ceiling(101n * upperEndpoint, 100n);
    const maxArgument = ceiling(1111n * nextUpper, 1000n * BigInt(d));
    const minArgument = (1110n * lowerEndpoint) / (1000n * BigInt(d));
    let lowerExp = scale - ceiling(maxArgument, subdivisions);
    let upperExp = ceiling(subdivisions * scale * scale, subdivisions * scale + minArgument);
    for (let square = 0; square < 12; square++) {
      lowerExp = (lowerExp * lowerExp) / scale;
      upperExp = ceiling(upperExp * upperExp, scale);
    }
    let positiveSum = 0n;
    let negativeSum = 0n;
    for (let n = cutoff; n >= 1; n--) {
      positiveSum = ((positiveSum + positive[n]) * lowerExp) / scale;
      negativeSum = ceiling((negativeSum + negative[n]) * upperExp, scale);
    }
    signedSum += lowerEndpoint * BigInt(j * j) * positiveSum;
    signedSum -= upperEndpoint * BigInt((j + 1) * (j + 1)) * negativeSum;
    lowerEndpoint = nextLower;
    upperEndpoint = nextUpper;
  }
  if (signedSum <= 0n) throw new Error("The signed quadrature lower bound is nonpositive.");
  const lowerBound = (2n * 99n * 99n * signedSum) / (100n * 10000n * 10000n * scale * scale);
  return [lowerBound.toString(), (lowerEndpoint / scale).toString()];
}

for (const d of [137, 219]) {
  const [lowerBound, endpoint] = certificate(d);
  console.log(d, lowerBound, endpoint);
}
