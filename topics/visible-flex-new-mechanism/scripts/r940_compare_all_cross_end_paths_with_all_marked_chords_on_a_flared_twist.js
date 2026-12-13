"use strict";
// node scripts/r940_compare_all_cross_end_paths_with_all_marked_chords_on_a_flared_twist.js
// Arithmetic down to integer truncation. See the accompanying proof for
// grid rounding, angular interpolation, and the two independent lower bounds.
const S=1000000000n;
function root(X) {
  if (X<0n) throw Error("negative input");
  if (X===0n) return 0n;
  let a=10n*S;
  if (a*a<X) a=100n*S;
  if (a*a<X) throw Error("root range");
  for (;;) {
    const b=(a+X/a)/2n;
    if (b>=a) return a;
    a=b;
  }
}
const hypot=(x,y,z=0n)=>root(x*x+y*y+z*z);
const R=486n*S/100n,h=8n*S/10n;
const circle=[];
for (let i=-32n;i<=32n;i++)
  for (const e of [1n,-1n])
    circle.push([e*R*(1024n-i*i)/(1024n+i*i),e*R*64n*i/(1024n+i*i)]);
function marks(k) {
  // sin and cos of k/250 through degree 15
  let c=S,s=0n,v=S;
  for(let j=1n;j<=15n;j++) {
    v=v*k/(250n*j);
    const d=(j&2n)===0n?v:-v;
    if (j%2n) s+=d; else c+=d;
  }
  const out=[];
  for (const e of [-1n,1n]) for (const j of [0,1,2]) {
    const l=j===0?960544409n:881231076n;
    const u=e*(174n*S/100n+(j===0?l:0n));
    const v=j===0?-101n*S/100n:j===1?l-101n*S/100n:-226n*S/100n-l;
    const y=29n*S/10n+l*(j===0?325n:560n)/1000n;
    const x=(u*c-v*s)/S,z=(u*s+v*c)/S+215n*S/100n;
    const radial=hypot(y-h,R-hypot(x,z));
    const fans=circle.map(([p,q])=>hypot(x-p,z-q,y));
    out.push({x,z,y,radial,fans});
  }
  return out;
}
const biggest=Array(36).fill(0n),smallest=Array(36).fill(100n*S);
for(let k=-147n;k<=147n;k++){
  const P=marks(k),Q=marks(-k);
  for (let i=0;i<6;i++) for (let j=0;j<6;j++){
    const m=6*i+j,p=P[i],q=Q[j];
    const L=hypot(p.x-q.x,p.z-q.z,p.y+q.y);
    if(L>biggest[m]) biggest[m]=L;
    let B=100n*S;
    for(let a=0;a<circle.length;a++){
      const b=p.fans[a]+q.fans[a];
      if (b<B) B=b;
    }
    const C=p.radial+q.radial+2n*h;
    const D=B>C?B:C;
    if (D<smallest[m]) smallest[m]=D;
  }
}
let gap=100n*S;
for (let i=0;i<36;i++) {
  if (smallest[i]-biggest[i]<gap) gap=smallest[i]-biggest[i];
}
if (gap<=93000000n) throw Error("grid margin");
console.log("Pairs",biggest.length,"poses",295,"rays",circle.length,"minimum grid gap in billionths",gap.toString());
