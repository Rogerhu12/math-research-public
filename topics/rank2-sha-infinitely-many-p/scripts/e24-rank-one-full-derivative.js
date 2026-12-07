// Run with Node. Coefficients [a,b] represent a+b*w, w^2+w+1=0.
"use strict";

const p = 71n;
const modulus = p;
const mod = n => ((n % modulus) + modulus) % modulus;
const elem = (a, b = 0) => [mod(BigInt(a)), mod(BigInt(b))];
const add = (z, w) => elem(z[0] + w[0], z[1] + w[1]);
const sub = (z, w) => elem(z[0] - w[0], z[1] - w[1]);
const mul = (z, w) => elem(z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0] - z[1]*w[1]);
const scale = (z, n) => elem(z[0]*BigInt(n), z[1]*BigInt(n));
const equal = (z, w) => z[0] === w[0] && z[1] === w[1];
const zero = elem(0);
const one = elem(1);
const omega = elem(0, 1);
const omegaPower = [one, omega, mul(omega, omega)];
const D = [elem(-1), zero];
const R = [zero, one];

function check(condition, message) {
  if (!condition) throw new Error(message);
}

function inverseScalar(x) {
  let a = modulus, b = mod(x), s = 0n, t = 1n;
  while (b !== 0n) {
    const q = a / b;
    [a, b] = [b, a - q*b];
    [s, t] = [t, s - q*t];
  }
  check(a === 1n, "inversion of a nonunit");
  return mod(s);
}

function inverse(z) {
  const norm = z[0]*z[0] - z[0]*z[1] + z[1]*z[1];
  return scale(elem(z[0]-z[1], -z[1]), inverseScalar(norm));
}

const div = (z, w) => mul(z, inverse(w));

function power(z, n) {
  let result = one;
  while (n > 0) {
    if (n % 2 === 1) result = mul(result, z);
    z = mul(z, z);
    n = Math.floor(n/2);
  }
  return result;
}

const negatePoint = P => P && [P[0], scale(P[1], -1)];

function addPoints(P, Q) {
  if (!P || !Q) return P || Q;
  let slope;
  if (equal(P[0], Q[0])) {
    if (equal(add(P[1], Q[1]), zero)) return null;
    slope = div(scale(power(P[0], 2), 3), scale(P[1], 2));
  } else {
    slope = div(sub(Q[1], P[1]), sub(Q[0], P[0]));
  }
  const x = sub(sub(power(slope, 2), P[0]), Q[0]);
  return [x, sub(mul(slope, sub(P[0], x)), P[1])];
}

function times(P, n) {
  if (n < 0) return times(negatePoint(P), -n);
  let result = null;
  while (n > 0) {
    if (n % 2 === 1) result = addPoints(result, P);
    n = Math.floor(n/2);
    if (n > 0) P = addPoints(P, P);
  }
  return result;
}

const cm = (P, a, b) => addPoints(times(P, a), times([mul(omega, P[0]), P[1]], b));
const samePoint = (P, Q) => (!P || !Q) ? P === Q : equal(P[0], Q[0]) && equal(P[1], Q[1]);


// Reduction of the eight- and nine-division points used in R1257.
const P8 = [elem(272270),elem(61918,123836)];
const P9 = [elem(86756),elem(331103,304295)];
check(samePoint(times(P8,4),D) && samePoint(cm(P9,-3,-6),R), "old marks");

const dyadic = [[1,0],[3,0],[1,2],[3,2]];
const sign = [1,1,1,-1];
const cubic = [[0,0,1],[0,0,0],[2,1,2]];
const orbit = [];
for (let i=0; i<4; i++) for (let a=0; a<3; a++) for (let b=0; b<3; b++) {
  const X = addPoints(cm(P8,...dyadic[i]),cm(P9,1+a-2*b,2*a-b));
  const baseWeight = scale(omegaPower[cubic[a][b]],-sign[i]);
  for (let s=0; s<2; s++) for (let t=0; t<2; t++) for (let j=0; j<3; j++) {
    const T = addPoints(addPoints(X,times(R,j)),cm(D,s,t));
    // Inverse weight. Remove the common sextic scale to work on E_1.
    const w = scale(mul(baseWeight,omegaPower[j]),t===0 ? 1 : -1);
    orbit.push([mul(power(w,4),T[0]),mul(power(w,3),T[1])]);
  }
}
const pointKey = P => P ? P.flat().join(",") : "O";
check(new Set(orbit.map(pointKey)).size===432, "orbit size");
const zeta = scale(power(omega,2),-1);
const rotate = (P,j) => [mul(power(zeta,(6-2*j%6)%6),P[0]),mul(power(zeta,(6-3*j%6)%6),P[1])];
const primitiveSet = new Set();
for (const T of orbit) for (let j=0; j<6; j++) primitiveSet.add(pointKey(rotate(T,j)));
check(primitiveSet.size===2592, "disjoint rotated orbits");


const signedWeights = [2, 1, -1, -2, -1, 1];
let unrotatedSum = zero;
let directDerivative = zero;
for (const T of orbit) {
  const [x,y] = T;
  const denominator = mul(x,sub(elem(2),power(x,3)));
  check(!equal(denominator,zero), "rank-one fibre hits a primitive mark");
  unrotatedSum = add(unrotatedSum,div(y,denominator));
  for (let j=0; j<6; j++) {
    const [xj,yj] = rotate(T,j);
    const dj = mul(xj,sub(elem(2),power(xj,3)));
    const summand = scale(div(yj,dj),12*signedWeights[j]);
    directDerivative = add(directDerivative,summand);
  }
}
check(equal(unrotatedSum,elem(5,10)), "432-mark sum");
check(equal(directDerivative,scale(unrotatedSum,72)), "full signed 2592-mark derivative");
check(!equal(directDerivative,zero), "vanishing first derivative");
console.log("E24 rank-one first slot: 432-point sum = 5+10w mod 71; all 2592 signed terms checked.");
