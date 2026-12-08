import {readFileSync} from "node:fs";
import {I,U,add,sub,mul,div,sq,sqrt,scale,exp,log,toFloat} from "./2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs";
export function fullAngularColumns(current){

const q128=s=>{const a=BigInt(s)<<32n;return [a,a];};
const abs128=q=>{const a=BigInt(q[0]),b=BigInt(q[1]);return a< -b?-a:b;};
const upper=(a,b)=>{if(a[1]>=I(b)[0])throw Error("upper "+b);};
const rows=[];
if(current.baseState!=="27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203")throw Error("different physical reference");
for(let side=0;side<2;side++){
 const r=current.roots[side],p=r.principalQ128;
 const z=p.a.map((q,k)=>q128(String(abs128(q)>abs128(p.d[k])?abs128(q):abs128(p.d[k]))));
 const v=q128(r.liouvilleQ128.potential),pv=q128(r.liouvilleQ128.derivative),lp=q128(r.liouvilleQ128.logSlope);
 const vs=add(v,scale(sq(lp),1,2)),vps=add(pv,mul(lp,add(scale(v,2),scale(sq(lp),1,2)))),N=I(4096);
 // The same spectral gap and derivative denominators hold for the new potential.
 upper(scale(v,2),"81.93");
 upper(add(v,vs),"100000");
 upper(scale(v,2),"671088");
 const high=div(add(add(scale(mul(add(I(9),div(add(I(3),vs),sq(N))),z[2]),4),div(scale(mul(I("3.001"),z[3]),4),N)),div(add(z[4],scale(mul(z[1],vps),2)),sq(N))),sq(I("8.99")));
 const constant=add(add(add(scale(mul(z[2],add(v,vs)),4),scale(mul(z[3],sqrt(add(v,vs))),4)),add(z[4],scale(mul(z[1],vps),2))),scale(z[3],6));
 const quadratic=add(scale(z[2],36),scale(z[3],6));
 const nearScale=high[1]>I(".361")[0]?div(high,I(".361")):I(1),near=mul(I(".28"),nearScale);
 const top=constant[1]>quadratic[1]?constant[1]:quadratic[1],unit=I(1000)[0],fee=((top>unit?top:unit)*1000000n+unit-1n)/unit;
 const ratio=div(I(fee),I(1000000)),far=mul(I("3.13"),ratio),column=add(near,far),schur=scale(column,9,2);
 const m0=q128(String(abs128(p.difference[0]))),m1=scale(q128(String(abs128(p.difference[1]))),1,3);
 const angularAll=add(add(mul(I(".8"),q128(String(abs128(p.a[0])))),mul(I(".7"),q128(String(abs128(p.d[0]))))),scale(m0,3,10));
 const real=side?[".89830158","1.14360110","6.790900"]:[".80745884","1.53483727","16.012093"];
 const [m,M,B]=real.map(I),power=(x,n,d=1)=>exp(scale(log(x),n,d)),l0=power(M,1,3),l1=power(M,4,3),a=div(scale(B,5,6),power(m,2,3)),trace=add(add(sq(l0),sq(a)),sq(l1));
 const h1Squared=scale(add(trace,sqrt(sub(sq(trace),scale(mul(sq(l0),sq(l1)),4)))),1,2);
 const fractional=power(mul(sq(sq(l0)),h1Squared),1,6);
 const fields={v,pv,logSlope:lp,high,constant,quadratic,nearScale,near,farMultiplier:ratio,far,column,schur,m0,m1,angularAll,fractional};
 rows.push({side,...Object.fromEntries(Object.entries(fields).map(([k,x])=>[k,{q160:x.map(String),upper:toFloat(x)[1]}]))});
}
return {status:"R593 actual R590 P46 angular-kernel columns; all intermediate modes retained",minimumInput:8192,rows};

}
const input=JSON.parse(readFileSync(new URL("2026-12-08-e68bc6c3-R593-forty-seven-cap-inputs.json",import.meta.url)));
console.log(JSON.stringify(fullAngularColumns(input)));
