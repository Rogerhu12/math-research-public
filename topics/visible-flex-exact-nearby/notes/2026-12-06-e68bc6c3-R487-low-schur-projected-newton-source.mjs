import {readFileSync} from 'node:fs';
import {I,add,sq,sqrt,div,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const name=s=>new URL('./'+s,import.meta.url);
const key='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203';
export function projectedNewtonPrice(green,head){
 if(green.identity.stateSha256!==key||head.ports.id!==key||green.identity.timesSha256!==head.ports.time)throw Error('physical identities differ');
 const source=green.parts.signedForcing.completeLowWithSignedCaps,rows=[];
 if(!source.normalizedMaterialAngle||source.leaves!==11906||source.rows.length!==8)throw Error('incorrect signed forcing');
 for(const [index,m] of [3,7].entries()){
  const tests=source.rows.slice(0,m+1);
  if(tests.some((x,j)=>x.j!==j))throw Error('wrong forcing basis');
  const bare=sqrt(tests.reduce((s,v)=>add(s,sq(I(v.modeWeakUpper))),I(0))),rad=I(index?'.000000000008243':'.000000000004539'),
   gauges=head.ports.gauges,field=add(bare,rad),B=I(index?'.00167385':'.00295925'),
   total=sqrt(add(sq(field),add(sq(I(gauges.centerDifference.absoluteUpper)),sq(I(gauges.amplitudeDifference.absoluteUpper))))),
   reduced=div(total,B),a=head.border[index].inertias[0];
  if(head.border[index].m!==m||a.excess!==2||I(a.shift-a.posterior)[0]<B[1])throw Error('uncertified third gap');
  rows.push({m,physicalSignedFieldUpper:toFloat(bare)[1],completeReducedRhsUpper:toFloat(total)[1],thirdGap:toFloat(B)[0],responseOffTwoSmallestUpper:toFloat(reduced)[1]});
 }
 return rows;
}
const green=JSON.parse(readFileSync(name('2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json'))),
 head=JSON.parse(readFileSync(name('2026-12-06-e68bc6c3-R487-low-schur-complete-material-receipt.json')));
console.log(JSON.stringify(projectedNewtonPrice(green,head),null,2));
