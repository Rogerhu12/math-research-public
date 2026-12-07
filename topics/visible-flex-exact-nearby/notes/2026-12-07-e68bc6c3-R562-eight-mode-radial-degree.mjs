import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {I,U,Z,add,sub,mul,div,sq,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {nodeTransfer} from './2026-12-07-e68bc6c3-R539-moderate-shell-node-transfer.mjs';
import {nonlinearRadialDegree} from './2026-12-07-e68bc6c3-R539-nonlinear-radial-degree.mjs';
const sum=(...x)=>x.reduce(add,Z);
const product=(...x)=>x.reduce(mul,U);
const cost=x=>toFloat(x)[1];
const verify=(key,x,limit)=>{if(x[1]>=I(limit)[0])throw Error(key+' exceeds '+limit);return cost(x);};

export function eightModeDegree(middle,outer){
 const support=[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181];
 const coefficients={...middle,upper:middle.upper.map(row=>row.slice())};
 if(!(middle.groups[56]<6.2128 && middle.groups[57]>6.2300))throw Error('wrong support group');
 coefficients.upper[56]=coefficients.upper[56].map((a,j)=>Math.max(a,support[j]));
 const initialInverse=I('1885.25'), e=I('1.212665e-11'), first=I('1.720428e-9');
 const defect=sum(I('1.110e-16'),I('4e-16'),I('1e-15'));
 const actualColumn=sum(I('.000012435'),mul(initialInverse,I('1.157712e-7')));
 const cases=[
  {width:'3.25e-6',middleScale:'2.20',forcing:'1.895e-8',extra:'1.343e-8',reference:'3.77e-9'},
  {width:'6e-6',middleScale:'2.24',forcing:'3.25e-8',extra:'2.698e-8',reference:'4.74e-9'}
 ];
 return cases.map(c=>{
  const h=div(I(7),I(2048));
  const forcing=div(mul(I('1.001'),sum(I('7.33e-9'),mul(I(c.width),sum(I('.0087674'),mul(h,sum(I('1.0258'),mul(h,I('2.213')))))))),
                    sq(I('1.5816')));
  verify('forcing',forcing,c.forcing);
  if(sum(I(c.extra),I('5.52433e-9'))[0]<I(c.forcing)[1])throw Error('middle adjustment');
  const L=nodeTransfer(7,{smooth:true,sum:c.width,projected:c.forcing,unprojected:'2.6e-7'});
  const d=sqrt(sum(sq(I(L.field)),sq(I(L.metric)),sq(I(L.kw))));
  const M=div(initialInverse,sub(U,mul(initialInverse,d)));
  verify('smooth inverse',M,'2855');
  const multiplier=add(U,mul(M,d));
  const base=sum(e,mul(multiplier,first),mul(M,add(defect,mul(d,e))));
  const column=sum(mul(multiplier,actualColumn),mul(M,I('2e-10')));
  const correction=sum(base,mul(I(c.width),column));
  verify('smooth correction',correction,c.reference);
  const degree=nonlinearRadialDegree(middle,outer,7,{
     coefficients,middleScale:c.middleScale,reference:c.reference,extraStrong:{56:c.extra}
  });
  const weak=I(degree.rawWeak.total);
  const energy=sum(I(c.reference),mul(M,weak));const fraction=div(energy,I('7.1e-9'));
  const interiors=[degree.middleJetRatio,...degree.polarJetRatios,...degree.polarCutRatios].map(v=>I(v));
  for(const bound of interiors)verify('jet or boundary',bound,'1');
  verify('energy fraction',fraction,'1');
  return {width:c.width,middleScale:c.middleScale,operatorChange:cost(d),smoothInverse:cost(M),
    shellDifferentialError:'2e-10',shellFreeStep:cost(base),unitControl:cost(column),reference:cost(correction),
    projectedStrong:cost(forcing),degreeProjectedInput:c.forcing,incrementMiddle56:c.extra,
    weakRemainder:degree.rawWeak.total,energy:cost(energy),energyRatio:cost(fraction),
    middleJetRatio:degree.middleJetRatio,polarJetRatios:degree.polarJetRatios,cutRatios:degree.polarCutRatios,
    polarDirichletAperture:degree.rawWeak.cap.map(v=>v.complexT),maximumRelativeWChange:degree.rawWeak.maximumRelativeWChange};
 });
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const load=key=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+key+'-coefficient-receipt.json',import.meta.url),'utf8'));
 console.log(JSON.stringify(eightModeDegree(load('middle-radial'),load('outer-polar')),null,2));
}
