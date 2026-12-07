'use strict';
// This changes the entire metric during design. It is not fixed-g refinement.
const fs=require('node:fs'),crypto=require('node:crypto'),base=require('./r389_fixed_metric_inverse');
function unpack(z,j){
 const off=1+j,kctrl=base.WORD.kctrl.map((x,i)=>x+z[off+i]),c=z.slice(off+5,off+8);
 const weights=base.WORD.cap.weights.map((w,i)=>{const x=i/8;return w*Math.exp(c[0]*(2*x-1)+c[1]*(6*x*x-6*x+1)+c[2]*(20*x*x*x-30*x*x+12*x-1));});
 const word={W:z[0],kctrl,kedge:base.WORD.kedge*Math.exp(z[off+8]),tail:base.WORD.tail*Math.exp(z[off+9]),cap:{weights}};
 if(!(word.W>.12&&word.W<.8&&word.tail>.005&&word.tail<word.W/2&&word.kedge<2&&z[1]>.2&&z[1]<1.2&&z.slice(off).every(x=>Math.abs(x)<2)))throw Error('design parameter range');
 return {word,mixed:z.slice(1,off)};
}
function evaluate(z,cfg,seed=null){
 const d=unpack(z,cfg.j),w=d.word;
 const v=base.model.capToWaist(base.API,[w.W,...d.mixed.slice(1)],d.mixed[0],{...cfg,kctrl:w.kctrl,kedge:w.kedge,tail:w.tail,capctrl:w.cap,alignTurning:true,world:true,weld:.07,capWeld:.02},seed);
 if(global.gc)global.gc();
 if(!Number.isFinite(v.audit.CD)||v.audit.minArea<.8)throw Error('invalid physical world');
 return {...v,designWord:w,mixed:d.mixed,metricSHA256:crypto.createHash('sha256').update(JSON.stringify(w)).digest('hex')};
}
function residual(v,target){
 return [...v.res.map(x=>150*x),25*(v.audit.ratio-target),Math.max(0,v.audit.CD-9.3),30*Math.max(0,v.fullM-.004),4*Math.max(0,.08-Math.min(...v.audit.support)),10*Math.max(0,.97-v.audit.minArea)];
}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function record(v,z,cfg,target,it,kind='metric_design_iteration'){
 const r=residual(v,target);
 return {kind,j:cfg.j,n:cfg.n,nr:cfg.nr,steps:cfg.steps,capSteps:cfg.capSteps,target,it,designCoordinates:z,designWord:v.designWord,metricSHA256:v.metricSHA256,mixed:v.mixed,retainedNorm:Math.hypot(...v.res),fullWaistMixed:v.fullM,capResidual:v.capDef,turn:v.turn,world:v.audit,merit:dot(r,r),residual:r};
}
function save(out,v,z,cfg,target,it){const r=record(v,z,cfg,target,it,'saved_metric_design');if(out)fs.writeFileSync(out,JSON.stringify(r)+'\n');}
function solve(z,cfg,target,its,out){
 let v=evaluate(z,cfg),r=residual(v,target),merit=dot(r,r),damp=.002;
 const scales=[.05,...Array.from({length:cfg.j},(_,j)=>.08/(1+.2*j)),...Array(10).fill(.25)];
 console.log(JSON.stringify(record(v,z,cfg,target,0)));save(out,v,z,cfg,target,0);
 for(let it=1;it<=its;it++){
  if(Math.hypot(...v.res)<2e-8&&Math.abs(v.audit.ratio-target)<3e-5&&v.audit.CD<9.31&&v.fullM<.0041)break;
  const cols=[],epsilon=.001;
  for(let k=0;k<z.length;k++){
   const zz=z.slice();zz[k]+=epsilon*scales[k];
   let sign=1,vv;
   try{vv=evaluate(zz,cfg,v.seed);}catch(e){zz[k]=z[k]-epsilon*scales[k];sign=-1;vv=evaluate(zz,cfg,v.seed);}
   const rr=residual(vv,target);cols.push(rr.map((x,i)=>(x-r[i])/(epsilon*sign)));
  }
  let accepted=false;
  for(let attempt=0;attempt<7&&!accepted;attempt++){
   const A=cols.map((a,i)=>cols.map((b,j)=>dot(a,b)+(i===j?damp*damp:0)));
   let dx=base.API.solveLinear(A,cols.map(a=>-dot(a,r))),scale=Math.max(1,...dx.map(Math.abs));dx=dx.map(x=>x/scale);
   for(const alpha of [1,.5,.25,.125,.0625]){
    const zz=z.map((x,k)=>x+alpha*scales[k]*dx[k]);
    try{const vv=evaluate(zz,cfg,v.seed),rr=residual(vv,target),mm=dot(rr,rr);
     if(mm<merit){z=zz;v=vv;r=rr;merit=mm;accepted=true;damp=Math.max(1e-5,damp*.5);break;}
    }catch(e){}
   }
   if(!accepted)damp*=4;
  }
  console.log(JSON.stringify(record(v,z,cfg,target,it,accepted?'metric_design_accepted':'metric_design_no_step')));
  save(out,v,z,cfg,target,it);
  if(!accepted)break;
 }
 return {z,v};
}
function main(){
 const o={j:9,n:256,nr:17,steps:320,capSteps:240,its:16,targets:'.14,.16,.18,.205',out:'',start:'',worldQ:1024,worldSteps:1800,worldNr:27,worldCap:500};
 for(let i=2;i<process.argv.length;i++){const k=process.argv[i].replace(/^--/,'');if(!Object.hasOwn(o,k))throw Error('unknown '+k);o[k]=typeof o[k]==='number'?Number(process.argv[++i]):process.argv[++i];}
 const cfg={j:o.j,n:o.n,nr:o.nr,steps:o.steps,capSteps:o.capSteps};
 let z=[base.WORD.W,...Array.from({length:o.j},(_,j)=>base.INITIAL[j]||0),...Array(10).fill(0)];
 if(o.start){const s=JSON.parse(fs.readFileSync(o.start,'utf8'));if(s.j!==o.j||s.designCoordinates.length!==o.j+11)throw Error('different design chart');z=s.designCoordinates;}
 for(const target of o.targets.split(',').map(Number)){const a=solve(z,cfg,target,o.its,o.out);z=a.z;}
 const fine={...cfg,n:o.worldQ,nr:o.worldNr,steps:o.worldSteps,capSteps:o.worldCap},v=evaluate(z,fine);
 console.log(JSON.stringify(record(v,z,fine,Number(o.targets.split(',').at(-1)),-1,'frozen_design_finer_world')));
}
if(require.main===module)main();
module.exports={unpack,evaluate,residual,record,solve};
