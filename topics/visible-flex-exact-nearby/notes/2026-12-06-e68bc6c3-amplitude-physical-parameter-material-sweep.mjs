/** Directed descending material flow, built from continuous physical packets.
 * Complete angular and radial residuals are priced after every accepted cell.
 * Physical packets are held temporarily on the runner to preserve descending
 * propagation even though the balanced scalar is assembled in both directions. */
import {writeFileSync,readFileSync,unlinkSync,mkdirSync} from 'node:fs';
import {serialize,deserialize} from 'node:v8';
import {join} from 'node:path';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalElementPowers} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
import {materialPhysicalWorkspace,DivideTransportCell} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-workspace.mjs';
import {physicalConstantColumnCell} from './2026-12-06-e68bc6c3-amplitude-physical-constant-material-column.mjs';
import {completeOpticalSquareRootSeed,opticalReciprocalSeed,opticalInverseSquareRootSeed} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-square-root.mjs';
import {priceTransportResidualCell,fullOpticalPolynomials} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-residual-cell.mjs';
import {buildMaterialCell,outgoingMaterialClock,opticalSpeedDesign} from './2026-12-06-e68bc6c3-amplitude-integrated-physical-material-flow.mjs';
import {anchoredVelocityDesign} from './2026-12-06-e68bc6c3-amplitude-anchored-material-velocity.mjs';
import {anchoredScalarPowers,angularOpticalPackets} from './2026-12-06-e68bc6c3-amplitude-anchored-scalar-optical-jets.mjs';
import {materialOrientationObserver} from './2026-12-06-e68bc6c3-amplitude-material-first-derivative-bounds.mjs';
const {ONE,I,fd,cd,max,min,upper}=pairedFieldPrimitives(),float=x=>Number(x)/Number(ONE),product=(x,y)=>cd(x*y,ONE),
 reportLow=v=>float(v)-Math.abs(float(v))*2**-48-1e-32;
export function directedMaterialFlow(runtime,metricData,T,dir,{strip='.004',angularModes=192,timeDegree=8,rootModes=128,
  tangentModes=48,tangentDegree=5,primitiveTolerance='1e-18',goal='0.00000000000009',iterations=3,refine=4,nominalCFL=.6,anchoredScalar=false,physicalSections=null,parameterRadius=null,withTangent=true,onProgress=()=>{}}={}){
 if(typeof nominalCFL!=='number'||!(nominalCFL>0))throw Error('invalid material subdivision hint');
 mkdirSync(dir,{recursive:true});const W=materialPhysicalWorkspace(runtime,metricData,T,{primitiveTolerance,onProgress}),rows=[],K=angularModes,
  eps=I(goal)[1],orient=materialOrientationObserver(T,K,{strip}),J=W.J,peaks=[],bins=Array(12).fill(0n),start=outgoingMaterialClock(T,K,runtime.state.warp);
 let carry=start,tangentCarry=Array.from({length:2*(tangentModes+1)},()=>[0n,0n]),first=0n,second=0n,tangentSize=0n,tangentY=0n,marker=ONE,coverage=0n,previousGap=0n,lower=1n<<390n,upperY=0n,maxR=0n,sum=0n,highest=0,layers=0,guard=0,splits=0,unmet=0,work=0,largestSquare=0n;
 const balanced=W.visit(({lo,hi,parent,block})=>{const i=rows.length,file=join(dir,i+'.bin');
  const stored=anchoredScalar?anchoredScalarPowers(block,parent.a,parent.b):{v:block.v,p:block.p};
  writeFileSync(file,serialize(stored));rows.push({lo,hi,parent,file});});
 rows.sort((l,r)=>l.hi>r.hi?-1:l.hi<r.hi?1:0);
 function step(lo,hi,parent,field,depth=0){
  const cut=physicalSections?.cuts.find(s=>lo<s&&s<hi);
  if(cut!==undefined){step(cut,hi,parent,field,depth);step(lo,cut,parent,field,depth);return;}
  const middle=(lo+hi)>>1n,split=()=>{if(depth>45||middle===lo||middle===hi)throw Error('material partition did not resolve a physical turn');
   splits++;step(middle,hi,parent,field,depth+1);step(lo,middle,parent,field,depth+1);};
  let g;try{g=W.fields(lo,hi,parent,field,depth);}catch(e){if(!(e instanceof DivideTransportCell))throw e;guard++;return split();}
  const {ph,speed}=g,op=fullOpticalPolynomials(T,{...ph,J});
  if(parameterRadius!==null)op.W=T.add(op.W,T.model([[0n]],[[0n]],2n*I(parameterRadius)[1]));
  const Sqrt=completeOpticalSquareRootSeed(T,op.W,{modes:rootModes,grid:1024,timeDegree}),
   inv=opticalReciprocalSeed(T,op.C,{modes:rootModes,grid:1024,timeDegree}),num=T.multiply(T.multiply(ph.clockDerivative,J),T.subtract(T.multiply(speed,Sqrt),op.M)),coef=opticalSpeedDesign(T,op.C,num,inv,K+16,timeDegree,1),
   width=hi-lo,cfl=float(width)*float(coef.total)*K;
  if(cfl>nominalCFL&&depth<20)return split();
  const velocity=anchoredVelocityDesign(T,carry,width,coef,{modes:K,degree:timeDegree}),f=buildMaterialCell(T,{incoming:carry,width,coefficient:coef,
   angularModes:K,timeDegree,initialVelocity:velocity,maxIterations:iterations}),r=priceTransportResidualCell(T,{...ph,U:f.U,Us:f.Us,J,S:Sqrt,optical:op,inverseC:inv,
   rootCurvatureOverW:speed,timeWidth:width}),o=orient(f.U);
  if((r.integrandBound>eps||o.lower<=I('.185')[1])&&depth<refine)return split();
  if(withTangent){
   const Gin=T.multiply(ph.clockDerivative,J),V=opticalInverseSquareRootSeed(T,op.W,Sqrt,{modes:72,grid:1024,timeDegree:tangentDegree}),
   source=T.multiply(inv,T.multiply(T.multiply(T.multiply(Gin,speed),V),T.add(T.constant(1),T.derivative(f.U)))),
   vel1=anchoredVelocityDesign(T,tangentCarry,width,coef,{modes:tangentModes,degree:tangentDegree,source}),
   f1=buildMaterialCell(T,{incoming:tangentCarry,width,coefficient:coef,source,angularModes:tangentModes,timeDegree:tangentDegree,initialVelocity:vel1,maxIterations:1}),
   derivativePrice=physicalConstantColumnCell(T,{base:f,tangent:f1,op,G:Gin,g:speed,S:Sqrt,V,basePrice:r,width});
  tangentCarry=f1.outgoing;first+=derivativePrice.first;second+=derivativePrice.second;
  tangentSize=max(tangentSize,derivativePrice.derivative);tangentY=max(tangentY,derivativePrice.angularDerivative);
  }
  if(r.integrandBound>eps)unmet++;lower=min(lower,o.lower);upperY=max(upperY,o.upper);highest=Math.max(highest,depth);
  layers++;coverage+=width;sum+=r.integralUpper;maxR=max(maxR,r.integrandBound);largestSquare=max(largestSquare,r.squareRootResidual);
  bins[Math.min(11,Number(12n*middle/ONE))]+=r.integralUpper;carry=f.outgoing;work+=f.iterations;
  if(physicalSections?.cuts.includes(lo))physicalSections.save(lo,carry,{sum,lower,upperY,fullGap:product(W.gap,product(W.gapVelocityBound(),upperY)),layers});
  if(peaks.length<8||r.integrandBound>peaks.at(-1).raw){peaks.push({s:[float(lo),float(hi)],tau:[parent.a,parent.b],depth,raw:r.integrandBound,
   bound:upper(r.integrandBound),sq:upper(r.squareRootResidual),lastStep:upper(f.change),cfl});peaks.sort((a,b)=>a.raw>b.raw?-1:1);peaks.length=Math.min(8,peaks.length);}
 }
 for(let i=0;i<rows.length;i++){const r=rows[i];if(r.hi>marker||r.hi<r.lo)throw Error('physical subinterval overlap');previousGap+=marker-r.hi;
  const stored=deserialize(readFileSync(r.file)),field=anchoredScalar?{...stored,angularBuilder:angularOpticalPackets}:physicalElementPowers(stored);unlinkSync(r.file);if(r.hi>r.lo)step(r.lo,r.hi,r.parent,field);marker=r.lo;
  if(i%30===0)onProgress({parents:i+1,total:rows.length,layers,unmet,guard,highest,lower:reportLow(lower),sum:upper(sum),s:float(marker),peak:upper(maxR)});}
 previousGap+=marker;if(previousGap!==W.gap||coverage+previousGap!==ONE)throw Error('unclosed physical material partition');
 const gapFee=product(previousGap,product(W.gapVelocityBound(),upperY));
 const gapB=W.gapVelocityBound(),firstGap=product(previousGap,product(gapB,tangentY+upperY)),extent=I('0.00000001')[1],
  secondGap=product(previousGap,product(gapB,tangentY+upperY+product(extent,tangentY)));
 return{endpoint:carry,tangentEndpoint:tangentCarry,prices:{base:sum+gapFee,first:first+firstGap,second:second+secondGap,lower,upperY,tangentY,tangentSize},summary:{physicalParents:rows.length,materialCells:layers,radialRefinements:splits,maximumDepth:highest,rootSplits:guard,aboveTarget:unmet,
  exactFullCubicTime:true,anchoredScalar,gapWidth:upper(previousGap),gapCost:upper(gapFee),totalDefect:upper(sum+gapFee),peakIntegrand:upper(maxR),squareRootSquare:upper(largestSquare),
  radius:strip,tangentModes,tangentDegree,physicalConstant:{allowed:'0.00000001',integralConstant:upper(sum+gapFee),integralLinear:upper(first+firstGap),
  integralQuadratic:upper(second+secondGap),value:upper(tangentSize),angularDerivative:upper(tangentY)},realDerivativeLower:reportLow(lower),derivativeUpper:upper(upperY),iterations:work,bins:bins.map(upper),peaks:peaks.map(({raw,...v})=>v),metric:W.metricSummary,
  balancedCells:balanced.cells,degree:timeDegree,angularModes:K,rootModes,goal}};
}
