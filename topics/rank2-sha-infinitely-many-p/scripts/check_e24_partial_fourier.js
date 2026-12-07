"use strict";

// Work in Z[zeta_36] with zeta_36^12-zeta_36^6+1=0.
function basis(e) {
  const v = Array(36).fill(0);
  v[(e%36+36)%36] = 1;
  for (let i = 35; i >= 12; --i) {
    v[i-6] += v[i];
    v[i-12] -= v[i];
  }
  return v.slice(0,12);
}
function check(terms, factor, exponent, message) {
  const acc = Array(12).fill(0);
  for (const e of terms) basis(e).forEach((c,i) => acc[i] += c);
  const rhs = basis(exponent);
  if (acc.some((c,i) => c !== factor*rhs[i])) throw new Error(message);
}

const cubic = [[0,0,1],[0,0,0],[2,1,2]];
const marks = [];
for (let m=0; m<2; m++) for (let n=0; n<2; n++) {
  for (let a=0; a<3; a++) for (let b=0; b<3; b++) {
    const e2=18*(1+m*n), e3=12*cubic[a][b];
    marks.push({m,n,a,b,e2,e3,e:e2+e3,
      r:17+18*(m-2*n)-24*a, s:34+18*(2*m-n)-24*b});
  }
}
for (const y of marks) {
  const phases2=[], phases3=[], phases6=[];
  for (const h of marks) {
    // d*(h-Y_sub) in the integral period basis.
    if (h.a===0 && h.b===0) {
      const u=h.m-2*h.n-(y.m-2*y.n), v=2*h.m-h.n-(2*y.m-y.n);
      phases2.push(h.e2+y.e3+3*(v*y.r-u*y.s));
    }
    if (h.m===0 && h.n===0) {
      const u=-2*(h.a-y.a), v=-2*(h.b-y.b);
      phases3.push(y.e2+h.e3+2*(v*y.r-u*y.s));
    }
    // d=6, Q=-Y, directly reframe at the lift 6Y.
    const u=3*(h.m-2*h.n-y.m+2*y.n)-4*(h.a-y.a);
    const v=3*(2*h.m-h.n-2*y.m+y.n)-4*(h.b-y.b);
    phases6.push(h.e+v*y.r-u*y.s);
  }
  check(phases2,2,y.e,"dyadic Fourier phase");
  check(phases3,3,y.e,"ternary Fourier phase");
  check(phases6,6,y.e,"full Fourier phase");
}
console.log("108 marked Fourier identities in Z[zeta_36]");
