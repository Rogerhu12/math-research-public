// Run next to r136-isogeny-pencil.mjs, or supply that file as the first argument.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';

const path = process.argv[2] ?? fileURLToPath(new URL('./r136-isogeny-pencil.mjs', import.meta.url));
const source = fs.readFileSync(path, 'utf8');
const stop = source.indexOf('function sylvester');
assert(stop > 0);
const [exactA, exactB] = Function(source.slice(0, stop) + '\nreturn [A, isogenyCoefficients()];')();
const sum = a => a.reduce((u,v) => u+v, 0n);
const derivativeAtOne = a => sum(a.map((v,j) => BigInt(j)*v));
const a = exactA.map(([x]) => x);
const b = exactB.map(([x]) => x);
const c = exactB.map(([,x]) => x);
assert.equal(sum(a), 4n*sum(b));
assert.equal(sum(c), 0n);
assert.equal(derivativeAtOne(a) - 4n*derivativeAtOne(b), 76n*sum(b));
assert.equal(-4n*derivativeAtOne(c), -44n*sum(b));

const p = 1009, i = 469;
const mod = x => (x % p + p) % p;
assert.equal(mod(i*i), p-1);
function power(a, n) {
  let result = 1;
  while (n) {
    if (n % 2) result = mod(result*a);
    a = mod(a*a);
    n = Math.floor(n/2);
  }
  return result;
}
function trim(a) {
  while (a.length && a.at(-1) === 0) a.pop();
  return a;
}
function add(a, b, scale=1) {
  return trim(Array.from({length: Math.max(a.length,b.length)},
    (_,j) => mod((a[j] ?? 0) + scale*(b[j] ?? 0))));
}
function multiply(a,b) {
  const product = Array(a.length+b.length-1).fill(0);
  for (let j=0; j<a.length; ++j) {
    for (let k=0; k<b.length; ++k) product[j+k] = mod(product[j+k]+a[j]*b[k]);
  }
  return trim(product);
}
function derivative(a) { return trim(a.slice(1).map((x,j) => mod((j+1)*x))); }
function evaluate(a,t) { return a.reduceRight((value,x) => mod(value*t+x), 0); }
function remainder(a,b) {
  const r = trim([...a]), inverse = power(b.at(-1), p-2);
  assert(b.length);
  while (r.length >= b.length) {
    const shift = r.length-b.length, scale = mod(r.at(-1)*inverse);
    for (let j=0; j<b.length; ++j) r[shift+j] = mod(r[shift+j]-scale*b[j]);
    trim(r);
  }
  return r;
}
function monic(a) { const c = power(a.at(-1),p-2); return a.map(x => mod(x*c)); }
function gcd(a,b) {
  while (b.length) [a,b] = [b,remainder(a,b)];
  return monic(a);
}
function resultant(a,b) {
  let scalar = 1;
  while (true) {
    const n = a.length-1, m = b.length-1;
    if (m < 0) return 0;
    if (m === 0) return mod(scalar*power(b[0],n));
    if ((n*m)%2) scalar = mod(-scalar);
    if (n < m) { [a,b] = [b,a]; continue; }
    const r = remainder(a,b);
    if (!r.length) return 0;
    scalar = mod(scalar*power(b.at(-1),n-r.length+1));
    [a,b] = [b,r];
  }
}
function interpolate(values) {
  let polynomial = [], basis = [1];
  for (let k=0; k<values.length; ++k) {
    const coefficient = mod((values[k]-evaluate(polynomial,k))*power(evaluate(basis,k),p-2));
    polynomial = add(polynomial,basis,coefficient);
    basis = multiply(basis,[mod(-k),1]);
  }
  return polynomial;
}
const reduce = x => mod(Number(x % BigInt(p)));
const A = a.map(reduce);
const B = b.map((x,j) => mod(reduce(x)+i*reduce(c[j])));
const C = b.map((x,j) => mod(reduce(x)-i*reduce(c[j])));
function branches(h, expected) {
  assert.equal(A.length,35); assert.equal(h.length,35);
  assert.deepEqual(gcd(A,h),[1]); assert.deepEqual(gcd(h,derivative(h)),[1]);
  const W = monic(add(multiply(derivative(A),h),multiply(A,derivative(h)),-1));
  assert.equal(W.length,67);
  const D = interpolate(Array.from({length:67},(_,t) => resultant(W,add(A,h,-t))));
  assert.equal(D.length,67);
  const Xvalues = [0,1].map(x => mod(evaluate(A,x)*power(evaluate(h,x),p-2)));
  Xvalues.push(mod(A.at(-1)*power(h.at(-1),p-2)));
  const data = [A.at(-1),h.at(-1),evaluate(D,0),evaluate(D,4),D.at(-1),...Xvalues];
  assert.deepEqual(data,expected);
  console.log(data.join(' '));
  return Xvalues.reduce((F,t) => multiply(F,[mod(-t),1]),D);
}
const fullB = branches(B,[977,856,684,461,687,0,4,264]);
const fullC = branches(C,[977,131,700,454,731,0,4,485]);
assert.deepEqual(gcd(fullB,fullC),[0,p-4,1]);
console.log('The two augmented branch divisors have monic gcd T(T-4).');
