import {closeSync,openSync,statSync,readFileSync,writeFileSync,writeSync} from 'node:fs';
import {join} from 'node:path';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {I,fromFloat,add,sub,mul,div,scale,U} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {bernsteinTimePowers} from './2026-12-06-e68bc6c3-R487-angular-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {physicalGalerkinWeights} from './2026-12-06-e68bc6c3-R487-low-schur-true-physical-projection.mjs';
import {certifiedPhysicalBasis} from './2026-12-06-e68bc6c3-R487-certified-physical-angular-dft.mjs';
import {timeBallAlgebra,upper} from './2026-12-06-e68bc6c3-R487-green-time-ball.mjs';
import {sampleAngularTimeModel} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {cosine,physicalFields,output} from './2026-12-07-e68bc6c3-R570-packed-signed-forcing.mjs';
import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';
const [cache,dir,sh,co,oldDir,mode]=process.argv.slice(2),shard=Number(sh),count=Number(co);
if(!Number.isInteger(shard)||!Number.isInteger(count)||shard<0||shard>=count)throw Error('invalid shard');
const high=mode==='25..46';
if(mode&&!high||high&&!oldDir)throw Error('unknown material coefficient range or missing parent clock');
const start=high?25:0,tag=high?'tail-':'packed-';
const balanced=statSync(cache).isDirectory()?readBalancedMeridianInput(cache):null;
const packet=balanced??readVerifiedPhysicalCache(cache,'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
const runtime=balanced?null:packet.makeRuntime();
const state=balanced?.cutState??runtime.state,times=balanced?.jets.times??runtime.times,O=8,half=512,E=high?22:25,B=timeBallAlgebra(O);
const metric=directedR487Metric(packet.metricData,{eta:state.gamma,lambda:state.lambda_metric,order:9});
const partition=Array.from(times);partition.push(5.05,6);
let blocks=null,oldData,accepted=0,computed=0;
if(high){
 const rows=JSON.parse(readFileSync(join(oldDir,'packed-'+shard+'.json'),'utf8'));
 blocks=rows.map(a=>{partition.push(a[0],a[1]);return {a,depth:1,seen:false};}).sort((a,b)=>a.a[0]-b.a[0]);
 for(let i=1;i<blocks.length;i++)if(blocks[i-1].a[1]!==blocks[i].a[0])throw Error('parent cells are not contiguous');
}else if(oldDir){
 const read=n=>readFileSync(join(oldDir,'packed-'+shard+n)),rows=JSON.parse(read('.json').toString()),raw=read('.bin');
 if(raw.length!==rows.length*E*(O+2)*8)throw Error('incomplete parent data');
 oldData=new Float64Array(raw.buffer,raw.byteOffset,raw.length/8);const target=1.5e-17;
 blocks=rows.map((a,i)=>{let price=0;for(let j=0;j<E;j++){const e=oldData[(i*E+j)*(O+2)+O+1];price+=e*e/((j?.5:1)*(1+9*j*j));}
  const depth=Math.min(5,Math.max(0,Math.ceil(Math.log2(Math.sqrt(price)/target)/7)));
  const n=2**depth;partition.push(a[0],a[1]);for(let j=1;j<n;j++)partition.push(a[0]+(a[1]-a[0])*j/n);
  return {a,i,depth,seen:false};}).sort((a,b)=>a.a[0]-b.a[0]);
}
const mt=prepareDirectedMetricClock(metric,[...new Set(partition)].sort((a,b)=>a-b),{tolerance:oldDir?'1e-24':'1e-18'});
if(!oldDir&&mt.pieces.length!==11906)throw Error('original material time partition');
const geo=certifiedPhysicalBasis({size:half*2,degree:195,warp:0}),N=half+1,cut=v=>v.map(a=>a.subarray(0,N));
const basis={...geo,size:N,C:cut(geo.C),S:cut(geo.S)},pr=physicalGalerkinWeights(48,half,'.045'),weights=[],qt=1n<<128n;
for(let i=0;i<N;i++){const node=Array.from({length:N},(_,k)=>k===i?[qt,qt]:[0n,0n]);weights.push(pr.project(node,0n,false).slice(start,start+E).map(z=>{
 const l=Number(z[0])/2**128,h=Number(z[1])/2**128,m=(l+h)/2;
 return [m,upper(Math.max(m-l,h-m)+3e-16*(Math.abs(m)+Math.abs(l)+Math.abs(h))+1e-36)];
}));}
const alias=pr.tailQ128.slice(start,start+E).map(v=>upper(Number(v)/2**128*(1+1e-15)+1e-35)),a=fromFloat(state.warp),a2=mul(a,a),den=sub(U,a2);
const J=cosine([[scale(div(add(U,a2),den),3)],[scale(div(a,den),6)]]);
const Y=v=>cosine(v.map(bernsteinTimePowers));
const pt=(s,i)=>B.make(s.powers.map(v=>v[i]),s.error),fd=openSync(join(dir,tag+shard+'.bin'),'w'),head=[];
const packetJets=balanced?.jets??packBalancedJets(runtime);
const A=pairedFieldPrimitives(), ratio=(x,n)=>A.div(x,A.I(n));
packetJets.originalControls=i=>{
 const h=A.sub(A.as(times[i+1]),A.as(times[i])),d1=ratio(h,5),d2=ratio(A.sq(h),20),e=packetJets.e;
 return Array.from({length:e},(_,j)=>{const k=3*(i*e+j),g=packetJets.jets,q=A.as(g[k]),r=A.as(g[k+3*e]),
  a=A.mul(d1,A.as(g[k+1])),b=A.mul(d1,A.as(g[k+3*e+1])),c=A.mul(d2,A.as(g[k+2])),d=A.mul(d2,A.as(g[k+3*e+2]));
  return [q,A.add(q,a),A.add(A.add(q,A.scalar(a,2)),c),A.add(A.sub(r,A.scalar(b,2)),d),A.sub(r,b),r];});
};
let ordinal=0,peak=0,low=0,worst,pre=0;
const lo=Math.floor(mt.pieces.length*shard/count),hi=Math.floor(mt.pieces.length*(shard+1)/count);
try{
 visitBalancedElements(packetJets,mt.times,(i,l,r,v)=>{
  const k=ordinal++;
  if(oldDir){
   let low=0,high=blocks.length;while(low<high){const mid=(low+high)>>1;if(blocks[mid].a[0]<=l)low=mid+1;else high=mid;}
   const b=blocks[low-1];if(!b||b.a[0]>l||r>b.a[1])return;
   if(!b.depth){
    if(!b.seen){b.seen=true;accepted++;head.push(b.a);
     const data=oldData.subarray(b.i*E*(O+2),(b.i+1)*E*(O+2));emit(data);}
    return;
   }
   b.seen=true;
  }else if(k<lo||k>=hi)return;
  computed++;
  const h=mt.byInterval.get(l+'|'+r);if(!h)throw Error('changed scalar/metric clock');
  const m=h.model,wi=cosine([h.reciprocal],[h.reciprocalRemainder]),u=cosine([m.u],[m.uRemainder]),kk=cosine([m.k],[m.kRemainder]);
  const vv=v.v.map(bernsteinTimePowers),pp=v.p.map(bernsteinTimePowers),M=physicalFields(cosine(vv),cosine(pp),Y(v.q),u,kk,wi,J,
    {vy:cosine(vv,[],1),py:cosine(pp,[],1),vyy:cosine(vv,[],2)});
  const WF=output(M.F,O),WW=output(M.W,O),wout=output(wi,O),uout=output(u,O);
  const F=sampleAngularTimeModel(WF,basis,O),W=sampleAngularTimeModel(WW,basis,O),
   bs=m=>B.fromIntervals(m.l.map((a,k)=>[a[0],m.h[k][0]]),m.error[0]),
   wic=bs(wout),uc=bs(uout),wsq=B.inverse(wic),out=new Float64Array(E*(O+2)),absS=new Float64Array(out.length),er=new Float64Array(E);
  for(let v=0;v<N;v++){const a=B.sqrtInverse(pt(W,v)),f=B.multiply(pt(F,v),B.multiply(wsq,B.multiply(a,B.multiply(a,a)))),nf=B.norm(f);
   for(let j=0;j<E;j++){const[c,fee]=weights[v][j],off=j*(O+2);for(let h=0;h<=O;h++){const z=c*f.c[h];out[off+h]+=z;absS[off+h]+=Math.abs(z);}
    er[j]=upper(er[j]+upper(Math.abs(c)*f.e+fee*nf));}
  }
  for(let j=0;j<E;j++){let b=upper(er[j]*(1+4e-13)+upper(2e-7*alias[j]));for(let p=0;p<=O;p++)b=upper(b+upper(4e-13*absS[j*(O+2)+p]));out[j*(O+2)+O+1]=b;}
  peak=Math.max(peak,out[O+1]);pre=Math.max(pre,WF.error[0]);low+=(r-l)*out[O+1]**2;
  if(peak===out[O+1])worst=[l,r,WF.error[0],F.error,ww(wsq),out[O+1]];
  emit(out);
  head.push([l,r,B.norm(wic),B.norm(uc)]);
  if(head.length===1||head.length%500===0)console.log('PACKED_FORCE_PROGRESS',JSON.stringify({shard,k,l,worst,meanRadiusSquared:low,peak}));
 });}finally{closeSync(fd);}
function emit(out){const bytes=Buffer.from(out.buffer,out.byteOffset,out.byteLength);
 for(let w=0;w<bytes.length;){const n=writeSync(fd,bytes,w,bytes.length-w);if(n<=0)throw Error('incomplete projection stream');w+=n;}}
function ww(q){return B.norm(q)}
if(ordinal!==mt.pieces.length||(oldDir?blocks.some(b=>!b.seen):head.length!==hi-lo))throw Error('incomplete meridian');
writeFileSync(join(dir,tag+shard+'.json'),JSON.stringify(head));
console.log('PACKED_SIGNED_FORCE',JSON.stringify({state:packet.stateSha256,clock:packet.timesSha256,firstMode:start,lastMode:start+E-1,shard,lo,hi,pre,peak,accepted,computed,meanL2:Math.sqrt(low),worst}));
