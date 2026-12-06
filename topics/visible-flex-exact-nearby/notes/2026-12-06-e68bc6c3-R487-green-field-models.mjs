/* A visitor for the actual final balanced C4 scalar and the exact metric.
 * Each callback receives certified full-angular Taylor models on the closed
 * real cell, with normalized time x in [-1,1]. No state arrays are published.
 */
import {I,Z,U,fromFloat,add,sub,mul,div,scale,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {angularTaylor} from './2026-12-06-e68bc6c3-R487-angular-time-model.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
export function visitFinalPhysicalTimeModels(runtime,metricData,{timeOrder=6,extraTimes=[],primitiveTolerance='1e-18',withResidual=true,onProgress=()=>{},visit}={}){
 const {state,times}=runtime;
 if(state.degree!==96||state.warp!==.43)throw Error('different final scalar');
 const D=directedR487Metric(metricData,{eta:state.gamma,lambda:state.lambda_metric??0,order:9}),
  Q=prepareDirectedMetricClock(D,Array.from(new Set([...times,...extraTimes,5.05,6])).sort((a,b)=>a-b),{tolerance:primitiveTolerance,onProgress}),
  T=angularTaylor(timeOrder),a=fromFloat(state.warp),a2=mul(a,a),den=sub(U,a2),
  J=T.fromPowers([[scale(div(add(U,a2),den),3)],[scale(div(a,den),6)]]),
  one=T.constant(1),two=T.constant(2),packet=packBalancedJets(runtime);
 let cells=0,maxK=0,maxWInv2=0;
 const balance=visitBalancedElements(packet,Q.times,(i,l,r,block)=>{
  const parent=Q.byInterval.get(l+'|'+r);if(!parent)throw Error('different scalar/metric cell');
  const m=parent.model,u=T.fromPowers([m.u],0,[m.uRemainder]),k=T.fromPowers([m.k],0,[m.kRemainder]),
   wi2=T.fromPowers([parent.reciprocal],0,[parent.reciprocalRemainder]),
   v=T.fromBernstein(block.v),p=T.fromBernstein(block.p),q=T.fromBernstein(block.q),
   va=T.product(J,T.derivative(v)),vaa=T.product(J,T.derivative(va)),pa=T.product(J,T.derivative(p)),
   up=T.product(u,p),Bss=T.subtract(T.product(T.subtract(q,up),wi2),one),
   Btt=T.subtract(T.product(T.add(vaa,up),wi2),one),Bst=T.product(T.subtract(pa,T.product(u,va)),wi2),
   W=T.subtract(T.product(two,v),T.product(wi2,T.add(T.product(p,p),T.product(va,va)))),
   K=T.product(k,wi2),
   F=withResidual?T.subtract(T.subtract(T.product(Bss,Btt),T.product(Bst,Bst)),T.product(K,W)):null;
  maxK=Math.max(maxK,T.summary(K).moments[0]);maxWInv2=Math.max(maxWInv2,T.summary(wi2).moments[0]);
  visit(l,r,{v,p,q,va,vaa,pa,u,k,wi2,K,W,Bss,Btt,Bst,F,block,metricPiece:parent,order:timeOrder});
  cells++;if(cells%100===0)onProgress({cells,total:Q.pieces.length,maxK,last:r});
 });
 return{status:'completed actual-field time-model visitor',cells,timeOrder,maxAbsPhysicalK:maxK,maxWInv2,metricPrimitive:Q.summary,balance:{L:balance.L,R:balance.R}};
}
