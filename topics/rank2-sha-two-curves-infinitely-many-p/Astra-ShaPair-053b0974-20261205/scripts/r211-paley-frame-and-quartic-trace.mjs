// The finite linear-algebra checks of R211. Run with Node.js.
const r = 73;
const size = r + 1;
const chi = Array(r).fill(-1);
chi[0] = 0;
for (let a = 1; a < r; ++a) chi[a * a % r] = 1;
const C = Array.from({length: size}, (_, x) =>
  Array.from({length: size}, (_, a) =>
    x === a ? 0 : (x === r || a === r ? 1 : chi[(x - a + r) % r])));
function check(condition, message) {
  if (!condition) throw new Error(message);
}
for (let a = 0; a < size; ++a) for (let b = 0; b < size; ++b) {
  let sum = 0;
  for (let x = 0; x < size; ++x) sum += C[x][a] * C[x][b];
  check(sum === (a === b ? r : 0), "conference");
}
const full = Array.from({length:size}, () => Array(size).fill(0));
for (let a = 0; a < size; ++a) for (let b = 0; b < a; ++b) {
  const v = C.map(row => row[a] * row[b]);
  for (let i = 0; i < size; ++i) for (let j = 0; j < size; ++j)
    full[i][j] += v[i] * v[j];
}
for (let i = 0; i < size; ++i) for (let j = 0; j < size; ++j)
  check(2 * full[i][j] === (r - 1) * ((i === j ? size : 0) - 1), "frame");
const mul = ([a,b,c,d],[e,f,g,h]) => [a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const tr = m => m[0] + m[3];
const conj = ([a,b,c,d], k) => {
  const x = k >= 2 ? [d,c/2,2*b,a] : [a,b,c,d];
  return k % 2 ? [x[0],-x[1],-x[2],x[3]] : x;
};
let checks = 0;
for (let a = -2; a <= 2; ++a) for (let b = -2; b <= 2; ++b)
for (let c = -2; c <= 2; ++c) for (let d = -2; d <= 2; ++d) {
  const m = [a,b,c,d], n = [a+c,b+1,a-d,b-d];
  const s = [0,1,2,3].map(k=>tr(mul(m,conj(n,k)))).reduce((x,y)=>x+y);
  check(s === 2 * tr(m) * tr(n), "quartic-type trace product");
  ++checks;
}
console.log(JSON.stringify({r, dimension:r, frameEigenvalue:(r*r-1)/2,
  lowerBoundAfterTwoDeletedStars:(r*r-1)/2-2*r, matrixChecks:checks}));
