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

const leadingCache = new Map();
function leadingW(P) {
  if (!P) return [0,one];
  const key = pointKey(P);
  if (leadingCache.has(key)) return leadingCache.get(key);
  const [x,y] = P;
  let result;
  if (equal(x,zero)) result = [-3,inverse(scale(y,8))];
  else if (equal(y,zero)) result = [2,scale(x,9)];
  else result = [0,div(power(y,2),power(x,3))];
  leadingCache.set(key,result);
  return result;
}
function leadingProduct(P) {
  let order=0, value=one;
  for (const T of orbit) {
    const [m,c] = leadingW(addPoints(P,negatePoint(T)));
    order+=m;
    value=mul(value,c);
  }
  return [order,value];
}
const [originOrder,origin] = leadingProduct(null);
check(originOrder===0 && equal(origin,power(div(elem(27),elem(16)),216)), "origin");
const divisor = [2,0,-3,4,-3,0];
const seventhRoot = elem(48);
const rootIndex = new Map();
for (let i=0; i<7; i++) rootIndex.set(power(seventhRoot,i).join(","),i);
check(rootIndex.size===7 && equal(power(seventhRoot,7),one),"seventh root");
function residueRow(P) {
  return divisor.map((m,j) => {
    const [order,c]=leadingProduct(rotate(P,j));
    check(order===m,"unexpected order");
    const i=rootIndex.get(power(c,720).join(","));
    check(i!==undefined,"seventh root reduction");
    return i;
  });
}
const base = residueRow(orbit[0]);
const rows = orbit.slice(1,6).map(T=>residueRow(T).map((v,j)=>(v-base[j]+7)%7));
const expected = [[3,0,4,0,0,0],[3,0,0,0,4,0],[2,5,5,5,2,2],
                  [4,4,2,6,3,2],[5,4,4,5,0,3]];
check(JSON.stringify(rows)===JSON.stringify(expected),"certificate matrix");
function determinant(A) {
  if (A.length===0) return 1;
  return A[0].reduce((s,x,j) => s+(j%2 ? -1 : 1)*x*
    determinant(A.slice(1).map(row=>row.filter((_,i)=>i!==j))),0);
}
const minor=(determinant(rows.map(row=>row.slice(0,5)))%7+7)%7;
check(minor!==0,"rank");
if (require.main===module) console.log(JSON.stringify({origin:origin.map(Number),divisor,rows,minor}));

function seventhLog(z) { return rootIndex.get(power(z,720).join(",")); }
function extendedRow(T) {
  const w=div(power(T[1],2),power(T[0],3));
  const X=power(T[0],3);
  let derivative=scale(mul(power(T[0],2),T[1]),6);
  let matches=0;
  for (const Q of orbit) {
    const difference=sub(X,power(Q[0],3));
    if (equal(difference,zero)) matches++;
    else derivative=mul(derivative,difference);
  }
  check(matches===1,"simple primitive root");
  return residueRow(T).concat([w, sub(one,w), sub(scale(w,8),elem(9)), derivative].map(seventhLog));
}
const indices=[1,2,3,4,5,6,7,12,13];
const extendedBase=extendedRow(orbit[0]);
const extended=indices.map(i=>extendedRow(orbit[i]).map((x,j)=>(x-extendedBase[j]+7)%7));
const extendedMinor=(determinant(extended.map(row=>row.filter((_,j)=>j!==5)))%7+7)%7;
check(extendedMinor!==0,"extended rank");
if (require.main===module) console.log(JSON.stringify({indices,extended,extendedMinor}));

module.exports={orbit,rotate,leadingProduct,addPoints,negatePoint,pointKey,times,cm,D,P9,
  elem,mul,add,scale,equal,power,inverse,div,one,zero,check,omega};
