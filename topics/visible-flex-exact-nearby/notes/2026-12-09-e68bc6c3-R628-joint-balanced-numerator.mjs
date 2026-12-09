/* Genuine balanced R497 physical jets for a joint nonlinear density measurement. */
import {closeSync,openSync,readFileSync,writeFileSync,writeSync} from 'node:fs';
import {join} from 'node:path';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {I,Z,U,add,sub,mul,div,scale,abs,fromFloat,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {bernsteinTimePowers} from './2026-12-06-e68bc6c3-R487-angular-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {certifiedPhysicalBasis} from './2026-12-06-e68bc6c3-R487-certified-physical-angular-dft.mjs';
import {cosine,integer,deriv,linear,product,physicalFields,coeff} from './2026-12-07-e68bc6c3-R570-packed-signed-forcing.mjs';
import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';
const [cache,dir,list]=process.argv.slice(2);
const clockOnly=list==='--amplitude-clock';
const names=clockOnly?[]:list?JSON.parse(readFileSync(list)):['south','north'];
const trials=names.map(side=>JSON.parse(readFileSync(join(dir,side,'physical-trial.json'))));
const packet=readBalancedMeridianInput(cache),packetJets=packet.jets,times=packetJets.times,state=packet.cutState;
const met=directedR487Metric(packet.metricData,{eta:state.gamma,lambda:state.lambda_metric,order:12});
const extra=[...trials.flatMap(t=>t.edges),5.05,6,...times];
const partition=[...new Set(extra)].sort((a,b)=>a-b);
let column=null;
if(clockOnly){
 // u is affine in eta. Computing the difference of two directed models on
 // precisely the same clock retains the four flat-switch value/tail prices.
 const c0=directedR487Metric(packet.metricData,{eta:0,lambda:0,order:12});
 const c1=directedR487Metric(packet.metricData,{eta:1,lambda:0,order:12});
 const columnMetric={...c0,model(l,r){
  const a=c0.model(l,r),b=c1.model(l,r),plus=(x,y)=>add([0n,abs(x)],[0n,abs(y)]);
  return {...a,u:a.u.map((x,i)=>sub(b.u[i],x)),uRemainder:plus(a.uRemainder,b.uRemainder),
    flatUError:plus(a.flatUError,b.flatUError),range:{...a.range,u:a.range.u.map((x,i)=>sub(b.range.u[i],x))}};
 }};
 column=prepareDirectedMetricClock(columnMetric,partition,{tolerance:'1e-23'});
 const selected=column.pieces;
 // g is the original eta log-w derivative with its southern zero. The
 // logarithmic primitive driver starts at -4, including for a synthetic u.
 const co=selected.map(z=>({l:z.a,r:z.b,gt:z.model.u.map(toFloat),gtR:toFloat(z.model.uRemainder)[1],
   g:[toFloat(add(z.logCenter,I(4))),...z.model.u.map((x,j)=>toFloat(scale(mul(z.model.h,x),1,j+1)))],
   gR:toFloat(mul(z.model.h,[0n,abs(z.model.uRemainder)]))[1]}));
 writeFileSync(join(dir,'true-amplitude-clock.json'),JSON.stringify(co));
 console.log('DIRECT_AMPLITUDE_PRIMITIVE',co.length,column.summary);process.exit(0);
}
const cstarts=list?JSON.parse(readFileSync(join(dir,'true-amplitude-clock.json'))).filter(z=>trials.some(t=>z.l<t.span[1]&&t.span[0]<z.r)).flatMap(z=>[z.l,z.r]):[];
const mt=prepareDirectedMetricClock(met,[...new Set([...partition,...cstarts])].sort((a,b)=>a-b),{tolerance:'1e-24'});
const A=pairedFieldPrimitives(), ratio=(x,n)=>A.div(x,A.I(n));
packetJets.originalControls=i=>{
 const h=A.sub(A.as(times[i+1]),A.as(times[i])),d1=ratio(h,5),d2=ratio(A.sq(h),20),e=packetJets.e;
 return Array.from({length:e},(_,j)=>{const k=3*(i*e+j),g=packetJets.jets,q=A.as(g[k]),r=A.as(g[k+3*e]),
  a=A.mul(d1,A.as(g[k+1])),b=A.mul(d1,A.as(g[k+3*e+1])),c=A.mul(d2,A.as(g[k+2])),d=A.mul(d2,A.as(g[k+3*e+2]));
  return [q,A.add(q,a),A.add(A.add(q,A.scalar(a,2)),c),A.add(A.sub(r,A.scalar(b,2)),d),A.sub(r,b),r];});
};

const O=12, N=4096, a=fromFloat(state.warp),a2=mul(a,a),den=sub(U,a2);
const jy=cosine([[scale(div(add(U,a2),den),3)],[scale(div(a,den),6)]]);
const fd=openSync(join(dir,'reference.bin'),'w'),pieces=[];let offset=0,maxOrder=0;
function append(v){const b=Buffer.from(v.buffer,v.byteOffset,v.byteLength);let w=0;while(w<b.length){const n=writeSync(fd,b,w,b.length-w);if(!n)throw Error('truncated numeric stream');w+=n;} const old=offset;offset+=b.length;return old;}
function field(v,odd=false){
 const m=v.m,c=new Float64Array((O+1)*(m+1));let e=v.err;
 for(let t=0;t<=v.t;t++)for(let j=0;j<=m;j++){
  const plus=coeff(v,t,j),v0=j?(odd?plus-coeff(v,t,-j):plus+coeff(v,t,-j)):plus;
  if(t>O){e+=v0<0n?-v0:v0;continue;}
  c[t*(m+1)+j]=Number(v0)*2**-136;
  // The actual center is dyadic Q136. Include its exact conversion discrepancy.
  const u=fromFloat(c[t*(m+1)+j]),aa=v0*(1n<<24n)-u[0],bb=u[1]-v0*(1n<<24n);
  e+=((aa>bb?aa:bb)+(1n<<24n)-1n)>>24n;
 }
 maxOrder=Math.max(m,maxOrder);
 return [append(c),m,Number(e)*2**-136*(1+1e-15)+1e-150,Number(odd)];
}
try{
 visitBalancedElements(packetJets,mt.times,(i,l,r,v)=>{
  if(!trials.some(t=>l>=t.span[0]&&r<=t.span[1]))return;
  const h=mt.byInterval.get(l+'|'+r);if(!h)throw Error('shared clock');
  const vv=v.v.map(bernsteinTimePowers),pp=v.p.map(bernsteinTimePowers);
  const z=cosine(vv),p=cosine(pp),q=cosine(v.q.map(bernsteinTimePowers)),vy=cosine(vv,[],1),py=cosine(pp,[],1),vyy=cosine(vv,[],2);
  const wi=cosine([h.reciprocal],[h.reciprocalRemainder]),u=cosine([h.model.u],[h.model.uRemainder]),k=cosine([h.model.k],[h.model.kRemainder]);
  const va=product(jy,vy),pa=product(jy,py),up=product(u,p);
  const aa=product(jy,linear(product(jy,vyy),product(deriv(jy,-1),vy),-1n));
  const X=linear(product(wi,linear(q,up,-1n)),integer(1),-1n);
  const C=linear(product(wi,linear(aa,up)),integer(1),-1n);
  const Mh=product(wi,linear(pa,product(u,va),-1n));
  const {F,W}=physicalFields(z,p,q,u,k,wi,jy,{vy,py,vyy});
  pieces.push([l,r,[field(F),field(W),field(X),field(C),field(Mh,true),field(p),field(va,true),field(wi),field(u),field(k)]]);
 });
 pieces.sort((a,b)=>a[0]-b[0]);

 const base=certifiedPhysicalBasis({size:N,degree:maxOrder,warp:state.warp});
 const spec=(basis,fields,degree)=>Object.fromEntries(fields.map(n=>[n,Array.from({length:degree+1},(_,i)=>append(basis[n][i]))]));
 const basis=spec(base,['C','S'],maxOrder),rad=[Array.from(base.ce),Array.from(base.se)];
 const physical={C:[],S:[]};const pr=[];
 for(let j=0;j<=354;j++){
  const co=new Float64Array(N),si=new Float64Array(N);let er=0;
  for(let k=0;k<N;k++){const z=(j*k)%N;co[k]=base.wr[z];si[k]=-base.wi[z];er=Math.max(er,base.we[z]);}
  physical.C.push(append(co));physical.S.push(append(si));pr.push(er);
 }
 for(const [i,t] of trials.entries()){
  const [L,R]=t.span,active=pieces.filter(p=>p[0]>=L&&p[1]<=R);
  if(!active.length||active[0][0]!==L||active.at(-1)[1]!==R||active.some((v,i)=>i&&active[i-1][1]!==v[0]))throw Error('partial pilot interval');
  writeFileSync(join(dir,names[i],'reference.json'),JSON.stringify({pieces:active,N,O,basis,rad,physical,pr,bytes:offset,state:packet.stateSha256}));
  console.log('JOINT_BALANCED_JETS',JSON.stringify({L,R,leaves:active.length,O,N,maxOrder,bytes:offset,clock:mt.summary}));
 }
}finally{closeSync(fd);}
