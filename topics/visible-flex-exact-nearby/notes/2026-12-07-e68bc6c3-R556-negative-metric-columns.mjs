import {readFileSync,writeFileSync} from 'node:fs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
const data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url))),
  rr=physicalRadiusOracle(data,4.061398403453756e-6,6.581255954053919e-7),times=JSON.parse(readFileSync(process.argv[2])).times;
const root=[4.671418214845624,6.230920331077978],sch=[2.51e-11,4.51e-10],l=root[0]-sch[0],r=root[1]+sch[1];
const cuts=[l,root[0]+sch[0],5.05,6,root[1]-sch[1],r],out=[];
function float(a){return a.map((x,j)=>Number(x)*2**(-128)+(j?1:-1)*2e-14);}
for(let i=0;i+1<times.length;i++){
  const a=Math.max(l,times[i]),b=Math.min(r,times[i+1]);if(a>=b)continue;
  const t=[a,...cuts.filter(z=>a<z&&z<b),b];for(let n=1;n<t.length;n++){
   const z=rr.atMaterial(t[n-1],t[n]);out.push({l:t[n-1],r:t[n],i,w:float(z.w),u:float(z.u),k:float(z.k),c:float(z.c),dc:float(z.dc)});
  }}
if(out[0].l!==l||out.at(-1).r!==r||out.some((o,i)=>i&&o.l!==out[i-1].r))throw Error('missing material time');
writeFileSync(process.argv[3],JSON.stringify(out));
