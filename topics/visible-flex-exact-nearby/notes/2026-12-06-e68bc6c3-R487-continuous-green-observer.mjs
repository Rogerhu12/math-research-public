/* Whole-radial, complete-angular posterior for a genuine Green pair.
 * Finite coefficients, exact DFT aliasing, all omitted angular modes, and
 * both genuine polar caps are paid separately. Frozen coefficient centers
 * define the trial primitive; their certification errors are not integrated
 * as though they were errors in that definition.
 */
import {I,U,sub,add,mul,div,exp,scale,sq,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {certifiedPhysicalBasis,certifiedComplexDFT} from './2026-12-06-e68bc6c3-R487-certified-physical-angular-dft.mjs';
import {timeBallAlgebra,upper as up} from './2026-12-06-e68bc6c3-R487-green-time-ball.mjs';
import {makeFrozenCubicGreenTrial,physicalFourierBasis,sampleAngularTimeModel,intervalRowsToAngular} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
const EPS=2**-50,PIUP=3.141592653589794;
const plus=(a,b)=>up(a+b),times=(a,b)=>up(a*b);
function sum(a){let s=0;for(const x of a)s=plus(s,x);return s;}
export function makeContinuousGreenObserver(harmonic,options={}){
 const N=options.size??4096,J=options.keep??1536,O=options.timeOrder??6,
  sigma=I(options.weight??'.001'),strip=I('.017'),T=harmonic.time.at(-1),split=6,
  basis=certifiedPhysicalBasis({size:N,degree:options.modelDegree??194,warp:.43}),
  hb=physicalFourierBasis(basis,harmonic.degree),B=timeBallAlgebra(O),trial=makeFrozenCubicGreenTrial(harmonic),
  w=Float64Array.from({length:J+1},(_,j)=>toFloat(exp(scale(sigma,j)))[1]),
  alias=Float64Array.from({length:J+1},(_,j)=>toFloat(div(add(exp(scale(strip,-N+j)),exp(scale(strip,-N-j))),sub(U,exp(scale(strip,-N)))))[1]),
  realExp=Float64Array.from({length:harmonic.degree+1},(_,j)=>toFloat(exp(scale(strip,j)))[1]),
  caps=options.caps??{south:.000023190671,north:.0000006015473},
  bModes=Array.from({length:3},()=>new Float64Array(J+1)),rsModes=new Float64Array(J+1),rtModes=new Float64Array(J+1),
  south={end:0,v:new Float64Array(J+1),e:new Float64Array(J+1)},north={end:T,v:new Float64Array(J+1),e:new Float64Array(J+1)};
 let leaves=0,minScale=Infinity,maxScale=0,maxHtStrip=0,maxHaStrip=0,maxPsStrip=0,maxPtStrip=0,
  minGridD=Infinity,maxGridTrace=0,maxH=0,maxHPhi=0,minHs=Infinity,maxHs=0,maxHa=0,maxMeanDerivativeCorrection=0;
 let meanIntegral=I(0);
 function at(sample,k){return B.make(sample.powers.map(row=>row[k]),typeof sample.error==='number'?sample.error:sample.error[k]);}
 function scalar(a){return B.fromIntervals(a.l.map((r,k)=>[r[0],a.h[k][0]]),a.error[0]);}
 function field(){return {powers:Array.from({length:O+1},()=>new Float64Array(N)),error:new Float64Array(N)};}
 function set(f,i,p){for(let k=0;k<=O;k++)f.powers[k][i]=p.c[k];f.error[i]=p.e;}
 function fourier(f,parity,M){
  const rows=Array.from({length:O+1},(_,k)=>certifiedComplexDFT(basis,f.powers[k])),
   avgError=up(sum(f.error)/N),out=[];
  for(let j=0;j<=J;j++){
   if(parity&&j===0){out.push(B.constant(0));continue;}
   const factor=j?2:1,c=new Float64Array(O+1);let e=times(factor,avgError);
   for(let k=0;k<=O;k++){c[k]=factor*(parity?-rows[k].im[j]:rows[k].re[j]);e=plus(e,times(factor,rows[k].er[j]));}
   e=plus(e,times(factor,times(M,alias[j])));out.push(B.make(c,e));
  }return out;
 }
 function physicalNorm(rows,weighted=false){
  let z=0;for(let j=0;j<rows.length;j++){
   let a=0;for(const x of rows[j])a=plus(a,Math.max(Math.abs(x[0]),Math.abs(x[1])));
   z=plus(z,times(weighted?realExp[j]:1,a));
  }return z;
 }
 function primitive(co,branch,width,dir){
  const out=new Array(J+1),wh=(width[0]+width[1])/2,we=up(Math.max(wh-width[0],width[1]-wh));
  out[0]=B.constant(0);
  for(let j=1;j<=J;j++){
   const c=new Float64Array(O+1);c[0]=branch.v[j];let e=branch.e[j],inc=0,incE=0;
   for(let k=0;k<=O;k++){
    const x=co[j].c[k],v=wh*x/(2*(k+1)),fee=plus(times(we,Math.abs(x)/(2*(k+1))),times(16*EPS,Math.abs(v)));
    const con=dir>0?(k%2?-v:v):v,pc=dir>0?v:-v;
    e=plus(e,plus(fee,times(EPS,Math.abs(c[0])+Math.abs(con))));c[0]+=con;
    if(k+1<=O)c[k+1]=pc;else e=plus(e,Math.abs(pc));
    e=plus(e,fee);
    if(k%2===0){const z=2*v;incE=plus(incE,plus(2*fee,times(EPS,Math.abs(inc)+Math.abs(z))));inc+=z;}
   }
   out[j]=B.make(c,e);
   branch.e[j]=plus(branch.e[j],plus(incE,times(EPS,Math.abs(branch.v[j])+Math.abs(inc))));
   branch.v[j]+=inc;
  }return out;
 }
 function observe(l,r,F){
  if(!(r>l)||l<0||r>T)throw Error('invalid Green time cell');
  const dir=l>=split?-1:1,branch=dir>0?south:north;
  if((dir>0?l:r)!==branch.end)throw Error('unexpected bidirectional Green traversal');
  const hc=trial.atCell(l,r),htModel=intervalRowsToAngular(hc.radials,0,O),haModel=intervalRowsToAngular(hc.angulars,1,O),
   V=sampleAngularTimeModel(F.v,basis,O),P=sampleAngularTimeModel(F.p,basis,O),VA=sampleAngularTimeModel(F.va,basis,O),
   HTBase=sampleAngularTimeModel(htModel,hb,O),HA=sampleAngularTimeModel(haModel,hb,O),wi=scalar(F.wi2),
   AA=[field(),field(),field()],PS=field(),PT=field();
  for(let i=0;i<N;i++){
   const v=B.scale(at(V,i),2),p=at(P,i),va=at(VA,i),pp=B.multiply(p,p),vv=B.multiply(va,va),
    W=B.subtract(v,B.multiply(wi,B.add(pp,vv))),den=B.sqrtInverse(B.multiply(v,W)),
    A11=B.multiply(B.subtract(v,B.multiply(wi,vv)),den),
    A22=B.multiply(B.subtract(v,B.multiply(wi,pp)),den),
    A12=B.multiply(B.multiply(wi,B.multiply(p,va)),den),ht=at(HTBase,i),ha=at(HA,i),
    ps=B.add(B.multiply(A11,ht),B.multiply(A12,ha)),pt=B.add(B.multiply(A12,ht),B.multiply(A22,ha));
   set(AA[0],i,A11);set(AA[1],i,A12);set(AA[2],i,A22);set(PS,i,ps);set(PT,i,pt);
  }
  // A free trial choice: normalize its mean radial flux before certifying it.
  // No precision or optimality assertion is made about these selected centers.
  const am=new Float64Array(O+1),pm=new Float64Array(O+1),dc=new Float64Array(O+1);
  for(let k=0;k<=O;k++){for(let i=0;i<N;i++){am[k]+=AA[0].powers[k][i];pm[k]+=PS.powers[k][i];}am[k]/=N;pm[k]/=N;}
  for(let k=0;k<=O;k++){let q=(k===0?1:0)-pm[k];for(let j=1;j<=k;j++)q-=am[j]*dc[k-j];dc[k]=q/am[0];}
  if(Array.from(dc).some(x=>!Number.isFinite(x)))throw Error('nonfinite mean-flux trial choice');
  const delta=B.make(dc,0),deltaNorm=B.centerNorm(delta),HT=field();
  maxMeanDerivativeCorrection=Math.max(maxMeanDerivativeCorrection,deltaNorm);
  const dh=sub(I(r),I(l));let di=I(0);for(let k=0;k<=O;k+=2)di=add(di,div(I(dc[k]),I(k+1)));
  meanIntegral=add(meanIntegral,mul(dh,di));
  for(let i=0;i<N;i++){
   set(HT,i,B.add(at(HTBase,i),delta));
   set(PS,i,B.add(at(PS,i),B.multiply(at(AA[0],i),delta)));
   set(PT,i,B.add(at(PT,i),B.multiply(at(AA[1],i),delta)));
  }
  let m11=0,m22=0;for(let i=0;i<N;i++){m11+=AA[0].powers[0][i];m22+=AA[2].powers[0][i];}
  const a=Math.max(.84,Math.min(2.15,Math.sqrt(m11/m22)));
  if(!Number.isFinite(a))throw Error('invalid frozen radial scale');
  minScale=Math.min(minScale,a);maxScale=Math.max(maxScale,a);
  const invScale=toFloat(div(U,I(a))),sf=(invScale[0]+invScale[1])/2,se=up(Math.max(sf-invScale[0],invScale[1]-sf)),
   hn=plus(physicalNorm(hc.radials),deltaNorm),an=physicalNorm(hc.angulars),hpn=up(physicalNorm(hc.mixed)/3),apn=up(physicalNorm(hc.angular2)/3),
   hs0=-up(-hc.radials[0][0][0]+sum(hc.radials[0].slice(1).map(x=>Math.max(Math.abs(x[0]),Math.abs(x[1]))))),
   nonmean=physicalNorm(hc.radials.slice(1));
  minHs=Math.min(minHs,-up(-a*(-up(-hs0+nonmean+deltaNorm))));maxHs=Math.max(maxHs,times(a,hn));maxHa=Math.max(maxHa,an);
  maxH=Math.max(maxH,plus(times(a,hn),an));maxHPhi=Math.max(maxHPhi,plus(times(a,hpn),apn));
  const htStrip=plus(physicalNorm(hc.radials,true),deltaNorm),haStrip=physicalNorm(hc.angulars,true),
   psStrip=plus(times(16.7,htStrip),times(1.311,haStrip)),ptStrip=plus(times(1.311,htStrip),times(20.1,haStrip));
  maxHtStrip=Math.max(maxHtStrip,htStrip);maxHaStrip=Math.max(maxHaStrip,haStrip);maxPsStrip=Math.max(maxPsStrip,psStrip);maxPtStrip=Math.max(maxPtStrip,ptStrip);
  const af=AA.map((f,j)=>fourier(f,j===1?1:0,[16.7,1.311,20.1][j])),ps=fourier(PS,0,psStrip),pt=fourier(PT,1,ptStrip),
   width=toFloat(sub(I(r),I(l))),pr=primitive(pt,branch,width,dir);
  for(let j=0;j<=J;j++){
   let x=B.scale(af[0][j],sf);x.e=plus(x.e,times(se,B.norm(af[0][j])));
   const y=af[1][j],z=B.scale(af[2][j],a);if(j===0){x=B.subtract(x,B.constant(1));const zz=B.subtract(z,B.constant(1));bModes[2][j]=Math.max(bModes[2][j],B.norm(zz));}else bModes[2][j]=Math.max(bModes[2][j],B.norm(z));
   bModes[0][j]=Math.max(bModes[0][j],B.norm(x));bModes[1][j]=Math.max(bModes[1][j],B.norm(y));
   let rr=j?B.add(ps[j],B.scale(pr[j],dir*3*j)):B.subtract(ps[0],B.constant(1));
   rsModes[j]=Math.max(rsModes[j],B.norm(rr));
   // p_hat is exactly the frozen center polynomial of the certified PT DFT.
   rtModes[j]=Math.max(rtModes[j],times(a,pt[j].e));
  }
  for(let i=0;i<N;i++){
   const ht=at(HT,i),ha=at(HA,i),ps=at(PS,i),pt=at(PT,i),
    d=B.scale(B.add(B.multiply(ht,ps),B.multiply(ha,pt)),a),dr=B.bernsteinRange(d),
    tr=B.add(B.scale(at(AA[0],i),sf),B.scale(at(AA[2],i),a));
   tr.e=plus(tr.e,times(se,B.norm(at(AA[0],i))));const trb=B.bernsteinRange(tr);
   minGridD=Math.min(minGridD,dr[0]);maxGridTrace=Math.max(maxGridTrace,trb[1]);
  }
  branch.end=dir>0?r:l;leaves++;
  options.onLeaf?.(l,r,F,{basis,V,P,VA,wi,HT,HA,conductivity:AA,scale:a});
 }
 function tail(M,derivative=0,weighted=true){
  const d=weighted?sub(strip,sigma):strip,q=exp(scale(d,-1)),qJ=exp(scale(d,-J-1)),den=sub(U,q);
  const z=derivative?mul(scale(mul(I(M),qJ),2),add(div(I(J+1),den),div(q,mul(den,den)))):div(scale(mul(I(M),qJ),2),den);
  return toFloat(z)[1];
 }
 function normModes(v,derivative=0,weighted=true){let z=0;for(let j=0;j<=J;j++)z=plus(z,times(times(weighted?w[j]:1,derivative?j:1),v[j]));return z;}
 function finish(){
  if(south.end!==split||north.end!==split||!leaves)throw Error('incomplete bidirectional Green annulus');
  const C=Float64Array.from({length:J+1},(_,j)=>up(Math.abs(south.v[j]+north.v[j])+south.e[j]+north.e[j]+EPS*(Math.abs(south.v[j])+Math.abs(north.v[j])))),
   cNorm=normModes(C),cDerivative=times(3,normModes(C,1)),fraction=up(Math.max(split/T,1-split/T)),
   bm=bModes.map((v,j)=>plus(normModes(v),tail([20.817,1.311,44.16][j]))),
   rs=plus(plus(normModes(rsModes),tail(maxPsStrip)),times(fraction,cDerivative)),
   rt=plus(plus(normModes(rtModes),times(maxScale,tail(maxPtStrip))),times(maxScale,up(cNorm/T))),
   capMu=plus(caps.south,caps.north),den=-up(-4+plus(bm[0],bm[2])),
   annMu=den>0?up(plus(plus(bm[0],bm[2]),times(2,bm[1]))/den):Infinity,mu=plus(annMu,capMu),
   defect=plus(times(times(.5,plus(1,annMu)),plus(rs,rt)),capMu),
   gradientError=mu<1/3?up(times(4,defect)/(-up(-1+times(3,mu)))):null,
   ad=bModes.map((v,j)=>plus(normModes(v,1,false),tail([20.817,1.311,44.16][j],1,false))),
   traceFee=times(PIUP/N,plus(ad[0],ad[2])),traceUpper=plus(maxGridTrace,traceFee),
   coarseL=plus(1,Math.max(plus(bm[0],bm[1]),plus(bm[2],bm[1]))),
   traceQ=I(Math.max(2,traceUpper)),lWitness=toFloat(scale(add(traceQ,sqrt(sub(sq(traceQ),I(4)))),1,2))[1],
   lop=Math.min(coarseL,lWitness),
   aDer=Math.max(plus(ad[0],ad[1]),plus(ad[2],ad[1])),
   dFee=times(PIUP/N,plus(times(2*coarseL,times(maxH,maxHPhi)),times(aDer,times(maxH,maxH)))),
   dLower=minGridD-dFee-EPS*(Math.abs(minGridD)+dFee);
  return{status:mu<1/3?'certified full-cylinder Beltrami contraction; trial residual separately priced':'complete coefficient enclosure; this trial did not certify Beltrami contraction',
   leaves,definition:trial.definition+'; then add the exact primitive of each frozen mean-flux correction polynomial, leaving all nonmean values unchanged',fftNodes:N,keptPhysicalModes:J,physicalAnalyticWeight:toFloat(sigma),timeOrder:O,
   radialScaleRange:[minScale,maxScale],annularB:bm,annularMuUpper:annMu,capMuUpper:capMu,wholeCylinderMuUpper:mu,
   meanPrimitiveCorrectionNorm:cNorm,meanPrimitiveAngularCorrectionNorm:cDerivative,
   fullRsWienerUpper:rs,fullRtWienerUpper:rt,wholeBeltramiTrialDefect:defect,pointwiseGradientPosterior:gradientError,
   trueTrialGradientSquaredLower:dLower,conductivityOperatorUpper:lop,
   trialBounds:{maxHtStrip,maxHaStrip,minHs,maxHs,maxHa,maxH,maxHPhi,minGridD,maxGridTrace,dFee,traceFee,maxMeanDerivativeCorrection,terminalMeanCorrection:toFloat(meanIntegral)},
   scope:'true final annular C4 scalar plus separately certified actual polar charts; no KW pairing or nonlinear-ball result is inferred'};
 }
 return{observe,finish,extraTimes:trial.times,basis,trial};
}
