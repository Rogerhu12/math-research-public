// Run with node. All coefficients are integers. No curve data are used.
function requireEqual(actual, expected, label) {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error(label + ": " + JSON.stringify(actual) + " != " + JSON.stringify(expected));
  }
}

function binomial(n, k) {
  let value = 1n;
  for (let i = 1; i <= k; i += 1) {
    value = value * BigInt(n - i + 1) / BigInt(i);
  }
  return value;
}

function coefficientsOfPower(exponents, n) {
  const result = new Map();
  for (let i = 0; i <= n; i += 1) {
    for (let j = 0; j <= n - i; j += 1) {
      const k = n - i - j;
      const degree = i * exponents[0] + j * exponents[1] + k * exponents[2];
      const coefficient = binomial(n, i) * binomial(n - i, j);
      result.set(degree, (result.get(degree) ?? 0n) + coefficient);
    }
  }
  return result;
}

function verifyRoot(p) {
  const prime = BigInt(p);
  const modulus = prime * prime;
  const q = p * p;
  const N = q * (p - 1);
  const exponents = [p, q - p + 1, 2 * q - 2 * p + 1];
  const degree = p * exponents[2];
  const residual = Array(degree + 1).fill(0n);

  // The proposed W is aD, with a^p=-a and A=-a. Divide by a.
  // The exact polynomial to evaluate is pD-D^p+v(v^(p-1)-p)^(p+1).
  for (const e of exponents) residual[e] += prime;
  for (const [e, c] of coefficientsOfPower(exponents, p)) residual[e] -= c;
  for (let j = 0; j <= p + 1; j += 1) {
    residual[1 + j * (p - 1)] += binomial(p + 1, j) * (-prime) ** BigInt(p + 1 - j);
  }

  // Monic defining relation: v^(p-1)(v^(p-1)-p)^(q-1)-p=0.
  // Mod p^2 its terms are v^N-(q-1)p v^(N-p+1)-p.
  function reduce(poly) {
    for (let e = poly.length - 1; e >= N; e -= 1) {
      const c = poly[e] % modulus;
      poly[e] = 0n;
      poly[e - N] += prime * c;
      poly[e - p + 1] += BigInt(q - 1) * prime * c;
    }
    // The valuation of an element in this Eisenstein basis is the minimum
    // of the valuations of its terms. Require valuation strictly >N+2q.
    for (let e = 0; e < N; e += 1) {
      const divisor = e <= 2 * q ? modulus : prime;
      if ((poly[e] ?? 0n) % divisor !== 0n) {
        throw new Error("DVR precision at p=" + p + ", degree=" + e);
      }
    }
  }
  reduce(residual);
  const precision = Array(N + 1).fill(0n);
  precision[0] = prime;
  precision[N] = -1n;
  reduce(precision);
}

function verifyProjectedWeights(p) {
  const q = p * p;
  const exponents = [p, q - p + 1, 2 * q - 2 * p + 1];
  for (let j = 0; j <= 2; j += 1) {
    const found = [];
    for (let n = 0; n <= j * p; n += 1) {
      const coefficients = coefficientsOfPower(exponents, n);
      const weights = [];
      for (let i = 0; i <= 2 * p + 2; i += 1) {
        const e = j * q - i * (p - 1);
        const c = (coefficients.get(e) ?? 0n) % BigInt(p);
        if (c) weights.push([i, Number(c)]);
      }
      if (weights.length) found.push([n, weights]);
    }
    const expected = [
      [[0, [[0, 1]]]],
      [[1, [[1, 1], [p, 1]]], [p, [[0, 1]]]],
      [[2, [[1, 2], [2, 1], [p + 1, 2], [2 * p, 1]]],
       [p + 1, [[1, 1], [p, 1]]], [2 * p, [[0, 1]]]]
    ];
    requireEqual(found, expected[j], "projection at p=" + p + ", order=" + j);
  }
}

for (const prime of [5, 7, 11]) {
  verifyRoot(prime);
  verifyProjectedWeights(prime);
  console.log("p=" + prime + ": ramified root and all three coefficient projections PASS");
}
