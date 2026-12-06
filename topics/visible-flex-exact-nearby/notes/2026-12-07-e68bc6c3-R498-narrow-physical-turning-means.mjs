/* New narrow physical q0 means at the two exact turning circles.
 * Uses the actual directed metric primitive, not the older broad radius oracle.
 */
import {I,Z,U,ONE,add,sub,neg,mul,div,sq,sqrt,scale,abs,exp,hull,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
const cm=(x,y)=>[sub(mul(x[0],y[0]),mul(x[1],y[1])),add(mul(x[0],y[1]),mul(x[1],y[0]))];
const cd=(x,y)=>{const d=add(sq(y[0]),sq(y[1]));return[div(add(mul(x[0],y[0]),mul(x[1],y[1])),d),div(sub(mul(x[1],y[0]),mul(x[0],y[1])),d)];};
const absolute=x=>[abs(x),abs(x)],a=I(.43),den=sub(U,sq(a)),
 base=scale(div(add(U,sq(a)),den),3),swing=scale(div(a,den),3);
function derivative(q,oddInput){
 const odd=!oddInput,r=q.map((z,j)=>scale(z,odd?-j:j)),out=Array.from({length:q.length+1},()=>Z);
 for(let j=0;j<r.length;j++){
  out[j]=add(out[j],mul(base,r[j]));if(odd&&j===0)continue;
  const z=mul(swing,r[j]);out[j+1]=add(out[j+1],z);
  if(!odd||j!==1)out[Math.abs(j-1)]=add(out[Math.abs(j-1)],z);
 }
 return out;
}
function rootsOfUnity(N){
 if(N<4||(N&(N-1)))throw Error('dyadic angular size required');
 let c=Z,s=U;for(let n=4;n<N;n*=2){const old=c;c=sqrt(scale(add(U,old),1,2));s=sqrt(scale(sub(U,old),1,2));}
 const q=N/4,first=[];let z=[U,Z];for(let j=0;j<q;j++){first.push(z);z=cm(z,[c,s]);}
 return Array.from({length:N},(_,j)=>{const r=first[j%q];switch(Math.floor(j/q)){case 0:return r;case 1:return[neg(r[1]),r[0]];case 2:return[neg(r[0]),neg(r[1])];case 3:return[r[1],neg(r[0])];}});
}
function coefficientHull(row){
 let lo=row[0][0],hi=row[0][1];
 for(const x of row){if(x[0]<lo)lo=x[0];if(x[1]>hi)hi=x[1];}
 return [lo<<32n,hi<<32n];
}
function stripNorm(q){let s=Z;for(let j=0;j<q.length;j++)s=add(s,mul(absolute(q[j]),exp(scale(I('.045'),j))));return s;}
export function pricePhysicalQ0Circle(v,p,w,u,{nodes=4096}={}){
 const va=derivative(v,false),vaa=derivative(va,true),D=Math.max(v.length,p.length,vaa.length),
  wi=div(U,sq(w)),tab=rootsOfUnity(nodes);
 let mean=Z,Wlower=null,blower=null;
 for(const r of tab){
  const y=cd([sub(r[0],a),r[1]],[sub(U,mul(a,r[0])),neg(mul(a,r[1]))]);
  let z=[U,Z],V=Z,P=Z,A=Z,AA=Z;
  for(let j=0;j<D;j++){
   if(j<v.length)V=add(V,mul(v[j],z[0]));
   if(j<p.length)P=add(P,mul(p[j],z[0]));
   if(j<va.length)A=add(A,mul(va[j],z[1]));
   if(j<vaa.length)AA=add(AA,mul(vaa[j],z[0]));
   z=cm(z,y);
  }
  const W=sub(scale(V,2),mul(wi,add(sq(P),sq(A)))),
   b=sub(U,mul(wi,add(AA,mul(u,P))));
  if(W[0]<=0n||b[0]<=0n)throw Error('real turning type failed');
  Wlower=Wlower===null?W[0]:W[0]<Wlower?W[0]:Wlower;
  blower=blower===null?b[0]:b[0]<blower?b[0]:blower;
  mean=add(mean,div(mul(w,b),sqrt(W)));
 }
 mean=div(mean,I(nodes));
 // Global R496 proves Re W>.56890833 on the complete physical strip .017.
 // Its Mobius image is contained in the rational y strip .045.
 const bSup=add(U,mul(wi,add(stripNorm(vaa),mul(absolute(u),stripNorm(p))))),
  M=div(mul(w,bSup),sqrt(I('.56890833'))),
  z=exp(scale(I('.017'),-nodes)),alias=div(scale(mul(M,z),2),sub(U,z)),
  result=add(mean,[-alias[1],alias[1]]);
 return {q0:result,receipt:{q0:toFloat(result),q0Integer:result.map(String),fractionBits:160,nodes,
  completePhysicalStrip:'.017',rationalPullbackStrip:'.045',analyticHeightUpper:toFloat(M)[1],
  aliasFeeUpper:toFloat(alias)[1],sampleMean:toFloat(mean),
  gridWLower:toFloat([Wlower,Wlower])[0],gridMinusBttLower:toFloat([blower,blower])[0]}};
}
export function priceNarrowTurningMeans(runtime,metricData,rootReceipt,{nodes=4096,onProgress=()=>{}}={}){
 const {state,times}=runtime;
 if(rootReceipt.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||
   state.gamma!==rootReceipt.eta||state.lambda_metric!==rootReceipt.lambdaMetric)throw Error('different physical root/metric input');
 const roots=rootReceipt.roots.map(r=>[BigInt(r.lowerQ160),BigInt(r.upperQ160)]),
  windows=roots.map(r=>[Number(r[0])/2**160-4e-15,Number(r[1])/2**160+4e-15]);
 for(let k=0;k<2;k++)if(I(windows[k][0])[1]>roots[k][0]||I(windows[k][1])[0]<roots[k][1])throw Error('root outside dyadic window');
 const metric=directedR487Metric(metricData,{eta:state.gamma,lambda:state.lambda_metric,order:9}),
  clock=prepareDirectedMetricClock(metric,Array.from(new Set([...times,...windows.flat(),5.05,6])).sort((a,b)=>a-b),
   {tolerance:'1e-18',onProgress:p=>onProgress({stage:'new exact root radii',...p})}),
  packet=packBalancedJets(runtime),out=[null,null];
 visitBalancedElements(packet,clock.times,(index,l,r,c)=>{
  for(let k=0;k<2;k++){
   if(I(l)[1]>roots[k][0]||I(r)[0]<roots[k][1])continue;
   if(out[k])throw Error('duplicate root-containing element');
   const piece=clock.byInterval.get(l+'|'+r);if(!piece)throw Error('root metric/scalar clocks differ');
   const m=piece.model,variation=mul(m.h,add(absolute(m.range.u[0]),absolute(m.flatUError))),
    logw=add(piece.logCenter,[-variation[1],variation[1]]),w=exp(logw),
    u=rootReceipt.roots[k].uIntervalQ160.map(BigInt),
    price=pricePhysicalQ0Circle(c.v.map(coefficientHull),c.p.map(coefficientHull),w,u,{nodes});
   out[k]={side:k?'north':'south',rootWindow:[l,r],rootQ160:roots[k].map(String),
    physicalW:toFloat(w),physicalLogW:toFloat(logw),physicalU:toFloat(u),...price.receipt};
   onProgress({stage:'new physical root mean complete',side:out[k].side,q0:out[k].q0});
  }
 });
 if(out.some(x=>!x))throw Error('one true root was not covered');
 return {status:'directed complete physical turning means with the exact metric primitive',
  stateSha256:rootReceipt.stateSha256,timesSha256:'86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8',
  metricPrimitive:clock.summary,bounds:out,scope:'new q0 means only; fixed true field and both genuine roots, no complete return or nonlinear zero'};
}
