// True R607 same-direction symbol: consume the existing 64-mode midpoint only.
import {I,U,Z,ONE,fd,add,sub,mul,div,sq,sqrt,exp,scale,neg,abs,hull,sym,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const A=(...x)=>x.reduce(add,Z),P=(...x)=>x.reduce(mul,U);
const positiveAbs=x=>x[0]>=0n?x:x[1]<=0n?neg(x):[0n,abs(x)];
const upper=x=>toFloat(x)[1],lower=x=>toFloat(x)[0];
const PI=hull(I('3.141592653589793238462643383279'),I('3.141592653589793238462643383280'));
const ALPHA=div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693));
function cotangent(j){
 const raw=scale(ALPHA,j),nearest=fd(raw[0]+raw[1]+ONE,2n*ONE);
 const reduced=sub(raw,I(nearest)),x=mul(PI,reduced);
 if(abs(x)>=2n*ONE)throw Error('failed phase reduction');
 let c=U,s=x,ct=U,st=x;
 for(let k=1;k<=32;k++){
  ct=neg(div(mul(ct,sq(x)),I((2*k-1)*(2*k))));
  st=neg(div(mul(st,sq(x)),I((2*k)*(2*k+1))));
  c=add(c,ct);s=add(s,st);
 }
 // |x|<2; after degree 64/65, both alternating remainders
 // are below 2^66/66! < 10^-60. Dyadic operations round outwards.
 let factorial=1n;for(let k=2n;k<=66n;k++)factorial*=k;
 if((1n<<66n)*10n**60n>=factorial)throw Error('Taylor tail');
 c=add(c,sym(I('1e-60')));s=add(s,sym(I('1e-60')));
 return div(c,s);
}
export function trueDirectionalGauge(data){
 if(data.degree!==64||data.cosine.length!==65||data.sine.length!==65||
    data.comparisonMean!==data.cosine[0]||data.sine[0]!==0||
    data.rawChartSHA256!=='d3cd50b4da1bb4b886fbec59c02adcc21055b4b4b2ddcee01c73602ec1407186')
  throw Error('different midpoint polynomial');
 const cc=data.cosine.map(I),ss=data.sine.map(I);
 let qOsc=Z,gauge=Z,cosOnly=Z,sineFee=Z;
 const modes=[];
 for(let j=1;j<=64;j++){
  const cot=cotangent(j),co=mul(cc[j],cot),combined=sub(co,ss[j]);
  gauge=add(gauge,scale(positiveAbs(combined),1,3));
  cosOnly=add(cosOnly,scale(positiveAbs(co),1,3));
  sineFee=add(sineFee,scale(positiveAbs(ss[j]),1,3));
  qOsc=add(qOsc,sqrt(add(sq(cc[j]),sq(ss[j]))));
  modes.push({j,realSineGauge:toFloat(scale(neg(combined),1,3))});
 }
 // The first six published R592 corrections are individually rounded up.
 // The remaining q < 2.925e-38, sigma < .000068 give shift < 1e-40.
 // Normalization h(0)=0 adds at most another copy of the displacement.
 const head=['.000030225990136','.000000613713597','.000000001027049',
             '5.421511e-15','6.386602e-25','1.407389e-44'].map(I);
 const h592=scale(A(...head,I('1e-40')),2);
 if(upper(h592)>=.0000617)throw Error('normalized R592 shift');
 const phaseShift=A(P(I('1.138'),A(I('2.22e-5'),I('4.2e-8'))),
                    I('.0000617'),I('1.14e-9'),I('3.121473e-6'));
 const rlo=sqrt(I('.966')),rhi=sqrt(I('1.034'));
 const densityMin=mul(I(data.coordinateSlopeLower),rlo);
 const ratioFee=hull(sub(div(U,rlo),U),sub(U,div(U,rhi)));
 const eMaterial=div(I('.121996248398'),densityMin);
 const eRatio=mul(I(data.bodyModelUpper),[0n,abs(ratioFee)]);
 const eTranslation=mul(I(data.modelDerivativeUpper),phaseShift);
 const eP=A(eMaterial,eRatio,I(data.realUniformResidual),eTranslation);
 const b=hull(I('.69447969872'),I('.70523388664')),B=mul(PI,b);
 const meanDifference=positiveAbs(sub(cc[0],scale(B,3)));
 const pairedMeanFee=scale(meanDifference,2,3);
 const residual=A(scale(eP,2,3),pairedMeanFee);
 const south=I('15.547262'),north=I('8.161577');
 const G=A(gauge,scale(south,1,6));
 const s=scale(A(qOsc,eP,meanDifference,scale(add(south,north),1,2)),1,3);
 const Delta=scale(G,2),a0=add(residual,Delta),Bmax=[0n,abs(B)];
 const budget=[512,1024,2048,4096,8192,11700,65536,170000,262144].map(J=>{
  const j=I(J),v=exp(div(Delta,j));
  if(sub(j,s)[0]<=0n)throw Error('one-leg inverse');
  const e0=div(A(P(add(s,Bmax),a0),P(I(2),s,Bmax)),sub(j,s));
  const amp=div(v,sub(U,div(s,j)));
  const known=A(residual,mul(v,e0),div(scale(P(Bmax,Bmax,Bmax),2,3),sq(j)),
                P(sub(v,U),A(Delta,scale(Bmax,2),a0)));
  return {J,knownUpper:upper(known),rawAmplificationUpper:upper(amp),
          sufficientRawUpperThreshold:lower(div(sub(I('.5714555'),known),amp))};
 });
 const values={normalizedH592Shift:upper(h592),phaseValueChange:upper(phaseShift),
  coordinateSlopeLower:lower(densityMin),densityRatio:[lower(rlo),upper(rhi)],
  materialFee:upper(eMaterial),densityRatioFee:upper(eRatio),
  savedPolynomialResidual:data.realUniformResidual,translationFee:upper(eTranslation),
  trueBodyPolynomialError:upper(eP),cosineOnlyGauge:upper(cosOnly),
  sineOnlyGaugeFee:upper(sineFee),completePolynomialGauge:upper(gauge),
  polynomialOscillation:upper(qOsc),actualMeanFee:upper(pairedMeanFee),
  completePairedResidual:upper(residual),completeGauge:upper(G),
  oneLegDeviationOver3:upper(s),signedGapLower:.5714555,budget};
 return {scope:'Actual R607 first same-direction symbol and finite normalization only; raw error, opposite wave, full histories, caps and complementary finite block remain separate.',
  values,modes,exact:Object.fromEntries(Object.entries({bodyError:eP,pairedResidual:residual,gauge:G,oneLeg:s}).map(([k,v])=>[k,v.map(String)]))};
}
if(process.argv[1]?.endsWith('R617-true-label-gauge.mjs')){
 const file=readFileSync(process.argv[2]),sha=createHash('sha256').update(file).digest('hex');
 if(sha!=='8c235a7e80db8fd370c8fab35d61dbf6ae86e408c794ac9cdb4410df8fe76758')throw Error('midpoint bytes changed');
 const result=trueDirectionalGauge(JSON.parse(file));result.midpointSHA256=sha;
 writeFileSync(process.argv[3],JSON.stringify(result,null,2)+'\n');
 console.log('R617_TRUE_LABEL_GAUGE',JSON.stringify(result.values));
 console.log('R617_TRUE_LABEL_GAUGE_SHA256',createHash('sha256').update(readFileSync(process.argv[3])).digest('hex'));
}
