'use strict';
// Exact specifications from the two-cell arm. All lengths in the initial world units.
const P=.28,B=2.10,E=.10,F=1,L=2.21,k=.02,b=1.07,H=1.10,n=128;
function trig(x,m) {
  if (!(x>=0 && x<2.1)) throw Error('angle');
  let a=m?x:1, y=a;
  for (let j=2+m;j<=24+m;j+=2) {
    a *= -x*x/(j*(j-1));
    y += a;
  }
  return y;
}
const sin=x=>trig(x,1),cos=x=>trig(x,0);
let x=P,z=0,t=0;
const v=[[0,0],[x,z]];
for (let j=0;j<2;j++) for(const [r,a] of [[B,F],[1/k,k*L]]) {
  for(let i=1;i<=n;i++) {
    const w=t+i*a/n;
    v.push([x+r*(sin(w)-sin(t)),z+r*(cos(t)-cos(w))]);
  }
  t+=a;
  [x,z]=v[v.length-1];
}
x+=E*cos(t);
z+=E*sin(t);
v.push([x,z]);
let dia2=0;
for(const [x,z] of v) for(const [y,w] of v) dia2=Math.max(dia2,(x+y)**2+(z-w)**2);
const gain=a=>(1/k-B)*(sin(a+k*L)-sin(a)+sin(a+F)-sin(a+F+k*L));
const left=gain(0),right=gain(t/2),end=2*(x+left+right+b*sin(t));
if (!(dia2<7.48**2 && x>2.153 && left>1.0123 && right>2.0298 &&
  end>12.250 && (7.48+.00004)**2+4*H*H<(9.94-2*b)**2)) throw Error('size '+[dia2,x,left,right,end]);
console.log(JSON.stringify({n,vertices:v.length,upper1e7:Math.ceil(dia2*1e7),
  lower1e7:[x,left,right,end].map(v=>Math.floor(1e7*v))}));
