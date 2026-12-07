import {writeFileSync,readFileSync} from 'node:fs';
import {I,U,sub,mul,exp,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {middleDirectionalRows} from './2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
export function metricJetCollars(data,old) {
 const etaSpan=I('1.879e-10')[1];
 const models=[old.eta,0,1].map(eta=>directedR487Metric(data,{eta,lambda:old.lambdaMetric,order:7}));
 return old.roots.map((r,side)=>{
  const oldRoot=[BigInt(r.lowerQ160),BigInt(r.upperQ160)];
  const oldW=side?[I('1.5927925183504474')[0],I('1.5927925183504532')[1]]:[I('1.0019709582258167')[0],I('1.0019709582258176')[1]];
  const center=(oldRoot[0]+oldRoot[1])/2n,step=I('.000001')[1],sg=side?-1n:1n;
  const rows=[];
  for(let j=-3;j<24;j++) {
   const a=center+sg*BigInt(j)*step,b=a+sg*step;
   const box=a<b?[a-1n,b+1n]:[b-1n,a+1n];
   const wide=[box[0]-2n*step,box[1]+2n*step];
   const compute=m=>{const x=sub(wide,m.southJoin),f=m.evaluate(x,U,x);
    if(abs(f.uError)||abs(f.kError))throw Error('unresolved root switch');
    return f;};
   const [orig,L,H]=models.map(compute);
   const diff=name=>H[name].slice(0,4).map((s,j)=>mul([-etaSpan,etaSpan],sub(s,L[name][j])));
   const maxU=side?I('.40'):I('.046'),dg=mul(I('1.235'),[0n,etaSpan]);
   const logdw=mul([0n,abs(sub(wide,oldRoot))],maxU);
   const w=mul(oldW,exp([-logdw[1],logdw[1]]));
   rows.push({t:toFloat(box),wide:toFloat(wide),u:orig.u.slice(0,4).map(toFloat),k:orig.k.slice(0,4).map(toFloat),
    w:toFloat(w),du:diff('u').map(toFloat),dk:diff('k').map(toFloat),dlogw:toFloat(dg)[1]});
  }return rows;
 });
}
if(process.argv[1]?.endsWith('R549-projected-root-third.mjs')){
 const read=x=>JSON.parse(readFileSync(new URL('./2026-12-'+x,import.meta.url),'utf8'));
 const rows=metricJetCollars(read('06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),read('06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'));
 const d=read('07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'),z=middleDirectionalRows(d,3);
 const dir=process.argv[2];
 writeFileSync(dir+'/collar-metric.json',JSON.stringify(rows));
 writeFileSync(dir+'/actual-rows.json',JSON.stringify({groups:d.groups,rows:z.map(v=>v.map(w=>1.607*Number(w)))}));
}
