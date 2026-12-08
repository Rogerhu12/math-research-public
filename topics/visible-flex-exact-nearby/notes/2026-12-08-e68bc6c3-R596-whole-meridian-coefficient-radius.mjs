/* Whole common-clock body radii at the rotation-locked, two-Cauchy R596 field. */
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const read=name=>readFileSync(new URL(name,import.meta.url),'utf8');
const body=read('2026-12-07-e68bc6c3-R562-whole-material-body-transfer.mjs');
const continuation=read('2026-12-08-e68bc6c3-R596-compatible-meridional-continuation.mjs');
const sha=s=>createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0'+s).digest('hex');
if(sha(body)!=='3d79a5ceea9edc4840a3dcb1b0f7d18ec1c6a809'||sha(continuation)!=='ecc47296132e1e72192351c577492913b8d0fdf1')throw Error('different physical transfer');
const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('ambiguous source: '+a);return s.replace(a,b);};
const {I,U,Z,scale,add,sub,mul,div,sqrt,sq,exp,toFloat}=Q;
const prod=(...x)=>x.reduce(mul,U),sum=(...x)=>x.reduce(add,Z);
const high=Function(...Object.keys(Q),'prod','sum',continuation.slice(continuation.indexOf('function high(side)'),continuation.indexOf('function incrementalPositive'))+'\nreturn high')(...Object.values(Q),prod,sum);
const old=JSON.parse(readFileSync(process.argv[2],'utf8'));
const md=JSON.parse(read('2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'));
const comp=read('2026-12-08-e68bc6c3-R596-compact-signed-bank-radius.mjs');
if(sha(comp)!=='0024b48d12a60b5e0d7d0a31fd276bf3d548a505')throw Error('different compact comparison');
const cf=comp.slice(comp.indexOf('const T='),comp.indexOf('const MROWS'))+comp.slice(comp.indexOf('export function currentCompactBankTape'),comp.indexOf('const r=currentCompactBankTape')).replace('export function','function');
const compactInputs=['I','U','Z','add','sub','mul','div','scale','sq','sqrt','exp','log','toFloat'];
const currentCompactBankTape=Function(...compactInputs,cf+'\nreturn currentCompactBankTape')(...compactInputs.map(k=>Q[k]));
const compact=currentCompactBankTape(md,read('2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs'));
let s=body.slice(body.indexOf('const sum='),body.indexOf('if(process.argv')).replace('export function ','function ');
s=once(s,"energy:'1.681389e-9'","energy:'2.160536e-11'"); // divide by 16 in evaluateCell
s=once(s,"shell:'2.50e-6'","shell:'0'");
s=once(s,"m===15?'1.25':'2'","'1'");
s=once(s,"m===15?'1.25':'2.24'","'1'");
s=once(s,"const potential=m===15?geometricPotential:sum(","const potential=sum(");
s=once(s,"m===15?Z:prod(e2,fj,coeff(wlow))","prod(e2,fj,coeff(wlow))");
s=once(s,"let excess=Z,count=0","const rows=[];let excess=Z,count=0");
s=once(s,"function charge(r,length,inside=false,interval){",`function charge(r,length,inside=false,interval){
 for(const [l,h] of [[0,4.29],[7.11,TEND]]){
   const a=Math.max(l,interval[0]-2e-12),b=Math.min(h,interval[1]+2e-12);if(a>=b)continue;
   const v=evaluateCell(r,m,false,false),p=evaluateCell(r,m,false,true);
   const c=b<4.6473||a>6.757?Z:mul(I('13.261'),r.w),g=b<4.6473?Z:I('1.235');
   rows.push([a,b,...[v.radial,v.mixed,v.angular,v.potential,div(mul(c,p.dFlux),I(16)),div(add(mul(c,p.dSlope),mul(g,p.dValue)),I(16))].map(top)]);
 }return;`);
s=once(s,"north?[8.90,12]:[0,2.401]","north?[TEND-(i+1)*3.0599999999/240,TEND-i*3.0599999999/240]:[i*2.3999999999/240,(i+1)*2.3999999999/240]");
s=once(s,"if(geometry)return {m,fluxL2:","return rows;\n if(geometry)return {m,fluxL2:");
const TEND=11.969690529955187;
const make=Function(...Object.keys(Q),'TEND',s+'\nreturn materialBodyTransfer')(...Object.values(Q),TEND);
const polar=old.polar.map((side,b)=>side.jets.map((q,i)=>q.map((v,k)=>i===0?toFloat(add(add(I(v),k===3?I('1.5e-7'):Z),high(b).frame[k]))[1]:v)));
if(old.middle.length!==96||polar.some(x=>x.length!==240))throw Error('incomplete angular jet tube');
let rows=make(md,null,15,{jets:old.middle,s:polar[0],n:polar[1]});
rows.push(...compact);
rows.sort((a,b)=>a[0]-b[0]);
let end=0;
for(const r of rows){if(r[0]>end||r[0]>=r[1]||r.slice(2).some(x=>!(x>=0&&Number.isFinite(x))))throw Error('invalid complete tape');end=Math.max(end,r[1]);}
if(end!==TEND)throw Error('missing northern endpoint');
const bytes=rows.map(r=>JSON.stringify(r)).join('\n')+'\n';
if(process.argv[3])writeFileSync(process.argv[3],bytes);
const cover=(l,r)=>Array.from({length:6},(_,j)=>Math.max(...rows.filter(a=>a[0]<r&&a[1]>l).map(a=>a[j+2])));
console.log(JSON.stringify({count:rows.length,sha256:createHash('sha256').update(bytes).digest('hex'),whole:cover(0,TEND),south:cover(0,4.29),north:cover(7.11,TEND),axis:cover(5.24488,5.24490)}));
