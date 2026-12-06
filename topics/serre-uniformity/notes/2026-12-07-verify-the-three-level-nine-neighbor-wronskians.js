"use strict";
// node verify-fixed-nine-wronskians.js
// All field operations and determinants in the proof use BigInt arithmetic.
function assert(value, message) {
  if (!value) throw new Error(message);
}

function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a, b] = [b, a % b];
  return a;
}

// An element is (c0+c1*x+c2*x^2)/den in the monic cubic x=a*v.
function normalize(z) {
  assert(z[3] !== 0n, "division by zero");
  let h = z.reduce(gcd, 0n);
  if (z[3] < 0n) h = -h;
  return z.map(x => x / h);
}
const scalar = n => [BigInt(n), 0n, 0n, 1n];
function scale(n, z) {
  n = BigInt(n);
  return normalize([n*z[0], n*z[1], n*z[2], z[3]]);
}
function add(x, y) {
  return normalize([x[0]*y[3]+y[0]*x[3], x[1]*y[3]+y[1]*x[3],
    x[2]*y[3]+y[2]*x[3], x[3]*y[3]]);
}
const sub = (x, y) => add(x, scale(-1, y));
const Rco = [19,-72,84,-10,-36,12,7];
const Gco = [1,-3,0,1];
const Pco = [[4,-6,3,1], [4,3,3,1], [2,-3,-3,5]];
const horner = (co, u) => co.reduceRight((v, c) => v*u+BigInt(c), 0n);

function evaluateAt(ui, verifyPhi = false) {
  const u = BigInt(ui), a = 2n*u-1n, b = 3n*u*u;
  const c = 2n*u**3n-3n*u+2n, d = -(u**3n)+2n*u-2n;
  const cMonic = a*c, dMonic = a*a*d;
  function raw(x, y) {
    const t = [x[0]*y[0], x[1]*y[0]+x[0]*y[1],
      x[2]*y[0]+x[1]*y[1]+x[0]*y[2], x[2]*y[1]+x[1]*y[2], x[2]*y[2]];
    for (let j = 4; j >= 3; j--) {
      t[j-1] -= b*t[j];
      t[j-2] -= cMonic*t[j];
      t[j-3] -= dMonic*t[j];
    }
    return t.slice(0, 3);
  }
  const mul = (x, y) => normalize([...raw(x,y), x[3]*y[3]]);
  const tr = x => normalize([3n*x[0]-b*x[1]+(b*b-2n*cMonic)*x[2],0n,0n,x[3]]);
  function reciprocal(x) {
    const f = x.slice(0, 3), g = raw(f,[0n,1n,0n]), h = raw(f,[0n,0n,1n]);
    const v = [g[1]*h[2]-g[2]*h[1], h[1]*f[2]-h[2]*f[1],
      f[1]*g[2]-f[2]*g[1]];
    const det = f[0]*v[0]+g[0]*v[1]+h[0]*v[2];
    return normalize([...v.map(y => y*x[3]), det]);
  }
  const div = (x, y) => mul(x, reciprocal(y));
  const sq = x => mul(x, x);
  const pow = (x, n) => n ? mul(x, pow(x,n-1)) : scalar(1);
  const sumOthers = x => sub(tr(x), x);
  const v = normalize([0n,1n,0n,a]);
  const atV = coeffs => coeffs.reduceRight((x,c) => add(mul(x,v),scalar(c)),scalar(0));
  if (verifyPhi) {
    const pu = Pco.reduce((acc, row) => acc*horner(row,u), 1n);
    const nu = -27n*pu**3n, du = horner(Gco,u)**9n;
    const nv = scale(-27,pow(Pco.reduce((x, row) => mul(x,atV(row)),scalar(1)),3));
    const dv = pow(atV(Gco),9);
    const phi2 = [[3,0,1],[0,3,1],[2,2,-1],[2,1,1488],[1,2,1488],
      [2,0,-162000],[0,2,-162000],[1,1,40773375],[1,0,8748000000],
      [0,1,8748000000],[0,0,-157464000000000]];
    let rem = scalar(0);
    for (const [i,j,coef] of phi2) {
      const k = BigInt(coef)*nu**BigInt(i)*du**BigInt(3-i);
      rem = add(rem,scale(k,mul(pow(nv,j),pow(dv,3-j))));
    }
    return rem.slice(0,3).every(x => x === 0n);
  }
  const Hu = atV([2n-3n*u*u,6n*u*u-3n,6n*u,2n]);
  const Hv = atV([c,2n*b,3n*a]);
  const Huu = atV([-6n*u,12n*u,6n]);
  const Huv = atV([6n*u*u-3n,12n*u,6n]);
  const Hvv = atV([2n*b,6n*a]);
  const ell = div(scale(-1,Hu),Hv);
  const ellPrime = div(scale(-1,add(Huu,add(scale(2,mul(Huv,ell)),mul(Hvv,sq(ell))))),Hv);
  const R = atV(Rco), Rp = atV([-72,168,-30,-144,60,42]);
  const h = div(scale(-1,sq(ell)),R);
  const L = sub(div(ellPrime,ell),div(mul(Rp,ell),scale(2,R)));
  const prodH = div(sub(sq(sumOthers(h)),sumOthers(sq(h))),scalar(2));
  const G = add(sumOthers(ell),sub(scale(2,sumOthers(mul(v,L))),mul(sumOthers(v),sumOthers(L))));
  const pair = sub(sq(sumOthers(mul(h,ell))),mul(prodH,sq(G)));
  const t = tr(pair), t2 = tr(sq(pair)), t3 = tr(mul(sq(pair),pair));
  const D = horner(Gco,u)*(u+1n)*horner(Rco,u);
  const q1 = scale(D**3n,t);
  const q2 = scale(D**6n,div(sub(sq(t),t2),scalar(2)));
  const q3 = scale(D**9n,div(add(sub(mul(t,sq(t)),scale(3,mul(t,t2))),scale(2,t3)),scalar(6)));
  return [q1,q2,q3].map(z => {
    assert(z[1] === 0n && z[2] === 0n, "nonrational trace");
    return [z[0],z[3]];
  });
}

// For equally spaced integer nodes u=2,3,..., Newton's divided differences
// have denominators j!. Use n! as a common denominator through interpolation.
function interpolate(rows, k) {
  const n = 18*k, total = Array.from({length:n}, (_,i)=>BigInt(i+1)).reduce((x,y)=>x*y,1n);
  const dyadic = 4n**BigInt(k);
  const values = rows.map(row => {
    const [x,y] = row[k-1];
    assert((x*dyadic)%y === 0n, "unexpected evaluation denominator");
    return x*dyadic/y;
  });
  let diff = values.slice(0,n+1), basis = [1n], factorial = 1n;
  const coeff = Array(n+1).fill(0n);
  for (let j=0; j<=n; j++) {
    for (let i=0; i<=j; i++) coeff[i] += total/factorial * diff[0] * basis[i];
    basis = Array.from({length:basis.length+1},
      (_,i) => (basis[i-1]||0n)-BigInt(2+j)*(basis[i]||0n));
    diff = diff.slice(1).map((x,i) => x-diff[i]);
    factorial *= BigInt(j+1);
  }
  for (let i=0;i<values.length;i++)
    assert(horner(coeff,BigInt(2+i)) === values[i]*total, "holdout identity");
  const content = coeff.reduce(gcd,0n), den = total*dyadic, h = gcd(content,den);
  return {polynomial:coeff.map(x=>x/content), numerator:content/h, denominator:den/h};
}

function resultant(a, b) {
  const m=a.length-1, n=b.length-1, N=m+n;
  const S = Array.from({length:N},()=>Array(N).fill(0n));
  for (let j=0;j<n;j++) for (let i=0;i<=m;i++) S[j][j+i]=a[m-i];
  for (let j=0;j<m;j++) for (let i=0;i<=n;i++) S[n+j][j+i]=b[n-i];
  let denominator=1n, sign=1n;
  for (let k=0;k<N-1;k++) {
    let t=k;
    while (t<N && S[t][k]===0n) t++;
    if (t===N) return 0n;
    if (t!==k) { [S[k],S[t]]=[S[t],S[k]]; sign=-sign; }
    const pivot=S[k][k];
    for (let i=k+1;i<N;i++) for (let j=k+1;j<N;j++) {
      const numerator=S[i][j]*pivot-S[i][k]*S[k][j];
      assert(numerator%denominator===0n,"inexact Bareiss step");
      S[i][j]=numerator/denominator;
    }
    denominator=pivot;
  }
  return sign*S[N-1][N-1];
}

for (let u=0;u<=320;u++) assert(evaluateAt(u,true),"Phi2 pseudoremainder at "+u);
const rows=Array.from({length:65},(_,i)=>evaluateAt(i+2));
const Q=[1,2,3].map(k=>interpolate(rows,k));
for (const q of Q) {
  console.log("degree", q.polynomial.length-1, "scale", String(q.numerator)+"/"+String(q.denominator));
  console.log(q.polynomial.map(String).join(","));
}
const [A,B,C]=Q.map(q=>q.polynomial);
const res=[resultant(A,B),resultant(A,C),resultant(B,C)];
const answer=res.reduce(gcd,0n);
assert(answer===2n**205n*3n**252n*31n*43n*211n,"resultant gcd");
console.log("gcd = 2^205 * 3^252 * 31 * 43 * 211");
