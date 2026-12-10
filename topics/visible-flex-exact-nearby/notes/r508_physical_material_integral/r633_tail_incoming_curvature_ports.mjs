import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import * as A from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const file=(name)=>readFileSync(new URL('../'+name,import.meta.url),'utf8');
function verified(name,expected){
  const s=file(name),digest=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0'+s).digest('hex');
  if(digest!==expected)throw Error(name+' has changed');
  return s;
}
function part(s,from,to) {
  const i=s.indexOf(from),j=s.indexOf(to,i);if(i<0||j<=i)throw Error(from);
  return s.slice(i,j);
}
function once(s,from,to){
  if(!s.includes(from)||s.indexOf(from)!==s.lastIndexOf(from))throw Error(from);
  return s.replace(from,to);
}
const four=verified('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const source=verified('2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.mjs','ff2804e50887f3438575510a05ac57cdfaa7b84d');
let body=part(source,'const pre=part','export function complete');
body=once(body,"'.00090':'.00096'","'.000183':'.000183'");
body=once(body,"const tau=sub(s,I('.000759'));pos(s,I('.000759'))","const tau=sub(s,I('.000001'));pos(s,I('.000001'))");
body=once(body,'return {crc,dist,trace,weak:', 'return {crc,dist,trace,beta,K0,Jb,weak:');
const forms=Function('A','four','part',body+';return {inc:incoming,own};')(A,four,part);
const bound=[['.000461','2.59','1.75','5.15','.887'],['.000391','2.17','4.24','8.40','.496']];
for(const e of [0,1]){
 const s=forms.inc(e,114688,354),r=bound[e].map(A.I);
 for(const [i,k] of ['dist','Jb','K0','beta'].entries())if(s[k][1]>=r[i][0])throw Error(k);
 if(s.crc[0]<=r[4][1])throw Error('coercivity');
 console.log(JSON.stringify({side:e,physicalDisplacement:A.toFloat(s.dist),jacobian:A.toFloat(s.Jb),energy:A.toFloat(s.K0),collar:A.toFloat(s.beta),coercivity:A.toFloat(s.crc)}));
}
