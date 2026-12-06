/** Strict price of an archived cubic-clock transport trial, with optional
 * polynomial corrections vanishing at both ends of every common subcell. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {cubicTransportElement,physicalElementPowers} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
import {materialPhysicalWorkspace,DivideTransportCell} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-workspace.mjs';
import {momentCorrection} from './2026-12-06-e68bc6c3-amplitude-zero-endpoint-transport-correction.mjs';
import {completeOpticalSquareRootSeed,opticalReciprocalSeed} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-square-root.mjs';
import {priceTransportResidualCell,fullOpticalPolynomials} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-residual-cell.mjs';
const {ONE,I,cd,max,min,upper}=pairedFieldPrimitives(),double=x=>Number(x)/Number(ONE),price=(a,b)=>cd(a*b,ONE);
export function continuousMaterialTransportPrice(runtime,metricData,archive,T,{strip='.004',timeDegree=7,sqrtModes=136,primitiveTolerance='1e-18',
 perTimeTarget='0.00000000005',maxDepth=7,correctionSteps=2,onProgress=()=>{}}={}){
 const W=materialPhysicalWorkspace(runtime,metricData,T,{primitiveTolerance,onProgress}),{gap,J}=W,targ=I(perTimeTarget)[1],peaks=[],bins=Array(10).fill(0n);
 let pieces=0,parents=0,oversized=0,deep=0,total=0n,square=0n,peak=0n,orientLoss=0n,guard=0,coverage=0n;
 function observe(lo,hi,parent,field,el,depth=0){
  const midpoint=(lo+hi)>>1n,split=()=>{if(midpoint===lo||midpoint===hi||depth>40)throw Error('physical subcell cannot be refined');observe(lo,midpoint,parent,field,el,depth+1);observe(midpoint,hi,parent,field,el,depth+1);};
  let v;try{v=W.fields(lo,hi,parent,field,depth);}catch(e){if(!(e instanceof DivideTransportCell))throw e;guard++;return split();}
  const {ph,clock,speed}=v;
 const trans=cubicTransportElement(T,el,clock),optical=fullOpticalPolynomials(T,{...ph,J}),Sqrt=completeOpticalSquareRootSeed(T,optical.W,{modes:sqrtModes,grid:1024,timeDegree}),
   inverse=correctionSteps?opticalReciprocalSeed(T,optical.C,{modes:100,grid:512,timeDegree}):null,
   correct=correctionSteps?momentCorrection(T,{inverse,width:hi-lo,iterations:correctionSteps,modes:160,degree:Math.min(7,timeDegree)}):null,
   r=priceTransportResidualCell(T,{...ph,...trans,optical,J,rootCurvatureOverW:speed,S:Sqrt,timeWidth:hi-lo,correction:correct,inverseC:inverse});
  if(r.integrandBound>targ&&depth<maxDepth)return split();
  if(r.integrandBound>targ)oversized++;pieces++;coverage+=hi-lo;deep=Math.max(deep,depth);total+=r.integralUpper;orientLoss=max(orientLoss,r.orientationChange);peak=max(peak,r.integrandBound);square=max(square,r.squareRootResidual);
  const bin=Number(10n*midpoint/ONE);bins[Math.min(9,bin)]+=r.integralUpper;
  if(peaks.length<8||r.integrandBound>peaks.at(-1).raw){peaks.push({s:[double(lo),double(hi)],tau:[parent.a,parent.b],raw:r.integrandBound,integrand:upper(r.integrandBound),
   numerator:upper(r.strictNumerator),sqrtResidual:upper(r.squareRootResidual),depth});peaks.sort((a,b)=>a.raw>b.raw?-1:1);if(peaks.length>8)peaks.pop();}}
 const balanced=W.visit(({lo:sL,hi:sR,parent,block})=>{const field=physicalElementPowers(block);let n=archive.locate(sL),v=sL;
  while(v<sR){const ent=archive.entries[n];if(!ent||v<ent.lo||v>=ent.hi)throw Error('transport archive coverage');
   const end=min(sR,ent.hi);observe(v,end,parent,field,archive.get(n));v=end;n++;}
  parents++;if(parents%50===0)onProgress({parents,pieces,oversized,deep,s:double(sR),partialIntegral:upper(total),peak:upper(peak)});});
 if(coverage+gap!==ONE)throw Error('full physical material clock coverage failed');
 const gapRate=archive.derivative+price(W.gapVelocityBound(),archive.orientationBound),gapFee=price(gap,gapRate),inTotal=total+gapFee;
 return {status:'complete directed all-angle real-material-time transport price for the actual final field',strip,
  elements:pieces,correctionSteps,maximumCorrectionToAngularDerivative:upper(orientLoss),scalarMetricParents:parents,depth:deep,oversized,guard,components:{fullPolynomialIntegral:upper(total),inverseClockGap:upper(gap),gapRate:upper(gapRate),
  gapFee:upper(gapFee),integral:upper(inTotal),maximumIntegrand:upper(peak),squareRootSquaredResidual:upper(square)},
  bins:bins.map(upper),peaks:peaks.map(({raw,...p})=>p),completeCubicTime:coverage+gap===ONE,archive:archive.summary,metric:W.metricSummary,balance:balanced.cells};
}
