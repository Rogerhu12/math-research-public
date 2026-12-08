/* New two-sided metric observer for R603; no regeneration of physical jets. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {I,U,add,sub,mul,sym,exp,abs,toFloat,fromFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
const ids={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs':'295ef390557a4d7339524db82c93c69926b8fbc9',
 '2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json':'b844742506799542ecd964a445608022326d098d',
 '2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json':'d593df4b9ce3130ca00fc10c3c2facbc354ae243'};
for(const [path,sha] of Object.entries(ids)){
 const b=readFileSync(new URL(path,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(path);
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8')),
 data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
 old=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),
 models=[old.eta,0,1].map(eta=>directedR487Metric(data,{eta,lambda:old.lambdaMetric,order:6})),
 et=I('1.351e-12'),sides=[];
for(let side=0;side<2;side++){
 const rr=old.roots[side],root=[BigInt(rr.lowerQ160),BigInt(rr.upperQ160)],
  wh=side?[I('1.5927925183504474')[0],I('1.5927925183504532')[1]]:[I('1.0019709582258167')[0],I('1.0019709582258176')[1]],
  maxu=I(side?'.41':'.06'), rows=[];
 for(let j=0;j<60;j++){
  const ta=add(root,add(I('-.00015'),mul(I('.000005'),I(j)))),
   tb=add(root,add(I('-.00015'),mul(I('.000005'),I(j+1)))),
   time=[toFloat(ta)[0],toFloat(tb)[1]],
   box=[fromFloat(time[0])[0],fromFloat(time[1])[1]];
  const values=models.map(m=>{const x=sub(box,m.southJoin),v=m.evaluate(x,U,x);
   if(abs(v.uError)||abs(v.kError))throw Error('unresolved germ');return v;});
  const v=values[0],du=v.u.map((a,k)=>mul(sym(et),sub(values[2].u[k],values[1].u[k]))),
   dk=v.k.map((a,k)=>mul(sym(et),sub(values[2].k[k],values[1].k[k])));
  if(abs(add(v.u[0],du[0]))>=abs(maxu))throw Error('root radius slope');
  const distance=[0n,abs(sub(box,root))],
   w=mul(wh,exp(sym(mul(maxu,distance))));
  rows.push({time,w:toFloat(w),u:v.u.slice(0,3).map(toFloat),k:v.k.slice(0,3).map(toFloat),
    du:du.slice(0,3).map(toFloat),dk:dk.slice(0,3).map(toFloat),
    dlogw:toFloat(mul(I('1.235'),et))[1]});
 }
 sides.push({side,root:toFloat(root),rows});
}
writeFileSync(process.argv[2],JSON.stringify({inputs:ids,etaRadius:'1.351e-12',
 halfWidth:'.00015',meaning:'fixed R596 base field on both sides of each original root; full low-control inclusion',sides})+'\n');
console.log('R603_TWO_SIDED_METRIC',JSON.stringify({sides:sides.map(x=>({side:x.side,root:x.root,rows:x.rows.length,span:[x.rows[0].time[0],x.rows.at(-1).time[1]]}))}));
