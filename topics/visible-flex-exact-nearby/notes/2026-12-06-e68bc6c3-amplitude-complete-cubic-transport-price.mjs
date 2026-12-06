/** Complete continuous material transport price on the specified final physical scalar.
 * The common clock uses all source metric/scalar/transport cuts; the narrow undetermined
 * inverse-clock intervals are paid independently by a uniform integrand bound. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {inverseCubicMaterialTime} from './2026-12-06-e68bc6c3-amplitude-continuous-material-trace-and-orientation.mjs';
import {cubicElementPrimitives,cubicMaterialCoordinates,cubicPhysicalElement,cubicTransportElement,physicalElementPowers,cubicRootSpeed,materialRootGerm,roundedMaterialTurns} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
import {momentCorrection} from './2026-12-06-e68bc6c3-amplitude-zero-endpoint-transport-correction.mjs';
import {completeOpticalSquareRootSeed,opticalReciprocalSeed} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-square-root.mjs';
import {priceTransportResidualCell,fullOpticalPolynomials} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-residual-cell.mjs';
const {ONE,I,as,add,sub,mul,div,fd,cd,absTop,min,max,zero,one,upper,scalar}=pairedFieldPrimitives(),
 {cosinePacket,t128}=cubicElementPrimitives(),q=x=>[x,x],to160=x=>[x[0]<<32n,x[1]<<32n],double=x=>Number(x)/Number(ONE),
 price=(x,y)=>cd(x*y,ONE),radius=p=>p.reduce((s,c)=>s+absTop(c),0n);
export function continuousMaterialTransportPrice(runtime,metricData,archive,T,{strip='.004',timeDegree=7,sqrtModes=136,primitiveTolerance='1e-18',
  perTimeTarget='0.00000000005',maxDepth=7,correctionSteps=2,onProgress=()=>{}}={}){
 const {state,times}=runtime,targ=I(perTimeTarget)[1],turns=roundedMaterialTurns(),tL=turns[0],tR=turns[1],rRight=double(tR[1]),
  m=directedR487Metric(metricData,{eta:state.gamma,lambda:state.lambda_metric??0,order:9}),pTimes=[...new Set([...times.filter(t=>t<=rRight+.05),5.05,6])].sort((a,b)=>a-b),
  D=prepareDirectedMetricClock(m,pTimes,{tolerance:primitiveTolerance,onProgress}),pack=packBalancedJets(runtime),
  cut=new Map(),warp=as(state.warp),wa=mul(warp,warp),den=sub(one,wa),J=cosinePacket(T,[[div(scalar(add(one,wa),3),den)],[div(scalar(warp,6),den)]]),
  germs=[0,1].map(j=>materialRootGerm(m,j,'0.000001',turns));
 let gap=0n,Kmax=0n,pieces=0,parents=0,oversized=0,deep=0,total=0n,square=0n,peak=0n,orientLoss=0n,guard=0,coverage=0n;
 const peaks=[],bins=Array.from({length:10},()=>0n);
 for(const t of D.times){const time=as(t),s=inverseCubicMaterialTime(turns,time);cut.set(t,s);
  if(time[0]>tL[1]&&time[1]<tR[0])gap+=s[1]-s[0];}
 function tauAt(dy){const s=q(dy),L=sub(tR,tL),d=sub(one,s);return dy<ONE/2n?add(tL,mul(mul(L,mul(s,s)),sub(I(3),scalar(s,2)))):sub(tR,mul(mul(L,mul(d,d)),add(one,scalar(s,2))));}
 function observe(lo,hi,parent,field,el,depth=0){
  if(lo>=hi)throw Error('empty continuous transport cell');
  const clock=cubicMaterialCoordinates(q(lo),q(hi),turns),ms=parent.model,scaleK=t128(ms.kRemainder)[1]+t128(ms.flatKError)[1],rlow=radius(clock.southDelta),rhigh=radius(clock.northDelta),
   germ=rlow<=germs[0].width[0]?germs[0]:rhigh<=germs[1].width[0]?germs[1]:null;
  const a=q(max(as(parent.a)[0],tauAt(lo)[0])),b=q(min(as(parent.b)[1],tauAt(hi)[1]));
  if(a[0]>=b[0])throw Error('physical subcell too narrow');
  let local=null;if(!germ&&(scaleK>I('0.0000000000000002')[0]||depth>=2)){
   const al=to160(a),br=to160(b),S=m.southJoin,off=v=>[v[0]-S[1],v[1]-S[0]];
   local={a,b,model:m.model(off(al),off(br))};}
  const ph=cubicPhysicalElement(T,parent,field,clock,local);
  const midpoint=(lo+hi)>>1n,split=()=>{if(midpoint===lo||midpoint===hi)throw Error('subcell cannot be refined');observe(lo,midpoint,parent,field,el,depth+1);observe(midpoint,hi,parent,field,el,depth+1);};
  if(!germ&&(lo===0n||hi===ONE)){guard++;if(depth>40)throw Error('could not enter divided-curvature window');return split();}
  let speed;try{speed=cubicRootSpeed(T,ph,clock,germ);}catch(error){if(depth>30||!String(error).includes('positive square-root'))throw error;guard++;return split();}
  const trans=cubicTransportElement(T,el,clock),optical=fullOpticalPolynomials(T,{...ph,J}),Sqrt=completeOpticalSquareRootSeed(T,optical.W,{modes:sqrtModes,grid:1024,timeDegree}),
   inverse=correctionSteps?opticalReciprocalSeed(T,optical.C,{modes:100,grid:512,timeDegree}):null,
   correct=correctionSteps?momentCorrection(T,{inverse,width:hi-lo,iterations:correctionSteps,modes:160,degree:Math.min(7,timeDegree)}):null,
   r=priceTransportResidualCell(T,{...ph,...trans,optical,J,rootCurvatureOverW:speed,S:Sqrt,timeWidth:hi-lo,correction:correct});
  if(r.integrandBound>targ&&depth<maxDepth)return split();
  if(r.integrandBound>targ)oversized++;pieces++;coverage+=hi-lo;deep=Math.max(deep,depth);total+=r.integralUpper;orientLoss=max(orientLoss,r.orientationChange);peak=max(peak,r.integrandBound);square=max(square,r.squareRootResidual);
  const bin=Number(10n*midpoint/ONE);bins[Math.min(9,bin)]+=r.integralUpper;
  if(peaks.length<8||r.integrandBound>peaks.at(-1).raw){peaks.push({s:[double(lo),double(hi)],tau:[parent.a,parent.b],raw:r.integrandBound,integrand:upper(r.integrandBound),
   numerator:upper(r.strictNumerator),sqrtResidual:upper(r.squareRootResidual),depth});peaks.sort((a,b)=>a.raw>b.raw?-1:1);if(peaks.length>8)peaks.pop();}}
 const balanced=visitBalancedElements(pack,D.times,(i,l,r,block)=>{
  if(as(r)[1]<=tL[0]||as(l)[0]>=tR[1])return;const parent=D.byInterval.get(l+'|'+r);if(!parent)throw Error('physical clock disagreement');
  const sL=cut.get(l)[1],sR=cut.get(r)[0];if(sL>sR)throw Error('overlapping undetermined physical cuts');const field=physicalElementPowers(block);
  Kmax=max(Kmax,t128(parent.model.flatKError)[1]+absTop(t128(parent.model.range.k[0])));
  let n=archive.locate(sL),v=sL;while(v<sR){const ent=archive.entries[n];if(!ent||v<ent.lo||v>=ent.hi)throw Error('transport archive coverage');
   const end=min(sR,ent.hi);observe(v,end,parent,field,archive.get(n));v=end;n++;}
  parents++;if(parents%50===0)onProgress({parents,pieces,oversized,deep,s:double(sR),partialIntegral:upper(total),peak:upper(peak)});});
 if(coverage+gap!==ONE)throw Error('full physical material clock coverage failed');
 // True values on the few undecidable dyadic clock slivers are priced without division by a vanishing root.
 // For real times sqrt(Kmax) <= max(1,Kmax). The positive-chart strip estimates are from the complete final field.
 const kBound=max(ONE,Kmax),vChart=div(add(I(1141),mul(I('2.647'),q(kBound))),I('.9987')),
  bUpper=div(mul(I('17.68'),vChart),I('.14232'))[1],gapRate=archive.derivative+price(bUpper,archive.orientationBound),
  gapFee=price(gap,gapRate),inTotal=total+gapFee;
 return {status:'complete directed all-angle real-material-time transport price for the actual final field',strip,
  elements:pieces,correctionSteps,maximumCorrectionToAngularDerivative:upper(orientLoss),scalarMetricParents:parents,depth:deep,oversized,guard,components:{fullPolynomialIntegral:upper(total),inverseClockGap:upper(gap),gapRate:upper(gapRate),
  gapFee:upper(gapFee),integral:upper(inTotal),maximumIntegrand:upper(peak),squareRootSquaredResidual:upper(square)},
  bins:bins.map(upper),peaks:peaks.map(({raw,...p})=>p),completeCubicTime:coverage+gap===ONE,archive:archive.summary,metric:D.summary,balance:balanced.cells};
}
