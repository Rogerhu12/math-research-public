"use strict";
// Direct bound on the gradient of the actual graph from its quintic words.
const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
const [src,dir,ctrl]=process.argv.slice(2).map(x=>path.resolve(x)),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
const get=n=>require(path.join(src,n)),{q,Q,fl,dec,SCALE}=get("joint_positive_annulus_guard.cjs");
const core=get("common_cap_quintic_trial.cjs"),p=path.join(src,"parameters"),data=core.load(path.join(p,"keep-shared-cap/raw-100.json"),path.join(p,"null-original-returns/keep/annulus-final.json"),ctrl);
const file=path.join(dir,"quintic.json"),rf=path.join(dir,"continuous-rows.json"),sf=path.join(dir,"continuous-spins.json");
const w=read(file),rows=read(rf),spin=read(sf)[0];core.validate(w,data.identity);
if(rows.length!==626||rows.some((a,i)=>a[0]!==i||a[2]<=0)||spin.ix!==0||spin.deltaWord!=="0")throw Error("Unsupported directional data");
let grad=q(0),winner=-1;
for(let i=0;i<626;i++){
 const h=q(...w.radial[i+1]).sub(q(...w.radial[i])),r=q(...w.radial[i]),h2=h.pow(2);
 let s=q(0),t=q(0);
 for(let k=0;k<97;k++){
  const [z,v,j]=w.jets[i].map(a=>fl(a[k])),[Z,V,J]=w.jets[i+1].map(a=>fl(a[k]));
  const b=h.mul(v),c=h2.mul(j).div(q(2)),D=Z.sub(z).sub(b).sub(c),S=h.mul(V).sub(b).sub(c.mul(q(2))),A=h2.mul(J).div(q(2)).sub(c);
  const coeff=[z,b,c,D.mul(q(10)).sub(S.mul(q(4))).add(A),D.mul(q(-15)).add(S.mul(q(7))).sub(A.mul(q(2))),D.mul(q(6)).sub(S.mul(q(3))).add(A)];
  for(let j=0;j<6;j++){const c=coeff[j].abs();s=s.add(c.mul(q(j)));t=t.add(c.mul(q(2*k)));}
 }
 const g=s.div(h).pow(2).add(t.div(r).pow(2)).sqrt();if(g.h>grad.h){grad=g;winner=i;}
}
const cap=get("joint_radial_development.cjs"),E=cap.metricUpper(w.radial,data.raw,data.geo);
if(!(E<1.005&&grad.h<SCALE))throw Error("Invalid positive projected chart");
let ci=1000;while(q(ci,1000).pow(2).mul(q(1).sub(grad.pow(2)).pow(3)).l<=SCALE)ci++;
// The upper endpoint must be used throughout the denominator comparison.
const G=Q.box(grad.h,grad.h),C=q(ci,1000);
if(C.pow(2).mul(q(1).sub(G.pow(2)).pow(3)).l<=SCALE)throw Error("Insufficient curvature conversion");
let turn=Q.box(BigInt(spin.scaled_lower),BigInt(spin.scaled_upper)).abs(),error=q(0),worst=q(0);
for(let i=0;i<626;i++){
 const a=q(...w.radial[i]),h=q(...w.radial[i+1]).sub(a),f=fl(rows[i][1]).mul(C);
 error=error.add(dec("1.003").mul(turn.mul(h).add(f.mul(a.mul(h.pow(2)).div(q(2)).add(h.pow(3).div(q(6)))))));
 turn=turn.add(f.mul(h).mul(a.add(h.div(q(2)))));const t=error.div(a);if(t.h>worst.h)worst=t;
}
console.log(JSON.stringify({canonical:w.canonical,field:sha(file),rows:sha(rf),spins:sha(sf),cells:626,minB:Math.min(...rows.map(row=>row[2])),gradient_upper_scaled:grad.h.toString(),gradient_peak_cell:winner,conversion_thousandths:ci,maximum_E:E,scale:SCALE.toString(),spectral_upper_scaled:q(3).mul(worst).add(worst.pow(2)).h.toString()}));

