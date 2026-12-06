import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {library} from "./side-metric-library.mjs";
const {S,interval:I,rational:R,add,sub,mul,div,absMax}=fixed,zero=I(0),one=I(1),z=[zero,zero,zero,zero];
const [cArg,hArg,out]=process.argv.slice(2),c=Number(cArg),h=Number(hArg),s=Number(process.env.R422_MATERIAL),eighth=Number(process.env.R422_EIGHTH);
if(!out||!(h>0&&h<=1/16&&c-h>=eighth/8&&c+h<=(eighth+1)/8)||![-1,1].includes(s))throw Error("dyadic center, halfwidth, output");
const knots=[c-h,c,c+h],tables=knots.map(t=>library(t,30200).buildTable());
const t=[I(String(c-h))[0],I(String(c+h))[1]],omega=add(I("5.3"),mul(I(".8"),t)),delay=add(add(I(".0196"),mul(I(".0377"),t)),mul(I(".005"),s));
const unsigned=v=>[0n,absMax(v)],sum=arr=>arr.reduce(add,zero),times=(a,b)=>a.map((_,j)=>sum(a.slice(0,j+1).map((v,i)=>mul(v,b[j-i]))));
const Ac=[I("3.53"),I(".55"),I(".02"),div(I(".01"),6)],om=[unsigned(omega),I(".8"),zero,zero],Ao=times(Ac,om),inv=[div(2,I("5.3"))];
for(let i=1;i<4;i++)inv[i]=mul(inv[i-1],div(I(".8"),I("5.3")));
function compose(bounds,d1,d2){
 const phase=[zero,d1,d2,zero],ret=z.slice();let q=[one,zero,zero,zero],factor=1;
 for(let j=0;j<4;j++){if(j>0)factor*=j;for(let i=0;i<4;i++)ret[i]=add(ret[i],mul(div(bounds[j],factor),q[i]));q=times(q,phase);}
 return ret;
}
function phi(z0){
 if(z0[1]<I("-.051")[0]||z0[0]>I("3.193")[1])return [zero,zero,zero,zero,zero];
 if(z0[0]>I(".051")[1]&&z0[1]<I("3.09")[0])return [one,one,one,one,one];
 return [one,one,I("19.75"),I("650"),I("63733")];
}
const n=5000,N=7500,errors=[],integrated=[zero,zero,zero,zero];
for(let i=0;i<N;i++){
 const y=[R(i,n)[0],R(i+1,n)[1]],zL=mul(omega,y),zD=mul(omega,sub(y,delay)),dl=unsigned(mul(I(".8"),y)),dd=unsigned(sub(mul(I(".8"),sub(y,delay)),mul(I(".0377"),omega))),d2=I(".03016");
 const f=zL[1]<I("1.6")[0]?[one,one,one,one,one]:phi(zL),g=phi(zD),L=times(inv,compose(f,dl,zero)),D=times(Ac,compose(g,dd,d2)),K=L.map((v,j)=>add(v,D[j]));
 // The stationary cut may instead be straight sine at the initial circle. Its absolute derivative bounds are one on that branch.
 const Ly=compose(f.slice(1),dl,zero).map(v=>mul(2,v)),Dy=times(Ao,compose(g.slice(1),dd,d2)),Ky=add(Ly[3],Dy[3]);
 for(let j=1;j<4;j++)integrated[j]=add(integrated[j],div(K[j],2*n));
 const Y=[y[1],y[1]],u=integrated,exp=[one];for(let j=1;j<4;j++)exp[j]=div(sum(Array.from({length:j},(_,i)=>mul(i+1,mul(u[i+1],exp[j-1-i])))),j);
 const ey=y[1]<=I(".1")[0]?I("1.106"):y[1]<=I(".5")[0]?I("1.65"):y[1]<=S?I("2.72"):I("4.49"),X=mul(I("1.19"),mul(ey,exp[3])),v3=mul(2,X),a3=y[1]<=S/2n?mul(Y,v3):X,raw=[a3,v3,K[3],Ky];
 errors.push(raw.map(v=>Number(v[1])/1e30*(1+1e-12)+1e-15));
}
fs.writeFileSync(out,JSON.stringify({knots,coordinate:"fixed",grid:n,errors,tables},(_k,v)=>typeof v==="bigint"?String(v):v));
console.log(JSON.stringify({s,eighth,knots,rows:N,peak:errors.reduce((a,b)=>a.map((v,i)=>Math.max(v,b[i])),[0,0,0,0])}));
