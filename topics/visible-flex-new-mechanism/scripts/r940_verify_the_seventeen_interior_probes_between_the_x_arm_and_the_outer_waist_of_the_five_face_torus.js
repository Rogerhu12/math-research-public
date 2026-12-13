"use strict";
// Run with Node without arguments. Margins and the d derivative bound are in the proof.
const s=1.001, m=.527997933748, c=2.67736614644;
const h=.427152087436, v=.90417979086;
const P=[2.982472110813,2.234590223120,.118];
const Q=[4.244338577417,0,2.173519943570];
const data=[[0.416,2.68],
  [0.703,2.861],
  [0.967,3.054],
  [1.211,3.257],
  [1.433,3.463],
  [1.43,-0.005],
  [1.399,-0.1824],
  [1.368,-0.3083],
  [1.337,-0.4092],
  [1.306,-0.5],
  [1.275,-0.5908],
  [1.244,-0.6917],
  [1.213,-0.8176],
  [1.182,-1],
  [1.205,-1,0.625],
  [1.225,-1,0.418],
  [1.247,-1,0.209]];
function point(d,[r,u,y0]) {
  const l=r-.12, a=Math.max(0,-u);
  const x=u>0?u:2.0142+(2.12-r)*v/h;
  const y=y0===undefined?c+d*l*l-m*x:y0;
  const g=Math.sqrt(1+m*m+4*d*d*l*l);
  const X=(1-a)*m/g+a*h,Y=(1-a)/g,Z=-(1-a)*2*d*l/g+a*v;
  const f=s/Math.sqrt(X*X+Y*Y+Z*Z);
  return [x+f*X,y+f*Y,r+f*Z];
}
function arc(l) {
  const t=l*l/4;
  return l*(1+t/6+3*t*t/40+5*t*t*t/112+t*t*t*t/(1-t));
}
const N=32768;
let maxLink=0,maxLength=0,maxArc=0;
for(let i=0;i<N;i++) {
  const d=.212+.029*(i+.5)/N;
  const pts=[P,...data.map(row=>point(d,row)),Q];
  let length=0,upper=0;
  for(let j=1;j<pts.length;j++) {
    const x=pts[j][0]-pts[j-1][0],y=pts[j][1]-pts[j-1][1],z=pts[j][2]-pts[j-1][2];
    const l=Math.sqrt(x*x+y*y+z*z);
    maxLink=Math.max(maxLink,l);
    length+=l;
    upper+=arc(l);
  }
  maxLength=Math.max(maxLength,length);
  maxArc=Math.max(maxArc,upper);
}
const w=.029/(2*N);
const link=maxLink+12*w+1e-6,length=maxLength+168*w+5e-6,rolled=maxArc+170*w+6e-6;
if(!(link<.260&&length<4.074&&rolled<4.084))throw new Error("probe bound");
console.log(JSON.stringify({N,probes:data.length,maxLink,maxLength,maxArc,link,length,rolled}));
