'use strict';
const fs=require('node:fs'),crypto=require('node:crypto');
const API={...require('./r389_receiver_core'),...require('./r389_inner_m_disk')};
const model=require('./r389_reverse_hooks').loadObservedModel();
const WORD={W:0.43882287330679576,kctrl:[-0.4268822795108507,0.6754177554361278,0.23884825128277726,0.7051706994523083,-0.12002190754571004],kedge:0.33753240822814407,tail:0.03223306583752856,cap:{weights:[0.3921027296262192,0.6303766563946316,1.2958162789231944,1.514031806942788,1.4983302435963912,1.881139382684355,1.5103607851970393,0.5569855175099743,0.29657652854160127]}};
const INITIAL=[0.54,0.16706569700221652,0.05997188227419034,0.03395051363540549,0.02191823075519221,0.013314110534301201,0.008181310895897007,0.004900836979687151,0.0032235497863540206,0.002163883956785193,0.001463601175316223,0.0009409100054854511,0.0005220393290653009,0.00026130911845602373,0.00013409028738636184,0.00006462564646995348,0.000022884920644528464];
const metricSHA256=crypto.createHash('sha256').update(JSON.stringify(WORD)).digest('hex');
const CUTS=[8,16,24,32,48,64,96,128,192,256];
const add=(A,B,h)=>A.map((col,i)=>col.map((v,k)=>v.map((x,q)=>x+h*B[i][k][q])));
function value(co,q,sine=false){return co.reduce((s,x,j)=>s+x*(sine?Math.sin(2*(j+1)*q):Math.cos(2*j*q)),0);}

class ReverseObserver {
 constructor(tangent,monitor){this.tangent=tangent;this.monitor=monitor;}
 init(o){
  Object.assign(this,{n:o.n,j:o.j,q:o.q});
  this.ft=new API.FFT(o.n);this.tailFT=new API.FFT(o.n);
  this.cuts=CUTS.filter(k=>k<this.n/2);
  this.peaks={n:Array(this.cuts.length).fill(0),m:Array(this.cuts.length).fill(0),halfWeightedN:0,halfWeightedM:0,minHoop:Infinity,maxShape:0,samples:0};
  this.radial={waistR:o.rr[0],capR:o.rr.at(-1),capOutwardSlope:-o.uu.at(-1),nodes:o.nodes.length};
  if(this.tangent){
   const resp=o.cap.response();
   this.Z=resp.map(b=>{
    const rn=o.q.map(t=>value(b.n,t)),mm=o.q.map(t=>value(b.mout,t,true));
    const dr=o.R.map((R,i)=>-R*R*rn[i]);
    const dv=o.R.map((R,i)=>-R*mm[i]-value(o.bd.mout,o.q[i],true)*dr[i]);
    return [dr,dv];
   });
  }
  this.sample({s:o.nodes.at(-1),r:o.rr.at(-1),K:o.tt.at(-1),Y:[o.R,o.V]});
 }
 tangentRate(Y,Z,r,u,K){
  const [R,V]=Y,qr=this.ft.op(R,1),qv=this.ft.op(V,1);
  return Z.map(([A,B])=>{
   const aq=this.ft.op(A,1),bq=this.ft.op(B,1);
   const a=R.map((x,i)=>(B[i]*qr[i]+V[i]*aq[i]-A[i]*qv[i]-x*bq[i]+u*A[i]*(1-V[i]*V[i]-3*K*x*x)-2*u*x*V[i]*B[i])/r);
   const b=R.map((x,i)=>(B[i]*qv[i]+V[i]*bq[i]+K*A[i]*qr[i]+K*x*aq[i]-u*B[i]*(1+3*V[i]*V[i]+K*x*x)-2*u*K*x*V[i]*A[i])/r);
   return [this.ft.op(a,0,true),this.ft.op(b,0,true)];
  });
 }
 step(o){
  if(!this.tangent)return;
  const a=this.tangentRate(o.stages[0],this.Z,o.r[0],o.u[0],o.K[0]);
  const b=this.tangentRate(o.stages[1],add(this.Z,a,o.d/2),o.r[1],o.u[1],o.K[1]);
  const c=this.tangentRate(o.stages[2],add(this.Z,b,o.d/2),o.r[2],o.u[2],o.K[2]);
  const e=this.tangentRate(o.stages[3],add(this.Z,c,o.d),o.r[3],o.u[3],o.K[3]);
  this.Z=this.Z.map((col,i)=>col.map((v,k)=>v.map((x,q)=>x+o.d*(a[i][k][q]+2*b[i][k][q]+2*c[i][k][q]+e[i][k][q])/6)));
 }
 coefficients(v){
  const re=Float64Array.from(v),im=new Float64Array(this.n);this.tailFT.run(re,im,false);
  const out=new Float64Array(this.n/2+1);
  for(let k=1;k<out.length;k++)out[k]=(k===this.n/2?1:2)*Math.hypot(re[k],im[k])/this.n;
  return out;
 }
 sample(o){
  if(!this.monitor)return;
  const [R,V]=o.Y,n=R.map(x=>1/x),m=V.map((v,i)=>v/R[i]);
  const nh=this.coefficients(n),mh=this.coefficients(m);this.peaks.samples++;
  for(let c=0;c<this.cuts.length;c++){
   let a=0,b=0;for(let k=this.cuts[c]+1;k<nh.length;k++){a+=nh[k];b+=mh[k];}
   this.peaks.n[c]=Math.max(this.peaks.n[c],a);this.peaks.m[c]=Math.max(this.peaks.m[c],b);
  }
  let aa=0,bb=0;
  for(let k=1;k<nh.length;k++){aa+=Math.sqrt(k)*nh[k];bb+=Math.sqrt(k)*mh[k];}
  this.peaks.halfWeightedN=Math.max(this.peaks.halfWeightedN,aa);
  this.peaks.halfWeightedM=Math.max(this.peaks.halfWeightedM,bb);
  for(let i=0;i<this.n;i++){
   const l=(o.K+m[i]*m[i])/n[i];
   this.peaks.minHoop=Math.min(this.peaks.minHoop,n[i]);
   this.peaks.maxShape=Math.max(this.peaks.maxShape,Math.abs((l+n[i])/2)+Math.hypot((l-n[i])/2,m[i]));
  }
 }
 finish(o){
  let jacobian=null;
  if(this.tangent){
   const [R,V]=o.Y;
   const cols=this.Z.map(([A,B])=>API.spectra(R.map((r,i)=>B[i]/r-V[i]*A[i]/(r*r)),this.q,this.j,true).slice(1));
   jacobian=Array.from({length:this.j},(_,i)=>cols.map(c=>c[i]));
  }
  return {jacobian,radial:this.radial,tail:this.monitor?{physicalFrequencyCuts:this.cuts,highestResolvedFrequency:this.n/2,...this.peaks}:null};
 }
}

function evaluate(mixed,cfg,seed=null,tangent=false,monitor=false){
 const observer=tangent||monitor?new ReverseObserver(tangent,monitor):null;
 return model.capToWaist(API,[WORD.W,...mixed.slice(1)],mixed[0],{...cfg,kedge:WORD.kedge,tail:WORD.tail,kctrl:WORD.kctrl,capctrl:WORD.cap,alignTurning:true,observer},seed);
}
function norm(v){return Math.hypot(...v);}
function packet(v,mixed,cfg,extra={}){
 return {metricWord:WORD,metricSHA256,mixed,j:cfg.j,n:cfg.n,nr:cfg.nr,steps:cfg.steps,retainedNorm:norm(v.res),fullWaistMixed:v.fullM,turn:v.turn,capResidual:v.capDef,axis:v.axis,tail:v.diagnostics?.tail,radial:v.diagnostics?.radial,...extra};
}
function solve(initial,cfg,its){
 let mixed=initial.slice(),seed=null,damp=1e-5,last=null;
 for(let it=0;it<=its;it++){
  const v=evaluate(mixed,cfg,seed,true,true);seed=v.seed;last=v;
  console.log(JSON.stringify(packet(v,mixed,cfg,{kind:'fixed_metric_iteration',it})));
  if(norm(v.res)<2e-10||it===its)break;
  const J=v.diagnostics.jacobian,cols=Array.from({length:cfg.j},(_,k)=>J.map(r=>r[k]));
  const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);let accepted=false;
  for(let retry=0;retry<7&&!accepted;retry++){
   const A=cols.map((a,i)=>cols.map((b,j)=>dot(a,b)+(i===j?damp*damp:0)));
   let dx=API.solveLinear(A,cols.map(a=>-dot(a,v.res)));
   const scale=Math.max(1,...dx.map((x,i)=>Math.abs(x)/(i?.12:.06)));dx=dx.map(x=>x/scale);
   for(const h of [1,.5,.25,.125,.0625]){
    const trial=mixed.map((x,i)=>x+h*dx[i]);
    if(!(trial[0]>.40&&trial[0]<.70))continue;
    try{const t=evaluate(trial,cfg,seed,false,false);if(norm(t.res)<norm(v.res)){
     mixed=trial;seed=t.seed;last=t;accepted=true;damp=Math.max(1e-8,damp*.35);
     console.log(JSON.stringify({kind:'accepted',it,step:h,retainedNorm:norm(t.res),fullWaistMixed:t.fullM,firstMixed:mixed[0],metricSHA256}));break;
    }}catch(e){}
   }
   if(!accepted)damp*=5;
  }
  if(!accepted){console.log(JSON.stringify({kind:'no_accepted_step',it,damp,metricSHA256}));break;}
 }
 return {mixed,value:last};
}
function directionCheck(mixed,cfg){
 const v=evaluate(mixed,cfg,null,true,false);
 const d=Array.from({length:cfg.j},(_,j)=>Math.cos(.7+j*.83)/(j+1));
 const exact=v.diagnostics.jacobian.map(r=>r.reduce((s,x,j)=>s+x*d[j],0));
 const rows=[];
 for(const h of [2e-5,1e-5,5e-6]){
  const p=evaluate(mixed.map((x,j)=>x+h*d[j]),cfg,v.seed,false,false);
  const m=evaluate(mixed.map((x,j)=>x-h*d[j]),cfg,v.seed,false,false);
  const diff=p.res.map((x,j)=>(x-m.res[j])/(2*h));
  rows.push({h,error:norm(diff.map((x,j)=>x-exact[j])),relative:norm(diff.map((x,j)=>x-exact[j]))/Math.max(1e-14,norm(exact))});
 }
 console.log(JSON.stringify({kind:'true_directional_derivative_check',metricSHA256,j:cfg.j,n:cfg.n,nr:cfg.nr,steps:cfg.steps,analyticNorm:norm(exact),rows}));
}
function options(){
 const o={j:17,n:512,nr:25,steps:800,its:8,check:false,world:false,worldQ:1024,worldSteps:1800,worldNr:33,capSteps:600,start:'',out:''};
 for(let i=2;i<process.argv.length;i++){
  const a=process.argv[i].replace(/^--/,'');if(!Object.hasOwn(o,a))throw Error('unknown option '+a);
  if(a==='check'||a==='world')o[a]=true;else o[a]=typeof o[a]==='number'?Number(process.argv[++i]):process.argv[++i];
 }return o;
}
function main(){
 const o=options(),cfg={j:o.j,n:o.n,nr:o.nr,steps:o.steps};
 let input=INITIAL;
 if(o.start){const q=JSON.parse(fs.readFileSync(o.start,'utf8'));if(q.metricSHA256!==metricSHA256||JSON.stringify(q.metricWord)!==JSON.stringify(WORD))throw Error('entire metric differs');input=q.mixed;}
 const mixed=Array.from({length:o.j},(_,j)=>input[j]||0);
 if(o.start&&o.j<input.length)throw Error('cannot truncate previous solved angular word');
 if(o.check){directionCheck(mixed,cfg);return;}
 const answer=solve(mixed,cfg,o.its);
 const result={metricWord:WORD,metricSHA256,mixed:answer.mixed,j:o.j,n:o.n,nr:o.nr,steps:o.steps};
 if(o.out)fs.writeFileSync(o.out,JSON.stringify(result)+'\n');
 if(o.world){
  const conf={...cfg,n:o.worldQ,nr:o.worldNr,steps:o.worldSteps,world:true,weld:.07,capWeld:.02,capSteps:o.capSteps};
  const v=evaluate(answer.mixed,conf,null,false,true);
  console.log(JSON.stringify(packet(v,answer.mixed,conf,{kind:'frozen_whole_world',world:v.audit})));
 }
}
if(require.main===module)main();
module.exports={WORD,INITIAL,metricSHA256,evaluate,ReverseObserver,packet,model,API};
