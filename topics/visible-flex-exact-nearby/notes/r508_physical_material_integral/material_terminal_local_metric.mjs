// Local directed metric used only on the specified mixed subinterval.
import fs from 'node:fs';
import {I,U,Z,add,sub,div,mul,scale,abs,sym,log,exp,hull,toFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric,MetricSplit} from '../2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
const [input,radius,path,left,right,origin]=process.argv.slice(2);
const meta=JSON.parse(fs.readFileSync(input));
const data=JSON.parse(fs.readFileSync(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const M=directedR487Metric(data,{eta:meta.eta,lambda:meta.lambdaMetric,order:6});
const fromSouthCut=origin==='cut';
const start=fromSouthCut?0:4.671418214845624,L=Number(left),R=Number(right);
if(!(start<=L&&L<R&&R<=(fromSouthCut?meta.times.at(-1):6.2309)))throw Error('outside metric replay');
function initialRadius(){
 if(fromSouthCut)return I(-4);
 const rr=JSON.parse(fs.readFileSync(radius)).result.bounds[0];
 return add(log([I(rr.physicalW[0])[0],I(rr.physicalW[1])[1]]),sym(I('3e-15')));
}
const cut=M.cuts.map(c=>{const q=add(c,M.southJoin);return Number((q[0]+q[1])>>1n)/2**160;});
const times=[...new Set([start,L,R,...meta.times,...cut])].filter(t=>t>=start&&t<=R).sort((a,b)=>a-b);
let lw=initialRadius(),count=0,kept=0;
const fd=fs.openSync(path,'w');
function visit(l,r,depth){
 if(depth>44)throw Error('unresolved metric');
 let m;try{m=M.model(sub(I(l),M.southJoin),sub(I(r),M.southJoin));}catch(e){if(!(e instanceof MetricSplit))throw e;}
 let whole=Z,half=Z,rem;
 if(m){
  const n=m.u.length;for(let j=0;j<n;j++){const v=scale(mul(m.h,m.u[j]),1,j+1);half=add(half,scale(v,j%2?-1:1));if(!(j%2))whole=add(whole,scale(v,2));}
  rem=mul(m.h,add(scale([0n,abs(m.range.u[n])],1,n+1),m.flatUError));
 }
 if(!m||whole[1]-whole[0]+4n*abs(rem)>mul(I('3e-13'),sub(I(r),I(l)))[1]){
  const c=(l+r)/2;if(c===r||c===l)throw Error('numerically inseparable metric cut');visit(l,c,depth+1);visit(c,r,depth+1);return;
 }
 if(l>=L){const c=[add(add(lw,half),sym(rem)),...m.u.map((x,k)=>scale(mul(m.h,x),1,k+1))];
  fs.writeSync(fd,JSON.stringify({l,r,u:m.u.map(toFloat),k:m.k.map(toFloat),lw:c.map(toFloat),remainder:[m.uRemainder,m.kRemainder,rem].map(x=>toFloat(x)[1])})+'\n');kept++;}
 lw=add(lw,add(whole,sym(scale(rem,2))));count++;
}
for(let i=0;i+1<times.length;i++)visit(times[i],times[i+1],0);
fs.closeSync(fd);console.log(JSON.stringify({leaves:count,written:kept,lo:L,hi:R,finalW:toFloat(exp(lw))}));