import {I,U,add,sub,mul,div,sq,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
const input=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R487-locked-metric-response-receipt.json',import.meta.url),'utf8'));
for(const row of input.results){
 const eta=I(row.eta),s=scale(eta,16),e=I(row.fullRadialResponseH1Error),M=I(row.m===3?'4690.576':'3091.614'),
  w=add(sqrt(sub(sq(I(row.fullTrialH1)),sq(s))),e),sigma=sub(s,e),a=div(w,sigma),b=div(I(16),sigma),
  t=add(U,add(sq(a),sq(b))),factor=sqrt(scale(add(t,sqrt(sub(sq(t),scale(sq(b),4)))),1,2));
 if(sigma[0]<=0n)throw Error('amplitude response crosses zero');
 console.log(JSON.stringify({m:row.m,amplitudeDerivative:toFloat([sub(eta,scale(e,1,16))[0],add(eta,scale(e,1,16))[1]]),
  normalizedColumnLower:toFloat(sigma)[0],perpendicularResponseUpper:toFloat(w)[1],changeOfBorderUpper:toFloat(factor)[1],inverseUpper:toFloat(mul(M,factor))[1]}));
}