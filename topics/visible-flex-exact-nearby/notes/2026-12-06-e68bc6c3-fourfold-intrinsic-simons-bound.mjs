/* Independent intrinsic curvature-Laplacian observer for the original R433 radial metric.
   Reuses the pinned trajectory generator, and runs only this new observation. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const dir="./2026-12-06-e68bc6c3-";
function pinned(name,hash){
 const buf=readFileSync(new URL(dir+name,import.meta.url));
 const h=hash.length===64?createHash("sha256"):createHash("sha1").update("blob "+buf.length+"\0");
 if(h.update(buf).digest("hex")!==hash)throw Error("input digest "+name);
 return buf.toString("utf8");
}
const old=pinned("positive-dirichlet-rim-certificate.mjs","8065e1205767aa17b8082305be74bfe9fb474b47bfbc3ba8ea291dfea750e02e");
const base=pinned("amplitude-exact-annulus.mjs","632ac4030ed6600fdee62ded283645cfce44d82d");
const polar=pinned("amplitude-fourmode-polar.mjs","c2aba72637e2c165b1cc67b115645439464cf628");
let launch=old.slice(old.indexOf("const arithmetic="),old.indexOf("const eps="));
if(launch.split("i>256").length!==2)throw Error("trajectory anchor");
launch=launch.replace("i>256","i>10");
const ops=old.slice(old.indexOf("const eps="),old.indexOf("function plusNorm("));
const grid=String.raw`function obs(ms,subdiv){let best=-1,loc=0,parts=[],low,kmax=0;for(let j=0;j<ms.length;j++){let top=1-j/1024;
 const n=j<16?128:j<64?32:4;for(let i=0;i<n;i++){let hi=top-i/1024/n,lo=hi-1/1024/n,rr=[lo,hi],h=[lo-top,hi-top],Y=ms[j].map(u=>a(u[0],m(h,a(u[1],m(h,a(u[2],m(h,u[3]))))))),z=kernelJ(rr,Y,field),K=z.K[0],kr=z.K[1],krr=c(z.K[2],2),E=z.E[0];
 const lap=d(a(krr,m(sub(d(one,rr),z.gam[0]),kr)),E),B=sub(c(K,4),d(lap,K));
 kmax=Math.max(kmax,K[1]);if(B[1]>best){best=B[1];loc=hi}if((j%64)==0&&!i)parts.push([hi,B,lap,K]);low=[lo,B,lap,K];
 }} return {best,loc,parts,low,kmax};}`;
const pole=String.raw`function par(t,y,ops){
 const [A,B,M,D,C]=ops,[p,v,H,E]=y,o=C(1),t2=M(t,t),q=M(M(t2,t),M(p,p)),d=A(C(3),v),inv=D(o,E),w=B(M(A(C(4),v),inv),C(16)),w2=M(w,w),d2=M(d,d);
 const G=B(M(w2,B(o,M(C(16),q))),M(C(16),M(t,M(M(H,H),M(inv,B(C(16),inv))))));
 const factor=D(M(C(16),d2),G),g=M(factor,B(M(M(H,inv),M(H,inv)),M(t2,M(M(p,p),w2))));
 const L=B(M(factor,B(inv,M(C(256),q))),o);
 const vx=D(M(d,A(M(inv,B(M(v,A(C(8),v)),M(C(16),B(E,o)))),M(C(16),M(t,g)))),B(C(0),w));
 return {g,L,vx,K:D(g,E),w,G,d,inv,q,d2,w2};
}
function near(){
 const [ja,js,jm,jd,jc]=makeJetOps(),jsop=[ja,js,jm,jd,jc],op=[a,sub,m,d,pt];
 const t=[0,.000100000000000001],p=[.013,.0145],H=[.97,1.02],V=[.5,.8],J=[-.611,.611],v=m(t,V),W=a(m(H,H),m(t,J)),E=a(one,m(t,W)),y=[p,v,H,E],tv=[t,one,zero];
 const X=u=>[u,zero,zero],tj=tv,Pj=X(p),Hj=X(H),Vj=X(V),Jj=X(J),Wj=ja(jm(Hj,Hj),jm(tj,Jj)),Ej=ja(jc(1),jm(tj,Wj)),vj=jm(tj,Vj);
 const st=par(tj,[Pj,vj,Hj,Ej],jsop),du=jd(st.d,jm(jc(-1),st.w)),alpha=js(jm(jm(du,st.inv),ja(jc(8),vj)),jc(2)),chi=js(st.g,jm(st.inv,Wj)),Vt=hlf(a(m(alpha[1],V),c(m(du[0],chi[1]),16)));
 const st0=par(t,y,op),{d2,w,w2,inv,G,g}=st0;
 const ss=m(sub(V,c(W,4)),inv),lovert=d(a(a(a(c(m(inv,sub(a(c(V,6),m(t,m(V,V))),c(W,9))),16),sub(c(ss,24),m(t,m(ss,ss)))),c(m(m(m(t,t),m(p,p)),sub(w2,c(d2,256))),16)),c(m(m(H,H),m(inv,sub(pt(16),inv))),16)),G);
 const yt=[hlf(m(p,V)),a(V,m(t,Vt)),hlf(m(H,lovert)),m(E,g)];
 const yj=y.map((v,i)=>[v,yt[i],zero]),z=par(tj,yj,jsop),Bt=[jm(yj[0],yj[1]),z.vx,jm(yj[2],z.L),jm(jm(jc(2),tj),jm(yj[3],z.g))].map(k=>hlf(k[1]));
 const ty2=Bt.map((v,i)=>sub(v,yt[i]));
 const r=[0,.01000000000000001],k2=par([t,r,zero],y.map((v,i)=>[v,m(r,yt[i]),hlf(ty2[i])]),jsop).K,kt=z.K[1];
 const lap=d(c(a(m(sub(one,hlf(m(t,g))),kt),c(k2[2],2)),4),E),B=sub(c(z.K[0],4),d(lap,z.K[0]));
 return {Vt,lovert,yt,ty2,K:z.K[0],Kt:kt,tKtt:c(k2[2],2),lap,B};
}`;
const calc=new Function("base","polar",launch+ops+grid+pole+
 "const field=polarField;const g=obs(polarModels(),4);return {compact:g.best,compactK:g.kmax,where:g.loc,tail:near()};");
const result=calc(base,polar);
if(!(result.compact<5.553**2&&result.compactK<1.041&&result.tail.K[1]<1.041&&result.tail.B[1]<17.90&&result.tail.Vt[0]>-3.14&&result.tail.Vt[1]<3.14))throw Error("Simons bound");
console.log(JSON.stringify({verified:true,...result}));
