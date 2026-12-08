'use strict';
const Base=require('./c3_canonical_marked_mother'),Mode=require('./c3_physical_marked_moments'),Field=require('./c3_marked_cartesian_collocation'),Metric=require('./c3_coherent_transport_movie'),Lin=require('./c3_frozen_arc_refine');
const ids=[6,9,12,17,20,23],dot=(a,b)=>a.reduce((u,v,i)=>u+v*b[i],0);
function guard(m,reference,settings={angles:36,per:2,bins:90,merBins:18}){
 const {a,raw,ms}=m,{angles,per,bins,merBins}=settings,st=a.body.st.slice(),cloud=new Map();const D0=a.actual.D0,list=new Set(st);
 for(let i=0;i<st.length-1;i++)for(let j=1;j<=per;j++)list.add(st[i]+(st[i+1]-st[i])*j/(per+1));
 function take(s,p,v){const id=[Math.min(bins-1,Math.floor(bins*s/a.b.L)),Math.min(merBins-1,Math.floor(merBins*3*p/Math.PI))].join('/'),old=cloud.get(id);if(!old||v>old.v)cloud.set(id,{s,p,v});}
 for(const s of [...list].sort((x,y)=>x-y))for(let j=0;j<=angles;j++){
  const p=Math.PI*j/(3*angles),r=raw(s,p),Y=ids.map(k=>r.slice(k,k+3)),W=Y.map(q=>q.slice());
  for(let i=0;i<ms.length;i++)if(reference[i]){const d=Mode.variation(Y,s,p,ms[i]);if(d)for(let k=0;k<6;k++)for(let l=0;l<3;l++)W[k][l]+=reference[i]*d[k][l];}
  const c=D0*Math.max(Field.obs(Y,Metric.form(Y)).C,Field.obs(W,Metric.form(W)).C);if(c>7.4)take(s,p,c);
 }
 const points=[...cloud.values()].sort((a,b)=>a.s-b.s||a.p-b.p).map(({s,p})=>{const r=raw(s,p),Y=ids.map(k=>r.slice(k,k+3)),cc=ms.map((m,i)=>[i,Mode.variation(Y,s,p,m)]).filter(z=>z[1]);return {s,p,Y,cc};});
 return {settings,scanStations:list.size,unique:points.length,model:{...m,points}};
}
function check(m,x){
 let C=m.a.b.capC,peak,minimum=Infinity;
 for(const pt of m.points){const Y=pt.Y.map(z=>z.slice());for(const [j,d] of pt.cc)if(x[j])for(let k=0;k<6;k++)for(let l=0;l<3;l++)Y[k][l]+=x[j]*d[k][l];const v=Field.obs(Y,Metric.form(Y));if(v.C>C){C=v.C;peak=[pt.s,pt.p];}minimum=Math.min(minimum,v.det);}return {C,peak,minimum};
}
function fit(m,g,x,steps,emit=()=>{}){
 let h=Base.evaluate(m,x),body=Base.globalSample(m,x),history=[];
 for(let it=0;it<steps;it++){
  const L=Lin.factor(h.H,x.length-1,.002),dx=L(h.rhs),u={...g,a:{...g.a,actual:{D0:body.D0}}},rows=Mode.curvatureRows(u,x,8.2).map(h=>({...h,w:L(h.j)})),mu=rows.map(()=>0);
  for(let n=0;n<80;n++)for(const [i,p] of rows.entries()){const d=dot(p.j,p.w);if(d<1e-15)continue;const v=Math.max(-mu[i],(dot(dx,p.j)-(9.90-p.v))/d);mu[i]+=v;for(let j=0;j<x.length;j++)dx[j]-=v*p.w[j];}
  const t0=Math.min(1,.018/Math.max(1e-15,...dx.map(Math.abs)));let ok=false;
  for(let t=t0;t>=t0/256;t/=2){const y=x.map((v,i)=>v+t*dx[i]);if(Math.max(...y.map(Math.abs))>.12)continue;
   const caps=check(g,y);if(caps.C*body.D0>=9.961)continue;const next=Base.evaluate(m,y,false);if(!(next.loss<h.loss))continue;
   const b=Base.globalSample(m,y),cd=Math.max(caps.C*b.D0,next.CD0*b.D0/m.a.actual.D0);
   if(cd>9.96||b.endMaterial<.2005||next.support<b.D0/10)continue;
   x=y;body=b;h=Base.evaluate(m,x);history.push({C:cd/body.D0,CD:cd,D0:body.D0,mark:body.endMaterial,support:h.support,peak:h.peak,rms:h.rms,ratios:h.logLengths,activeAt:caps.peak});emit(history.at(-1));ok=true;break;
  }if(!ok)break;
 }return {x,history,body,final:{peak:h.peak,rms:h.rms,ratios:h.logLengths,dist:h.dist,check:check(g,x)}};
}
module.exports={guard,check,fit};