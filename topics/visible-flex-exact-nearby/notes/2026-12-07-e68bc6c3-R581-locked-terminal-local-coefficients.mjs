/* Pointwise changes in the four material fields and the two eta loads. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {lockedTube} from './2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs';
const file=s=>readFileSync(new URL('./2026-12-07-e68bc6c3-'+s,import.meta.url),'utf8');
const plain=s=>s.split('\n').filter(l=>!l.startsWith('import ')).join('\n').replaceAll('export ','').split('if(process.argv')[0];
function once(s,a,b){if(s.split(a).length!==2)throw Error('unexpected source near '+a);return s.replace(a,b);}
const md=JSON.parse(file('R539-middle-radial-coefficient-receipt.json'));
const polar=JSON.parse(file('R539-outer-polar-coefficient-receipt.json'));
md.upper[56]=md.upper[56].map((x,j)=>Math.max(x,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][j]));
const {rows:r}=lockedTube(true,true);
const original=file('R562-whole-material-body-transfer.mjs');
if(createHash('sha1').update('blob '+Buffer.byteLength(original)+'\0'+original).digest('hex')!=='3d79a5ceea9edc4840a3dcb1b0f7d18ec1c6a809')throw Error('different field evaluator');
let s=plain(original);
s=once(s,"energy:'1.681389e-9',shell:'2.50e-6',width:1/2048,left:6.23048,right:6.233","energy:'4.505093e-11',shell:'2.482509e-7',width:7/2048,left:6.215780,right:6.229946");
s=once(s,"m===15?'1.25':'2'","m===15?'1':'2'");
s=once(s,"m===15?'1.25':'2.24'","m===15?'1':'2.24'");
s=once(s,'const potential=m===15?geometricPotential:sum(','const potential=sum(');
s=once(s,'m===15?Z:prod(e2,fj,coeff(wlow))','prod(e2,fj,coeff(wlow))');
s=once(s,'let excess=Z,count=0','const records=[];let excess=Z,count=0');
s=once(s,'function charge(r,length,inside=false,interval){',`function charge(r,length,inside=false,interval){
 const B=evaluateCell(r,m,inside),P=evaluateCell(r,m,inside,true);
 const c=interval[0]>6.757||interval[1]<4.6473?Z:mul(I('13.261'),r.w),g=interval[1]<4.6473?Z:I('1.235');
 records.push([interval[0],interval[1],...['radial','mixed','angular','potential'].map(k=>top(B[k])),top(div(mul(c,P.dFlux),I(16))),top(div(add(mul(c,P.dSlope),mul(g,P.dValue)),I(16)))]);`);
s=once(s,'north?[8.90,12]:[0,2.401]','north?[11.969690529955187-(i+1)*3.0599999999/240-2e-12,11.969690529955187-i*3.0599999999/240+2e-12]:[i*2.3999999999/240-2e-12,(i+1)*2.3999999999/240+2e-12]');
s=once(s,'if(geometry)return {m,fluxL2:', 'return records;\n if(geometry)return {m,fluxL2:');
const data=Function(...Object.keys(Q),s+'\nreturn materialBodyTransfer')(...Object.values(Q))(md,polar,15,{jets:r.middle,s:r.polar[0].jets,n:r.polar[1].jets});
const T=11.969690529955187;
const clipped=data.map(z=>[Math.max(0,z[0]-1e-12),Math.min(T,z[1]+1e-12),...z.slice(2)]).sort((a,b)=>a[0]-b[0]);
let end=0;for(const [l,r] of clipped){if(l>end)throw Error('gap '+l);end=Math.max(r,end);}if(end!==T)throw Error('incomplete');
const price=(l,r)=>{const rows=clipped.filter(z=>z[0]<r&&z[1]>l);return Array.from({length:6},(_,j)=>Math.max(...rows.map(z=>z[j+2])));};
const bytes=clipped.map(z=>JSON.stringify(z)).join('\n')+'\n';
if(process.argv[2])writeFileSync(process.argv[2],bytes);
console.log(JSON.stringify({rows:clipped.length,sha256:createHash('sha256').update(bytes).digest('hex'),whole:price(0,T),negative:price(4.6714,6.23094),example:price(4.9485,4.9495)}));
