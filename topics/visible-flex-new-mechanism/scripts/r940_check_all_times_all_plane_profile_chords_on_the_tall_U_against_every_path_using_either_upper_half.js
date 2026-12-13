'use strict';

// The physical constants and the grid are fixed. See the accompanying proof.
const N = 400, K = 48, J = 64;
const B = 1.10, b = .55, A = .045, F = 3.225, H = 1.34;
const pi = 3.141592653589793, a = pi * b;
const p = 2 * A + F + a, q = p + 2 * a, L = p + a;
const mesh = 2 * q / N;
const sq = x => x * x;
function root(x) {
  if (!(x >= 0 && x < 4096)) throw Error('radicand');
  let a = 0, b = 64;
  for (let i = 0; i < 34; ++i) {
    const c = (a + b) / 2;
    if (c * c <= x) a = c;
    else b = c;
  }
  return a;
}
function trig(x, m) {
  if (!(x >= -1e-9 && x <= pi + 1e-9)) throw Error('angle');
  let term = m ? x : 1, y = term;
  for (let i = 2 + m; i <= 24 + m; i += 2) {
    term *= -x * x / (i * (i - 1));
    y += term;
  }
  return y;
}
const sin = x => trig(x, 1), cos = x => trig(x, 0);

// Returns the two physical coordinates, axis arclength, accumulated turn,
// and angular distance from the outside in units of radians.
function foot(r, h) {
  const ell = A + (F - h) / 2;
  if (r >= q && r < q + a) {
    const v = (r - q) / b;
    return [h / 2 + B + b * cos(v), B + ell + b * sin(v), L, pi, v];
  }
  if (r >= q + a + p) {
    const v = (2 * q - r) / b;
    return [-h / 2 - B - b * cos(v), B + ell + b * sin(v), 0, 0, v];
  }
  const outer = r < q;
  const R = outer ? B + b : B - b, len = outer ? q : p;
  const u = outer ? r : q + a + p - r;
  const left = u <= len / 2, y = left ? u : len - u;
  const theta = Math.max(0, Math.min(pi / 2, (y - ell) / R));
  const x = y >= ell + pi * R / 2 ? y - len / 2 : -h / 2 - R * cos(theta);
  const z = y < ell ? B + ell - y : B - R * sin(theta);
  const s = y - (R - B) * theta;
  return [left ? x : -x, z, left ? s : L - s, left ? theta : pi - theta, outer ? 0 : pi];
}

const movies = Array.from({length: K + 1}, (_, k) =>
  Array.from({length: N}, (_, i) => foot(i * mesh, k * F / K)));
const angle = Array.from({length: J + 1}, (_, i) => i * pi / J);
const radial = angle.map(v => b * cos(v));
const squareMatrix = () => Array.from({length: N}, () => new Float64Array(N));
const middle = squareMatrix(), endChord = squareMatrix(), ascent = squareMatrix();
let checks = 0;
for (let i = 0; i < N; ++i) for (let j = 0; j <= i; ++j) {
  let maxDist = 0, low = 1024;
  const length = mesh * Math.min(i - j, N + j - i);
  ascent[i][j] = ascent[j][i] = root(H * H + length * length);
  for (const movie of movies) {
    const [x, z, s, alpha, u] = movie[i], [y, w, t, beta, v] = movie[j];
    maxDist = Math.max(maxDist, sq(x - y) + sq(z - w));
    const d = Math.abs(s - t), g = Math.abs(alpha - beta), bound = Math.max(u, v);
    for (let k = 1; k <= J; ++k) {
      if (angle[k] + 1e-7 < bound) continue;
      // The longitudinal term decreases, the angular term increases.
      const result = sq(d + radial[k] * g) + sq(b * (2 * Math.max(angle[k - 1], bound) - u - v));
      low = Math.min(low, result);
      ++checks;
    }
  }
  middle[i][j] = middle[j][i] = root(low);
  endChord[i][j] = endChord[j][i] = root(maxDist);
}
function addAscent(M) {
  const C = squareMatrix();
  for (let i = 0; i < N; ++i) for (let k = 0; k < N; ++k) {
    let m = 128;
    const row = M[i], col = ascent[k];
    for (let j = 0; j < N; ++j) m = Math.min(m, row[j] + col[j]);
    C[k][i] = m;
  }
  return C;
}
const lower = addAscent(addAscent(middle));
let gap = 100, pair;
for (let i = 0; i < N; ++i) for (let j = i; j < N; ++j) {
  const d = lower[i][j] - endChord[i][j];
  if (d < gap) { gap = d; pair = [i, j]; }
}
const lost = 4 * mesh + (1.415 + 2 / 3) * F / (2 * K) + .001;
if (!(gap > lost + .10)) throw Error('unpaid continuum gap');
console.log(JSON.stringify({
  N, K, J, checks, pair, gridLower10000: Math.floor(10000 * gap),
  lossUpper10000: Math.ceil(10000 * lost),
  netLower10000: Math.floor(10000 * (gap - lost))
}));
