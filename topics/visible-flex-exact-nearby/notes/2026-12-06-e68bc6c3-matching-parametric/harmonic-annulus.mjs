import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const [center,metric,receipt,profile]=process.argv.slice(2);
if(!receipt)throw Error("harmonic-annulus.mjs CENTER-TRIAL CENTER-METRIC-TABLE BOUNDARY-RECEIPT [WEIGHTS]");
const C=readTrial(center),data=JSON.parse(fs.readFileSync(receipt)),tab=JSON.parse(fs.readFileSync(metric)).map(t=>t.map(x=>x.map(BigInt)));
const L=makeLibrary(),{S,interval:I,rational:R,add,sub,mul,div,square,radical,absMax,minimum,maximum}=fixed;
const zero=I(0),one=I(1),k=I(".025"),root=radical(k,2n),ab=[I("1.01355984")[0],I("1.01368317")[1]],rb=div(ab,add(1,radical(sub(1,mul(k,square(ab))),2n)));
const M=(...v)=>v.reduce((a,b)=>mul(a,b)),P=(...v)=>v.reduce((a,b)=>add(a,b)),U=x=>[0n,absMax(x)],pos=x=>[x[1],x[1]],cap=I(".001");
const n=C.nodes,w=C.weights,lo=.62837,hi=w.at(-1)[0],ys=[...new Set([lo,hi,...n.map(q=>q.y).filter(z=>z>lo&&z<hi),...w.map(q=>q[0]).filter(z=>z>lo&&z<hi)])].sort((a,b)=>a-b);
const coeff=data.modeBounds.map(q=>U(q.map(BigInt)));
function idx(nodes,y,key){let a=0,b=nodes.length-1;while(b-a>1){let m=(a+b)>>1;if(key(nodes[m])<=y)a=m;else b=m;}return a;}
function cv(p){const center=R(p.r[0][0],L.unit),extra=p.r.slice(1).reduce((n,q)=>n+absMax([q[0],q[0]]),0n),e=add(R(extra,L.unit),L.fi(p.err));
 return add(center,[-e[1],e[1]]);}
const at=(poly,x)=>poly.reduceRight((a,b)=>add(b,mul(a,x)),zero);
let seg,index=-1,hist=[],right=zero,total=0,minF=S,minAdm=S,maxQ=0n,maxCost=0n,maxRate=0n,maxForce=0n;
for(let i=ys.length-2;i>=0;i--){const l=L.fi(ys[i]),r=L.fi(ys[i+1]),h=sub(r,l),q=(ys[i]+ys[i+1])/2,ix=idx(n,q,x=>x.y),wi=idx(w,q,x=>x[0]);
 if(index!==ix){index=ix;const N=Math.max(n[ix].u.length,n[ix+1].u.length),pad=p=>{if(p.u.length===N)return p;const s={...p};for(const k of ["u","uy","uyy"])s[k]=Array.from({length:N},(_,j)=>s[k][j]??0);return s;};seg=L.onSegment(pad(n[ix]),pad(n[ix+1]),null);}
 const x=div(sub([l[0],r[1]],seg.left),seg.h),a=cv(L.metricLocal(tab,l,r).a),V=radical(sub(1,mul(k,square(a))),2n),v=mul(-1,V);
 const a2=square(a),rad=div(a,add(1,V)),frac=div(rad,rb),f2=square(frac),rho=div(1,mul(root,a2));
 if(!(a[0]>0n&&V[0]>0n&&frac[1]<I("1.001")[0]))throw Error("spherical geometry "+i);
 const [y0,w0]=w[wi],[y1,w1]=w[wi+1],ws=div(sub(L.fi(w1),L.fi(w0)),sub(L.fi(y1),L.fi(y0)));
 const wm=U([minimum(L.fi(w0)[0],L.fi(w1)[0]),maximum(L.fi(w0)[1],L.fi(w1)[1])]);
 let dev=add(U(sub(at(seg.mean,x),root)),wm),sy=add(U(at(seg.dmean,x)),U(ws)),B=zero,By=zero,Bt=zero;
 for(let j=0;j<seg.js.length;j++){const n=2*(j+1),u=at(seg.js[j],x),uy=at(seg.djs[j],x),uyy=at(seg.ddjs[j],x);
 dev=add(dev,U(add(M(2,v,u),mul(a,uy))));sy=add(sy,U(P(M(-2,a,k,u),M(3,v,uy),mul(a,uyy))));
 B=add(B,mul(n,U(u)));By=add(By,mul(n,U(uy)));Bt=add(Bt,mul(n*n,U(u)));}
 let dy=zero,dt=zero,dyy=zero,pp=one;
 for(let j=0;j<coeff.length;j++){const n=2*(j+1);pp=mul(pp,f2);const amp=div(M(n,coeff[j],pp),a2);
 dy=add(dy,amp);dt=add(dt,mul(n,amp));dyy=add(dyy,div(mul(U(add(n,mul(2,v))),amp),a));}
 const Z=add(root,dev),z=add(Z,dy),dev2=add(dev,dy),dk0=mul(dev,add(mul(2,root),dev)),dk1=mul(dev2,add(mul(2,root),dev2));
 const diffD=mul(dy,add(mul(2,B),dy));
 const forcing=P(M(3,V,dk0,dy),mul(dk1,dt),M(dy,P(mul(V,square(B)),M(2,a,B,By))),M(a,square(B),dyy),
 M(z,P(mul(V,diffD),M(2,a,P(mul(B,dyy),mul(By,dy),mul(dy,dyy))))),
 M(a,diffD,add(sy,dyy)),M(dy,add(mul(2,Z),dy),Bt),M(3,V,Z,square(dy)),M(V,dy,square(dy)));
 const bb=add(B,dy),bby=add(By,dyy),bbt=add(Bt,dt),HG=P(M(2,a,bb,bby),M(2,z,bbt),M(3,V,add(square(bb),dk1)));
 const ad=div(root,a),b1=mul(rho,HG),b2=mul(square(rho),add(bbt,M(3,V,z))),b3=M(V,rho,square(rho)),goal=I(".0000000001");
 // Solve the monotone local bootstrap with a cap near the already propagated weight.
 let local=pos(add(mul(2,right),I(".000000001"))),left,step,Wbound;
 for(let attempt=0;attempt<25;attempt++){
 if(local[1]>cap[0])throw Error("normalized budget cap "+i);
 Wbound=P(b1,mul(b2,local),mul(b3,square(local)));const den=sub([ad[0],ad[0]],mul(h,Wbound));if(den[0]<=0n)throw Error("weight denominator "+i);
 step=div(add(mul([ad[0],ad[0]],right),mul(h,add(goal,forcing))),den);left=pos(add(step,I(".000000000000001")));
 if(left[1]<=local[0])break;local=pos(mul(2,local));}
 if(!(left&&left[1]<=local[0]))throw Error("bootstrap");
 const F=sub(sub(mul([ad[0],ad[0]],div(sub(left,right),h)),mul(Wbound,left)),forcing),Apos=sub(sub(sub(root,dev),dy),mul(rho,left));
 if(!(left[0]>=right[1]&&F[0]>0n&&Apos[0]>0n))throw Error("comparison "+i);
 minF=minimum(minF,F[0]);minAdm=minimum(minAdm,Apos[0]);maxQ=maximum(maxQ,left[1]);maxCost=maximum(maxCost,mul(rho,left)[1]);maxRate=maximum(maxRate,div(b1,ad)[1]);maxForce=maximum(maxForce,forcing[1]);
 total++;if(profile)hist.push([ys[i],String(left[1])]);right=left;
}
if(profile)fs.writeFileSync(profile,JSON.stringify([[hi,"0"],...hist].reverse()));
console.log(JSON.stringify({first:ys[0],last:ys.at(-1),intervals:total,rightStart:String(right[1]),minF:String(minF),minAdmissibility:String(minAdm),maxNormalized:String(maxQ),maxWeight:String(maxCost),maxRate:String(maxRate),maxForcing:String(maxForce),scale:String(S)}));

