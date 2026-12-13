"use strict";
// Every operation affecting the inequalities is integer arithmetic.
// Angles and lengths represented in units 10^-20.
const t=10n**20n, A=367n*t/100n, r=1006n*t/1000n, u=1018n*t/1000n, B=r+u;
const half=157079632679489661923n;
function trig(x) {
  if (x<0n||x>16n*t/10n) throw Error("Taylor domain");
  let w=t,z=x,c=w,s=z;
  for(let j=2n;j<=30n;j+=2n) {
    w=-w*x*x/((j-1n)*j*t*t);
    z=-z*x*x/(j*(j+1n)*t*t);
    c+=w;s+=z;
  }
  return [s,c];
}
let sites=[];
for(let i=0n;i<=804n;i++){
  const [s,c]=trig(i*t/512n);
  let x=A*s/t, y=A*c/t, z=x*t/u;
  if(z>half)z=half;
  let [sn,cs]=trig(z);
  sites.push([B*sn/t,y,B*(t-cs)/t+x-u*z/t]);
}
function sq(x){return x*x}
let peak=0n,at=[];
for(let i=0;i<sites.length;i++) for(let j=0;j<=i;j++) {
  let [x,y,z]=sites[i],[a,b,c]=sites[j];
  let d=sq(x+a)+sq(y+b)+sq(z-c);
  if(d>peak){peak=d;at=[i,j]}
}
if(peak>=sq(7885n*t/1000n))throw Error("grid bound");
if(7885n*10000n+1n+144000n+2012n*10000n>=9920n*10000n)throw Error("cover");
console.log(JSON.stringify({samples:sites.length,at,peakSquaredTimes1e40:String(peak),gridBelow:7.885,diameterBelow:9.920}));
