import assert from 'node:assert/strict';
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';

const path=process.argv[2]??fileURLToPath(new URL('./brandt137-certificate.mjs',import.meta.url));
const source=fs.readFileSync(path,'utf8');
const stop=source.indexOf('const requested=');
assert.ok(stop>0);
const {dyadicIndex,canonicalDyadic,conjugate,evaluateState,evaluatePrime,pairsByNorm}
  =Function(source.slice(0,stop)+'\nreturn {dyadicIndex,canonicalDyadic,conjugate,evaluateState,evaluatePrime,pairsByNorm};')();
let residueQuadruples=0,comparisons=0;
for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++){
  const m=a*a+b*b,n=c*c+d*d;
  if((m+n)%4!==1)continue;
  const state=dyadicIndex.get(canonicalDyadic(conjugate([2*a,2*b,2*c,2*d])));
  assert.ok(Number.isInteger(state));
  const even=m%2?n:m,sign=even%8===4?-1:1;
  for(let r=0;r<138;r++)for(let j=0;j<2;j++){
    assert.equal(evaluateState(138*state+r)[j],sign*evaluateState(r)[j]);comparisons++;
  }
  residueQuadruples++;
}
const at89=evaluatePrime(89,pairsByNorm(89));
assert.deepEqual(at89.product,[4,1]);assert.equal(at89.order,11);
assert.equal(residueQuadruples,64);assert.equal(comparisons,17664);
console.log({residueQuadruples,comparisons,at89});
