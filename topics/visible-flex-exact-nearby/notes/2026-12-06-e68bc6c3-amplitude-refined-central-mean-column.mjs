import {readFile} from 'node:fs/promises';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {positiveMeanColumn} from './2026-12-06-e68bc6c3-amplitude-positive-only-mean-column.mjs';
const clock=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-amplitude-scalar-witness-R487-848-clock.json',import.meta.url),'utf8'));
const z=positiveMeanColumn(await readScalarNodes(),clock,{n:8192,nuMax:0});
if(z.scalarMeanDerivative[1]>=-.32)throw Error('new central signed-mean column misses the requested derivative budget');
console.log(JSON.stringify(z,null,2));
