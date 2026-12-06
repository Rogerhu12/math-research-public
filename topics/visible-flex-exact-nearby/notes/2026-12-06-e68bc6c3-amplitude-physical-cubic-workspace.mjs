/** Shared exact physical clock and field restriction for both proposed transport trials. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {inverseCubicMaterialTime} from './2026-12-06-e68bc6c3-amplitude-continuous-material-trace-and-orientation.mjs';
import {cubicElementPrimitives,cubicMaterialCoordinates,cubicPhysicalElement,cubicRootSpeed,materialRootGerm,roundedMaterialTurns} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
const {ONE,I,as,add,sub,mul,div,absTop,min,max,one,scalar}=pairedFieldPrimitives(),{cosinePacket,t128}=cubicElementPrimitives(),
 pt=x=>[x,x],to160=x=>[x[0]<<32n,x[1]<<32n],double=x=>Number(x)/Number(ONE),radius=p=>p.reduce((a,b)=>a+absTop(b),0n);
export class DivideTransportCell extends Error{}
export function materialPhysicalWorkspace(runtime,metricData,T,{primitiveTolerance='1e-18',onProgress=()=>{}}={}){
 const {state,times}=runtime,turns=roundedMaterialTurns(),[tL,tR]=turns,rRight=double(tR[1]),
  m=directedR487Metric(metricData,{eta:state.gamma,lambda:state.lambda_metric??0,order:9}),pTimes=[...new Set([...times.filter(t=>t<=rRight+.05),5.05,6])].sort((a,b)=>a-b),
  D=prepareDirectedMetricClock(m,pTimes,{tolerance:primitiveTolerance,onProgress}),cut=new Map(),warp=as(state.warp),wa=mul(warp,warp),den=sub(one,wa),
  J=cosinePacket(T,[[div(scalar(add(one,wa),3),den)],[div(scalar(warp,6),den)]]),germs=[0,1].map(j=>materialRootGerm(m,j,'0.000001',turns));
 let gap=0n,Kmax=0n;
 for(const t of D.times){const time=as(t),s=inverseCubicMaterialTime(turns,time);cut.set(t,s);if(time[0]>tL[1]&&time[1]<tR[0])gap+=s[1]-s[0];}
 function tauAt(dy){const s=pt(dy),L=sub(tR,tL),d=sub(one,s);return dy<ONE/2n?add(tL,mul(mul(L,mul(s,s)),sub(I(3),scalar(s,2)))):sub(tR,mul(mul(L,mul(d,d)),add(one,scalar(s,2))));}
 function visit(cb){return visitBalancedElements(packBalancedJets(runtime),D.times,(i,l,r,block)=>{
  if(as(r)[1]<=tL[0]||as(l)[0]>=tR[1])return;const parent=D.byInterval.get(l+'|'+r);if(!parent)throw Error('metric-clock disagreement');
  const lo=cut.get(l)[1],hi=cut.get(r)[0];if(lo>hi)throw Error('overlapping uncertain scalar cuts');
  Kmax=max(Kmax,t128(parent.model.flatKError)[1]+absTop(t128(parent.model.range.k[0])));cb({parent,lo,hi,block});});}
 function fields(lo,hi,parent,field,depth){
  if(hi<=lo)throw Error('empty scalar subcell');const clock=cubicMaterialCoordinates(pt(lo),pt(hi),turns),ms=parent.model,
   scaleK=t128(ms.kRemainder)[1]+t128(ms.flatKError)[1],germ=radius(clock.southDelta)<=germs[0].width[0]?germs[0]:radius(clock.northDelta)<=germs[1].width[0]?germs[1]:null;
  if(!germ&&(lo===0n||hi===ONE))throw new DivideTransportCell('cut to enter the divided-curvature window');
  const a=pt(max(as(parent.a)[0],tauAt(lo)[0])),b=pt(min(as(parent.b)[1],tauAt(hi)[1]));if(a[0]>=b[0])throw Error('physical restriction too narrow');
  let local=null;if(!germ&&(scaleK>I('0.0000000000000002')[0]||depth>=2)){const off=x=>[x[0]-m.southJoin[1],x[1]-m.southJoin[0]];
   local={a,b,model:m.model(off(to160(a)),off(to160(b)))};}
  const ph=cubicPhysicalElement(T,parent,field,clock,local);let speed;
  try{speed=cubicRootSpeed(T,ph,clock,germ);}catch(e){if(String(e).includes('positive square-root'))throw new DivideTransportCell(String(e));throw e;}
  return{clock,ph,speed};
 }
 function gapVelocityBound(){const kBound=max(ONE,Kmax),vChart=div(add(I(1141),mul(I('2.647'),pt(kBound))),I('.9987'));
  return div(mul(I('17.68'),vChart),I('.24325'))[1];}
 return {visit,fields,J,gap,gapVelocityBound,metricSummary:D.summary};
}
