'use strict';
// Controls on all initial station/clock pairs for the rounded elliptical profile.
const B=2.16,b=1.13,P=.45,E=.20,k=.10,L=3.55,F=1.50,T=F+k*L,S=P+L+B*F+E;
const n=1024;
function trig(x,m) {
  if (!(x>=-1e-10 && x<2)) throw Error('angle');
  let a=m?x:1, y=a;
  for (let j=2+m;j<=24+m;j+=2) {
    a *= -x*x/(j*(j-1));
    y += a;
  }
  return y;
}
const sin=x=>trig(x,1), cos=x=>trig(x,0);
// The straight terminal pieces have offset arclength independent of the offset.
function at(x,q,z) {
  let X=0,Z=0,t=0;
  for (const [l,c] of [[P,0],[L*q,k],[B*F,1/B],[L*(1-q),k],[E,0]]) {
    const d=Math.min(l,Math.max(0,x/(1+z*c))), v=t+c*d;
    X+=c?(sin(v)-sin(t))/c:d*cos(t);
    Z+=c?(cos(t)-cos(v))/c:d*sin(t);
    t=v;
    x-=d*(1+z*c);
  }
  return [X+z*sin(t),Z-z*cos(t),t];
}
let low=10,high=0,orient=10,count=0;
for(let i=0;i<=n;i++) {
  const s=S*i/n, initial=at(s,0,0)[2];
  for(let j=0;j<=n;j++) {
    const a=at(s-b*initial,j/n,-b), o=at(s+b*initial,j/n,b);
    const x=o[0]-a[0], z=o[1]-a[1], d2=x*x+z*z;
    low=Math.min(low,d2);
    high=Math.max(high,d2);
    for (const t of [a[2],o[2]]) {
      const y=x*sin(t)-z*cos(t);
      orient=Math.min(orient,y,y*y-.35**2*d2);
    }
    count++;
  }
}
if (!(low>2.259**2 && high<3.418**2 && orient>.001)) throw Error('frame');
console.log(JSON.stringify({count,low1e5:Math.floor(low*1e5),high1e5:Math.ceil(high*1e5),orientation1e5:Math.floor(orient*1e5)}));
