// Compare the actual generated native periodic primitive to independent full complex DFTs.
// node audit_fft_check.mjs /path/to/recovered/bundle/topics/visible-flexible-closed-surface/scripts
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {metricFFT} from './audit_fft.mjs';
const src=path.resolve(process.argv[2]),sha=b=>createHash('sha256').update(b).digest('hex');
const native=fs.readFileSync(path.join(src,'../repro/source-root/topics/large-amplitude-twist-flex/scripts/f6tail_actual_metric.mjs'));
assert.equal(sha(native),'36e4e642014d5afd733ed3fecc13267d23c40927e1bd2113e53abcdbb588dcb4');
const radix2=Function(native.toString().split('export function periodicPrimitiveReal')[0]+';return fft;')();
const {periodicPrimitiveReal}=await import(pathToFileURL(path.join(src,'q20-metric-384.mjs')));
const n=384,freq=2*Math.PI/n;
let seed=230021601;
function sample(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/(2**32)-.5;}
const rr=Array.from({length:n},sample),ii=Array.from({length:n},sample);
function direct(r,i,inv){
  return Array.from({length:n},(_,k)=>{
    let a=0,b=0;
    for(let j=0;j<n;j++){const x=(inv?1:-1)*freq*((j*k)%n);a+=r[j]*Math.cos(x)-i[j]*Math.sin(x);b+=i[j]*Math.cos(x)+r[j]*Math.sin(x);}
    const v=inv?1/n:1;return [a*v,b*v];
  });
}
const result={};
for(const inv of [false,true]){
  const r=Float64Array.from(rr),i=Float64Array.from(ii),exp=direct(rr,ii,inv);
  metricFFT(r,i,inv,radix2);
  result[inv?'complex_inverse':'complex_forward']=Math.max(...exp.map(([a,b],j)=>Math.hypot(r[j]-a,i[j]-b)));
}
const d=direct(rr,new Float64Array(n),false).map(([a,b],j)=>{
  const k=j<n/2?j:j-n;return j===0||j===n/2?[0,0]:[b/k,-a/k];
});
const p=periodicPrimitiveReal(rr),exp=direct(d.map(v=>v[0]),d.map(v=>v[1]),true);
result.real_primitive=Math.max(...exp.map(([a],j)=>Math.abs(p[j]-a)));
const a=Float64Array.from(rr.slice(0,128)),b=Float64Array.from(ii.slice(0,128)),x=a.slice(),y=b.slice();
metricFFT(a,b,false,radix2);radix2(x,y,false);
result.original_128_bit_identical=a.every((v,j)=>Object.is(v,x[j]))&&b.every((v,j)=>Object.is(v,y[j]));
assert.ok(result.complex_forward<1e-12&&result.complex_inverse<1e-14&&result.real_primitive<1e-14&&result.original_128_bit_identical);
console.log(JSON.stringify(result));
