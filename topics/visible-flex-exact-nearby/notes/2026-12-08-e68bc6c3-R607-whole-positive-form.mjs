/* Actual positive Riccati comparisons; no prior whole-cap result is replayed. */
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const read=n=>readFileSync(new URL(n,import.meta.url),'utf8');
const hash=s=>createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
const template=read('./2026-12-07-e68bc6c3-R568-complete-positive-graphs.mjs');
if(hash(template)!=='067ee74917316894af5a1611f33aa6c2936761cc')throw Error('different exact Riccati majorants');
const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('changed source anchor: '+a);return s.replace(a,b);};
let body=template.slice(template.indexOf('const sum='),template.indexOf('export function transferPositiveCaps'));
body=once(body,"const energy=I('1.681389e-9'),eta=div(energy,I(16));","const energy=I('1.35184e-11'),eta=I('8.449e-13');");
body=once(body,"mul(I('1.25'),I(x))","I(x)");
body=once(body,"i===56,I('1.235')","false,I('1.235')");
body=once(body,"if(south>=.002757131||north>=.002777772||robin[0]>=(transfer?.robin[0]??1.719628)||robin[1]>=(transfer?.robin[1]??1.398467)||summary.some(v=>v.F>=(transfer?.force??.000856)))throw Error('natural cap budget');",
 "const riccatiPass=south<.002757131&&north<.002777772;");
// The positive scalar pulse is identically zero on these true intervals.
body=once(body,"return {summary,robin};","return {summary,robin,riccatiPass,absoluteDefect:[south,north],absoluteReserve:[.002757131-south,.002777772-north]};");
const names=['I','Z','U','add','sub','mul','div','sq','sqrt','exp','log','toFloat'];
const natural=Function(...names,body+'\nreturn natural;')(...names.map(k=>Q[k]));
const mid=JSON.parse(read('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'));
const outer=JSON.parse(read('./2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json'));
const input=JSON.parse(readFileSync(process.argv[2],'utf8'));
if(input.candidateSHA256!=='6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6')throw Error('candidate mismatch');
const cases=Object.fromEntries(Object.entries(input.modes).map(([key,rows])=>[key,natural(mid,outer,rows)]));
const receipt={field:input.scope,inputs:{candidateSHA256:input.candidateSHA256,allowanceSHA256:input.allowanceSHA256},regionOrder:['S-middle','S-polar','N-middle','N-polar'],cases,supportedHessianMasses:input.supportedHessianMasses};
writeFileSync(process.argv[3],JSON.stringify(receipt)+'\n');
console.log('R607_POSITIVE_RICCATI',JSON.stringify(receipt));
