// Supply R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md.
import { readFileSync } from 'node:fs';

const source = readFileSync(process.argv[2], 'utf8');
const prime = 233n;
const modulus = prime ** 3n;
const period = 58;
const lift = 26n ** 2n;
const limit = 4 * (4 * period - 2);
const residue = x => (x % modulus + modulus) % modulus;
const zero = () => Array(limit + 2).fill(0n);
const binom = [[1n]];
for (let n = 1; n <= limit + 1; n++) {
  const row = Array(n + 1).fill(1n);
  for (let j = 1; j < n; j++) row[j] = (binom[n - 1][j - 1] + binom[n - 1][j]) % modulus;
  binom.push(row);
}
function coefficient(f, g, n) {
  let total = 0n;
  for (let j = 0; j <= n; j++) if (f[j] && g[n - j]) total += binom[n][j] * f[j] * g[n - j];
  return total % modulus;
}
function product(f, g) {
  const result = zero();
  for (let n = 0; n <= limit; n += 4) result[n] = coefficient(f, g, n);
  return result;
}
const s = zero(), s2 = zero(), s4 = zero(), integral = zero(), ds = zero();
s[1] = 1n;
for (let n = 2; n <= limit + 1; n += 4) {
  s2[n] = coefficient(s, s, n);
  integral[n + 1] = s2[n];
  if (n + 3 <= limit + 1) s[n + 3] = residue(-2n * coefficient(s2, s, n + 1));
}
for (let n = 0; n <= limit; n += 4) {
  s4[n] = coefficient(s2, s2, n);
  ds[n] = s[n + 1];
}
function jacobi(d) {
  const coefficients = source.match(new RegExp(`A${d}=\\[([^\\]]+)\\]`))[1].split(',').map(BigInt);
  let a = zero();
  for (const c of coefficients.reverse()) { a = product(a, s4); a[0] = residue(c); }
  if (d === 219) a = product(a, ds);
  const h = zero();
  h[0] = 1n;
  for (let n = 4; n <= limit; n += 4) h[n] = BigInt(d) * coefficient(integral, h, n - 1) % modulus;
  return product(a, h);
}
function det233(a) {
  const p = Number(prime), dim = a.length;
  let det = 1;
  for (let j = 0; j < dim; j++) {
    let row = j;
    while (row < dim && !a[row][j]) row++;
    if (row === dim) return 0;
    if (row !== j) { [a[row], a[j]] = [a[j], a[row]]; det = p - det; }
    const pivot = a[j][j];
    det = det * pivot % p;
    let inv = 1;
    while (inv * pivot % p !== 1) inv++;
    for (let i = j + 1; i < dim; i++) {
      const f = a[i][j] * inv % p;
      for (let k = j; k < dim; k++) a[i][k] = (a[i][k] - f * a[j][k]) % p;
      for (let k = j; k < dim; k++) if (a[i][k] < 0) a[i][k] += p;
    }
  }
  return det;
}
for (const d of [137, 219]) {
  const f = jacobi(d), sign = d === 137 ? 1n : -1n;
  const moments = Array.from({length: limit / 4 + 1}, (_, i) => sign * f[4 * i] ** 2n);
  function entry(i, j) {
    const n = i % period + j % period;
    const k = Math.floor(i / period) + Math.floor(j / period);
    let x = moments[n];
    if (k === 1) x = moments[n + period] - lift * moments[n];
    if (k === 2) x = moments[n + 2 * period] - 2n * lift * moments[n + period] + lift * lift * moments[n];
    const denominator = prime ** BigInt(k);
    if (x % denominator !== 0n) throw Error(`nonintegral entry ${d},${i},${j}`);
    return Number((x / denominator % prime + prime) % prime);
  }
  const matrix = n => Array.from({length: n}, (_, i) => Array.from({length: n}, (_, j) => entry(i, j)));
  const data = [det233(matrix(period)), det233(matrix(2 * period)), entry(period, period)];
  const expected = d === 137 ? [136,72,0] : [166,61,0];
  if (data.toString() !== expected.toString()) throw Error(`${d}: ${data}`);
  process.stdout.write(`${d} ${data.join(' ')}\n`);
}
