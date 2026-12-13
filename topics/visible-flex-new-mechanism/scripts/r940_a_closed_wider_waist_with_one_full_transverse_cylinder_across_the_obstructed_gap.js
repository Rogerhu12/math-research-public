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
  return {a,b,h,g,x,X,z,Z,hi,L,k:(x-A)/(H-z)-pad};
}
for (let i=0;i<n;++i) {
  const t=i/n,T=(i+1)/n;
  const x=arm(2.04+3.004*t,2.04+3.004*T,.015+.62*t,.015+.62*T,4.04);
  const y=arm(3.83-1.802*T,3.83-1.802*t,.015+0.705*t,.015+0.705*T,2.807);
  const R=3.990+3.5*t, S=R+.006;
  check("x",x.x-3.46);
  check("y",y.x-2.56);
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
  check("diagonal perimeter",5.548-i0-j0-norm(x.b-i0,y.b-j0));
  // Greatest perimeter dominates this inscribed polygon.
  let p=Math.min(x.a,Math.sqrt(R*R-y.b*y.b),x.x+.005-0.414*y.b);
  let q=Math.min(y.a,Math.sqrt(R*R-x.b*x.b),(x.x+.005-x.b)/0.414);
  check("polygon perimeter",p+q+norm(x.a-p,y.a-q)-5.548);

  if (x.Z>=y.z) {
    const k=0.414*y.k;
    check("x rise versus y slope",
      x.a+0.414*A+k*(H-x.g)+C*(1-norm(1,k))-x.X-.005);
  }
  if (y.Z>=x.z) {
    let b=Math.min(x.a,A+(H-y.Z)*x.k);
    check("y rise versus x slope",b+norm(x.a-b,y.a)-5.548);
  }
  const [c,s]=cs(1.03);
  check("x normal",(x.a+C)*c-C-x.g*s);
  const [d,f]=cs(y.hi);
  check("y normal",(y.a+C)*d-C-y.g*f);
  if (x.hi>=1.03) {
    const X=x.b+C*(1-c), Z=x.g+C*s;
    const W=(x.X+.005-x.a-C*(1-c))/0.414;
    check("steep x sphere",S-norm(norm(X,Z),Math.max(0,W)));
  }
  const l=(y.x-.006)/(x.X-.006)-pad, m=(y.X-.006)/(x.x-.006)+pad;
  const b=Math.max(.007*(1+l)+y.x-.006,
           l*x.a+y.a-(x.b+y.b-5.548)*(1+m+norm(1,m))*.5)-pad;
  for (let j=0;j<2;j++) {
    let arm=j?y:x;
    const p=arm.L+1.001*1.5707963267948966;
    const rad=arm.X-A,vert=H-arm.Z;
    const sinMax=rad/norm(rad,vert)+pad,cosMin=vert/norm(rad,vert)-pad;
    function angle(r,z) {
      let a=0,b=1.58;
      for(let k=0;k<30;k++){
        const v=(a+b)/2,[c,s]=cs(v);
        if(s*z>c*r)b=v;else a=v;
      }
      a-=1e-6;b+=1e-6;
      const [u,v]=cs(a),[w,y]=cs(b);
      check("angle signs",u*r-v*z);check("angle signs",y*z-w*r);
      return [a,b];
    }
    const q0=arm.L+1.001*angle(arm.x-A,H-arm.z)[0]-pad;
    const q1=arm.L+1.001*angle(rad,vert)[1]+pad;
    let minimum=Infinity;
    function test(k,U,V,W) {
      // W is an upper bound for the half width over [U,V].
      // Omit the auxiliary outward-rise estimate past the flat side.
      let r=Math.min(arm.X,A+Math.max(0,q1-U)*sinMax+pad);
      if(j&&U<1.5) {
        const d=Math.min(1.4,Math.max(0,(V-arm.h)/(C-1.001)));
        r=Math.min(r,arm.b+C*(1-cs(d)[0])+pad);
      }
      const z=Math.max(arm.Z,H-Math.max(0,q0-V)*cosMin+pad);
      let D=j?(b-r)/m:b-m*r;
      const gap=Math.min(D-W, (j?x.a:y.a)-W,
                      R-norm(r,W),S-norm(norm(r,z),W),
                      j?x.x+.005-W-0.414*r:Math.max(0,x.x-r)+.005-0.414*W);
      minimum=Math.min(gap,minimum);
    }
    const step=1/1024;
    for(let i=0;i<Math.ceil(p/step);i++) {
      let U=i*step,V=Math.min(p,(i+1)*step),d=p-V;
      let W=j?Math.max(wing(U),Math.min(1.127,1.185-1.965*d)):
              Math.max(.010,Math.min(1.555,1.755-.46*d,3.79-2.39*d));
      test("clearance",U-pad,V+pad,W+pad);
    }
    check(j?"y clearance":"x clearance",minimum);
  }
}
function wing(u) {
  const t=[0,.80,1,1.2,1.4,1.48],w=[1.085,1.085,.945,.65,.23,.026];
  for(let k=1;k<t.length;k++)
    if(u<=t[k])return w[k-1]+(w[k]-w[k-1])*(u-t[k-1])/(t[k]-t[k-1]);
  return .026;
}
console.log(JSON.stringify({n,min}));