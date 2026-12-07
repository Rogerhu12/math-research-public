import {readFileSync,writeFileSync} from 'node:fs';
import {I,mul,div,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function positiveThinMetricProduct(r){
 const x=r.rows.find(x=>x.deltaPower===24);
 if(!x||x.scaledEulerDensity[0]<.15865778556260||x.scaledEulerDensity[1]>.55718419280373||
 r.moment11over2[0]<.01276402591877||r.moment11over2[1]>.21240129470575)
  throw Error('input exceeds the certified positive endpoint rectangle');
 const pi=[I('3.14159265358979323846264338327950288')[0],I('3.14159265358979323846264338327950289')[1]];
 const lower=div(mul(I('.15865778556260'),I('.01276402591877')),scale(pi,3));
 const upper=div(mul(I('.55718419280373'),I('.21240129470575')),scale(pi,3));
 x.directDb=[toFloat(lower)[0],toFloat(upper)[1]];
 r.postprocess={method:'Monotone endpoint multiplication of the positive Euler and bump-moment bounds, recomputed at Q160. The broad centered-ball product is not used as the positive lower bound.',lowerFactors:['.15865778556260','.01276402591877'],upperFactors:['.55718419280373','.21240129470575'],scaleBits:160};
 return r;
}
if(process.argv[1]?.endsWith('R533-positive-endpoint-product.mjs')){
 const r=positiveThinMetricProduct(JSON.parse(readFileSync(process.argv[2],'utf8')));
 writeFileSync(process.argv[3],JSON.stringify(r,null,2)+'\n');
}
