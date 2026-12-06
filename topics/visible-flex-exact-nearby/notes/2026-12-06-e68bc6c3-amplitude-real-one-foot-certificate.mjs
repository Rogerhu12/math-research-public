import {writeFileSync,readFileSync,unlinkSync,mkdirSync} from 'node:fs';
import {join} from 'node:path';
import {serialize,deserialize} from 'node:v8';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalElementPowers} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
import {materialPhysicalWorkspace,DivideTransportCell} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-workspace.mjs';
import {completeOpticalSquareRootSeed,opticalReciprocalSeed} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-square-root.mjs';
import {priceTransportResidualCell,fullOpticalPolynomials} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-residual-cell.mjs';
import {buildMaterialCell,outgoingMaterialClock,opticalSpeedDesign} from './2026-12-06-e68bc6c3-amplitude-integrated-physical-material-flow.mjs';
import {anchoredVelocityDesign} from './2026-12-06-e68bc6c3-amplitude-anchored-material-velocity.mjs';
import {realCircleLaurent} from './2026-12-06-e68bc6c3-amplitude-compressed-real-laurent-model.mjs';
import {translatedOddLabel} from './2026-12-06-e68bc6c3-amplitude-physical-scalar-and-odd-label-fit.mjs';
import {certifyOddEndpoint} from './2026-12-06-e68bc6c3-amplitude-finite-odd-map-full-contour.mjs';
const {ONE,I,as,add,sub,absTop,div,scalar,mul,cd,max,upper}=pairedFieldPrimitives(),float=x=>Number(x)/Number(ONE),p=(a,b)=>cd(a*b,ONE);
export function realFootShooting(runtime,metricData,dir,{K=128,rootModes=96,degree=5,pTick=50,goal='0.0000000003',onProgress=()=>{}}={}){
 const begun=Date.now(),T=realCircleLaurent({order:degree+2,minimumProductWidth:rootModes,compression:'0.0000000000000000002'}),
  W=materialPhysicalWorkspace(runtime,metricData,T,{primitiveTolerance:'1e-14',onProgress:q=>{if(q.parents==null)onProgress({stage:'building verified metric clock',...q});}}),
  rows=[],J=W.J,opts={modes:rootModes,grid:1024,timeDegree:degree},eps=I(goal)[1],
  top=outgoingMaterialClock(T,K,runtime.state.warp);mkdirSync(dir,{recursive:true});
 const balanced=W.visit(({lo,hi,parent,block})=>{const file=join(dir,rows.length+'.bin');writeFileSync(file,serialize({v:block.v,p:block.p}));rows.push({lo,hi,parent,file});});
 rows.sort((a,b)=>a.hi>b.hi?-1:a.hi<b.hi?1:0);
 let marker=ONE,coverage=0n,gaps=0n,sum=0n,peak=0n,dy=0n,above=0,cells=0,splits=0,high=0,carry=top,worst=[];
 onProgress({stage:'physical packets available',parents:0,total:rows.length,seconds:(Date.now()-begun)/1000});
 function accepted(lo,hi,parent,field,depth=0){
  const mid=(hi+lo)>>1n,cut=()=>{if(mid===lo||mid===hi||depth>45)throw Error('unpaid turn interval');splits++;accepted(mid,hi,parent,field,depth+1);accepted(lo,mid,parent,field,depth+1);};
  let q;try{q=W.fields(lo,hi,parent,field,depth);}catch(e){if(e instanceof DivideTransportCell)return cut();throw e;}
  const {ph,speed}=q,op=fullOpticalPolynomials(T,{...ph,J}),S=completeOpticalSquareRootSeed(T,op.W,opts),inverse=opticalReciprocalSeed(T,op.C,opts),
   G=T.multiply(ph.clockDerivative,J),num=T.multiply(G,T.subtract(T.multiply(speed,S),op.M)),coef=opticalSpeedDesign(T,op.C,num,inverse,K+8,degree,1),width=hi-lo;
  if(float(width)*float(coef.total)*K>1.4&&depth<10)return cut();
  const vv=anchoredVelocityDesign(T,carry,width,coef,{modes:K,degree}),f=buildMaterialCell(T,{incoming:carry,width,coefficient:coef,angularModes:K,timeDegree:degree,initialVelocity:vv,maxIterations:1}),
   price=priceTransportResidualCell(T,{...ph,U:f.U,Us:f.Us,J,S,optical:op,inverseC:inverse,rootCurvatureOverW:speed,timeWidth:width});
  if(price.integrandBound>eps&&depth<2)return cut();
  const uDy=T.add(T.constant(1),T.derivative(f.U)).total;
  sum+=price.integralUpper;dy=max(dy,uDy);coverage+=width;carry=f.outgoing;cells++;high=Math.max(depth,high);peak=max(peak,price.integrandBound);
  if(price.integrandBound>eps)above++;if(worst.length<5||price.integrandBound>worst.at(-1).v){worst.push({v:price.integrandBound,lo:float(lo),hi:float(hi),squareError:upper(price.squareRootResidual)});
   worst.sort((a,b)=>a.v>b.v?-1:a.v<b.v?1:0);if(worst.length>5)worst.pop();}
 }
 for(let i=0;i<rows.length;i++){const r=rows[i];if(r.hi>marker||r.hi<r.lo)throw Error('overlapping inward time panels');
  gaps+=marker-r.hi;const field=physicalElementPowers(deserialize(readFileSync(r.file)));unlinkSync(r.file);if(r.hi>r.lo)accepted(r.lo,r.hi,r.parent,field);
  marker=r.lo;if((i+1)%pTick===0||i===0)onProgress({stage:'real inward transport',parents:i+1,total:rows.length,seconds:(Date.now()-begun)/1000,coverage:float(coverage),
   sum:upper(sum),peak:upper(peak),above,cells,splits,deepest:high});}
 gaps+=marker;if(gaps!==W.gap||coverage+gaps!==ONE)throw Error('incomplete physical interval');const gap=p(p(gaps,W.gapVelocityBound()),dy),a=absTop(as(runtime.state.warp));
 let pow=ONE;for(let j=0;j<=K;j++)pow=p(pow,a);const topTail=cd(2n*pow*ONE,BigInt(K+1)*(ONE-a)),E=sum+gap+topTail;
 const samples=1024,coordinates=new Float64Array(samples),midpoint=z=>float((z[0]+z[1])>>1n);
 for(let i=0;i<samples;i++){const y=2*Math.PI*i/samples;let f=y+midpoint(carry[0]);for(let j=1;j<=K;j++)f+=2*(midpoint(carry[2*j])*Math.cos(j*y)-midpoint(carry[2*j+1])*Math.sin(j*y));coordinates[i]=f/3;}
 const proposal=translatedOddLabel({footRadians:coordinates,frequency:3},(-1114+3*Math.sqrt(3))/1693,{harmonics:96,iterations:3,useDerivatives:false}),H=proposal.coefficients,
  raw=certifyOddEndpoint(carry,H,0,{strip:'0',outer:'.04',n:1536,N:8192,m:6144});
 let dev=0n;for(let j=1;j<=H.length;j++)dev+=BigInt(3*j)*absTop(as(H[j-1]));
 const e=as(raw.fullEvenDefect)[1]+p(ONE+dev,E),dc=div([e,e],mul(I('.6659933'),[ONE-dev,ONE-dev]));
 return {complete:true,parents:rows.length,balancedCells:balanced.cells,K,rootModes,degree,coverage:'exact unit s interval including directed cut gaps',
  realCharacteristicError:upper(E),initialTail:upper(topTail),gaps:upper(gap),floatingProposalTranslation:proposal.beta,integratedResidual:upper(sum),largestIntegrand:upper(peak),realTerminalDefect:raw,
  lowerLabelDerivative:float(ONE-dev)-1e-14,uniformTrueEvenDefect:upper(e),physicalConstantHalfWidth:upper(dc[1]),peakCells:worst.map(({v,...d})=>({...d,value:upper(v)})),
  physicalAlpha1693Bracket:dc[1]<I('0.00000001')[0],cells,splits,maxDepth:high,above,
  seconds:(Date.now()-begun)/1000};}
