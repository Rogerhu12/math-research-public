import fs from "node:fs";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
const [file,atlas,selector,depthArg="0"]=process.argv.slice(2),maxDepth=Number(depthArg);
if(!selector)throw Error("annulus.mjs TRIAL GEOMETRY COMMA-SEPARATED-SEGMENTS|sample DEPTH");
const data=readTrial(file),geo=JSON.parse(fs.readFileSync(atlas)),libs=geo.knots.map(s=>library(s,30000)),tab=geo.tables.map(t=>t.map(r=>r.map(v=>v.map(BigInt))));
const L=makeLibrary(),ang=L.buildTrig(1024),{fi,add,sub,div,mul,pack,prod,poly,scaled,sum,minus,section,onSegment,bothSignedFields,boundPoly}=L;
const hr=(geo.knots[2]-geo.knots[0])/2,keys=["a","v","K","Kp"],fields=["U","Uy","Uyy","IB","IBy","Bt","mean","mean_y"];
const lag=x=>[x*(x-1)/2,1-x*x,x*(x+1)/2],lambda=geo.knots.map(s=>lag(s/.125)),fullNorm=p=>p.norm+p.err+1e-18;
function index(a,y,fn){let i=0,j=a.length-1;while(j-i>1){const m=(i+j)>>1;if(fn(a[m])<=y)i=m;else j=m;}return i;}
const val=z=>z;
function mix(p,b){if(b[1]===1)return p[1];if(b[0]===1)return p[0];if(b[2]===1)return p[2];return sum(...p.map((v,i)=>scaled(v,b[i])));}
function control(p){return [p[0],minus(scaled(p[1],2),scaled(sum(p[0],p[2]),.5)),p[2]];}
function coefficients(p){return [p[1],scaled(minus(p[2],p[0]),.5),minus(scaled(sum(p[2],p[0]),.5),p[1])];}
function raw(p,e=0){return {n:coefficients(p).map(fullNorm),e};}
function span(a){return a.n.reduce((s,v)=>s+v,0)*(1+1e-13)+1e-18;}
const cap=x=>x*(1+2e-13)+1e-18;
function plus(...rs){const n=Array(Math.max(...rs.map(r=>r.n.length))).fill(0);let e=0;
 for(const r of rs){for(let j=0;j<r.n.length;j++)n[j]+=r.n[j];e+=r.e;}return {n:n.map(cap),e:cap(e)};}
function times(p,q){const n=Array(p.n.length+q.n.length-1).fill(0);
 for(let i=0;i<p.n.length;i++)for(let j=0;j<q.n.length;j++)n[i+j]+=p.n[i]*q.n[j];
 return {n:n.map(cap),e:cap(span(p)*q.e+span(q)*p.e+p.e*q.e)};}
const number=v=>({n:[v],e:0});
function truncation(p){let d=p.e;for(let j=3;j<p.n.length;j++)d+=p.n[j]*(j===3?.385:j===4?.25:1);return cap(d);}
function inflation(f,a,v,K,Kp,w,wy){
 const A=plus(f.mean,times(number(2),times(v,f.U)),times(a,f.Uy)),Ay=plus(f.mean_y,times(number(2),times(times(a,K),f.U)),times(number(3),times(v,f.Uy)),times(a,f.Uyy));
 const D=plus(K,times(f.IB,f.IB)),Dy=plus(Kp,times(number(2),times(f.IB,f.IBy))),Z=plus(A,w);
 const pr=plus(times(v,D),times(a,Dy)),Zy=plus(Ay,wy),z2=times(Z,Z);
 const N=plus(times(Z,pr),times(times(a,D),Zy),times(z2,plus(f.Bt,times(v,Z))));
 return {loss:truncation(N),e:N.e,tail:N.n.slice(3),apos:truncation(Z)};
}
function pair(n0,n1){const m=Math.max(n0.u.length,n1.u.length),pad=n=>{
 if(n.u.length===m)return n;const v={...n};for(const k of ["u","uy","uyy"])v[k]=Array.from({length:m},(_,j)=>n[k][j]??0);return v;};
 return onSegment(pad(n0),pad(n1),null);}
const segmentCache=new Map();
function piece(j,i,y0,y1,dep){
 const translated=geo.coordinate==="translated",pad=translated?.000626:0;
 if(translated&&y0+Math.min(...geo.knots)*.005<.603)throw Error("leading pulse has not ended");
 const mid=(y0+y1)/2,l=fi(y0),r=fi(y1),c=div(add(l,r),2),h=div(sub(r,l),2);
 if(!segmentCache.has(i)){if(segmentCache.size>4)segmentCache.clear();segmentCache.set(i,data.nodes.map(nn=>pair(nn[i],nn[i+1])));}
 const src=segmentCache.get(i).map(seg=>section(seg,l,r)),actual=libs.map((lib,k)=>{
  const offset=translated?mul(L.interval(".005"),L.interval(String(geo.knots[k]))):L.interval(0);
  return lib.metricLocal(tab[k],add(l,offset),add(r,offset));
 });
 const models=lambda.map(b=>Object.fromEntries(fields.map(k=>[k,mix(src.map(f=>f[k]),b)])));
 const lower=Math.max(0,Math.floor((y0-pad)*geo.grid)-1),upper=Math.min(geo.errors.length-1,Math.ceil((y1+pad)*geo.grid)+1);
 const geographic=geo.errors.slice(lower,upper+1).reduce((s,v)=>s.map((q,k)=>Math.max(q,v[k])),[0,0,0,0]);
 const E=keys.map((key,k)=>cap(1.25*Math.max(...actual.map(p=>p[key].err))+.385*hr**3*geographic[k]));
 const mt=actual.map(g=>Object.fromEntries(keys.map(k=>[k,poly(0,g[k].r,0)])));
 const ws=data.weightCurves.map(q=>{const m=index(q,mid,z=>z[0]),[a,x]=q[m],[b,z]=q[m+1],s=div(sub(fi(z),fi(x)),sub(fi(b),fi(a)));
 return [pack([[add(fi(x),mul(s,sub(c,fi(a))))],[mul(s,h)]],0),pack([[s]],0)];});
 const W=lambda.map(b=>mix(ws.map(z=>z[0]),b)),Wy=lambda.map(b=>mix(ws.map(z=>z[1]),b));
 const out=models.map((f,k)=>bothSignedFields(f,mt[k],W[k],Wy[k]));
 const normF=Object.fromEntries(fields.map(k=>[k,raw(models.map(z=>z[k]))]));
 const loss=inflation(normF,...keys.map((k,idx)=>raw(mt.map(q=>q[k]),E[idx])),raw(W),raw(Wy));
 const numerators=["plus","negativeMinus"].map(k=>control(out.map(v=>v[k])).map(p=>boundPoly(p,1,ang)));
 const base=Math.min(...numerators.flat()),amin=Math.min(...control(out.map((o,k)=>minus(o.A,W[k]))).map(q=>boundPoly(q,1,ang)))-loss.apos;
 const low=base-loss.loss;
 if(!(low>0&&amin>0)&&dep<maxDepth){
  const a=piece(j,i,y0,mid,dep+1),b=piece(j,i,mid,y1,dep+1);return a.low<b.low?a:b;
 }
 const minGeo=k=>Math.min(...control(mt.map(q=>q[k])).map(p=>boundPoly(p,1,ang)))-E[keys.indexOf(k)]-1e-13;
 const al=minGeo("a"),kl=minGeo("K");
 if(!(al>0&&kl>0))throw Error("annulus geometry factors");
 const aD=al*kl-1e-12;
 const maxG=k=>span(raw(mt.map(q=>q[k])))+E[keys.indexOf(k)],aa=maxG("a"),vv=maxG("v"),K=maxG("K"),Kp=maxG("Kp");
 const n=k=>span(normF[k]),D=K+n("IB")**2,Dy=Kp+2*n("IB")*n("IBy"),Z=n("mean")+2*vv*n("U")+aa*n("Uy")+span(raw(W));
 const B1=cap(vv*D+aa*Dy+2*Z*n("Bt")+3*vv*Z*Z),B2=cap(n("Bt")+3*vv*Z);
 const row={j,i,y0,y1,base,low,amin,error:loss.e,tail:loss.loss-loss.e,aD,B1,B2,B3:vv};
 console.log(JSON.stringify(row));return row;
}
const sample=geo.coordinate==="translated"?[.6034,.605,.608,.611,.614,.618,.622,.625,.628]:[.04,.08,.15,.3,.5,.59,.601,.605,.611,.618,.625,.72,1.17,1.45];
const tests=selector==="sample"?sample.map(y=>index(data.W,y,val)):selector.split(",").map(Number);
for(const j of tests){if(!(j>=0&&j<data.W.length-1))throw Error("index "+j);const a=data.W[j],b=data.W[j+1],idx=index(data.Y,a,val),cuts=[a];for(let i=idx+1;i<data.Y.length&&data.Y[i]<b;i++)cuts.push(data.Y[i]);cuts.push(b);
 for(let i=0;i+1<cuts.length;i++)piece(j,index(data.Y,(cuts[i]+cuts[i+1])/2,val),cuts[i],cuts[i+1],0);
}

