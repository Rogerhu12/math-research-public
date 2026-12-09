// Run with Node.js. Optional arguments select entries of the four-prime table.
// The finite equations and the signs of the cusp paths are specified in the proof.
function computeRows(p) {
  const modulusSquared = p * p;
  const mod = (value, modulus = p) => (value % modulus + modulus) % modulus;
  function power(value, exponent, modulus) {
    let base = mod(value, modulus);
    let result = 1;
    while (exponent > 0) {
      if (exponent % 2 === 1) result = mod(result * base, modulus);
      base = mod(base * base, modulus);
      exponent = Math.floor(exponent / 2);
    }
    return result;
  }
  function inverseTable(modulus) {
    return Array.from({ length: modulus }, (_, a) => {
      for (let b = 1; b < modulus; b++) {
        if (mod(a * b, modulus) === 1) return b;
      }
      return 0;
    });
  }
  const inverseP = inverseTable(p);
  const inverse32 = inverseTable(32);
  const half = inverseP[2];
  const chooseTwo = (x) => mod(x * (x - 1) * half);
  const logarithm = Array.from({ length: modulusSquared }, (_, d) =>
    d % p === 0 ? 0 : mod(-(power(d, p - 1, modulusSquared) - 1) / p)
  );
  function multiply(g, h) {
    return [
      g[0] * h[0] + g[1] * h[2], g[0] * h[1] + g[1] * h[3],
      g[2] * h[0] + g[3] * h[2], g[2] * h[1] + g[3] * h[3],
    ];
  }
  const inverseSL2 = ([a, b, c, d]) => [d, -b, -c, a];
  const identity = [1, 0, 0, 1];
  const reversal = [0, -1, 1, 0];
  const rotation = [0, -1, 1, -1];
  const rotationSquared = multiply(rotation, rotation);
  const conjugation = [-1, 0, 0, 1];
  function projectiveKey(g) {
    const [, , c, d] = g;
    const oldIndex = mod(d, 32) % 2 === 1
      ? mod(c * inverse32[mod(d, 32)], 32)
      : 32 + mod(d * inverse32[mod(c, 32)], 32) / 2;
    const studyIndex = mod(d) === 0 ? p : mod(c * inverseP[mod(d)]);
    return oldIndex * (p + 1) + studyIndex;
  }
  const representatives = [identity];
  const indices = new Map([[projectiveKey(identity), 0]]);
  for (let j = 0; j < representatives.length; j++) {
    for (const generator of [reversal, rotation]) {
      const candidate = multiply(representatives[j], generator);
      const key = projectiveKey(candidate);
      if (!indices.has(key)) {
        indices.set(key, representatives.length);
        representatives.push(candidate);
      }
    }
  }
  const count = representatives.length;
  if (count !== 48 * (p + 1)) throw Error("Wrong number of projective cosets");

  // An edge stores its chosen index and the two coefficients B,H of its defect.
  function resolve(g) {
    const index = indices.get(projectiveKey(g));
    const gamma = multiply(g, inverseSL2(representatives[index]));
    const [, , c, d] = gamma;
    if (c % (32 * p) !== 0) throw Error("Incorrect coset representative");
    return [index, logarithm[mod(d, modulusSquared)], mod(c / p * inverseP[mod(d)])];
  }
  function fromInfinity(numerator, denominator) {
    if (denominator === 0) return [];
    if (denominator < 0) {
      numerator = -numerator;
      denominator = -denominator;
    }
    let x = 1, y = 0, previousX = 0, previousY = 1;
    const edges = [];
    while (denominator !== 0) {
      const quotient = Math.floor(numerator / denominator);
      const remainder = numerator - quotient * denominator;
      const nextX = quotient * x + previousX;
      const nextY = quotient * y + previousY;
      const sign = x * nextY - nextX * y;
      edges.push(resolve([x, sign * nextX, y, sign * nextY]));
      [previousX, previousY, x, y] = [x, y, nextX, nextY];
      [numerator, denominator] = [denominator, remainder];
    }
    return edges;
  }
  const relations = representatives.map((g) => [
    resolve(multiply(g, reversal)), resolve(multiply(g, rotation)),
    resolve(multiply(g, rotationSquared)), resolve(multiply(multiply(conjugation, g), conjugation)),
  ]);
  const correspondences = representatives.map((g) => Array.from({ length: p }, (_, i) => {
    const [a, b, c, d] = multiply([1, i, 0, p], g);
    return [fromInfinity(b, d), fromInfinity(a, c)];
  }));

  let trace = 0;
  for (let x = 0; x < p; x++) {
    const legendre = power(x ** 3 - x, (p - 1) / 2, p);
    trace -= legendre === p - 1 ? -1 : legendre;
  }
  const alpha = mod(trace);
  const liftedRoot = mod(trace - p * inverseP[alpha], modulusSquared);
  const slope = logarithm[liftedRoot];
  const coefficients = [];
  const moments = [];
  const ranks = [];
  function defect([j, B, H], degree) {
    if (degree === 0) return 0;
    const [h0, m10, m20] = moments[0][j];
    if (degree === 1) return mod(B * h0 - H * m10);
    const [h1, m11] = moments[1][j];
    return mod(B * h1 - H * m11 + chooseTwo(B) * h0
      + half * H * (1 - 2 * B) * m10 + half * H ** 2 * m20);
  }
  const evaluateEdge = (edge, degree) => mod(coefficients[degree][edge[0]] + defect(edge, degree));
  function evaluateHeckeBranch(j, i, degree) {
    const [end, start] = correspondences[j][i];
    const sum = (edges) => edges.reduce((v, edge) => v + evaluateEdge(edge, degree), 0);
    return mod(sum(end) - sum(start));
  }

  for (let degree = 0; degree <= 2; degree++) {
    const basis = new Array(count);
    let rank = 0;
    // Incremental elimination retains one normalized row per pivot and checks
    // all remaining equations for consistency, including the overdetermined ones.
    function impose(terms, rightSide) {
      const row = new Uint16Array(count + 1);
      for (const [edge, sign] of terms) {
        row[edge[0]] = mod(row[edge[0]] + sign);
        rightSide -= sign * defect(edge, degree);
      }
      row[count] = mod(rightSide);
      for (let j = 0; j < count; j++) {
        const entry = row[j];
        if (entry === 0) continue;
        if (!basis[j]) {
          const scale = inverseP[entry];
          for (let k = j; k <= count; k++) row[k] = mod(row[k] * scale);
          basis[j] = row;
          rank++;
          return;
        }
        const pivot = basis[j];
        for (let k = j; k <= count; k++) {
          if (pivot[k] !== 0) row[k] = mod(row[k] - entry * pivot[k]);
        }
      }
      if (row[count] !== 0) throw Error("Inconsistent modular-symbol equation");
    }
    const representativeEdge = (j) => [j, 0, 0];
    for (let j = 0; j < count; j++) {
      const edge = representativeEdge(j);
      const [reverse, rotate, rotateTwice, conjugate] = relations[j];
      impose([[edge, 1], [reverse, 1]], 0);
      impose([[edge, 1], [rotate, 1], [rotateTwice, 1]], 0);
      impose([[edge, 1], [conjugate, -1]], 0);
    }
    impose([[representativeEdge(0), 1]], degree === 0 ? 1 : 0);
    for (let j = 0; j < count; j++) {
      const terms = [[representativeEdge(j), -alpha]];
      for (const [end, start] of correspondences[j]) {
        for (const edge of end) terms.push([edge, 1]);
        for (const edge of start) terms.push([edge, -1]);
      }
      let rightSide = 0;
      if (degree >= 1) rightSide += alpha * slope * coefficients[degree - 1][j];
      if (degree >= 2) rightSide += alpha * chooseTwo(slope) * coefficients[degree - 2][j];
      impose(terms, rightSide);
    }
    if (rank !== count) throw Error("Undetermined normalized symbol");
    ranks.push(rank);
    const values = new Uint16Array(count);
    for (let j = count - 1; j >= 0; j--) {
      let value = basis[j][count];
      for (let k = j + 1; k < count; k++) value -= basis[j][k] * values[k];
      values[j] = mod(value);
    }
    coefficients.push(values);
    if (degree < 2) {
      moments.push(Array.from({ length: count }, (_, j) => {
        let first = 0, second = 0;
        for (let i = 0; i < p; i++) {
          const value = evaluateHeckeBranch(j, i, degree);
          first += i * value;
          if (degree === 0) second += i * i * value;
        }
        first = mod(inverseP[alpha] * first - (degree === 1 ? slope * moments[0][j][1] : 0));
        return [values[j], first, mod(inverseP[alpha] * second)];
      }));
    }
  }

  function quadraticWeight(a, conductor) {
    if (conductor === 137) {
      const t = power(a, 68, 137);
      return t === 136 ? -1 : t;
    }
    if (a % 2 === 0) return 0;
    const at3 = [0, 1, -1][a % 3];
    const at73 = power(a, 36, 73);
    return (a % 4 === 1 ? 1 : -1) * at3 * (at73 === 72 ? -1 : at73);
  }
  const rows = [137, 876].map((conductor) => {
    const result = [0, 0, 0];
    for (let a = 1; a < conductor; a++) {
      const weight = quadraticWeight(a, conductor);
      if (weight === 0) continue;
      for (const edge of fromInfinity(a, conductor)) {
        for (let d = 0; d <= 2; d++) result[d] += weight * evaluateEdge(edge, d);
      }
    }
    return result.map((x) => mod(x * (conductor === 876 ? half : 1)));
  });
  return { p, cosets: count, ranks, trace, slope, rows };
}

const examples = new Map([
  [13, [3, 1]], [17, [10, 15]], [29, [10, 6]], [37, [36, 23]],
]);
const selected = process.argv.length > 2 ? process.argv.slice(2).map(Number) : [...examples.keys()];
for (const p of selected) {
  if (!examples.has(p)) throw Error("Select one of the four primes in the table");
  const result = computeRows(p);
  const quadratic = examples.get(p);
  result.rows.forEach((row, j) => {
    if (row[0] !== 0 || row[1] !== 0 || row[2] !== quadratic[j]) throw Error("Table mismatch");
  });
  console.log(JSON.stringify(result));
}
