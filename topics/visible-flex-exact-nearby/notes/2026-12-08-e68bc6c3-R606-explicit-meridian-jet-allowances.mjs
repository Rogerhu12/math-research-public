/* The six signed-reference jet allowances entering the two R606 comparisons. */
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const read=name=>readFileSync(new URL(name,import.meta.url),'utf8');
const hash=s=>createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0'+s).digest('hex');
const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('ambiguous jet observer');return s.replace(a,b)};
const old=JSON.parse(readFileSync(process.argv[2],'utf8'));
const md=JSON.parse(read('2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'));
const compact=read('2026-12-08-e68bc6c3-R596-compact-signed-bank-radius.mjs');
const posterior=read('2026-12-08-e68bc6c3-R596-posterior-material-bank.mjs');
const outer=read('2026-12-08-e68bc6c3-R596-compatible-meridional-continuation.mjs');
if(hash(compact)!=='0024b48d12a60b5e0d7d0a31fd276bf3d548a505'||hash(outer)!=='ecc47296132e1e72192351c577492913b8d0fdf1')throw Error('different comparison');
let src=compact.slice(compact.indexOf('const T='),compact.indexOf('const MROWS'))+
        compact.slice(compact.indexOf('export function currentCompactBankTape'),compact.indexOf('const r=currentCompactBankTape')).replace('export function','function');
const original='const z=ys[i].map((v,k)=>A(T(\'1.18\',v),trial[k],shell?shellJet[k]:Z));';
const patched='const z=lowJet(ys[i],trial,t,i,md,shellJet).map((v,k)=>A(v,trial[k],shell?shellJet[k]:Z));';
// Exact same lowJet routine as the posterior reduction, including conservative old input at shell group 56.
const low=posterior.slice(posterior.indexOf('const lo='),posterior.indexOf('const original='));
let combined=once(src,"T('3e-7',trial1[i])","T('1.8463061e-7',trial1[i])");
combined=once(combined,"xi=I('2.170103e-7'),eta=I('1.350335e-12')","xi=I('1.8463061e-7'),eta=I('1.030582e-12')");
combined=once(combined,original,patched);
const expr='result.push([lo,end,...z.map((x,k)=>toFloat(shell?sub(x,shellJet[k]):x)[0]*(1-1e-10)),up(t[8]),up(t[9])]);continue;';
const names=['I','U','Z','add','sub','mul','div','scale','sq','sqrt','exp','log','toFloat'];
const evalC=(s,prefix)=>{
 const body=once(s,'const [v,pr,pa,hx,hm,hc]=z;',expr+'const [v,pr,pa,hx,hm,hc]=z;');
 return Function(...names,prefix+body+'\nreturn currentCompactBankTape')(...names.map(x=>Q[x]))(md,read('2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs'));
};
const core=evalC(combined,low),wide=evalC(src,'');
const result=core.map((v,i)=>v.map((x,k)=>k>=2&&k<8?Math.min(x,wide[i][k]):x));
const prod=(...xs)=>xs.reduce(Q.mul,Q.U),sum=(...xs)=>xs.reduce(Q.add,Q.Z);
const high=Function(...Object.keys(Q),'prod','sum',outer.slice(outer.indexOf('function high(side)'),outer.indexOf('function incrementalPositive'))+'\nreturn high')(...Object.values(Q),prod,sum);
const TEND=11.969690529955187;
const emit=(l,r,a,iw,u)=>{
 for(const [x,y] of [[0,4.29],[7.11,TEND]]){
  const left=Math.max(x,l-2e-12),right=Math.min(y,r+2e-12);
  if(right>left)result.push([left,right,...a.map(z=>z*(1-1e-11)),iw*(1+1e-9),u*(1+1e-9)]);
 }
};
for(let i=0;i<96;i++)emit(md.groups[i],md.groups[i+1],old.middle[i],md.upper[i][8]+1e-6,md.upper[i][9]+1e-6);
for(let b=0;b<2;b++)for(let i=0;i<240;i++){
 const h=(b?3.0599999999:2.3999999999)/240,l=b?TEND-(i+1)*h:i*h,r=b?TEND-i*h:(i+1)*h;
 const a=old.polar[b].jets[i].map((x,k)=>i===0?Q.toFloat(Q.add(Q.add(Q.I(x),k===3?Q.I('1.5e-7'):Q.Z),high(b).frame[k]))[0]:x);
 emit(l,r,a,1.000001*Math.exp(-.96*i*h)/(b?.00973326:.01831562),2.4);
}
result.sort((a,b)=>a[0]-b[0]);if(result.length!==582)throw Error('incomplete physical partition');
writeFileSync(process.argv[3],JSON.stringify(result)+'\n');
