// Run with node certify_degree34_reflected_character_ranks.mjs.
// Interval endpoints are integers in units of 10^-12.
const unit = 10n ** 12n;
const limit = 704;
function floorRatio(a, b) {
  if (b <= 0n) throw Error("Denominator must be positive");
  return a >= 0n ? a / b : -((-a + b - 1n) / b);
}
const ceilRatio = (a, b) => -floorRatio(-a, b);
function rational(a, b = 1) {
  return [floorRatio(BigInt(a) * unit, BigInt(b)), ceilRatio(BigInt(a) * unit, BigInt(b))];
}
const zero = rational(0), one = rational(1);
const add = (a, b) => [a[0] + b[0], a[1] + b[1]];
const negate = a => [-a[1], -a[0]];
const subtract = (a, b) => add(a, negate(b));
function multiply(a, b) {
  const products = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]];
  const lo = products.reduce((x, y) => x < y ? x : y);
  const hi = products.reduce((x, y) => x > y ? x : y);
  return [floorRatio(lo, unit), ceilRatio(hi, unit)];
}
function divide(a, b) {
  if (b[0] <= 0n) throw Error("Division by a nonpositive interval");
  return multiply(a, [floorRatio(unit*unit, b[1]), ceilRatio(unit*unit, b[0])]);
}
function scale(a, n) {
  return n < 0 ? negate(scale(a, -n)) : [a[0] * BigInt(n), a[1] * BigInt(n)];
}
function divideInt(a, n) {
  return [floorRatio(a[0], BigInt(n)), ceilRatio(a[1], BigInt(n))];
}
const pi = [3141592653589n, 3141592653590n];
const sqrt3 = [1732050807568n, 1732050807569n];
if (sqrt3[0]**2n >= 3n*unit**2n || sqrt3[1]**2n <= 3n*unit**2n) throw Error("sqrt(3)");
function cosineSine(x) {
  let cosine = zero, sine = zero, term = one;
  for (let k = 0; k <= 28; k++) {
    const signed = k % 4 < 2 ? term : negate(term);
    if (k % 2 === 0) cosine = add(cosine, signed);
    else sine = add(sine, signed);
    term = divideInt(multiply(term, x), k + 1);
  }
  // |x| < 3 and 3^29/29! < 10^-12.
  return [cosine, sine].map(([lo, hi]) => [lo - 1n, hi + 1n]);
}
function expNegative(x) {
  let sum = zero, term = one;
  for (let k = 0; k <= 14; k++) {
    sum = add(sum, k % 2 === 0 ? term : negate(term));
    term = divideInt(multiply(term, x), k + 1);
  }
  // 0 <= x < 1 and 1/15! < 10^-12.
  return [sum[0] - 1n, sum[1] + 1n];
}
function powers(x, max) {
  const result = [one];
  while (result.length <= max) result.push(multiply(result.at(-1), x));
  return result;
}

// Arithmetic in F_17[omega]/(omega^2+omega+1).
const mod17 = x => (x % 17 + 17) % 17;
const prod = ([a,b],[c,d]) => [mod17(a*c-b*d), mod17(a*d+b*c-b*d)];
const conj = ([a,b]) => [mod17(a-b), mod17(-b)];
function inverse([a, b]) {
  const norm = a*a - a*b + b*b;
  let multiplier = 1;
  while (multiplier < 17 && mod17(multiplier*norm) !== 1) multiplier++;
  if (multiplier === 17) throw Error("Singular residue");
  return [mod17(multiplier*(a-b)), mod17(-multiplier*b)];
}
const generator = prod(conj([4,1]), inverse([4,1]));
const exponents = new Map();
let element = [1,0];
for (let k = 0; k < 9; k++) {
  exponents.set(element.toString(), k);
  exponents.set(element.map(x => mod17(-x)).toString(), k);
  element = prod(element, generator);
}
if (exponents.size !== 18) throw Error("Incomplete torus");
const roots = Array.from({length: 9}, (_, j) => cosineSine(
  divideInt(scale(pi, 2 * (j <= 4 ? j : j - 9)), 9)));
const labels = [[1,3],[1,6],[2,1],[2,4],[2,7]];
const coefficients = labels.map(() => Array(limit + 1).fill(zero));
// Choose the unique sector a>b>=0. The norm is at least 3a^2/4.
for (let a = 1; a <= 31; a++) {
  for (let b = 0; b < a; b++) {
    const n = a*a - a*b + b*b;
    if (n > limit || n % 2 === 0 || n % 3 === 0 || n % 17 === 0) continue;
    const residue = prod(conj([a,b]), inverse([a,b]));
    const k = exponents.get(residue.toString());
    if (k === undefined) throw Error("Missing torus angle");
    const sign = (a+b) % 3 === 1 ? 1 : -1;
    const e2 = b % 2 === 0 ? 0 : a % 2 === 0 ? 1 : 2;
    for (let j = 0; j < labels.length; j++) {
      const [dyadic, angular] = labels[j];
      const [cosine, sine] = roots[((-3*dyadic*e2-angular*k) % 9 + 9) % 9];
      const realPart = divideInt(subtract(scale(cosine, 2*a-b), scale(multiply(sqrt3,sine), b)), 2);
      coefficients[j][n] = add(coefficients[j][n], scale(realPart,sign));
    }
  }
}
const c = divideInt(scale(pi,2),102);
const q = powers(expNegative(c),limit);
const qHalf = powers(expNegative(divideInt(c,2)),limit);
const qDouble = powers(expNegative(scale(c,2)),limit);
const step = rational(1,128), end = 2560;
const decay = powers(expNegative(step),end), E1 = [zero];
for (let n = 1; n <= limit; n++) {
  const x = scale(c,n);
  let interior = zero;
  for (let i = 1; i < end; i++) {
    interior = add(interior, divide(decay[i], add(x,rational(i,128))));
  }
  const tail = divide(decay[end],add(x,rational(20)));
  const upper = add(multiply(step, add(interior,divide(one,x))),tail);
  const lower = multiply(step, add(interior,tail));
  E1.push(multiply(q[n],[lower[0],upper[1]]));
}
// The omitted Fricke sums are bounded by 2 sum_{n>limit} n (971/1000)^n.
// The central derivatives have a smaller tail since E1(x) <= exp(-x)/x.
if (expNegative(divideInt(c,2))[1] >= rational(971,1000)[0]) throw Error("Decay bound");
const Q = 971n, R = 1000n, L = BigInt(limit);
if (200n*Q**(L+1n)*((L+1n)*(R-Q)+Q) >= R**L*(R-Q)**2n) throw Error("Tail bound");
const error = unit/100n;
// Use integers throughout, including the final conversion to enclosing hundredths.
function hundredths([lo,hi]) {
  return [Number(floorRatio(100n*(lo-error),unit)), Number(ceilRatio(100n*(hi+error),unit))];
}
for (let j = 0; j < labels.length; j++) {
  let small = zero, large = zero, derivative = zero;
  for (let n = 1; n <= limit; n++) {
    const a = coefficients[j][n];
    small = add(small,multiply(a,qHalf[n]));
    large = add(large,multiply(a,qDouble[n]));
    derivative = add(derivative,divideInt(scale(multiply(a,E1[n]),2),n));
  }
  const row = [small,large,derivative].map(hundredths);
  if (row[2][0] <= 0 || !(row[0][0] > 0 && row[1][1] < 0 ||
      row[0][1] < 0 && row[1][0] > 0)) throw Error("Rank certificate failed");
  console.log(JSON.stringify({label: labels[j], endpointsInHundredths: row}));
}