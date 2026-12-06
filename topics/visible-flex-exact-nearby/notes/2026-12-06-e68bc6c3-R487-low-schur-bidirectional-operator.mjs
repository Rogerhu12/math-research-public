import {readFileSync} from 'node:fs';
import {pricePhysicalTransfer,priceSeparatedBands,pricePhysicalForcings,priceAllAngularRadialComplement} from './2026-12-06-e68bc6c3-R487-low-schur-paired-operator-price.mjs';
const read=name=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-low-schur-'+name,import.meta.url),'utf8'));
export function finalBidirectionalPrice(){
 const a=read('paired-first-receipt.json').pairs,h=read('bidirectional-hessian-receipt.json').pairs,column=read('physical-curvature-column-receipt.json');
 if(a.length!==2||h.length!==2)throw Error('both adjacent changes required');
 for(let i=0;i<2;i++){
  if(a[i].timeSHA!==h[i].timeSHA||JSON.stringify(a[i].identities)!==JSON.stringify(h[i].identities)||h[i].price.strip!=='.045'||h[i].price.cells!==7233)throw Error('inconsistent true field identity');
  for(const [to,from] of [['whole','sup'],['integral','integral'],['polar','polar']])for(const k of ['aW','st','tt'])a[i].price[to][k]=Math.min(a[i].price[to][k],h[i].price[from][k]);
 }
 const out={};for(const wideControl of [false,true])for(const complex of [false,true])out[(wideControl?'wide':'actual')+(complex?'Complex':'Real')]=pricePhysicalTransfer(...a,column,{wideControl,complex});
 out.radial=priceAllAngularRadialComplement(out.actualReal);out.sep=priceSeparatedBands(out.actualComplex,46,2048);out.borders=pricePhysicalForcings(...a,out.actualComplex,column);return out;
}
if(process.argv[1]?.endsWith('R487-low-schur-bidirectional-operator.mjs'))console.log(JSON.stringify(finalBidirectionalPrice(),null,2));
