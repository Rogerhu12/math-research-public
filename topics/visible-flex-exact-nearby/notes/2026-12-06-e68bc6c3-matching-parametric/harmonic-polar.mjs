import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
function polar(b,fixed){
 const {S,interval:I,add,sub,mul,div,square,radical,absMax,minimum,maximum}=fixed;
 const k=[I(".8683")[0],I(".8685")[1]],root=radical(I(40),2n),ab=[I("1.01355984")[0],I("1.01368317")[1]],vb=radical(sub(1,div(square(ab),40)),2n);
 const expected=[I(".86838075165160")[0],I(".86838075165162")[1]],c=b.modeBounds.map(z=>z.map(BigInt));
 const c2=[0n,absMax(c[0])],h=[0n,c.slice(1).reduce((a,w)=>a+absMax(w),0n)],Rb=div(ab,add(1,vb));
 const lambda=div(c2,mul(4,square(Rb))),rhs=mul(mul(4,root),lambda),f=x=>sub(x,div(1,x)),F=f(expected);
 if(!(f([k[0],k[0]])[1]<F[0]-rhs[1]&&f([k[1],k[1]])[0]>F[1]+rhs[1]))throw Error("pole k range");
 const dk=div(rhs,add(1,div(1,square(k)))),mean=mul([0n,absMax(sub(1,div(1,square(k))))],dk);
 function cost(top){const a=[0n,I(top)[1]],rho=div(square(a),40),v=radical(sub(1,rho),2n),r=div(a,add(1,v)),frac=div(r,Rb);
 if(!(rho[1]<I(".006")[0]&&frac[1]<S))throw Error("polar radius");
 const leadingMean=div(mul(square(a),mean),mul(4,root)),bend=mul(mul(lambda,square(a)),sub(square(div(2,add(1,v))),1)),high=mul(h,square(square(frac)));
 const D1=div(add(2,square(k)),mul(2,sub(1,rho))),D2=div(add(2,square(square(k))),mul(2,square(sub(1,rho))));
 const Fup=div(1,sub(1,rho)),curve=div(mul(mul(mul(mul(root,dk),square(rho)),Fup),add(square(D1),D2)),mul(2,square(k)));
 const total=add(add(leadingMean,bend),add(high,curve));return {top,mean:String(leadingMean[1]),bend:String(bend[1]),higher:String(high[1]),remainder:String(curve[1]),total:String(total[1])};}
 const ends=[".466",".158"].map(cost),loss=BigInt(ends[0].total)+BigInt(ends[1].total);
 if(!(loss<I(".00000011")[0]))throw Error("polar crossing loss");
 return {k:k.map(String),dk:String(dk[1]),lambda:String(lambda[1]),ends,loss:String(loss),positiveClearance:String(I(".000000637")[0]-loss),negativeClearance:String(I(".000000199")[0]-loss),scale:String(S)};
}
const [atlas,receipt]=process.argv.slice(2),G=JSON.parse(fs.readFileSync(atlas)),b=JSON.parse(fs.readFileSync(receipt));
const M=library(0,30000),L=makeLibrary(),tab=G.tables[0].map(t=>t.map(w=>w.map(BigInt))),T=L.buildTrig(8);
for(const [y,top] of [[1.1806324723003123,.466],[1.489060476292595,.158]]){const x=L.fi(y),a=M.metricLocal(tab,x,x).a,up=-L.boundPoly(L.poly(0,a.r,0),-1,T)+a.err;if(!(up<top-1e-10))throw Error("center polar circle");}
console.log(JSON.stringify(polar(b,fixed)));

