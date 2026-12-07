import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {priceWiderCurrentCaps} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
import {mixedCurrentCaps} from './2026-12-07-e68bc6c3-R557-mixed-actual-cap-blocks.mjs';
export function twoLowerCapCuts(whole,turns){
 return {
  whole:priceWiderCurrentCaps(whole,turns,{Js:[2**16,2**17]}),
  mixed:mixedCurrentCaps(whole,turns,{H:2**50,Ls:[2**16,2**17]})
 };
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8'));
 console.log(JSON.stringify(twoLowerCapCuts(
  read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'),
  read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'))));
}
