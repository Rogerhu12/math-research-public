import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
function booster(rows,G,L,libs,tables,F){const {S,interval:I,rational:R,add,sub,mul,div,square,radical,absMax,minimum,maximum}=F,one=I(1),zero=I(0),mu=I(".00023199"),margin=I(".0000001"),cap=I(".00003"),T=L.buildTrig(8);
 const P=(...v)=>v.reduce((a,b)=>add(a,b)),M=(...v)=>v.reduce((a,b)=>mul(a,b)),U=z=>[0n,absMax(z)],lo=z=>[z[0],z[0]],hi=z=>[z[1],z[1]],fixed=v=>[BigInt(v),BigInt(v)];
 let left=zero,gain=zero,clear=10n*S,minRate=10n*S,maxL=0n,maxAlpha=0n,minAd=100n*S,logs=[];
 for(const row of rows){const l=L.fi(row.l),r=L.fi(row.r),h=sub(r,l),mt=libs.map((lib,j)=>lib.metricLocal(tables[j],l,r)),a0=Math.max(0,Math.floor(row.l*1e4)-1),e=Math.min(G.errors.length-1,Math.ceil(row.r*1e4)+1);
 function geom(key,ix){const q=mt.map(z=>L.poly(0,z[key].r,0)),co=[q[0],L.minus(L.scaled(q[1],2),L.scaled(L.sum(q[0],q[2]),.5)),q[2]];
 const ex=1.25*Math.max(...mt.map(g=>g[key].err))+.385*(1/32)**3*Math.max(...G.errors.slice(a0,e+1).map(z=>z[ix]))+2e-12;
 return [L.fi(Math.min(...co.map(z=>L.boundPoly(z,1,T)))-ex)[0],L.fi(-Math.min(...co.map(z=>L.boundPoly(z,-1,T)))+ex)[1]];}
 const a=geom("a",0),v=geom("v",1),K=row.K.map(BigInt),Kp=row.Kp.map(BigInt),PS=row.P.map(BigInt),px=fixed(row.px),qa=fixed(row.qt),qaa=fixed(row.qtt),a2=square(a),Gm=sub(1,square(v)),g3=mul(Gm,radical(Gm,2n)),rho=div(mul(a,K),g3);
 if(!(K[0]>0n&&PS[0]>0n&&Gm[0]>0n&&v[0]>0n))throw Error("invalid root factor "+row.k);
 const B=div(qa,a2),Bt=div(qaa,a2),bt2=[0n,square(B)[1]],D=add(K,bt2),g=hi(div(hi(bt2),add(lo(K),hi(bt2)))),A=div(mul(a,D),PS);
 const diff=sub(div(K,Gm),div(D,square(PS)));
 const L1=P(div(mul(2,Bt),PS),div(M(2,B,px),square(PS)),mul(g,add(div(mul(4,v),a),div(U(Kp),K))),M(3,v,a,U(diff)));
 const L2=add(div(Bt,g3),div(M(3,v,rho),PS)),L3=div(M(v,a,K),square(g3));
 const src=lo(div(mul(mu,g3),square(PS))),bb=hi(P(L1,mul(cap,L2),mul(square(cap),L3))),force=sub(src,margin);
 let proposal=div(add(left,mul(h,force)),add(one,mul(h,bb)));if(proposal[0]<left[1])proposal=add(left,mul(h,sub(force,mul(bb,left))));
 let rr=proposal[0]-I(".000000000000001")[1];if(rr<0n)rr=0n;const right=[rr,rr],maxp=[0n,maximum(rr,left[1])],minp=[minimum(rr,left[0]),minimum(rr,left[0])],der=div(sub(right,left),h),sur=sub(sub(src,mul(bb,maxp)),der),adm=sub(A,mul(rho,maxp));
 if(!(rr<cap[0]&&sur[0]>0n&&adm[0]>0n))throw Error("root addition failed "+row.k);
 if(row.k>=396)gain=add(gain,mul(h,mul(a,mul(rho,minp))));clear=minimum(clear,sur[0]);minRate=minimum(minRate,src[0]);maxL=maximum(maxL,L1[1]);maxAlpha=maximum(maxAlpha,mul(rho,maxp)[1]);minAd=minimum(minAd,adm[0]);
 if(row.k%20===0||row.k===395||row.k===435)logs.push([row.r,String(rr),String(gain[0])]);left=right;}
 return {start:rows[0].l,end:rows.at(-1).r,cells:rows.length,gainLower:String(gain[0]),endNormalized:String(left[0]),minimumNormalizedResidual:String(clear),minBaselineRate:String(minRate),maxLinear:String(maxL),maxWeight:String(maxAlpha),minA:String(minAd),trace:logs,scale:String(S)};
}
const [fields,atlas]=process.argv.slice(2),rows=JSON.parse(fs.readFileSync(fields)),geo=JSON.parse(fs.readFileSync(atlas)),libs=geo.knots.map(s=>library(s,1800)),tables=geo.tables.map(x=>x.map(t=>t.map(v=>v.map(BigInt))));
console.log(JSON.stringify(booster(rows,geo,makeLibrary(),libs,tables,fixed)));
