// Extra rows of the original upper-endpoint comparison for the dynamic partition.
import {readFileSync} from 'node:fs';
import * as A from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const get = file => readFileSync(new URL('../'+file+'.mjs',import.meta.url),'utf8');
const cover=readFileSync(new URL('r634_cover_repeated_rectangles.mjs',import.meta.url),'utf8');
const {edges,repeat,flt}=Function('A','get',cover.slice(cover.indexOf('const joint='),cover.indexOf('const e=L.map'))+'return {edges,repeat,flt};')(A,get);
const levels=[75000,90000,131072,196608,262144];
for(const [i,l] of [24576,27500,32000,38000,45000,64000,68500].entries()){
 for(const h of levels){
  const f=flt(l===27500?27000:l,h).price[1],b=repeat(edges(l),edges(h))[1],z=f<b?f:b;
  const cents=i<5?35462:i===5?12510:11324;
  const lower=h===75000?cents:(i<5?16000:i===5?6200:5700);
  if(z*100n<BigInt(lower)*A.ONE||h===75000&&z>=BigInt(i<5?355:i===5?126:114)*A.ONE)throw Error([i,l,h]);
 }
}
console.log('dynamic partition bounds proved');
