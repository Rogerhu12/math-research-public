import fs from "node:fs";
import crypto from "node:crypto";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const upstream=fs.readFileSync(new URL("../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs",import.meta.url),"utf8");
const expected="4653e66a7d2533a50bc3036c5fdaf2fa12f7feca";
const blob=crypto.createHash("sha1").update("blob "+Buffer.byteLength(upstream)+"\0").update(upstream).digest("hex");
if(blob!==expected)throw Error("R427 profile and fourth-order meridian integrator changed");
let body=upstream.slice(upstream.indexOf("const {S,interval:I"),upstream.indexOf("if(process.argv"))
 .replaceAll("export function","function");
function replaceOnce(source,needle,value){
 if(source.split(needle).length!==2)throw Error("ambiguous meridian hook");
 return source.replace(needle,value);
}
body=replaceOnce(body,"function energies(t,s,amps,n)","function energies(t,s,amps,n,visit)");
body=replaceOnce(body,"const d=derivatives(a,v,k0),e=derivatives(aw,vw,kw);",
 "visit(i,aw,vw,kw);const d=derivatives(a,v,k0),e=derivatives(aw,vw,kw);");
const integrate=Function("fixed",body+";return energies;")(fixed);
function meridian(n,visit){
 const I=fixed.interval;
 integrate(I(".4375"),I(".25"),[[I("3.2235272012")[0],I("3.2235272034")[1]]],n,visit);
}
function cover(fixed,each,epsilon,n){
 const {S,interval:I,rational:R,add,sub,mul,div,square,neg,minimum:min,maximum:max}=fixed;
 const zero=I(0),one=I(1),eps=[0n,I(epsilon)[1]],delta=I('.000000000001')[1];
 const hull=(a,b)=>[min(a[0],b[0]),max(a[1],b[1])];
 const clamp=x=>[min(S,max(0n,x[0])),min(S,max(0n,x[1]))];
 const pow=(x,k)=>{let z=one;for(let i=0;i<k;i++)z=mul(z,x);return z;};
 const sum=(...r)=>r.reduce(add,zero);
 const scale=(k,...r)=>r.reduce(mul,I(k));
 const tail=I('.125'),start=I('.185'),left=[I('.002')[0],I('.17')[1]];
 const rows=[Array.from({length:10},(_,i)=>I(i<5?1:0))];
 for(let j=1;j<=4;j++){const p=rows[j-1];rows.push(p.slice(1).map((v,i)=>div(mul(p.length-1,sub(v,p[i])),tail)));}
 function bern(row,t){let r=row;const om=sub(1,t);
   for(let d=r.length-1;d;d--)r=r.slice(0,d).map((s,i)=>add(mul(s,om),mul(r[i+1],t)));
   return r[0];}
 function jets(z){const rw=[z[0]-delta,z[1]+delta];
   const raw=sub(rw,left),p=[max(0n,raw[0]),max(0n,raw[1])];
   const P=[pow(p,3),scale(3,p,p),mul(6,p),raw[0]>0n?I(6):[0n,6n*S],zero];
   const tt=div(sub(rw,start),tail);let cs;
   if(tt[1]<=0n)cs=[one,zero,zero,zero,zero];
   else if(tt[0]>=S)cs=[zero,zero,zero,zero,zero];
   else {const t=clamp(tt);cs=rows.map(q=>bern(q,t));
      if(tt[0]<0n||tt[1]>S)cs=cs.map((q,i)=>hull(q,i?zero:tt[0]<0n?one:zero));}
   const bin=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]];
   return bin.map((co,j)=>co.reduce((out,c,i)=>add(out,mul(c,mul(P[i],cs[j-i]))),zero));}
 let qY=zero,p=I(".20"),tau=zero,gU=zero,gL=zero,payed=0;
 let z=zero,leaves=0,cof=-(10n**60n),klo=10n**60n,last=0n;
 const step=R(72,100*n);
 each(n,(i,aw,vw,kw)=>{const az=div(step,square(aw));const zr=[z[0],add(z,az)[1]];z=add(z,az);
   const active=zr[1]>=left[0]-delta&&zr[0]<=I('.310')[1]+delta;
   const collar=72*i<21*n;
   if(!active&&!collar)return;
   const [K,Kp,Kpp]=kw,a=aw,v=vw,h=div(1,a),d=neg(v),w=scale(1,pow(a,3),K);
   const j3=sum(scale(3,pow(a,4),v,K),scale(1,pow(a,5),Kp));
   const j4=sum(scale(12,pow(a,5),square(v),K),scale(-3,pow(a,7),square(K)),scale(8,pow(a,6),v,Kp),scale(1,pow(a,7),Kpp));
   const g=active?jets(zr):[zero,zero,zero,zero,zero],[H,H1,H2,H3,H4]=[h,d,w,j3,j4].map((u,j)=>add(u,mul(eps,g[j])));
   const curv=scale(1,pow(H,3),H2);
   if(collar){
     const inc=div(step,square(add(1,div(mul(eps,g[0]),h)))),ym=[qY[0],add(qY,inc)[1]];
     const aa=div(one,H),vv=neg(H1),pw=[p[0],add(p,mul(30,inc))[1]],tw=[tau[0],add(tau,mul(5,inc))[1]];
     if(aa[0]<=S||vv[0]<=0n||vv[1]>=S)throw Error("barrier geometry");
     const aa2=square(aa),inv=div(1,aa2),slope=div(vv,aa);
     const dtau=div(inv,pw),dp=sum(I(".02"),div(mul(I("1.07"),inv),sub(1,mul(I("2.14"),tw))),
       mul(div(slope,pw),add(mul(aa2,curv),mul(square(I(".237")),inv))));
     if(dp[0]<0n||dp[1]>=I(30)[0]||dtau[0]<0n||dtau[1]>=I(5)[0])throw Error("barrier first exit");
     const ri=div(1,fixed.radical(sub(1,square(vv)),2n));
     gU=add(gU,scale(1,inc,aa2,curv,sub(div(1,pw),ri)));
     gL=add(gL,scale(1,inc,aa2,curv,sub(ri,div(1,sub(4,mul(2,ym))))));
     p=add(p,mul(inc,dp));tau=add(tau,mul(inc,dtau));qY=add(qY,inc);payed++;
   }
   if(!active)return;
   if(H2[0]<=0n)throw Error('curvature recovery '+i+' '+Number(H2[0])/1e30);
   const ambient=sub(sub(sub(curv,scale(9,square(H),square(H1))),div(scale(7,pow(H,3),H1,H3),H2)),div(scale(1,pow(H,4),H4),H2));
   if(ambient[1]>cof){cof=ambient[1];last=zr[0];}klo=min(klo,curv[0]);leaves++;
 });
 if(72*payed!==21*n||gU[0]<=I(".217")[1]||gL[0]<=I(".217")[1]||tau[1]>=I(".46")[0])throw Error("unpaid true R399 barrier "+[gU[0],gL[0],tau[1]]);
 return {epsilon,leaves,barrierCells:payed,barrierPhysicalEnd:qY.map(String),clock:tau.map(String),
  upperExcess:gU.map(String),lowerExcess:gL.map(String),minModifiedK:String(klo),maxModifiedSimons:String(cof),maximumAt:String(last),scale:String(S)};
}
const result=cover(fixed,meridian,".002",6000);
if(result.leaves<=0||BigInt(result.minModifiedK)<=5000000000000000000000000000n||
 BigInt(result.maxModifiedSimons)>=fixed.interval("52.68")[0])throw Error("unpaid positive cap bound");
console.log(JSON.stringify(result));
