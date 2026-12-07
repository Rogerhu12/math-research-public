// Whole real rows for the R556 field observer, from verified material times.
import {createHash} from 'node:crypto';
import { readFileSync,writeFileSync } from 'node:fs';
import { amplitudeCells } from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
import { I,U,Z,ONE,add,sub,mul,div,scale,abs,sym,sqrt,toFloat,fromFloat,exp,min,max } from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const read=f=>JSON.parse(readFileSync(f,'utf8')),cells=read(process.argv[2]),data=read(new URL('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)),at=amplitudeCells(data);
if(createHash('sha256').update(readFileSync(process.argv[2])).digest('hex')!=='7f3289f015c27230d6cc7ae92419c0666e06a8debaef3413dff6d00275866f44')throw Error('wrong material metric input');
const E=x=>[fromFloat(x[0])[0],fromFloat(x[1])[1]],eta=sym(I('1.3351e-10')),amp=I('3.25001e-6'),Rs=4.671418214845624,Rn=6.230920331077978,mid=5.45117;
const xs=[Rs+.0008-2.6e-11,mid,Rn-.0008+4.6e-10,5.05,6,...[2,3,9,10,23,24,30,31].map(k=>Rn-k/2048)];
const out=[[],[]];
for(const row of cells){let l=Math.max(xs[0],row.l),r=Math.min(xs[2],row.r);if(!(l<r))continue;
 const c=[l,...xs.filter(x=>l<x&&x<r),r].sort((a,b)=>a-b),side=r<=mid?0:l>=mid?1:null;
 function go(a,b,dep){if(dep>30)throw Error('uncovered material cell');
 const side=b<=mid?0:1,ep=1-2*side,ts=side?Rn:Rs,sh=side?'4.501e-10':'2.501e-11',delta=I(sh),t=add(scale(sub(E([a,b]),fromFloat(ts)),ep),sym(delta));
 if(t[0]<=0n)throw Error('root');
 const split=()=>{const m=(a+b)/2;go(a,m,dep+1);go(m,b,dep+1)};
 if((b-a)*40>toFloat(t)[0]||b-a>.00061)return split();
 let k;try {k=at(a,b)}catch(e){return split()}
 const active=a<Rn-2/2048+1e-14&&b>Rn-31/2048-1e-14;
 let dk=Z,du=Z,kp=Z;
 if(active){dk=sym(amp);du=sym(scale(amp,1,64));kp=sym(scale(mul(amp,I('5.91')),4096));}
 const qq=neg(add(E(k.k),add(dk,mul(eta,E(k.eta[1]))))),qp=neg(add(E(k.kp),add(kp,mul(eta,E(k.eta[2])))));
 if(qq[0]<=0n||100n*qq[1]>106n*qq[0])return split();
 const u=add(E(k.u),add(du,mul(eta,E(k.eta[0]))));
 const w=mul(E(row.w),[I('.9999999')[0],I('1.0000001')[1]]);
 out[side].push({a,b,i:row.i,t:toFloat(t),w:toFloat(w),u:toFloat(u),q:toFloat(qq),qp:toFloat(qp)});
 }
 for(let j=0;j+1<c.length;j++)go(c[j],c[j+1],0);
}
function neg(a){return [-a[1],-a[0]]}
for(let s=0;s<2;s++){if(s)out[s].reverse();for(let j=1;j<out[s].length;j++){const a=out[s][j-1],b=out[s][j];if(s?a.a!==b.b:a.b!==b.a)throw Error('gap')}}
writeFileSync(process.argv[3],JSON.stringify(out));console.log(out.map(x=>x.length));
