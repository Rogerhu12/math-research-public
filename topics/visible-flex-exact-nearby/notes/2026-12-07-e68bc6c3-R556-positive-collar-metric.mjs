import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {positiveReferenceCurvature} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
const {ONE,I,as,add,sub,mul,div,neg,one,zero}=pairedFieldPrimitives();
const scale=1n<<32n;
const toF=x=>[Number(x[0])/2**128-2**-45*(Math.abs(Number(x[0])/2**128)+1),Number(x[1])/2**128+2**-45*(Math.abs(Number(x[1])/2**128)+1)];
export function priceCollarMetric(data,original,times){
 const o=positiveReferenceCurvature(data,original.eta,true),e0=positiveReferenceCurvature(data,0,true),
   e1=positiveReferenceCurvature(data,1,true),radius=physicalRadiusOracle(data,original.eta,original.lambdaMetric);
 const sJ=original.southJoinQ160.map(BigInt),off=[sJ[0]/scale,(sJ[1]+scale-1n)/scale],
   eta=I('.0000000001335')[1],ep=[-eta,eta],out=[];
 for(let s=0;s<2;s++){
   const r=s?6.230920331077979:4.671418214845623,shift=s?5e-10:3e-11,
    l=s?r-shift:r-.006-shift,h=s?r+.006+shift:r+shift;
   const points=[l,...times.filter(t=>l<t&&t<h),h],rows=[];
   for(let j=1;j<points.length;j++){
     const a=points[j-1],b=points[j],count=Math.ceil((b-a)/.000010);
     for(let k=0;k<count;k++){
       const x=k===0?a:a+(b-a)*k/count,y=k+1===count?b:a+(b-a)*(k+1)/count;
       const T=[as(x)[0]-off[1],as(y)[1]-off[0]];
       const base=radius.atMaterial(x,y),gp=o.rootSlope(T);
       const du=mul(ep,sub(e1.u(T),e0.u(T))),dk=mul(ep,sub(e1.k(T),e0.k(T))),dp=mul(ep,sub(e1.rootSlope(T),e0.rootSlope(T)));
       // Physical metric perturbations use exactly the same conformal clock; u'=-k.
       rows.push({time:[x,y],w:toF(base.w),u:[toF(base.u),toF(neg(base.k))],k:[toF(base.k),toF(gp)],du:[toF(du),toF(neg(dk))],dk:[toF(dk),toF(dp)],dlogw:1.649e-10});
     }
   }
   out.push(rows);
 }
 return out;
}
if(process.argv[1]?.endsWith('R556-positive-collar-metric.mjs')){
 const read=n=>JSON.parse(readFileSync(new URL(n,import.meta.url)));
 const data=read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),b=read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
 const raw=readFileSync(process.argv[2]);
 if(createHash('sha256').update(raw).digest('hex')!=='ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b')throw Error('different clock');
 writeFileSync(process.argv[3],JSON.stringify(priceCollarMetric(data,b,JSON.parse(raw).times)));
}
