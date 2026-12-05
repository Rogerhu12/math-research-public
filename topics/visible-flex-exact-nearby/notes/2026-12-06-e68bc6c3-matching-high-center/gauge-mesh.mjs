import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {readTrial,makeLibrary} from "./common.mjs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
function gaugeMesh(v,lib,tab,range,W=2048,R=48,fix){
const {fi,add,sub,mul,div,pack}=lib,ax=lib.buildTrig(W/2),rz=lib.buildTrig(R),nw=W/2+1,Q=2**82,pi=3.141592653589794;
const qlo=x=>Number(x[0])/1e30,qhi=x=>Number(x[1])/1e30;
function ff(a,m,im){const x=new Float64Array(W),y=new Float64Array(W);
 for(let j=-m;j<=m;j++)x[(j+W)%W]=Number(a[j+m])/Q;
 for(let i=1,t=0;i<W;i++){let h=W>>1;while(t&h){t^=h;h>>=1;}t^=h;if(i<t){const z=x[i];x[i]=x[t];x[t]=z;}}
 for(let l=2;l<=W;l*=2){let h=l/2,step=W/l;for(let j=0;j<W;j+=l)for(let k=0;k<h;k++){const a=j+k,b=a+h,n=k*step,c=ax.co[n],s=ax.si[n],p=c*x[b]-s*y[b],q=c*y[b]+s*x[b];x[b]=x[a]-p;y[b]=y[a]-q;x[a]+=p;y[a]+=q;}}
 return (im?y:x).slice(0,nw);}
function poly(p,imag=false){const r=p.r.map(a=>p.m?ff(a,p.m,imag):Number(a[0])/Q);
 return {r,norm:p.norm,model:p.err,numeric:(p.m?9e-13:3e-13)*(r.length+1+p.norm*(r.length+2))};}
function scalar(p,u){return p.r.reduceRight((a,b)=>a*u+b,0);}
function wave(p,u,out){const e=p.r;out.fill(0);for(let k=e.length-1;k>=0;k--){const q=e[k];for(let j=0;j<nw;j++)out[j]=q[j]+u*out[j];}}
const names=['U','Uy','Uyy','IB','IBy','Bt','mean','mean_y'],states=Array.from({length:6},()=>new Float64Array(nw));
function removeTail(p){let m=p.m,total=0n;const cutoff=lib.unit/10000000000000n;while(m>1){let t=total;for(const row of p.r)t+=lib.ab(row[p.m-m])+lib.ab(row[p.m+m]);if(t>cutoff)break;total=t;m--;}return m===p.m?p:lib.poly(m,p.r.map(z=>z.slice(p.m-m,p.m+m+1)),p.err+Number(total)/Q*(1+1e-12)+1e-24);}
const factor=(d,h)=>{const x=d*h/2+2e-14,t=x*x;if(x>1.51)throw Error("resolution");return 1/(1-t/2+t*t/24-t*t*t/720-1e-13);};
function boundSample(F,m,n,eps,md,needed=true){
 let mn=Infinity,xx=0,zz=0;for(let k=0;k<=R;k++){const v=F[k],prev=F[k?k-1:1],next=F[k===R?R-1:k+1];for(let j=0;j<nw;j++){const a=v[j],b=v[j?j-1:1],c=v[j===nw-1?nw-2:j+1];mn=Math.min(mn,a);xx=Math.max(xx,Math.abs(b-2*a+c));zz=Math.max(zz,Math.abs(prev[j]-2*a+next[j]));}}
 const hx=2*pi/W,hz=pi/R,rx=m*hx,rz=n*hz,amp=factor(m,hx)*factor(n,hz)*(1+1e-13),nx=1-rx*rx/12-1e-13,nz=1-rz*rz/12-1e-13;if(Math.min(nx,nz)<=0)throw Error("second difference bound");
 const round=2e-13*(1+Math.max(Math.abs(mn),xx,zz)),pay=amp*((xx+4*eps+round)/nx+(zz+4*eps+round)/nz)/8+eps+md+round;
 return {low:mn-pay,min:mn,pay,xx,zz,eps,md};}
function propagate(F,g,w,wy,key){const V=p=>[p.norm,p[key]],C=c=>[Math.abs(c),0],
 P=(x,y)=>[x[0]+y[0],(x[1]+y[1])*(1+1e-13)+1e-17],M=(x,y)=>[x[0]*y[0],(x[0]*y[1]+y[0]*x[1]+x[1]*y[1])*(1+1e-13)+1e-17],sum=(...v)=>v.reduce(P),times=(...v)=>v.reduce(M);
 const [U,Uy,Uyy,B,By,Bt,mean,my]=F.map(V),[a,v,K,Kp]=g.map(V),D=P(K,M(B,B)),Dy=P(Kp,times(C(2),B,By)),A=sum(mean,times(C(2),v,U),M(a,Uy)),Ay=sum(my,times(C(2),a,K,U),times(C(3),v,Uy),M(a,Uyy)),Z=P(A,V(w)),Zy=P(Ay,V(wy));
 const f=sum(M(Z,P(M(v,D),M(a,Dy))),times(a,D,Zy),times(Z,Z,P(Bt,M(v,Z))));
 const G=P(C(1),M(v,v)),n=sum(times(a,G,sum(times(C(2),K,B,By),times(B,B,Kp))),times(C(2),K,G,Z,Bt),times(C(3),v,sum(times(a,a,K,K,D),times(K,G,Z,Z))));return [f,Z,n].map(t=>t[1]+(key==='numeric'?2e-13*(1+t[0]):0));}
const I=lib.interval,result=[],cache=new Map();
const idx=(a,y,key)=>{let i=0,j=a.length-1;while(j-i>1){const k=(i+j)>>1;if(key(a[k])<=y)i=k;else j=k;}return i;};
for(const j of range){const l=v.weights[j][0],r=v.weights[j+1][0],k=idx(v.nodes,l,x=>x.y),cuts=[l];for(let i=k+1;i<v.nodes.length&&v.nodes[i].y<r;i++)cuts.push(v.nodes[i].y);cuts.push(r);
 for(let e=0;e+1<cuts.length;e++){const l=cuts[e],r=cuts[e+1],i=idx(v.nodes,(l+r)/2,x=>x.y),nn=v.nodes[i],mm=v.nodes[i+1];
 if(!cache.has(i)){cache.clear();const m=Math.max(nn.u.length,mm.u.length),pad=n=>({...n,...Object.fromEntries(['u','uy','uyy'].map(k=>[k,Array.from({length:m},(_,i)=>n[k][i]||0)]))}),S=lib.onSegment(pad(nn),pad(mm),null),f=lib.section(S,fi(nn.y),fi(mm.y)),fp=names.map(k=>removeTail(f[k]));cache.set(i,{F:fp.map((p,j)=>poly(p,j===3||j===4)),m:Math.max(...fp.map(x=>x.m)),S});}
 const {F,m,S}=cache.get(i),center=div(add(fi(l),fi(r)),2),half=div(sub(fi(r),fi(l)),2),shift=sub(div(mul(2,sub(center,S.left)),S.h),I(1)),dil=div(mul(2,half),S.h),u0=(qlo(shift)+qhi(shift))/2,du=(qlo(dil)+qhi(dil))/2;
 if(qhi(shift)-qlo(shift)>3e-13||qhi(dil)-qlo(dil)>3e-13||Math.abs(u0)+du>1+2e-13)throw Error("Hermite coordinates");
 const gm=lib.metricLocal(tab,fi(l),fi(r)),g=['a','v','K','Kp'].map(k=>poly(gm[k])),wp=v.weights[j],wt=v.weights[j+1],wy=div(sub(fi(wt[1]),fi(wp[1])),sub(fi(wt[0]),fi(wp[0]))),W0=poly(pack([[add(fi(wp[1]),mul(wy,sub(center,fi(wp[0]))))],[mul(wy,half)]],0)),W1=poly(pack([[wy]],0)),out=Array.from({length:5},()=>Array.from({length:R+1},()=>new Float64Array(nw)));
 const numeric=propagate(F,g,W0,W1,'numeric'),model=propagate(F,g,W0,W1,'model');
 for(let k=0;k<=R;k++){const z=rz.co[k],u=u0+du*z,[a,v,K,Kp]=g.map(p=>scalar(p,z)),w=scalar(W0,z),wy=scalar(W1,z),M=scalar(F[6],u),My=scalar(F[7],u);for(let p=0;p<6;p++)wave(F[p],u,states[p]);const [U,Uy,Uyy,B,By,Bt]=states,low=out[0][k],high=out[1][k],ad=out[2][k],gp=out[3][k],gm=out[4][k],G=1-v*v;for(let aidx=0;aidx<nw;aidx++){const b=B[aidx],D=K+b*b,Dy=Kp+2*b*By[aidx],A=M+2*v*U[aidx]+a*Uy[aidx],Ay=My-2*a*K*U[aidx]+3*v*Uy[aidx]+a*Uyy[aidx],pr=v*D+a*Dy,ap=a*D,zm=A-w,zp=A+w;low[aidx]=zp*pr-ap*(Ay+wy)-zp*zp*(Bt[aidx]+v*zp);high[aidx]=-(zm*pr-ap*(Ay-wy)-zm*zm*(Bt[aidx]+v*zm));ad[aidx]=zm;const radial=a*G*(2*K*b*By[aidx]-b*b*Kp),geom=3*v*a*a*K*K*D;gp[aidx]=radial-2*K*G*zp*Bt[aidx]+geom-3*v*K*G*zp*zp;gm[aidx]=radial-2*K*G*zm*Bt[aidx]+geom-3*v*K*G*zm*zm;}}
 const bp=boundSample(out[0],3*m,27,numeric[0],model[0]),bm=boundSample(out[1],3*m,27,numeric[0],model[0]),ba=boundSample(out[2],m,8,numeric[1],model[1]);const hp=boundSample(out[3],2*m,27,numeric[2],model[2]),hm=boundSample(out[4],2*m,27,numeric[2],model[2]);
 const {rational:rat,interval:int,add:addI,sub:subI,mul:mulI,div:divI,radical,square,absMax,minimum,maximum}=fix;
 function fixedRange(p){const c=rat(p.r[0][0],lib.unit),e=addI(fi(p.err),rat(p.r.slice(1).reduce((q,t)=>q+lib.ab(t[0]),0n),lib.unit))[1];return [c[0]-e,c[1]+e];}
 const a=fixedRange(gm.a),vv=fixedRange(gm.v),K=fixedRange(gm.K),G=subI(int(1),square(vv));if(!(a[0]>0n&&G[0]>0n&&K[0]>0n))throw Error("true gauge denominator");
 const rho=divI(mulI(a,K),mulI(G,radical(G,2n))),adr=mulI(mulI(a,K),rho),Hg=fi(Math.min(0,hp.low,hm.low)),H=divI(Hg,mulI(G,K)),b1=mulI([0n,maximum(0n,-H[0])],rho);
 const maxZ=F[6].norm+F[6].model+2*Math.max(Math.abs(qlo(vv)),Math.abs(qhi(vv)))*(F[0].norm+F[0].model)+qhi(a)*(F[1].norm+F[1].model)+W0.norm+W0.model;
 const Bt=[0n,fi(F[5].norm+F[5].model+1e-10)[1]],Z=[0n,fi(maxZ*(1+1e-12)+1e-10)[1]],V=[0n,absMax(vv)],b2=mulI(addI(Bt,mulI(3,mulI(V,Z))),square(rho)),b3=mulI(V,mulI(rho,square(rho)));
 result.push({j,i,l,r,low:Math.min(bp.low,bm.low),A:ba.low,m,al:String(a[0]),ah:String(a[1]),rl:String(rho[0]),rh:String(rho[1]),adr:String(adr[0]),b1:String(b1[1]),b2:String(b2[1]),b3:String(b3[1]),h:Math.min(hp.low,hm.low)});}}
return result;}
const [dir,lo,hi,wArg="2048",rArg="48"]=process.argv.slice(2),first=Number(lo),end=Number(hi),W=Number(wArg),R=Number(rArg);
if(!(Number.isSafeInteger(first)&&Number.isSafeInteger(end)&&end>first&&W>=2048&&(W&(W-1))===0&&Number.isSafeInteger(R)&&R>=40))throw Error("range");
const data=readTrial(path.join(dir,"inner.json.gz")),bytes=fs.readFileSync(path.join(dir,"metric-table.json"));
if(crypto.createHash("sha256").update(bytes).digest("hex")!=="6eacd776a13a163e0af3c75a30ea66491f9aa5ff28534887daf11709f404f91a")throw Error("high metric table");
const tab=JSON.parse(bytes).map(q=>q.map(v=>v.map(BigInt))),rows=gaugeMesh(data,makeLibrary(),tab,Array.from({length:end-first},(_,j)=>first+j),W,R,fixed);
for(const r of rows)console.log(JSON.stringify(r));

