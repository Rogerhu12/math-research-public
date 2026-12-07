// Exact calculation on E_1 over F_2281 using the original R43 coefficients.
// Coefficient source: d3156efc79538ee52bac7ebd6e41f9219f26e5ff,
// Astra-ShaPair-053b0974-20261205/scripts/r135-absolute-219-calibration.mjs.
// Run with node r175-common-137-tangent-reference.mjs .
import assert from 'node:assert/strict';
const q = 2281;
const A219 = [
  0n, -960n, 1140864n, 604509056n, -12989094400n,
  296391310656n, -5959353943680n, 205120871218688n, -1119292555100160n, 3401822133907840n,
  -32773369586911488n, -537963888116713728n, 10341982616265774080n, -86642154560557068928n, 507055708652341489920n,
  -2197559748988599482880n, 6962874556284444856320n, -15767681804110757729088n, 21929764196711718780288n, 3075483578829945386112n,
  -115971319966712852712960n, 359464776755365136175552n, -679568574185786299188096n, 916475206027677993827328n, -928889107412518723043328n,
  707727865768490548144384n, -338716527657265566008832n, -86074813597859855891968n, 470771597677162053335040n, -708413904914202252875520n,
  751336158713655500908032n, -657652272555446290646016n, 521330242354943521480704n, -383552240396424419147328n, 245600549802830277221248n,
  -123979034163225702075264n, 44595589662315163052544n, -9568501941347406922560n, 261290763281727740544n, 530656838268762408448n,
  -158567847899081228288n, 19306348843863027072n, -1243368409084829952n, 54318753910339328n, 50910496206320640n,
  -19859430177304192n, 2157039614449920n, -30518135112192n, -33583724474368n, 1720093461824n,
  9075093120n, 93148032n, -19251712n, -37824n, -128n,
];
function mod(value, modulus=q) {
  return ((value % modulus) + modulus) % modulus;
}
function power(value, exponent, modulus=q) {
  let result = 1;
  let term = mod(value, modulus);
  while (exponent > 0) {
    if (exponent % 2) result = result * term % modulus;
    term = term * term % modulus;
    exponent = Math.floor(exponent / 2);
  }
  return result;
}
function inverse(value) {
  assert.notEqual(mod(value), 0);
  return power(value, q-2);
}
function add(left, right) {
  if (!left) return right;
  if (!right) return left;
  const [x, y] = left;
  const [u, v] = right;
  if (x === u && mod(y+v) === 0) return null;
  const slope = x === u
    ? mod(mod(3*x*x-1)*inverse(2*y))
    : mod((v-y)*inverse(u-x));
  const xNext = mod(slope*slope-x-u);
  return [xNext, mod(slope*(x-xNext)-y)];
}
function multiply(point, scalar) {
  let result = null;
  let next = point;
  while (scalar > 0) {
    if (scalar % 2) result = add(result, next);
    next = add(next, next);
    scalar = Math.floor(scalar/2);
  }
  return result;
}
function negate(point) {
  return [point[0], mod(-point[1])];
}
function curveOrder() {
  let count = 1;
  for (let x=0; x<q; ++x) {
    const rhs = mod(x*x*x-x);
    if (rhs === 0) ++count;
    else if (power(rhs, (q-1)/2) === 1) count += 2;
  }
  return count;
}
for (let d=2; d*d<=q; ++d) assert.notEqual(q%d,0);
const i = 1571;
const S = [31,179];
assert.equal(mod(i*i),q-1);
assert.equal(mod(S[1]**2),mod(S[0]**3-S[0]));
assert.equal(curveOrder(),2192);
assert.equal(multiply(S,137),null);
const iS = [mod(-S[0]),mod(i*S[1])];
assert.equal(add(multiply(S,11), negate(multiply(iS,4))),null);
assert.equal(137*233%(q-1),1);
const T0 = [0,0];
const roots = Array.from({length:68},(_,j)=>multiply(S,j+1)[0]);
assert.equal(new Set(roots).size,68);
const coeffs = A219.map(c=>mod(Number(c%BigInt(q))));
function originalValue(point) {
  const xShift = add(point,T0)[0];
  let quotient = 1;
  for (const x of roots) quotient = quotient*mod(1-xShift*inverse(x))%q;
  const U = power(inverse(quotient),233);
  assert.equal(power(U,137)*quotient%q,1);
  const H = multiply(point,69);
  const s = mod(-2*H[1]*inverse(H[0]*H[0]+1));
  const t = mod(-point[1]*power(s,3));
  const X = inverse(point[0]*point[0]);
  assert.equal(mod(t*t),mod(1-X));
  let A = 0;
  for (let j=coeffs.length-1; j>=0; --j) A=mod(A*X+coeffs[j]);
  return power(U,219)*t%q*A%q;
}
const prefix = [];
let sum = 0;
for (let n=1; n<137; ++n) {
  const V = multiply(S,22*n%137);
  const value = originalValue(V);
  if (n<=7) prefix.push(value);
  const symbol = power(n,68,137);
  assert.ok(symbol===1 || symbol===136);
  sum = mod(sum+(symbol===1?value:-value));
}
assert.deepEqual(prefix,[949,851,84,166,1351,251,1222]);
assert.equal(sum,2265);
console.log(JSON.stringify({q,i,S,groupOrder:curveOrder(),prefix,sum}));
