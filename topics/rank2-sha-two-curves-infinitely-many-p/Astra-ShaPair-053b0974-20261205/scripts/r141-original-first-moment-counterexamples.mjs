// Two exact original angular first-moment witnesses; no asymptotic assertion.
import {readFileSync} from 'node:fs';
const quiet={log:()=>{},error:()=>{}};
const source137=readFileSync(new URL('./brandt137-certificate.mjs',import.meta.url),'utf8');
const source219=readFileSync(new URL('./brandt219-certificate.mjs',import.meta.url),'utf8');
const first=new Function('process','console',source137+'\nreturn q=>evaluatePrime(q,pairsByNorm(q));')({argv:['node','source','113','353']},quiet);
const second=new Function('process','console',source219+'\nreturn period;')({argv:['node','source']},quiet);
function logarithm(generator,value,q){
 let term=1;
 for(let k=0;k<q-1;k++){if(term===value)return k;term=term*generator%q;}
 throw Error('Value is outside the generated group');
}
const expected=[[113,7,[0,0],[4,0]],[353,11,[9,0],[0,0]]];
for(const[Q,p,want137,want219]of expected){
 const one=first(Q),two=second(Q);
 const j137=one.product.map(v=>logarithm(two.gen,v,Q)%p);
 const j219=two.moment.map(v=>(v%p+p)%p);
 if(JSON.stringify(j137)!==JSON.stringify(want137)||JSON.stringify(j219)!==JSON.stringify(want219))throw Error('Original moment mismatch');
 console.log(JSON.stringify({Q,p,generator:two.gen,B137:one.product,j137,j219}));
}
