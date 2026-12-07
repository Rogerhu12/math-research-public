import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {I} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {currentRadialParameters,actualRadialTail} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';
import {priceSmallCurrentCaps} from './2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs';
import {widerCollars,encloseWiderCollars} from './2026-12-07-e68bc6c3-R557-wider-positive-langer.mjs';
export function widerRadialTail(c,lambda){
 let best=actualRadialTail(c,lambda);
 for(const box of widerCollars.filter(x=>x.side===(c.side==='south'?0:1))){
  const tail=actualRadialTail({...c,...box},lambda);
  if(tail&&(!best||tail[1]<best[1]))best=tail;
 }
 return best;
}
export function priceWiderCurrentCaps(whole,turns,{Js}={}){
 // All selected spectral cuts already satisfy lambda*A_old >= 2.
 // Every additional collar is longer, so each lambda*B continuation is valid.
 for(const c of currentRadialParameters)for(const b of widerCollars.filter(x=>x.side===(c.side==='south'?0:1))){
  if(I(b.A)[0]<=I(c.A)[1])throw Error('new collar must contain original collar');
 }
 return priceSmallCurrentCaps(whole,turns,{radialTail:widerRadialTail,...(Js?{Js}:{})});
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8'));
 const turns=read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json');
 const germs=encloseWiderCollars(
  read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
  read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),turns);
 console.log(JSON.stringify({germs,caps:priceWiderCurrentCaps(read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'),turns)}));
}
