/* Uses the two verified base scalar slices; only the new nonlinear uncertainty changes. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const previous=new URL('./2026-12-07-e68bc6c3-R579-physical-root-symbols.mjs',import.meta.url);
let code=readFileSync(previous,'utf8');
const blob=createHash('sha1').update('blob '+Buffer.byteLength(code)+'\0').update(code).digest('hex');
if(!code.includes('angularDegree=72n')||!code.includes('const cases=['))throw Error('unexpected angular kernel');
code=code.slice(0,code.indexOf('const cases=[')).replace('angularDegree=72n','angularDegree=138n')
 .replace(/from '(\.\/[^']+)'/g,(_,n)=>'from '+JSON.stringify(new URL(n,previous).href))
 .replaceAll('import.meta.url',JSON.stringify(previous.href));
code+=`const eta='1.387516e-12',jets=[
 ['3.672288e-10','1.216776e-8','2.150871e-9','3.833449e-6','9.742321e-7','2.127839e-7'],
 ['3.673e-10','6.411e-9','1.368e-9','6.549e-7','3.269e-7','8.733e-8']];
const out=evaluateNonlinearTurningCoefficients(metric,base,slices,1024,2048,{eta,jets});
console.log('P46_TWO_ROOTS '+JSON.stringify(out));`;
console.log('REFERENCE_KERNEL',blob);
await import('data:text/javascript;base64,'+Buffer.from(code).toString('base64'));
