import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {capFormEnvelope,priceWholePositiveForm} from './2026-12-06-e68bc6c3-R498-positive-cap-form-envelope.mjs';
const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const data=read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const expected=read('./2026-12-06-e68bc6c3-R498-positive-cap-form-receipt.json');
const points=[0,1].map(side=>{
  const m=capFormEnvelope(data,side,expected.cells);
  return {side,zeroTraceReserve:m.zeroTraceReserve.toString(),bounds:[1024,2048,3360,4096,8192,32768].map(nu=>({nu,q128:priceWholePositiveForm(m,nu)}))};
});
const sha=createHash('sha256').update(JSON.stringify(points)).digest('hex');
if(sha!==expected.sha256ExactRows)throw Error('whole cap envelope differs from the recorded exact output');
console.log(JSON.stringify({sha,points},null,2));
