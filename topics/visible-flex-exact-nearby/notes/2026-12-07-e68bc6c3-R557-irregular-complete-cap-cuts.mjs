import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {I} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {widerRadialTail} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
import {highDerivativeCompleteCaps} from './2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs';

// table is the existing weightedCompleteCaps output; no old physical producer is run.
export function irregularCompleteCaps(weighted,whole,current){
 if(weighted.state!==whole.state||whole.state!==current.baseState)throw Error('different actual points');
 const tail=(c,lambda)=>{
  let r=widerRadialTail(c,lambda);
  if(c.side==='north')for(const t of weighted.table)if(I(t.lambda)[1]<=lambda[0]){
   const v=t.priceQ160.map(BigInt);if(!r||v[1]<r[1])r=v;
  }
  return r;
 };
 return highDerivativeCompleteCaps(whole,current,{Js:[24576,26624,28672],H:2**50,N:16,radialTail:tail});
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 if(!process.argv[2])throw Error('Pass the existing weighted-Langer JSON output; do not replay its producer.');
 const raw=JSON.parse(readFileSync(process.argv[2],'utf8')),weighted=raw.data??raw,
 read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8')),
 result=irregularCompleteCaps(weighted,
 read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'),
 read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'));
 console.log(JSON.stringify({sha256:createHash('sha256').update(JSON.stringify(result)+'\n').digest('hex'),data:result}));
}
