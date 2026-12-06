import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {library} from "./metric-library.mjs";
const {S,interval:I,rational:R,add,sub,mul,div}=fixed,zero=I(0),one=I(1);
const [cArg,hArg,out]=process.argv.slice(2),c=Number(cArg),h=Number(hArg),t=Number(process.env.R422_FREQUENCY),small=process.env.R422_GEOMETRY==="root";
if(!out||!(h>0&&h<=1/16&&c-h>=-1&&c+h<=1)||![0,1].includes(t))throw Error("horizontal geometry domain");
const knots=[c-h,c,c+h],tables=knots.map(s=>library(s,small?1900:30200).buildTable());
const S0=[I(String(c-h))[0],I(String(c+h))[1]],omega=t?I("6.1"):I("5.3"),delay=add(add(I(".0196"),mul(I(".0377"),t)),mul(I(".005"),S0)),ds=mul(I(".005"),omega);
const sum=arr=>arr.reduce(add,zero),times=(a,b)=>a.map((_,j)=>sum(a.slice(0,j+1).map((v,i)=>mul(v,b[j-i]))));
const Ac=[I("3.53"),I(".0083"),I(".000041"),I(".00000019")],q=[one];for(let k=1;k<4;k++)q[k]=div(mul(q[k-1],ds),k);
function phi(z0){
 if(z0[1]<I("-.051")[0]||z0[0]>I("3.193")[1])return [zero,zero,zero,zero,zero];
 if(z0[0]>I(".051")[1]&&z0[1]<I("3.09")[0])return [one,one,one,one,one];
 return [one,one,I("19.75"),I(650),I(63733)];
}
const n=small?10000:5000,N=small?920:7500,errors=[],integrated=[zero,zero,zero,zero];
for(let i=0;i<N;i++){
 const y=[R(i,n)[0],R(i+1,n)[1]],b=phi(mul(omega,sub(y,delay))),K=times(Ac,q.map((w,j)=>mul(w,b[j]))),Ky=mul(omega,times(Ac,q.map((w,j)=>mul(w,b[j+1])))[3]);
 for(let j=1;j<4;j++)integrated[j]=add(integrated[j],div(K[j],2*n));
 const Y=[y[1],y[1]],u=integrated,exp=[one];for(let j=1;j<4;j++)exp[j]=div(sum(Array.from({length:j},(_,i)=>mul(i+1,mul(u[i+1],exp[j-1-i])))),j);
 const ey=y[1]<=I(".1")[0]?I("1.106"):y[1]<=I(".5")[0]?I("1.65"):y[1]<=S?I("2.72"):I("4.49"),X=mul(I("1.19"),mul(ey,exp[3])),v3=mul(2,X),a3=y[1]<=S/2n?mul(Y,v3):X,raw=[a3,v3,K[3],Ky];
 errors.push(raw.map(v=>Number(v[1])/1e30*(1+1e-12)+1e-15));
}
fs.writeFileSync(out,JSON.stringify({knots,coordinate:"fixed",grid:n,errors,tables},(_k,v)=>typeof v==="bigint"?String(v):v));
console.log(JSON.stringify({t,knots,rows:N,peak:errors.reduce((a,b)=>a.map((v,i)=>Math.max(v,b[i])),[0,0,0,0])}));
