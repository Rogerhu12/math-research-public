"use strict";
/* Regenerate the integral ring, regular cap and boundary data for the physical-spline solve. */
const fs = require("node:fs");
const path = require("node:path");
const body = require("./larger_tangent_mirror_c2.js");
const {macroDisk,diskAngleCfg,angleRing,target} = require("./larger_tangent_mirror_candidate.js");
const {mirrorStatic} = require("./larger_planar_mirror_cap.js");
function generate(directory) {
  fs.mkdirSync(directory,{recursive:true});
  const z=body.fixedState(),j=target.j,Q=64;
  const m=macroDisk(...target.polar,target.inner,360);
  const cfg=diskAngleCfg(m,target.D,[],j,target.N,Q,4,0,null);
  cfg.F=diskAngleCfg(m,target.D,[],j,target.N,target.Q,4,0,null).F;
  const shell=body.angleWorld(cfg,z,body.smoothDisk(m),target.N,Q,3);
  const cap=mirrorStatic(j,4,1,m,z.p[0],true,()=>[]).prep([0,...z.p.slice(1)]).cap;
  const angles=Array.from({length:Q},(_,i)=>i*2*Math.PI/Q);
  const F=angles.map(q=>[0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,-1]);
  const radial=80;
  for(let i=0;i<radial;i++)for(let k=0;k<Q;k++){
    const rows=[i,i+.5,i+.5,i+1].map(t=>{
      const x=t/radial,[l,v]=cap.trace(x,angles[k]),ds=m.R*Math.sqrt(m.disk(x*x).f2)/radial;
      return [ds,l/m.R,v/m.R];
    });
    F[k]=body.frameStep(F[k],rows);
  }
  const ring=angleRing(12,Q),capAngles=ring.capData({F}),capRates=Array(24).fill(0);
  const dot=(a,b)=>a.reduce((s,v,k)=>s+v*b[k],0);
  for(let k=0;k<Q;k++){
    const x=F[k],T=x.slice(6,9),nu=x.slice(9,12),q=angles[k],theta=Math.atan2(-T[0],T[1]),psi=Math.asin(T[2]);
    const U=[-Math.cos(theta),-Math.sin(theta),0],V=[Math.sin(theta)*Math.sin(psi),-Math.cos(theta)*Math.sin(psi),Math.cos(psi)];
    const v=-cap.trace(1,q)[1]/m.R,thetaS=v*dot(nu,U)/Math.cos(psi),psiS=v*dot(nu,V);
    for(let h=0;h<12;h++){
      const sn=2*Math.sin(2*(h+1)*q)/Q;
      capRates[h]+=sn*thetaS;
      capRates[12+h]+=sn*psiS;
    }
  }
  const seed={...target,capAngles,capRates,capCenter:F.reduce((s,x)=>s+x[2]/Q,0),capCenterRate:F.reduce((s,x)=>s+x[5]/Q,0),
    stations:shell.rings.filter((_,i)=>i%3===0).map((row,i)=>({s:row.s,y:z.Y[i],c:row.cent})),rimCenter:shell.cen};
  fs.writeFileSync(path.join(directory,"spline_seed.json"),JSON.stringify(seed));
  const nc=256,nq=96,lo=target.inner,high=m.S+target.D[0],blend=lo+3*(m.S-lo)/target.N;
  const stations=Array.from({length:50},(_,k)=>lo*(k+1)/51);
  for(let k=0;k<=nc;k++){
    const s=lo+(high-lo)*k/nc;
    if(s>blend+1e-12)break;
    stations.push(s);
  }
  const rows=body.capsTo(m,cap,nq,stations);
  fs.writeFileSync(path.join(directory,"spline_cap_256_96.json"),JSON.stringify({rows,Q:nq,n:nc}));
}
if(require.main===module)generate(path.resolve(process.argv[2]));
module.exports={generate};
