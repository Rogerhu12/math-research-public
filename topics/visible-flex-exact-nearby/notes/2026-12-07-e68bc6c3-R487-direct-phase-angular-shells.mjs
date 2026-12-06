import {I,Z,U,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const S=(...x)=>x.reduce(add,Z),P=(...x)=>x.reduce(mul,U),up=x=>toFloat(x)[1];
export function completePhaseShells(){
 const strip=I('.0002476'),H0=I('1.137465'),Ad=I('1.028687267'),Yd=I('2.532'),warp=I('2.516368'),
  label=P(H0,Ad,Yd,warp),w=I('1.722'),wmin=I('.9987'),W=I('.63065'),C=I('.38611'),Cmax=I('7.525'),M=I('1.141'),X=I('8.152'),Wmax=I('7.002'),m=sqrt(I('9.543')),u=I('1.001'),P0=I('1.511'),
  speed=div(add(M,div(P(m,sqrt(Wmax)),wmin)),C),root=sqrt(W),B=[div(P(w,m),root),add(P(u,speed),div(P(m,P0),root)),add(div(P(u,X),C),div(P(m,speed,P0),root))],
  o=P(sq(wmin),C),coeff=div(P(sq(label),sqrt(S(...B.map(sq)))),o),pair=P(I(2),sqrt(I('1.56')),sqrt(I(2)),coeff),
  tail={};for(const j of [1120,2049,4097,8192,16384,32768,65536,131072,262144]){
   const val=P(pair,exp(scale(strip,-j)));tail[j]={ordinary:up(val)};
   if(j>=4097)tail[j].oneAngularDerivative=up(P(val,sqrt(add(U,sq(I(3*j))))));
  }
 // The finite Eulerian comparison field is holomorphic on the whole old .008 material strip.
 const wide=I('.00315'),warpWide=I('2.53'),yd=I('2.531'),ymin=I('.39464'),
  chartWide=P(wide,warpWide),imageWide=mul(chartWide,yd),Hdev=I('.1371'),
  hfinite=P(add(U,mul(Hdev,exp(scale(imageWide,76)))),yd,warpWide),
  Wf=I('.61994'),Cf=I('.36136'),sf=div(add(M,div(P(m,sqrt(Wmax)),wmin)),Cf),
  Bf=[div(P(w,m),sqrt(Wf)),add(P(u,sf),div(P(m,P0),sqrt(Wf))),add(div(P(u,X),Cf),div(P(m,sf,P0),sqrt(Wf)))],
  wideNorm=P(I(2),sqrt(I('1.56')),sqrt(I(2)),div(P(sq(hfinite),sqrt(S(...Bf.map(sq)))),P(sq(wmin),Cf))),
  potentialErr=I('.000000000040047'),dyErr=div(potentialErr,I('.0012463')),
  relY=div(dyErr,ymin),relH=div(P(scale(Hdev,76),potentialErr),sub(U,Hdev)),relA=I('.000027131'),
  low=P(sub(U,relA),sub(U,relY),sub(U,relH)),high=P(add(U,relA),add(U,relY),add(U,relH)),
  rem=mul(I('150.926687'),sub(div(U,sq(low)),U)),other=mul(I('150.926687'),sub(U,div(U,sq(high))));
 if(chartWide[1]>=I('.008')[0]||other[1]>rem[0])throw Error('strip or relative-error orientation');
 const widePrices={};for(const j of [1120,1575,2049,3072,4097,6144,8192,16384,32768,65536]){
  widePrices[j]=up(add(rem,mul(wideNorm,exp(scale(wide,-j)))));
 }
 return {finiteMaterialStrip:up(chartWide),finitePhysicalLabelDerivative:up(hfinite),finiteEnvelope:up(wideNorm),
  absoluteRelativeRemainderInH1:up(rem),widePrices,physicalStrip:up(strip),trueLabelDerivative:up(label),completeBulkCoefficient:up(coeff),physicalAngularTailPrefactor:up(pair),tail};
}
if(import.meta.url===`file://${process.argv[1]}`)console.log(JSON.stringify(completePhaseShells(),null,2));
