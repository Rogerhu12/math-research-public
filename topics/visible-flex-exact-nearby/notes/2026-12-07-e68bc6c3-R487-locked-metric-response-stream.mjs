/* Directed Fourier coefficients for the locked physical metric-response validation.
 * This observer uses the R512 quadrature algebra with both true physical metric columns and R517 shifted coefficients.
 * The large meridional polynomial stream is runner-local and is never a git output.
 */
import {lockedControlRows} from './2026-12-07-e68bc6c3-R487-locked-metric-response-rows.mjs';
import {openSync,closeSync,writeSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {I,Z,U,add,sub,mul,div,scale,sq,abs,neg,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {timeBallAlgebra,upper as up} from './2026-12-06-e68bc6c3-R487-green-time-ball.mjs';
import {sampleAngularTimeModel} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
import {certifiedPhysicalBasis} from './2026-12-06-e68bc6c3-R487-certified-physical-angular-dft.mjs';
import {physicalGalerkinWeights} from './2026-12-06-e68bc6c3-R487-low-schur-true-physical-projection.mjs';
import {frozenC9LinearModels} from './2026-12-06-e68bc6c3-R487-low-schur-frozen-c9-linear.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {visitFinalPhysicalTimeModels} from './2026-12-06-e68bc6c3-R487-green-field-models.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
const O=2,M=14,half=256,B=timeBallAlgebra(O),z128=1n<<128n,E=2**-48,plus=(a,b)=>up(a+b),prod=(a,b)=>up(a*b);
const box=(q)=>toFloat(q),Bfrom=q=>B.fromIntervals([box(q)]),sym=q=>[-abs(q),abs(q)],bval=(v,e=0)=>B.constant(v,e);
function step(q){
 if(q[1]<=0n)return Z;if(q[0]>=U[1])return U;
 function val(v){if(v<=0n)return Z;if(v>=U[1])return U;const x=[v,v],od=sub(div(U,x),div(U,sub(U,x)));if(od[0]>=I(100)[0])return [0n,exp(I(-100))[1]];if(od[1]<=I(-100)[1])return sub(U,[0n,exp(I(-100))[1]]);return div(U,add(U,exp(od)));}
 return [val(q[0])[0],val(q[1])[1]];
}
function tanhBall(x){
 const i=Math.floor(x.c[0]*2048);if(!tanhBall.table)tanhBall.table=new Map();let y=tanhBall.table.get(i);
 if(!y){const q=scale(I(i),1,2048);const at=exp(neg(scale([abs(q),abs(q)],2))),v=div(sub(U,at),add(U,at));y=q[1]<0n?neg(v):v;tanhBall.table.set(i,y);}
 const y0=Bfrom(y),d=B.subtract(bval(1),B.multiply(y0,y0)),dx=B.subtract(x,bval(i/2048)),p=B.add(y0,B.multiply(d,dx));
 const quad=B.multiply(B.multiply(y0,d),B.multiply(dx,dx)),ans=B.subtract(p,quad),n=B.norm(dx);
 ans.e=plus(ans.e,prod(prod(n,n),n));return ans;
}
function projection(){
 const p=physicalGalerkinWeights(Math.max(M,24),half,'.045'),N=half+1,g=certifiedPhysicalBasis({size:2*half,degree:195,warp:0});
 const cut=arrays=>arrays.map(v=>v.subarray(0,N)),basis={...g,size:N,C:cut(g.C),S:cut(g.S)};
 const weights=[[],[]],cosH=Array.from({length:N},()=>[]);
 for(let k=0;k<N;k++){
  const node=Array.from({length:N},(_,i)=>i===k?[z128,z128]:[0n,0n]);
  for(let a=0;a<2;a++)weights[a].push(p.project(node,0n,!!a).slice(0,M+1).map(q=>{
    const l=Number(q[0])/2**128,h=Number(q[1])/2**128,c=(l+h)/2;return [c,up(Math.max(c-l,h-c)+3e-16*(Math.abs(c)+Math.abs(l)+Math.abs(h))+1e-36)];
  }));
  for(let j=0;j<=24;j++){const q=p.physicalCosine(k,j),lo=Number(q[0])/2**128,hi=Number(q[1])/2**128,c=(lo+hi)/2;cosH[k].push(bval(c,up(Math.max(c-lo,hi-c)+2e-15)));}
 }
 const alias=p.tailQ128.map(x=>up(Number(x)/2**128*(1+1e-15)+1e-35));return {basis,weights,cosH,alias};
}
function gTime(model,zeroMetric,unitMetric){
 if(model.r[1]<=I(1/64)[0]||model.l[0]>=I(17/8)[1])return {h:model.h,c:[Z],error:Z};
 const a=zeroMetric.model(model.l,model.r),b=unitMetric.model(model.l,model.r),c=b.u.map((v,j)=>sub(v,a.u[j])),error=add(a.uRemainder,b.uRemainder);
 return{h:model.h,c,error};
}
function shape(z){return B.fromIntervals(z.l.map((row,j)=>[row[0],z.h[j][0]]),z.error[0]);}
function addError(p,e){p.e=plus(p.e,e);return p;}
function sample(s,i){return B.make(s.powers.map(row=>row[i]),s.error);}
function writeArray(fd,array){const bytes=Buffer.from(array.buffer,array.byteOffset,array.byteLength);for(let i=0;i<bytes.length;){const w=writeSync(fd,bytes,i,bytes.length-i);if(!(w>0))throw Error('partial stream write');i+=w;}}
export function materialRitzCoefficients(packet,directory,{observeLoad=null,observeAux=null,lockedResponse=false}={}){
 const runtime=packet.makeRuntime(),pr=projection(),fc9=frozenC9LinearModels(packet.harmonic),nm=packet.checkpoint.normalization,
  cfg=runtime.state,MT0=directedR487Metric(packet.metricData,{eta:0,lambda:cfg.lambda_metric,order:9}),MT1=directedR487Metric(packet.metricData,{eta:1,lambda:cfg.lambda_metric,order:9}),TT=runtime.times.at(-1),
  fd=openSync(join(directory,'ritz-coefficients.bin'),'w'),meta=[],stats=Array(8).fill(0),
  LC0=lockedResponse?directedR487Metric(packet.metricData,{eta:0,lambda:0,order:9}):null,LC1=lockedResponse?directedR487Metric(packet.metricData,{eta:0,lambda:1,order:9}):null,
  fAbs=1.885e-9,FUP=2.7927e-8,analytic=lockedResponse?[40,8,48,110,3,1700,420,86]:[18,3,20,45,1.33,850,210,43],wpref=Bfrom(div(scale(I(nm.A),-2),I(nm.reference)));
 const start=Date.now();
 const visitor=visitFinalPhysicalTimeModels(runtime,packet.metricData,{timeOrder:observeLoad?8:4,withResidual:!!observeLoad,onProgress:o=>{if(o.cells&&o.cells%1000===0)console.log('RITZ_CERTIFIED_COEFFICIENT_PROGRESS '+JSON.stringify(o));},visit(l,r,fs){
  if(observeLoad)observeLoad(l,r,fs,pr);
  if(observeAux)observeAux(l,r,fs,pr);
  const flags=fs.metricPiece,mt=gTime(flags.model,MT0,MT1),H=fc9(l,r).map(a=>B.fromIntervals([a.value,a.slope],a.error)),
   fields=[fs.v,fs.p,fs.va,fs.Bss,fs.Bst,fs.Btt,fs.W].map(a=>sampleAngularTimeModel(a,pr.basis,O)),K=shape(fs.K),k=shape(fs.k),wi=shape(fs.wi2),w2=B.inverse(wi),
   interval=[I(l)[0],I(r)[1]],chi=Bfrom(mul(step(scale(sub(interval,I('.25')),4)),step(scale(sub(sub(I(TT),I('.25')),interval),4)))),
   out=new Float64Array(8*(M+1)*(O+2)),sumabs=new Float64Array(out.length),chunk=M+1;
  for(let i=0;i<=half;i++){
   const[v,p,a,X,Y,C,W]=fields.map(z=>sample(z,i)),iq=B.sqrtInverse(W),fac=B.multiply(iq,B.multiply(iq,iq)),area=B.multiply(w2,fac),D=B.multiply(C,fac),S=B.scale(B.multiply(Y,fac),-1),
    G=addError(B.multiply(X,fac),2e-8),V=addError(B.scale(B.multiply(k,fac),2),7e-8),
    fG=addError(B.scale(B.multiply(area,B.add(B.add(X,C),B.scale(B.multiply(K,v),2))),-2),7e-7),
    fdv=B.scale(B.multiply(fac,B.subtract(B.multiply(p,C),B.multiply(a,Y))),-1);
   let h=bval(-nm.center);for(let j=0;j<H.length;j++)h=B.add(h,B.multiply(H[j],pr.cosH[i][j]));
   const sv=B.multiply(W,iq),vi=B.inverse(v),
    kw=B.scale(B.multiply(B.multiply(B.multiply(B.multiply(w2,sv),B.multiply(vi,vi)),wpref),B.multiply(chi,tanhBall(h))),.25);
   const rows=lockedResponse?[...lockedControlRows(B,{v,p,a,X,M:Y,C,W,K,k,w2},l<4.58178&&r>2.13175),kw]:[D,S,G,V,B.scale(iq,-1),fG,fdv,kw];
   for(let k=0;k<rows.length;k++){
    const a=rows[k],ws=pr.weights[k===1?1:0][i],norm=B.norm(a);
    for(let j=0;j<=M;j++){
     const [t,e]=ws[j],off=(k*chunk+j)*(O+2);for(let p=0;p<=O;p++){const z=t*a.c[p];out[off+p]+=z;sumabs[off+p]+=Math.abs(z);}
     out[off+O+1]+=up(Math.abs(t)*a.e+e*norm);
    }
   }
  }
  for(let k=0;k<8;k++)for(let j=0;j<=M;j++){
   const off=(k*chunk+j)*(O+2);let total=out[off+O+1]*(1+4e-13)+1e-285;
   for(let p=0;p<=O;p++)total=plus(total,prod(sumabs[off+p],4e-13));
   out[off+O+1]=plus(total,prod(analytic[k],pr.alias[j]));stats[k]=Math.max(stats[k],out[off+O+1]);
  }
  writeArray(fd,out);meta.push({l,r,t:mt,lambda:lockedResponse?gTime(flags.model,LC0,LC1):null,index:meta.length});
 }});
 closeSync(fd);
 let g=Z,gl=Z;const ordered=meta.slice().sort((a,b)=>a.l-b.l),clock=[];
 for(const x of ordered){
  const{c,error,h}=x.t,pr=Array.from({length:c.length+1},()=>Z);
  for(let j=1;j<pr.length;j++)pr[j]=scale(mul(h,c[j-1]),1,j);
  let atLeft=Z;for(let j=1;j<pr.length;j++)atLeft=add(atLeft,j%2?neg(pr[j]):pr[j]);pr[0]=sub(g,atLeft);
  const er=mul(scale(h,2),error);let gr=Z;for(let j=0;j<c.length;j+=2)gr=add(gr,scale(mul(h,c[j]),2,j+1));g=add(g,add(gr,sym(er)));
  const shape=(all,fee)=>{const z=B.fromIntervals(all.map(toFloat),toFloat(fee)[1]);return [...z.c,z.e];};
  const entry=[x.l,x.r,x.index,...shape(c,error),...shape(pr,er)];
  if(x.lambda){
   const z=x.lambda,lp=Array.from({length:z.c.length+1},()=>Z);let lv=Z,li=Z;
   for(let j=1;j<lp.length;j++){lp[j]=scale(mul(z.h,z.c[j-1]),1,j);lv=add(lv,j%2?neg(lp[j]):lp[j]);if(j%2)li=add(li,scale(lp[j],2));}
   lp[0]=sub(gl,lv);const le=mul(scale(z.h,2),z.error);gl=add(gl,add(li,sym(le)));entry.push(...shape(z.c,z.error),...shape(lp,le));
  }
  clock.push(entry);
 }
 writeFileSync(join(directory,'ritz-clock.json'),JSON.stringify(clock));
 const data={state:packet.stateSha256,time:packet.timesSha256,raw:packet.fileSha256,mode:M,half,order:O,leaves:ordered.length,completeCoefficientError:stats,
  amplitudeLogEnd:toFloat(g),seconds:(Date.now()-start)/1000,meridian:visitor.metricPrimitive,analytic,realF:fAbs,stripF:FUP};
 console.log('RITZ_CERTIFIED_COEFFICIENTS '+JSON.stringify(data));return data;
}
if(process.argv[1]?.endsWith('R487-locked-metric-response-stream.mjs')){
 const [cache,sha,directory]=process.argv.slice(2);materialRitzCoefficients(readVerifiedPhysicalCache(cache,sha),directory,{lockedResponse:true});
}
