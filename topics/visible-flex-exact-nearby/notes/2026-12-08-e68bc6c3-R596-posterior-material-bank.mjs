/* Pointwise compact coefficient prices from the true R596 low response posterior. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const read=n=>readFileSync(new URL(n,import.meta.url),'utf8');
const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('ambiguous compact coefficient expression');return s.replace(a,b);};
const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,scale,toFloat}=Q;
const lo=(a,b)=>a[1]<b[1]?a:b;
const t=(...v)=>v.map(I).reduce(mul,U),a=(...v)=>v.map(I).reduce(add,Z);
const E=I('3.263535e-12'),xi=I('1.8463061e-7');
function trace(r){
 let s=Z;
 for(let j=0;j<=46;j++){
  const n=3*j,d=sqrt(I(1+n*n)),e=exp(scale(d,-2));
  s=add(s,div(t(j===0&&r===0?1:n**(2*r),add(U,e)),t(j?1:2,d,sub(U,e))));
 }
 return t(sqrt(s),E);
}
const traceY=[trace(0),trace(1),trace(2)];
function lowJet(base,trial,c,i,md,shell){
 const [wb,iw,uu]=[c[7],c[8],c[9]],iw2=sq(iw);
 const old=base.map((z,k)=>a(t('1.18',z),t(4,trial[k]),i===56?t(3,shell[k]):Z));
 const L=a(t(sq(wb),old[3]),t(uu,wb,old[1]));
 let vel=t(wb,old[1]);
 if(md.groups[i+1]-md.groups[i]<.063)throw Error('one-sided velocity interval too long');
 for(let k=5;k<=22;k++){
  const delta=div(U,I(2**k));
  vel=lo(vel,a(div(E,sqrt(delta)),t('.5',delta,L)));
 }
 const pt=t('9.643651',vel),mt=t('776.658227',vel);
 return [traceY[0],t(iw,pt),t(iw,traceY[1]),old[3],
   t(iw2,a(mt,t(uu,traceY[1]))),t(iw2,a(traceY[2],t(uu,pt)))].map((z,k)=>lo(z,old[k]));
}
const original=read('2026-12-08-e68bc6c3-R596-compact-signed-bank-radius.mjs');
if(createHash('sha1').update('blob '+Buffer.byteLength(original)+'\0'+original).digest('hex')!=='0024b48d12a60b5e0d7d0a31fd276bf3d548a505')throw Error('different compact comparison');
let src=original.slice(original.indexOf('const T='),original.indexOf('const MROWS'))+
        original.slice(original.indexOf('export function currentCompactBankTape'),original.indexOf('const r=currentCompactBankTape')).replace('export function','function');
src=once(src,"T('3e-7',trial1[i])","T('1.8463061e-7',trial1[i])");
src=once(src,"xi=I('2.170103e-7'),eta=I('1.350335e-12')","xi=I('1.8463061e-7'),eta=I('1.030582e-12')");
src=once(src,"const z=ys[i].map((v,k)=>A(T('1.18',v),trial[k],shell?shellJet[k]:Z));",
              "const z=lowJet(ys[i],trial,t,i,md,shellJet).map((v,k)=>A(v,trial[k],shell?shellJet[k]:Z));");
const names=['I','U','Z','add','sub','mul','div','scale','sq','sqrt','exp','log','toFloat'];
const make=Function(...names,'lowJet',src+'\nreturn currentCompactBankTape')(...names.map(k=>Q[k]),lowJet);
const rows=make(JSON.parse(read('2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json')),
                read('2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs'));
const incoming=readFileSync(process.argv[2],'utf8');
if(createHash('sha256').update(incoming).digest('hex')!=='e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848')throw Error('different complete preceding envelope');
let patched=0;
const out=incoming.trim().split('\n').map(line=>{
 const original=JSON.parse(line),q=rows.find(r=>r[0]===original[0]&&r[1]===original[1]);
 if(!q)return original;
 patched++;return original.map((x,j)=>j<2?x:Math.min(x,q[j]));
});
if(patched!==47||out.length!==582)throw Error('incomplete compact replacement');
const bytes=out.map(r=>JSON.stringify(r)).join('\n')+'\n';
if(process.argv[3])writeFileSync(process.argv[3],bytes);
const maxima=(l,r)=>Array.from({length:6},(_,j)=>Math.max(...out.filter(x=>x[0]<r&&x[1]>l).map(x=>x[j+2])));
console.log(JSON.stringify({patched,total:out.length,sha256:createHash('sha256').update(bytes).digest('hex'),trace:traceY.map(z=>toFloat(z)[1]),
 core:maxima(4.54,6.86),section:maxima(5.24488,5.24490),panel:maxima(4.9485,4.9495)}));
