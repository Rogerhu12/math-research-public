'use strict';
// Terminal comparison after the minimum-radius and excursion estimate.
// The middle rim and the inner wall comparisons are analytic.
const pi=3.141592653589793, r=1.23, b=1.01, R=3.25, H=1.30, c=1.05;
const T=1.95, P=1.29, L=2.2, E=1.24, Mo=P+L+E+R*T;
function trig(x,m) {
  if (!(x>=0 && x<=pi+1e-14)) throw Error('trig');
  let a=m?x:1, y=a;
  for (let j=2+m;j<=24+m;j+=2) {
    a *= -x*x/(j*(j-1));
    y += a;
  }
  return y;
}
const sin=x=>trig(x,1), cos=x=>trig(x,0);
let nodes=0, leaves=0, depth=0, gap=1e5;
function split(d0,d1,a,A,v,V,n) {
  nodes++;
  const p=r+(c*d1)**2/(2*b), z=Math.max(0,v-c*Math.min(d1,A)/b);
  const F=b*b*(z*z-2*(1-cos(z)));
  const g=Math.min(d1,2*A/3);
  const lo=F+2*(3.439+r*d0-r*A)*r*(a-sin(a))+r*r*(a*a-2*(1-cos(a)));
  const hi=2*p*b*(1-cos(A))*(1-cos(V))+(3.44+r*d1)*c*c/b*g*g*(A-g);
  if (lo>hi+1e-7) {
    leaves++;
    depth=Math.max(n,depth);
    gap=Math.min(gap,lo-hi);
    return;
  }
  if (n>32) throw Error('split '+[d0,d1,a,A,v,V]);
  const mid=(a+A)/2, mv=(v+V)/2;
  if ((A-a)*2>V-v) {
    split(d0,d1,a,mid,v,V,n+1);
    split(d0,d1,mid,A,v,V,n+1);
  } else {
    split(d0,d1,a,A,v,mv,n+1);
    split(d0,d1,a,A,mv,V,n+1);
  }
}
for (let j=0;j<8;j++) split(j/50,(j+1)/50,Math.max(.01,j/50),T,0,pi,0);
let outer=1e6, visits=0;
function clip(a) { return Math.min(T,Math.max(0,a)); }
for (let i=0;i<=128;i++) for (let j=0;j<=192;j++) {
  const h=L*i/128, sigma=Mo*j/192, phi=1.865, psi=phi-h/r;
  const g=clip((sigma-P-h)/R), D=sigma-P-h-R*g;
  const dx=R*sin(g)-r*sin(psi)+D*cos(g), dz=-R*cos(g)+r*cos(psi)+D*sin(g);
  const d=Math.max(0,Math.abs(sigma-2*b*clip((sigma-P)/R)-P-r*phi)-.13);
  const u=dx*dx+dz*dz, z=d*d+15.2-u-.16**2;
  outer=Math.min(outer,z,z*z-4*.16**2*u);
  visits++;
}
if (outer<.01) throw Error('outer');
const e=.10, V=.345, a=.108, d=.05, u=.10436, D=3.44+r*(d-a);
const rad=x=>r+b*(1-cos(x/b)), p=rad(e);
const actual2=(D+p*sin(a))**2+(rad(V*b)-p*cos(a))**2+b*b*(sin(V)-sin(e/b))**2;
const one=(rad(u)*d)**2+(u-e)**2, two=3.44**2+(V*b-u)**2;
if (!(one<.06193**2 && two<3.44866**2 && actual2>3.51065**2)) throw Error('sample '+[one,two,actual2]);
console.log(JSON.stringify({nodes,leaves,depth,gap1e9:Math.floor(1e9*gap),visits,outer1e3:Math.floor(1e3*outer)}));
