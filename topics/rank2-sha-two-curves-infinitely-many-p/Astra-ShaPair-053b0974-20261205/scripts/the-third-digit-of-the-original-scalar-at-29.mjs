// Run beside the immutable R108 Brandt certificate, or pass its path as argv[2].
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const canonical = process.argv[2] || fileURLToPath(new URL('./brandt137-certificate.mjs', import.meta.url));
const input = readFileSync(canonical);
const blob = createHash('sha1').update('blob ' + input.length + '\0').update(input).digest('hex');
assert.equal(blob, 'e3e66d78e0f00218e54be153288b3a7fe2c8f5e2');
const q = 585337, p = 29, m = p ** 3, exponent = (q-1)/m;
assert.equal(exponent, 24);
const evaluation = spawnSync(process.execPath, [canonical, String(q)], {encoding: 'utf8', maxBuffer: 2**20});
if (evaluation.error) throw evaluation.error;
if (evaluation.status !== 0) throw Error(evaluation.stderr || 'canonical Brandt evaluator failed');
const [old, angular] = evaluation.stdout.trim().split('\n').map(line => JSON.parse(line));
assert.equal(old.dimension, 142);
assert.deepEqual(angular.product, [1, 63814]);
assert.equal(angular.Q, q);

// All products have absolute value less than 2^53.
function mod(a) { return (a % q + q) % q; }
function power(a, n) {
  let b = mod(a), out = 1;
  for (; n; n = Math.floor(n / 2), b = b*b % q) if (n % 2) out = out*b % q;
  return out;
}
function divide(a, b) {
  assert.notEqual(mod(b), 0);
  return mod(a) * power(b, q-2) % q;
}
let i = 1;
while (i*i % q !== q-1) ++i;
const A = 749, B = 156, N = q+1-2*A;
assert.equal(i, 18756);
assert.equal(A*A+B*B, q);
assert.equal(mod(A+B*i), 0);
assert.equal((A-1)%4, 0);
assert.equal(B%4, 0);
assert.notEqual(N%p, 0);
const xiResidue = (A+37*B)%137;
const oldSquares = new Set(Array.from({length: 69}, (_, n) => n*n % 137));
assert.ok(xiResidue && !oldSquares.has(xiResidue));
const xi = -1, c = divide(1073-840*i, 1073+840*i);
const P = [divide(-3136,25),divide(77112,125)], T = [divide(38025,289),divide(2151240*i,4913)];
const [x,y] = P, [u,v] = T;
for (const [a,b] of [P,T]) assert.equal(mod(b*b), mod(mod(a*a)*a-137**2*a));

// Ratio of lines at T and -T. Every vertical line cancels exactly.
function millerLine(R, S) {
  if (!R || !S) return [R || S, 1];
  const [a,b] = R, [d,e] = S;
  if (a === d && mod(b+e) === 0) return [null, 1];
  const slope = a === d ? divide(3*a*a-137**2, 2*b) : divide(e-b,d-a);
  const z = mod(slope*slope-a-d), lineValue = mod(b+slope*mod(u-a));
  assert.notEqual(v, lineValue);
  return [[z,mod(slope*mod(a-z)-b)],divide(v-lineValue,-v-lineValue)];
}
let R = null, miller = 1;
for (const bit of N.toString(2)) {
  let [next,h] = millerLine(R,R);
  R = next;
  miller = (miller*miller % q)*h % q;
  if (bit === '1') {
    [next,h] = millerLine(R,P);
    R = next;
    miller = miller*h % q;
  }
}
assert.equal(R,null);
assert.equal(miller,569989);
const Z = power(c,N)*miller % q;

// Independent finite-slope formula of R113. The two ramified evaluations
// at rPlus and rMinus use the tangent slopes and the signed leading term.
const squares = new Int8Array(q).fill(-1);
squares[0] = 0;
for (let j=1; j <= (q-1)/2; ++j) squares[j*j%q] = 1;
const rPlus = divide(v-y,u-x), rMinus = divide(-v-y,u-x);
const tangent = divide(3*u*u-137**2,2*v);
const dPlus = divide(tangent-rPlus,u-x), dMinus = divide(-tangent-rMinus,u-x);
let num=1, den=1;
for (let r=0; r<q; ++r) {
  if (r === rPlus || r === rMinus) continue;
  const t = r*r % q;
  const discr = mod(t*t-(6*x%q)*t+(8*y%q)*r+4*137**2-3*x*x);
  const sign = squares[discr];
  if (!sign) continue;
  num = num*mod(r-(sign===1 ? rPlus : rMinus)) % q;
  den = den*mod(r-(sign===1 ? rMinus : rPlus)) % q;
}
const quartic = mod(-power(c,N)*power(divide(dPlus,dMinus),2))*divide(num,den) % q;
assert.equal(Z,quartic);
assert.equal(Z,416485);
const base = power(Z,exponent), target = power(angular.product[1],exponent);
assert.equal(base,562561);
assert.equal(target,350105);
assert.equal(power(base,m),1);
assert.notEqual(power(base,m/p),1);
let discreteLog=0, running=1;
while (running !== target && discreteLog < m) {
  running = running*base % q;
  ++discreteLog;
}
assert.equal(discreteLog,6097);
const cp = (m+xi*discreteLog) % m;
assert.equal(cp,18292);
assert.equal((4*cp)%m,1);
console.log(JSON.stringify({p,m,q,i,A,B,xi,N,c,brandt:angular.product,miller,Z,quartic,
  base,target,discreteLog,cp,quarter:(4*cp)%m}));
