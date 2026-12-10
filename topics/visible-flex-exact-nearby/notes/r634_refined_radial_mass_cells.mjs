// Refine only poorly resolved *radial* metric cells of the existing R607 clock.
// Its reference scalar, signed B,H tapes and all cross-foot characteristics stay fixed.
import {readFileSync, writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {I,sym,add,mul,neg,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const hash=x=>createHash('sha256').update(x).digest('hex'),read=p=>readFileSync(p);
const data=JSON.parse(read(new URL('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const clock=read(process.argv[2]);
if(hash(clock)!=='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599')throw Error('original physical clock changed');
const frames=JSON.parse(clock), get=amplitudeCells(data,4),eta=I('8.449e-13'),xi=I('1.699863e-7'),rt=[4.671418214845624,6.230920331077978];
const as=([a,b])=>[I(a)[0],I(b)[1]],intersect=(v,b)=>[Math.max(v[0],b[0]),Math.min(v[1],b[1])];
const four=JSON.parse(read(process.argv[3]));
if(hash(read(process.argv[3]))!=='c5273ee674988d4fa22fe04a6099c348659f0e8359ffbc573f64a72277d30a78')throw Error('four original subgrids changed');
const keep=new Set(four.original.map(a=>a[0])), rows=[...four.rows];
const selection=[];
for(const [index,f] of frames.entries()){
 const {l,r}=f,q=f.q[0],span=f.q2[1]-f.q2[0],score=(r-l)*span/(4*q**1.75);
 if(keep.has(index)||f.core||q<=0||Math.min(l-rt[0],rt[1]-r)<.0008||!(score>3))continue;
 const parts=score>80?64:score>15?32:16;
 selection.push([index,parts]);
 let left=l;
 for(let j=1;j<=parts;j++){
  const right=j===parts?r:l+(r-l)*j/parts;
  if(!(left<right&&right<=r))throw Error('bad subdivision');
  const original=get(left,right);
  const x=[(rt[1]-right)*2048-1e-8,(rt[1]-left)*2048+1e-8],on=x[0]<31&&x[1]>2,edge=[2,9,23,30].some(v=>x[0]<v+1&&x[1]>v);
  if(on&&!f.on||edge&&!f.edge)throw Error('held sector expanded');
  const held=[on?.00342:0,on?1:0,edge?2*2048*5.91:0,edge?2*2048**2*5*5.91:0,edge?2*2048**3*40*5.91:0];
  const vals=[original.u,original.k,original.kp,original.kpp,original.kppp].map((v,i)=>add(add(as(v),sym(mul(as(original.eta[i]),eta))),sym(mul(xi,I(held[i]*(1+1e-12))))));
  const o={index,part:j-1,l:left,r:right,on,edge,w:f.w};
  for(const [k,name] of ['u','q','qt','q2','q3'].entries()){
   o[name]=intersect(toFloat(k?neg(vals[k]):vals[k]),f[name]);
   if(o[name][0]>o[name][1])throw Error('empty metric cell');
  }
  rows.push(o);left=right;
 }
}
const result={originalClock:hash(clock),selection,rows};
const body=JSON.stringify(result)+'\n';
writeFileSync(process.argv[4],body);
console.log('R634_RADIAL_REFINEMENT',selection.length,rows.length,hash(body));
