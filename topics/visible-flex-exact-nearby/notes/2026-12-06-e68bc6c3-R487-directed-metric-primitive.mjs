/* Exact primitive accumulation and reciprocal metric Taylor models.
 * Only source and short summaries belong in git; this clock is temporary.
 */
import {ONE,I,Z,U,fromFloat,add,sub,neg,mul,div,scale,abs,hull,exp,jets,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {MetricSplit} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
const norm=a=>[0n,abs(a)],sym=a=>[-abs(a),abs(a)];
export function prepareDirectedMetricClock(metric,times,{tolerance='1e-18',maxLeaves=200000,onProgress=()=>{},keepModel=()=>true}={}){
 const N=metric.order,J=jets(N),tol=I(tolerance),S=metric.southJoin,
  shifts=metric.cuts.map(x=>{const q=add(x,S);return Number((q[0]+q[1])>>1n)/2**160;}),
  clock=Array.from(new Set([...times,...shifts.filter(x=>x>times[0]&&x<times.at(-1))])).sort((a,b)=>a-b),
  pieces=[];let LW=I(-4),rejected=0,maxPrimitiveLocalWidth=0;
 function integrals(m){
  let half=Z,whole=Z;for(let j=0;j<N;j++){half=add(half,scale(mul(m.h,m.u[j]),j%2?-1:1,j+1));if(j%2===0)whole=add(whole,scale(mul(m.h,m.u[j]),2,j+1));}
  const rem=add(div(norm(m.range.u[N]),I(N+1)),m.flatUError),error=mul(m.h,rem);
  return{half:add(half,sym(error)),whole:add(whole,sym(scale(error,2)))};
 }
 function append(a,b,depth){
  if(depth>45||pieces.length>maxLeaves)throw Error('metric subdivision budget');
  let m,q;try{m=metric.model(sub(fromFloat(a),S),sub(fromFloat(b),S));q=integrals(m);}catch(e){if(!(e instanceof MetricSplit))throw e;}
  const width=q?q.whole[1]-q.whole[0]:null,allowed=mul(tol,sub(fromFloat(b),fromFloat(a)))[1]*2n;
  if(!q||width>allowed){const c=(a+b)/2;if(c===a||c===b)throw Error('unresolved exact metric seam '+a+' '+b);rejected++;append(a,c,depth+1);append(c,b,depth+1);return;}
  const centerLog=add(LW,q.half),L=J.c(centerLog),R=J.c(add(LW,mul(sub(fromFloat(b),fromFloat(a)),hull(Z,add(m.range.u[0],sym(m.flatUError))))));
  for(let j=1;j<=N;j++){L[j]=div(mul(m.h,m.u[j-1]),I(j));R[j]=div(mul(m.h,m.range.u[j-1]),I(j));}
  const flatLog=mul(m.h,m.flatUError);R[0]=add(R[0],sym(flatLog));
  const inv=J.exp(J.scale(L,I(-2))),ran=J.exp(J.scale(R,I(-2))),
   flatFee=mul(scale(flatLog,2),exp(add(neg(scale(R[0],2)),scale(flatLog,2)))),
   reciprocalRemainder=add(norm(ran[N]),flatFee);
  // All primitive increments and the physical partition are identical for every reader.
  // A range consumer may release unneeded Taylor arrays after updating the clock.
  pieces.push(keepModel(pieces.length)?{a,b,model:m,reciprocal:inv.slice(0,N),reciprocalRemainder,logLeft:LW,logCenter:centerLog}:{a,b});
  maxPrimitiveLocalWidth=Math.max(maxPrimitiveLocalWidth,Number(width)/2**160);
  LW=add(LW,q.whole);if(pieces.length%500===0)onProgress({metricLeaves:pieces.length,last:b,rejected,logWidth:Number(LW[1]-LW[0])/2**160});
 }
 for(let i=0;i+1<clock.length;i++)append(clock[i],clock[i+1],0);
 return{pieces,times:[pieces[0].a,...pieces.map(p=>p.b)],byInterval:new Map(pieces.map(p=>[p.a+'|'+p.b,p])),
  summary:{pieces:pieces.length,rejected,tolerance,maxPrimitiveLocalWidth,finalLogWidth:Number(LW[1]-LW[0])/2**160,finalLog:toFloat(LW),southJoin:toFloat(S)}};
}
