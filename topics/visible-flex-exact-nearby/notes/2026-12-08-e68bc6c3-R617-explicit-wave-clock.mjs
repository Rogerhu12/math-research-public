import {readFileSync,writeFileSync} from 'node:fs';
import {I,Z,U,ONE,add,sub,mul,neg,div,exp,log,hull,abs,sym,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const data=JSON.parse(readFileSync(new URL('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const times=JSON.parse(readFileSync(process.argv[2])).times,get=amplitudeCells(data,4);
const rt=[4.671418214845624,6.230920331077978],start=rt[0]-3e-12,end=rt[1]+3e-12,mid=(rt[0]+rt[1])/2;
const xi=I('1.699863e-7'),eta=I('8.449e-13'),as=([a,b])=>[I(a)[0],I(b)[1]];
const frames=[];let profile=log([I('1.001')[0],I('1.003')[1]]);
function addCell(l,r,idx,depth){
 const bisect=()=>{if(depth>30)throw Error('unresolved subcell');const h=(l+r)/2;addCell(l,h,idx,depth+1);addCell(h,r,idx,depth+1);};
 let a;try{a=get(l,r)}catch{return bisect();}
 const x=[(rt[1]-r)*2048-1e-8,(rt[1]-l)*2048+1e-8],on=x[0]<31&&x[1]>2,edge=[2,9,23,30].some(v=>x[0]<v+1&&x[1]>v);
 const vals=[a.u,a.k,a.kp,a.kpp,a.kppp].map((v,i)=>add(as(v),sym(mul(as(a.eta[i]),eta))));
 const p=[on?.00342:0,on?1:0,edge?2*2048*5.91:0,edge?2*2048**2*5*5.91:0,edge?2*2048**3*40*5.91:0];
 const [u,k,kp,kpp,kppp]=vals.map((v,i)=>add(v,sym(mul(xi,I(p[i]*(1+1e-12))))));
 const dt=sub(I(r),I(l)),q=neg(k),qt=neg(kp),q2=neg(kpp),q3=neg(kppp);
 const core=l<rt[0]+.00030000001||r>rt[1]-.00030000001;
 if((!core&&(q[0]<=0n||q[1]>mul(I('1.065'),q)[0]))||(core&&r-l>8e-6)||((r-l)>2e-6&&toFloat([0n,abs(q3)])[1]>1e9))return bisect();
 const lw=add(profile,mul(hull(Z,dt),u)),w=exp(lw);profile=add(profile,mul(dt,u));
 frames.push({l,r,i:idx,side:l>=mid?1:0,on,edge,core,q:toFloat(q),qt:toFloat(qt),q2:toFloat(q2),q3:toFloat(q3),u:toFloat(u),w:toFloat(w)});
}
for(let i=0;i<times.length-1;i++){
 let l=Math.max(start,times[i]),r=Math.min(end,times[i+1]);if(l>=r)continue;
 const cuts=[l,...[rt[0]+.0003,5.05,6,mid,rt[1]-.0003].filter(x=>x>l&&x<r),r].sort((a,b)=>a-b);
 for(let j=0;j+1<cuts.length;j++)addCell(cuts[j],cuts[j+1],i,0);
}
writeFileSync(process.argv[3],JSON.stringify(frames));
console.log(frames.length,toFloat(exp(profile)));
