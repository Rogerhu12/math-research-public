import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {readTrial,makeLibrary} from "./common.mjs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const [dir,atlas]=process.argv.slice(2),raw=readTrial(path.join(dir,"root.json.gz")),L=makeLibrary(1700),bytes=fs.readFileSync(atlas);
if(crypto.createHash("sha256").update(bytes).digest("hex")!=="6eacd776a13a163e0af3c75a30ea66491f9aa5ff28534887daf11709f404f91a")throw Error("metric table");
const table=JSON.parse(bytes).map(r=>r.map(z=>z.map(BigInt))),{S,interval:I,rational:R,add,sub,mul,div,square,radical,absMax,minimum,maximum}=fixed;
function fixedRange(p,L,F){const {rational:R,add}=F,c=R(p.r[0][0],L.unit),e=add(L.fi(p.err),R(p.r.slice(1).reduce((a,r)=>a+L.ab(r[0]),0n),L.unit))[1];return [c[0]-e,c[1]+e];}
function fields(k){const left=raw.root[k],right=raw.root[k+1],l=L.fi(left.s.y),r=L.fi(right.s.y),h=sub(r,l);
 const hull=v=>[v.reduce((a,p)=>minimum(a,p[0]),10000n*S),v.reduce((a,p)=>maximum(a,p[1]),-10000n*S)];
 function co(a,b,ca,cb,n){const x=L.fi(a[n]??0),y=L.fi(b[n]??0);return hull([x,y,add(x,div(mul(h,L.fi(ca[n]??0)),3)),sub(y,div(mul(h,L.fi(cb[n]??0)),3))]);}
 const pressure=co(left.P,right.P,left.Py,right.Py,0);let ps=0n,pt=0n,qt=0n,qtt=0n;
 for(let j=1;j<=384;j++){const p=absMax(co(left.P,right.P,left.Py,right.Py,j)),n=BigInt(2*j);ps+=p;pt+=n*p;let w=0n;
 for(const sg of [-1,1]){const a=raw.signed[sg][k],b=raw.signed[sg][k+1];w=maximum(w,absMax(co(a.q,b.q,a.qy,b.qy,j)));}qt+=n*w;qtt+=n*n*w;}
 const width=sub(I(".00006600000001"),mul(I(".0006"),l))[1],mt=L.metricLocal(table,l,r);
 return {k,l:left.s.y,r:right.s.y,P:[pressure[0]-ps-width,pressure[1]+ps+width].map(String),px:String(pt),qt:String(qt+I(".000000763")[1]),qtt:String(qtt+I(".000093")[1]),K:fixedRange(mt.K,L,fixed).map(String),Kp:fixedRange(mt.Kp,L,fixed).map(String)};}
for(const sg of [-1,1]){const checkpoint=path.join(dir,"root-"+sg+"-596.json");const v=fs.existsSync(checkpoint)?JSON.parse(fs.readFileSync(checkpoint)):JSON.parse(fs.readFileSync(path.join(dir,"hj-"+sg+".json")))[596];if(!(v.e0<.000000763&&v.e1<.000093&&v.F>.00037791))throw Error("true root margin");}
const rows=[];for(let i=0;i<596;i++)if(raw.root[i].s.y>=.005)rows.push(fields(i));
function booster(rows,G,L,libs,tables,F){const {S,interval:I,rational:R,add,sub,mul,div,square,radical,absMax,minimum,maximum}=F,one=I(1),zero=I(0),mu=I(".00037791"),margin=I(".0000001"),cap=I(".00003"),T=L.buildTrig(8);
 const P=(...v)=>v.reduce((a,b)=>add(a,b)),M=(...v)=>v.reduce((a,b)=>mul(a,b)),U=z=>[0n,absMax(z)],lo=z=>[z[0],z[0]],hi=z=>[z[1],z[1]],fixed=v=>[BigInt(v),BigInt(v)];
 let left=zero,gain=zero,clear=10n*S,minRate=10n*S,maxL=0n,maxAlpha=0n,minAd=100n*S,logs=[];
 for(const row of rows){const l=L.fi(row.l),r=L.fi(row.r),h=sub(r,l),mt=L.metricLocal(tables[0],l,r);function geom(k){return fixedRange(mt[k],L,F);}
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
console.log(JSON.stringify(booster(rows,null,L,null,[table],fixed),null,2));

