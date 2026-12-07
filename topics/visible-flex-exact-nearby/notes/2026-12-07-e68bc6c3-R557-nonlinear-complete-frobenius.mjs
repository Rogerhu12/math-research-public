import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {I,add,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {priceNonlinearFullFormInLabelFourier} from './2026-12-07-e68bc6c3-R557-nonlinear-full-form-in-label-fourier.mjs';
import {priceActualRadialInLabelFourier} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';
import {currentPrincipalFull} from './2026-12-07-e68bc6c3-R557-nonlinear-principal-in-label-fourier.mjs';
export function assembleNonlinearCompleteFrobenius(whole,turns){
 const principal={baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))};
 const form=priceNonlinearFullFormInLabelFourier(whole,principal),radial=priceActualRadialInLabelFourier(),angular=currentPrincipalFull();
 const from=z=>z.map(BigInt),rows=form.rows.map(r=>{
  const rad=radial.rows.find(x=>x.side===r.side&&x.J===r.J),ang=angular.rows.find(x=>x.side===r.side&&x.J===r.J),value=add(add(from(r.combinedQ160),from(rad.priceQ160)),from(ang.priceQ160));
  return {side:r.side,J:r.J,completeQ160:value.map(String),completeUpper:toFloat(value)[1]};
 });
 return {status:'Complete physical Frobenius graph at the same R556 nonlinear zero and prescribed alpha; designed grips included; all intermediate cap channels retained',
  physicalState:whole.state,normalization:'norm(P_J D^(1/2) R_*^(-1/2) (R_phys-R_*) R_*^(-1/2) D^(1/2) P_J)',
  form:{dyadicRowUpper:form.dyadicRowUpper,constants:form.constants,rows:form.rows.map(r=>({side:r.side,J:r.J,
   positiveForm:{K:r.positiveForm.K,priceQ160:r.positiveForm.total.Q160},
   exactMoment:{K:r.exactMoment.K,priceQ160:r.exactMoment.total.Q160},
   angularRemainder:{K:r.angularRemainder.K,priceQ160:r.angularRemainder.total.Q160}}))},
  radial:{constants:radial.constants.map(c=>({side:c.side,blocks:c.blocks,selectedTail:c.tailCoefficients.at(-1)})),
   rows:radial.rows.map(({side,J,K,priceQ160,upper})=>({side,J,K,priceQ160,upper}))},
  angular:{constants:angular.constants,rows:angular.rows.map(({side,J,delta,priceQ160,upper})=>({side,J,delta,priceQ160,upper}))},
  rows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
 const result=assembleNonlinearCompleteFrobenius(read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'),read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'));
 const text=JSON.stringify(result,null,2)+'\n';
 console.log(text);
 console.log('BYTES '+Buffer.byteLength(text)+' SHA256 '+createHash('sha256').update(text).digest('hex'));
}
