"use strict";
// Node, no arguments. All coordinates in units of the required rolling scale.
const C = 2.012, H = 2.12, A = 2.0142, n = 4096;
const pad = 1e-8, min = Object.create(null);
const norm = (x,y) => Math.sqrt(x*x + y*y);
function check(tag,x) {
  if (!(x > pad)) throw new Error(tag + " " + x);
  min[tag] = Math.min(x, min[tag] === undefined ? Infinity : min[tag]);
}
function cs(z) {
  let c = 1, s = 1;
  for (let j=12;j>0;--j) {
    c = 1 - z*z*c/((2*j)*(2*j-1));
    s = 1 - z*z*s/((2*j)*(2*j+1));
  }
  return [c,z*s];
}
function bracket(a,h,L) {
  function f(v) {
    const [c,s] = cs(v);
    return h + C*v + norm(a-A+C*(1-c),H-h-C*s) - L;
  }
  let l = 0, r = 1.4;
  for (let i=0;i<40;++i) {
    let m = (l+r)/2;
    if (f(m) > 0) r=m; else l=m;
  }
  l -= 1e-7; r += 1e-7;
  check("angle",l);
  check("angle",1.4-r);
  check("root",-f(l));
  check("root",f(r));
  return [l,r];
}
function arm(a,b,h,g,L) {
  const lo = bracket(b,g,L)[0], hi = bracket(a,h,L)[1];
  const [c,s] = cs(lo), [d,f] = cs(hi);
  let x = a + C*(1-c) - pad, X = b + C*(1-d) + pad;
  let z = h + C*s - pad, Z = g + C*f + pad;
  check("height",H-Z-.01);
  return {a,b,h,g,x,X,z,Z,hi,k:(x-A)/(H-z)-pad};
}
for (let i=0;i<n;++i) {
  const t=i/n,T=(i+1)/n;
  const x=arm(2.04+3.004*t,2.04+3.004*T,.015+.62*t,.015+.62*T,4.04);
  const y=arm(3.976-1.948*T,3.976-1.948*t,.015+.64*t,.015+.64*T,2.90);
  const R=3.990+3.5*t, S=R+.006;
  check("x",x.x-3.46);
  check("y",y.x-2.64);
  for (let p of [x,y]) {
    check("axial disk",R-p.X-.010);
    check("corner ball",S-norm(p.X,p.Z)-.01);
  }

  // Least possible perimeter uses an auxiliary diagonal through two shoulder tips.
  let u=x.X-.006,v=y.X-.006;
  let i0=.007 + (v+.007-y.a)*u/(y.x-.006);
  let j0=.007 + (u+.007-x.a)*v/(x.x-.006);
  check("diagonal active",x.a-i0);
  check("diagonal active",y.a-j0);
  check("diagonal perimeter",5.5515-i0-j0-norm(x.b-i0,y.b-j0));
  // Greatest perimeter dominates this inscribed polygon.
  let p=Math.min(x.a,Math.sqrt(R*R-y.b*y.b),x.x+.005-.4*y.b);
  let q=Math.min(y.a,Math.sqrt(R*R-x.b*x.b),(x.x+.005-x.b)/.4);
  check("polygon perimeter",p+q+norm(x.a-p,y.a-q)-5.5515);

  if (x.Z>=y.z) {
    const k=.4*y.k;
    check("x rise versus y slope",
      x.a+.4*A+k*(H-x.g)+C*(1-norm(1,k))-x.X-.005);
  }
  if (y.Z>=x.z) {
    let b=Math.min(x.a,A+(H-y.Z)*x.k);
    check("y rise versus x slope",b+norm(x.a-b,y.a)-5.5515);
  }
  const [c,s]=cs(1.03);
  check("x normal",(x.a+C)*c-C-x.g*s);
  const [d,f]=cs(y.hi);
  check("y normal",(y.a+C)*d-C-y.g*f);
  if (x.hi>=1.03) {
    const X=x.b+C*(1-c), Z=x.g+C*s;
    const W=(x.X+.005-x.a-C*(1-c))/.4;
    check("steep x sphere",S-norm(norm(X,Z),Math.max(0,W)));
  }
}
console.log(JSON.stringify({n,min}));