# 偶槽固定结果式的可复算源和输出

这是[偶槽稿 §2](2026-12-07-the-original-even-six-twelve-eighteen-neighbors-and-the-second-central-sign.md)中的单个有理多项式互素证书。以下程序不枚举原曲线或异常素数。权齐次界限定两个插值矩形，固定域为 $\mathbf F_{101}$。用 Node.js 运行完整代码。

```js
// Arithmetic in F_101. Polynomials are arrays in ascending degree.
const modulus = 101;
const residue = value => (value % modulus + modulus) % modulus;

function inverse(value) {
  if (residue(value) === 0) throw new Error("inverse of zero");
  let result = 1;
  for (let i = 0; i < modulus - 2; i++) result = residue(result * value);
  return result;
}

function trim(poly) {
  while (poly.length && poly[poly.length - 1] === 0) poly.pop();
  return poly;
}

function add(left, right, scalar = 1) {
  const result = Array(Math.max(left.length, right.length));
  for (let i = 0; i < result.length; i++)
    result[i] = residue((left[i] || 0) + scalar * (right[i] || 0));
  return trim(result);
}

function multiply(left, right) {
  const result = Array(Math.max(0, left.length + right.length - 1)).fill(0);
  for (let i = 0; i < left.length; i++)
    for (let j = 0; j < right.length; j++)
      result[i + j] = residue(result[i + j] + left[i] * right[j]);
  return trim(result);
}

function power(poly, exponent) {
  let result = [1];
  for (let i = 0; i < exponent; i++) result = multiply(result, poly);
  return result;
}

function remainder(left, right) {
  let result = left.slice();
  while (result.length >= right.length) {
    const shift = result.length - right.length;
    const scalar = residue(result.at(-1) * inverse(right.at(-1)));
    for (let j = 0; j < right.length; j++)
      result[shift + j] = residue(result[shift + j] - scalar * right[j]);
    trim(result);
  }
  return result;
}

function coefficient(left, right, degree) {
  let total = 0;
  for (let i = 0; i <= degree; i++) total += left[i] * right[degree - i];
  return residue(total);
}

// Derivatives with respect to T, with Z(0)=0.
function moment(k, g, u, v) {
  const F = [1], h = [g], X = [u], Y = [v];
  const squareF = [], cubeF = [], squareX = [], Z = [0];
  for (let i = 0; i < k; i++) {
    squareF[i] = coefficient(F, F, i);
    cubeF[i] = coefficient(squareF, F, i);
    squareX[i] = coefficient(X, X, i);
    const integrate = inverse(i + 1);
    Z.push(residue(integrate * squareF[i]));
    F.push(residue(integrate * coefficient(h, squareF, i)));
    h.push(residue(-integrate * inverse(4) * coefficient(X, cubeF, i)));
    X.push(residue(2 * integrate * coefficient(Y, squareF, i)));
    Y.push(residue(3 * integrate * coefficient(squareX, squareF, i)));
  }
  return Z[k];
}

// Newton interpolation on 0,1,...,degree. The weight bounds fix the degree.
function interpolate(values) {
  let differences = values.slice(), falling = [1], result = [], factorial = 1;
  for (let i = 0; i < values.length; i++) {
    result = add(result, falling, residue(differences[0] * inverse(factorial)));
    differences = differences.slice(1).map((next, j) => residue(next - differences[j]));
    falling = multiply(falling, [residue(-i), 1]);
    factorial = residue(factorial * (i + 1));
  }
  return result;
}

function polynomialInV(k) {
  const ud = Math.floor((k - 1) / 2), vd = Math.floor((k - 1) / 3);
  const rows = Array.from({length: ud + 1}, (_, u) =>
    interpolate(Array.from({length: vd + 1}, (_, v) => moment(k, 1, u, v))));
  return Array.from({length: vd + 1}, (_, j) =>
    interpolate(rows.map(row => row[j] || 0)));
}

const [A, B] = polynomialInV(6);
function eliminate(k) {
  const entries = polynomialInV(k);
  let result = [];
  for (let j = 0; j < entries.length; j++) {
    const multiplier = multiply(power(A, j), power(B, entries.length - j - 1));
    result = add(result, multiply(entries[j], multiplier), j % 2 ? -1 : 1);
  }
  return result;
}

const L12 = eliminate(12), L18 = eliminate(18), euclid = [];
let left = L18.slice(), right = L12.slice();
while (right.length) {
  const next = remainder(left, right);
  if (next.length) euclid.push([next.length - 1, next.at(-1)]);
  left = right;
  right = next;
}
console.log(JSON.stringify({
  A, B, L12, L18, euclid, AB: remainder(A, B), gZeroXY: moment(6, 0, 1, 1)
}));
```

本稿同版程序的实际输出如下。

```json
{"A":[1,16,82],"B":[8,31],"L12":[78,79,78,64,79,70,97,45,86],"L18":[14,66,57,45,66,54,31,60,4,48,86,86,75,78],"euclid":[[7,86],[6,46],[5,38],[4,43],[3,40],[2,86],[1,9],[0,97]],"AB":[80],"gZeroXY":31}
```
