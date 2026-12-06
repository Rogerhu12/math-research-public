import {profileIntegrationPrimitives} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-coordinate-intervals.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
import * as Time from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,exp,toFloat}=Time;
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';

export function opticalNeighborPrices(A){
 const {I,U,add,sub,mul,scale,div,exp,sqrt,toFloat}=A,e=I('.00001'),ex=exp(scale(e,2)),del=sub(ex,U),
  W=I('7.002'),K=I('9.582'),A0=I('8.152'),C0=I('7.525'),M=I('1.141'),H=I('2.21212'),
  d=mul(e,I('4.51104')),m=mul(e,I('1.51202')),base=add(I('.000000001885'),I('.00000019164')),
  det=add(mul(add(A0,C0),d),add(scale(mul(M,m),2),add(mul(d,d),mul(m,m)))),
  omega=add(mul(e,I('6.04602')),mul(scale(add(H,e),2),del)),changed=mul(exp(scale(e,4)),add(base,add(det,add(mul(K,omega),mul(e,add(W,omega)))))),
  bTransfer=add(I('.01474801'),add(mul(ex,d),mul(del,A0))),kFee=mul(e,mul(I('1.722'),I('1.722'))),uFee=add(I('.000061757'),mul(e,I('1.722')));
 if(changed[1]>=I('.0023')[0]||bTransfer[1]>=I('.0151')[0]||kFee[1]>=I('.0000301')[0]||uFee[1]>=I('.00008')[0])throw Error('coefficient budget');
 return {gauss:toFloat(changed)[1],diagonalHessian:toFloat(bTransfer)[1],kFee:toFloat(kFee)[1],uFee:toFloat(uFee)[1],actionLossUpper:toFloat(mul(I('1.561'),sqrt(I('.0000301'))))[1]};}

export function uniformPhysicalTwist(nodes,clock,metric,options={}){
 const {box,plus,minus,times,divi,square,sqrtR,down,up,hullR,absmax,widen,rowsOf,trigs,unhexR}=profileIntegrationPrimitives(),
  ts=clock.nodes.map(unhexR),WS=supportMetricLadder(metric),N=options.angularSectors||32,PI=[3.141592653589792,3.141592653589795],
  tabs=Array.from({length:N},(_,i)=>trigs(down(PI[0]*i/(3*N)),up(PI[1]*(i+1)/(3*N)),32)),
  shift=box(4.631767316312726),L=[4.671217,4.671620],R=[6.230719,6.231123],zero=[0,0],one=[1,1],two=[2,2],neg=x=>[-x[1],-x[0]],ex=x=>[toFloat(exp(I(x[0])))[0],toFloat(exp(I(x[1])))[1]];
 const clip=(a,b)=>{const v=[Math.max(a[0],b[0]),Math.min(a[1],b[1])];if(v[0]>v[1])throw Error('empty field box');return v;};
 if(ts.length!==848||N<8)throw Error('bad scalar reference');
 let terminal=null,band=[],qall=null;
 for(let i=0;i<847;i++){
  const tl=ts[i],th=ts[i+1],physical=plus([tl,th],shift);if(physical[1]<L[0]||physical[0]>R[1])continue;
  const phyL=plus(box(tl),shift),phyR=plus(box(th),shift),
   lo=Math.max(L[0],phyL[0]),hi=Math.min(R[1],phyR[1]),full=phyL[0]>=L[1]&&phyR[1]<=R[0],
   dt=minus(box(th),box(tl)),w0=WS(tl,th),w02=square(w0),u0=WS.u(tl,th),w=times(w0,[.9999799,1.0000201]),u=widen(u0,.00008),
   r=rowsOf(nodes,i,dt),Q=r.P.map(row=>row.slice(1).map((v,j)=>divi(times([4,4],minus(v,row[j])),dt))),
   M=[r.V,r.P,r.V,Q,r.V],der=[0,0,1,0,2],tail=M.map((mat,m)=>mat[0].map((_,b)=>{let e=0;for(let j=32;j<129;j++)e=up(e+up(absmax(mat[j][b])*(3*j)**der[m]));return e;}));
  let rate=null,bW=null,qt=null;
  for(const [co,si] of tabs){
   const v=M.map((mat,m)=>hullR(mat[0].map((_,b)=>{let s=zero;for(let j=0;j<32;j++){const a=m===2?si[j]:m===4?times([-9*j*j,-9*j*j],co[j]):co[j];s=plus(s,times(mat[j][b],a));}return widen(s,tail[m][b]);})));
   const [z,p,a,pp,aa]=v,V=times(two,widen(z,.0000401)),P=widen(divi(p,w),.0001301),A=widen(divi(a,w),.0000401),W=clip(minus(minus(V,square(P)),square(A)),[.63144,4.42428]),
    Bss=widen(minus(divi(minus(pp,times(u0,p)),w02),one),.0151),Btt=clip(widen(minus(divi(plus(aa,times(u0,p)),w02),one),.0151),[-7.526,-.3879]),
    Qphys=divi(times(w,neg(Btt)),sqrtR(W)),source=plus(divi(times(u,Bss),Btt),divi(times([-.0023,.0023],times(w,P)),times(Btt,W)));
   rate=rate?hullR([rate,source]):source;bW=bW?hullR([bW,W]):W;qt=qt?hullR([qt,Qphys]):Qphys;
  }
  if(hi>=R[0]&&lo<=R[1])terminal=terminal?hullR([qt,terminal]):qt;qall=qall?hullR([qall,qt]):qt;
  band.push({lo,hi,rate,W:bW,width:full?dt:[0,up(hi-lo)]});
 }
 let cumulative=zero,least=Infinity,largest=0,exponentRange=zero,largestW=0;
 for(let j=band.length-1;j>=0;j--){const b=band[j],term=times(b.rate,b.width),prefix=plus(cumulative,hullR([zero,term])),weight=divi(ex(prefix),b.W);least=Math.min(least,weight[0]);largest=Math.max(largest,weight[1]);exponentRange=hullR([exponentRange,prefix]);largestW=Math.max(largestW,b.W[1]);cumulative=plus(cumulative,term);}
 const action=minus(box(.64694512646),times(box(1.561),box(.005487))),twist=divi(times(action,[least,least]),terminal),
  actionUpper=times(box(1.561),sqrtR(box(9.551))),upperBound=divi(times(actionUpper,[largest,largest]),terminal);
 if(!(twist[0]>.2219977 && upperBound[1]<11.224))throw Error('pointwise constant-column budget');
 return {coefficientPrices:opticalNeighborPrices(Time),stateSha256:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',coveredParents:band.length,angularSectors:N,
  turnWindows:[L,R],newActionLower:action[0],BssAndBttAbsoluteTransfer:.0151,physicalResidualBound:.0023,
  positiveFootFluxExponent:exponentRange,weightedReciprocalW:[least,largest],unionQ:qall,terminalQ:terminal,
  uniformPhysicalFootSlopeLower:twist[0],uniformNormalizedFootSlopeLower:down(3*twist[0]),uniformPhysicalFootSlopeUpper:upperBound[1]};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-uniform-physical-one-foot-twist.mjs')){
 const {readFile}=await import('node:fs/promises'),read=async n=>JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-'+n,import.meta.url),'utf8')),
 [nodes,clock,metric]=await Promise.all([readScalarNodes(),read('amplitude-scalar-witness-R487-848-clock.json'),read('amplitude-frozen-conformal-metric-data.json')]);console.log(JSON.stringify(uniformPhysicalTwist(nodes,clock,metric),null,2));}
