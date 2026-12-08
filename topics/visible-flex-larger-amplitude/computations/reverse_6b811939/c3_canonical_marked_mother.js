'use strict';
const Clock=require('./c3_integral_clock'),Field=require('./c3_marked_cartesian_collocation'),Modes=require('./c3_physical_marked_moments'),World=require('./c3_coherent_world_case'),Metric=require('./c3_coherent_transport_movie'),Charts=require('./c3_full_material_rechart'),Lin=require('./c3_frozen_arc_refine');
const P=2*Math.PI/3,dot=(u,v)=>u.reduce((a,x,i)=>a+x*v[i],0),rot=(v,p)=>[v[0]*Math.cos(p)-v[1]*Math.sin(p),v[0]*Math.sin(p)+v[1]*Math.cos(p),v[2]],add=(v,w,f=1)=>v.map((x,i)=>x+f*w[i]),mul=(v,f)=>v.map(x=>x*f),ids=[6,9,12,17,20,23];
function window(s,L,d=.12){
 const south=s<L/2,u=((south?s:L-s)-.035)/d;if(u<=0)return [0,0,0];if(u>=1)return [1,0,0];
 return [u**3*(10-15*u+6*u*u),(south?1:-1)*30*u*u*(1-u)**2/d,60*u*(1-u)*(1-2*u)/d**2];
}
function canonical(a,arc=96){
 let last=NaN,clock;const outer=a.body.geom;
 return (s,p)=>{
  const [f,fs,fss]=window(s,a.b.L);if(!f)return outer(s,p);
  if(last!==s){clock=Clock.clock(outer,s,arc);last=s;}
  let raw=p,lo=p-P,hi=p+P;
  for(let j=0;j<16;j++){const v=clock.at(raw),res=raw+f*(v.a-raw)-p;if(Math.abs(res)<5e-15)break;
   if(res>0)hi=raw;else lo=raw;const next=raw-res/(1+f*(v.ap-1));raw=next>lo&&next<hi?next:(lo+hi)/2;}
  const z=clock.at(raw),h=z.a-raw,g=1+f*(z.ap-1),u=-(fs*h+f*z.as)/g,v=1/g,mix=fs*(z.ap-1)+f*z.asp,curve=f*z.app,
   uu=-(fss*h+2*fs*z.as+f*z.ass+2*mix*u+curve*u*u)/g,
   uv=-(mix+curve*u)*v/g,vv=-curve*v*v/g,t=z.v;
  const Y=[t.X,add(t.U,t.V,u),mul(t.V,v),add(add(add(t.ss,t.sp,2*u),t.pp,u*u),t.V,uu),add(mul(add(t.sp,t.pp,u),v),t.V,uv),add(mul(t.pp,v*v),t.V,vv)].map(z=>rot(z,-p));
  return [...Metric.form(Y),0,0,0,...Y[0],...Y[1],...Y[2],0,0,...Y[3],...Y[4],...Y[5]];
 };
}
function setup(a,o){
 const raw=canonical(a,o.arc),ms=Modes.modes(a.b),Q=o.Q,L=a.b.L,st=[...new Set([...Array.from({length:o.N+1},(_,i)=>L*i/o.N),a.b.mark,...(o.sites||[])])].sort((a,b)=>a-b),points=[];
 if(Q%4)throw Error('angular grid must include both phase shifts');
 for(const s of st)for(let j=0;j<Q;j++){const p=P*j/Q,r=raw(s,p),Y=ids.map(k=>r.slice(k,k+3)),cc=ms.map((q,i)=>[i,Modes.variation(Y,s,p,q)]).filter(a=>a[1]);points.push({s,p,Y,cc});}
 return {a,ms,points,st,Q,raw};
}
function shape(m,x){const {b}=m.a,geom=(s,p)=>{const r=m.raw(s,p),Y=ids.map(k=>r.slice(k,k+3)),base=Y.map(z=>z.slice());
 for(let i=0;i<x.length;i++)if(x[i]){const d=Modes.variation(base,s,p,m.ms[i]);if(d)for(let k=0;k<6;k++)for(let j=0;j<3;j++)Y[k][j]+=x[i]*d[k][j];}
 return [...Metric.form(Y),0,0,0,...Y[0],...Y[1],...Y[2],0,0,...Y[3],...Y[4],...Y[5]];};
 return {...m.a.body,geom};
}
function evaluate(m,x,linear=true){
 const n=x.length,H=Array.from({length:n},()=>new Float64Array(n)),rhs=new Float64Array(n),Y=m.points.map(p=>{const y=p.Y.map(z=>z.slice());for(const [j,d] of p.cc)if(x[j])for(let k=0;k<6;k++)for(let l=0;l<3;l++)y[k][l]+=x[j]*d[k][l];return y;});
 const form=Y.map(Metric.form),col=linear?Y.map((y,i)=>new Map(m.points[i].cc.map(([k,d])=>[k,[2*dot(y[1],d[1]),dot(y[2],d[1])+dot(y[1],d[2]),2*dot(y[2],d[2])]]))):null;
 let CD0=m.a.b.capC*m.a.actual.D0,CAt=null,support=Math.min(...m.a.capSupport),loss=0,peak=[0,0],peakAt=[null,null],sq=[0,0];const total=Y.length,Q=m.Q;
 function insert(row,res,w){if(!linear)return;for(const [j,r] of row){rhs[j]-=w*dot(r,res);for(const [k,u] of row)if(k<=j)H[j][k]+=w*dot(r,u);}}
 for(let i=0;i<total;i++){
  const g=form[i],ob=Field.obs(Y[i],g),C=ob.C*m.a.actual.D0,pt=m.points[i];if(C>CD0){CD0=C;CAt=[pt.s,pt.p];}support=Math.min(support,dot(ob.N,[Y[i][0][0],Y[i][0][1],Y[i][0][2]-2.4]));
  for(let h=0;h<2;h++){const j=i-i%Q+(i%Q+Q/(2+h*2))%Q,d=Charts.whiten(g,form[j].map((z,k)=>z-g[k]));d[1]*=Math.SQRT2;
   const p=Math.abs((d[0]+d[2])/2)+Math.hypot((d[0]-d[2])/2,d[1]/Math.SQRT2);if(p>peak[h]){peak[h]=p;peakAt[h]=[pt.s,pt.p];}sq[h]+=dot(d,d)/total;
   const w=(h?.17:1)*(.2+220*Math.max(0,p-.025)**2)/total;loss+=w*dot(d,d);
   if(!linear)continue;const row=[];for(const k of new Set([...col[i].keys(),...col[j].keys()])){const a=col[i].get(k)||[0,0,0],b=col[j].get(k)||[0,0,0],v=Charts.whiten(g,b.map((z,k)=>z-a[k]));v[1]*=Math.SQRT2;row.push([k,v]);}insert(row,d,w);
  }
 }
 const path=Modes.witness(m,x,42,2,linear,true),comp=[['A','B'],['AS','BS'],['AN','BN']],diff=[];
 for(const [a,b] of comp){const p=path[a],q=path[b],d=Math.log(p.length/q.length);diff.push(d);loss+=20*d*d;
  if(linear){const row=p.jac.map((u,i)=>[i,[u/p.length-q.jac[i]/q.length]]);insert(row,[d],20);}}
 return {CD0,CAt,support,H,rhs,loss,peak,peakAt,rms:sq.map(Math.sqrt),logLengths:diff,dist:Object.fromEntries(Object.entries(path).map(([k,p])=>[k,p.length]))};
}
function globalSample(m,x){const {b}=m.a,pts=[...b.cap],axes=[];
 for(const [i,t] of m.points.entries()){const Y=t.Y[0].slice();for(const [k,c] of t.cc)if(x[k])for(let j=0;j<3;j++)Y[j]+=x[k]*c[0][j];
  for(let j=0;j<3;j++)pts.push(rot(Y,t.p+j*P));if(t.s===b.mark&&(i%m.Q===0||i%m.Q===m.Q/2))axes.push(rot(Y,t.p));
 }if(axes.length!==2)throw Error('missing actual material mark');const pair=[[axes[0],axes[1]],[axes[1],rot(axes[0],P)]],dia=require('./c3_active_cold').diameter(pts),seven=require('./c3_transport_geometry').seven,height=require('./c3_cap_height_band').input.H;
 const absolute=Math.max(seven(pair,0),seven(pair,height));return {D0:dia.D,diameterPoints:pts.length,witness:dia.witness,absoluteSeven:absolute,endMaterial:absolute/dia.D};
}
function design(m,x,steps=8,emit=()=>{}){
 let v=evaluate(m,x),body=globalSample(m,x),history=[];for(let it=0;it<steps;it++){const L=Lin.factor(v.H,x.length-1,.0025),dx=L(v.rhs),high=Modes.curvatureRows(m,x,8.4).map(p=>({...p,dir:L(p.j)})),bounds=high.map(p=>Math.max(9.93,p.v+.00002)-p.v);
  const mu=high.map(()=>0);for(let n=0;n<45;n++)for(const [i,p] of high.entries()){const sq=dot(p.j,p.dir);if(sq<1e-15)continue;const step=Math.max(-mu[i],(dot(dx,p.j)-bounds[i])/sq);mu[i]+=step;for(let k=0;k<x.length;k++)dx[k]-=step*p.dir[k];}
  let ok=false;const initial=Math.min(1,.02/Math.max(1e-15,...dx.map(Math.abs)));
  for(let f=initial;f>=initial/256;f/=2){const y=x.map((u,i)=>u+f*dx[i]);if(Math.max(...y.map(Math.abs))>.11)continue;const t=evaluate(m,y,false);
   if(t.loss<v.loss&&t.CD0<=Math.max(9.965,v.CD0+.00005)){const g=globalSample(m,y),cd=t.CD0*g.D0/m.a.actual.D0;if(!(g.endMaterial>.2002&&cd<9.98&&t.support>g.D0/10))continue;body=g;x=y;v=evaluate(m,x);history.push({body,CDnew:cd,loss:v.loss,peak:v.peak,peakAt:v.peakAt,rms:v.rms,CD0:v.CD0,logLengths:v.logLengths});emit(history.at(-1));ok=true;break;}}
  if(!ok)break;
 }return {x,history,initialWord:m.ms.length,final:{body,CDnew:v.CD0*body.D0/m.a.actual.D0,loss:v.loss,peak:v.peak,rms:v.rms,CD0:v.CD0,CAt:v.CAt,support:v.support,logLengths:v.logLengths,dist:v.dist}};
}
module.exports={canonical,setup,shape,evaluate,globalSample,design};