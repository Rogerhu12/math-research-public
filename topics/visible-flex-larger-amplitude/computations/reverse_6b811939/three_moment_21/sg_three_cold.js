'use strict';
const W=require('./sg_three_world'),D=require('./ellipse_closed_xyz');
function doubleKnots(x,opt,newJ){
 const a=opt.core??(opt.keep/opt.speed),b=opt.cap??.965,degree=5,M=opt.rad+5,F=3*(opt.J+1),pad=()=>Array(F).fill(0);
 let points=[pad(),pad(),pad(),...Array.from({length:M-1},(_,i)=>x.slice(i*F,(i+1)*F)),pad(),pad(),pad()];
 let knots=[...Array(6).fill(a),...Array.from({length:M-1},(_,i)=>a+(b-a)*(i+1)/M),...Array(6).fill(b)];
 for(let j=0;j<M;j++){
  const u=a+(b-a)*(j+.5)/M,k=knots.findIndex(z=>z>u)-1;
  points=Array.from({length:points.length+1},(_,i)=>{
   if(i<=k-degree)return points[i];if(i>k)return points[i-1];
   const alpha=(u-knots[i])/(knots[i+degree]-knots[i]);
   return points[i].map((v,t)=>alpha*v+(1-alpha)*points[i-1][t]);});knots.splice(k+1,0,u);
 }
 return points.slice(3,-3).flatMap(row=>[0,1,2].flatMap(ax=>[...row.slice(ax*(opt.J+1),(ax+1)*(opt.J+1)),...Array(newJ-opt.J).fill(0)]));
}

const configurations=[
 {
  "N": 75,
  "Q": 26,
  "rad": 8,
  "J": 4,
  "sgN": 2048,
  "sgV": 0.22,
  "keep": 0.025,
  "releaseWidth": 0.08,
  "blend": 0.49,
  "speed": 1.72,
  "curv": 0.5,
  "diameter": 3,
  "maxr": 1.415,
  "cmax": 3.45,
  "height": 1.13,
  "amp": 0.85,
  "steps": 22,
  "support": 0.5,
  "auditN": 280,
  "auditQ": 72
 },
 {
  "N": 125,
  "Q": 38,
  "rad": 8,
  "J": 4,
  "sgN": 4096,
  "sgV": 0.22,
  "keep": 0.025,
  "releaseWidth": 0.08,
  "blend": 0.49,
  "speed": 1.72,
  "curv": 0.8,
  "diameter": 6,
  "maxr": 1.451,
  "cmax": 3.36,
  "height": 1.13,
  "amp": 0.85,
  "steps": 28,
  "support": 0.75,
  "auditN": 380,
  "auditQ": 104,
  "power": 4,
  "unit": 0.025,
  "smin": 0.28
 },
 {
  "N": 131,
  "Q": 38,
  "rad": 8,
  "J": 4,
  "sgN": 4096,
  "sgV": 0.22,
  "keep": 0.025,
  "releaseWidth": 0.08,
  "blend": 0.49,
  "speed": 1.72,
  "curv": 0.85,
  "diameter": 8,
  "maxr": 1.391,
  "cmax": 3.46,
  "height": 1.13,
  "amp": 0.85,
  "steps": 28,
  "support": 0.25,
  "auditN": 480,
  "auditQ": 144,
  "power": 5,
  "unit": 0.017,
  "smin": 0.28,
  "waistWidth": 0.09,
  "releaseChecks": 24
 },
 {
  "N": 150,
  "Q": 45,
  "rad": 21,
  "J": 6,
  "sgN": 4096,
  "sgV": 0.22,
  "keep": 0.025,
  "releaseWidth": 0.08,
  "blend": 0.49,
  "speed": 1.72,
  "curv": 0.7,
  "diameter": 7,
  "maxr": 1.396,
  "cmax": 3.49,
  "height": 1.13,
  "amp": 0.85,
  "steps": 28,
  "support": 0.1,
  "auditN": 522,
  "auditQ": 160,
  "power": 5,
  "unit": 0.01,
  "smin": 0.25,
  "waistWidth": 0.09,
  "releaseChecks": 24,
  "spectral": true
 }
];
function cold(count=4,log=()=>{}) {
 let x=null,previous=null,w;
 for(const cfg of configurations.slice(0,count)){
  if(previous&&previous.rad!==cfg.rad)x=doubleKnots(x,previous,cfg.J);
  const opt=W.provider(cfg);w=D.run(opt,x,log);x=w.x;previous=cfg;
 }
 return {cfg:previous,x,hist:w.hist,audit:D.verify(w,previous.auditN,previous.auditQ)};
}
module.exports={configurations,cold,doubleKnots};
if(require.main===module){
 const fs=require('fs'),result=cold(Number(process.argv[2]||4),x=>console.log(JSON.stringify(x)));
 console.log(JSON.stringify(result.audit));if(process.argv[3])fs.writeFileSync(process.argv[3],JSON.stringify(result));
}
