import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
function boundary(data,original,L,fixed){
 const {S,interval:I,rational:R,range,add,sub,mul,div,square,radical,absMax,minimum,maximum}=fixed;
 const z=L.fi(.6284977435660741),zero=I(0);
 const maxabs=v=>[0n,absMax(v)],hull=(a,b)=>[minimum(a[0],b[0]),maximum(a[1],b[1])],at=(p,x)=>p.reduceRight((v,c)=>add(c,mul(x,v)),zero);
 const onlyPoint=(n,p)=>{let i=0;const y=Number(p[0])/1e30;while(i+2<n.length&&n[i+1].y<y)i++;return L.onSegment(n[i],n[i+1],null);};
 const dataPoints=data.nodes.map(n=>onlyPoint(n,z)),base=onlyPoint(original,z);
 function atSeg(p,T){const x=div(sub(T,p.left),p.h);return {U:p.js.map(s=>at(s,x)),Uy:p.djs.map(s=>at(s,x)),Uyy:p.ddjs.map(s=>at(s,x)),m:at(p.mean,x),my:at(p.dmean,x)};}
 const ap=dataPoints.map(p=>atSeg(p,z)),bp=atSeg(base,z);
 const d=bp.U.length,env=Array.from({length:d},()=>zero),hyp=Array.from({length:d},()=>zero);
 const a=[I("1.01355984")[0],I("1.01368317")[1]],v=mul(-1,radical(sub(1,mul(I(".025"),square(a))),2n));
 const shift0=[I("-.00000004634")[0],I(".00000005297")[1]];
 const rawWeights=data.weightCurves;
 function interp(x,f,base){const c0=sub(f[1],base),c1=div(sub(f[2],f[0]),2),c2=sub(div(add(f[2],f[0]),2),f[1]);return add(c0,mul(x,add(c1,mul(x,c2))));}
 function weight(c,T){let e=null;for(let j=0;j+1<c.length;j++){const l=L.fi(c[j][0]),r=L.fi(c[j+1][0]);if(r[1]<T[0]||l[0]>T[1])continue;
 const x=[maximum(T[0],l[0]),minimum(T[1],r[1])],y0=L.fi(c[j][1]),y1=L.fi(c[j+1][1]),rr=add(y0,mul(div(sub(x,l),sub(r,l)),sub(y1,y0)));
 e=e?hull(e,rr):rr;}if(!e)throw Error("weight range");return e;}
 const wr=rawWeights.map(c=>weight(c,z)),center=wr[1];
 let jmax=zero,needed=zero,um=zero,aum=zero;
 for(let k=0;k<32;k++){const s=[R(k,512)[0],R(k+1,512)[1]],x=mul(8,s),dy=add(mul(I(".001998"),s),shift0),w=sub(z,dy);
 const joined=hull(w,z);
 let bands=null;
 for(let i=0;i+1<original.length;i++){const l=L.fi(original[i].y),r=L.fi(original[i+1].y);if(r[1]<joined[0]||l[0]>joined[1])continue;
 const T=[maximum(joined[0],l[0]),minimum(joined[1],r[1])],entry=atSeg(L.onSegment(original[i],original[i+1],null),T);
 if(!bands)bands=entry;else{for(const key of ["Uy","Uyy"])bands[key]=bands[key].map((q,i)=>hull(q,entry[key][i]));bands.my=hull(bands.my,entry.my);}}
 if(!bands)throw Error("center chart missed");
 const dm=add(interp(x,ap.map(p=>p.m),bp.m),mul(dy,bands.my));let J=maxabs(dm),u=zero,du=zero;
 for(let j=0;j<d;j++){const n=2*(j+1),U=add(interp(x,ap.map(p=>p.U[j]),bp.U[j]),mul(dy,bands.Uy[j])),
 Uy=add(interp(x,ap.map(p=>p.Uy[j]),bp.Uy[j]),mul(dy,bands.Uyy[j]));
 const h=mul(square(a),U);env[j]=hull(env[j],h);hyp[j]=hull(hyp[j],U);
 J=add(J,maxabs(add(mul(add(mul(2,v),n),U),mul(a,Uy))));u=add(u,maxabs(h));du=add(du,mul(n,maxabs(h))); }
 const iw=add(center,interp(x,wr,center)),ow=weight(rawWeights[1],w),req=add(J,sub(ow,iw));
 um=hull(um,u);aum=hull(aum,du);needed=hull(needed,req);jmax=hull(jmax,J);
 }
 return {cells:32,coefficients:d,normalJump:String(jmax[1]),weightNeeded:String(needed[1]),angularTrace:String(um[1]),angularDerivative:String(aum[1]),modeBounds:env.map(v=>v.map(String)),scale:String(S)};
}
const [trial,center]=process.argv.slice(2);
if(!center)throw Error("harmonic-boundary.mjs TRANSLATED-TRIAL CENTER-INNER");
const data=readTrial(trial), raw=readTrial(center).nodes.filter(n=>Math.abs(n.y-.6284977435660741)<.002);
const out=boundary(data,raw,makeLibrary(),fixed);
if(BigInt(out.normalJump)>=fixed.interval(".00000072931")[0]||BigInt(out.weightNeeded)>=fixed.interval(".00000072857")[0])throw Error("interface normal jump");
console.log(JSON.stringify(out));
