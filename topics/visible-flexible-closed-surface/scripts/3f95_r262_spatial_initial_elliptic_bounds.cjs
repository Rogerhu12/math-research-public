"use strict";
// Signed end curvature of the R414 raw sphere, evaluated on real open x/y rectangles.
function certifyCell(I,data,row,ylo,yhi,c){
 const {D,pt,add:A,sub:S,mul:M,div:Q,square:sq}=I,Z=pt(0),O=pt(1),W=D(.0097),T=D(.0406),T2=sq(T),ab=x=>Math.max(-x[0],x[1]),sym=x=>[-x,x],hull=a=>[Math.min(...a.map(q=>q[0])),Math.max(...a.map(q=>q[1]))],
 root=x=>{if(x[1]<0)throw Error("negative root");const l=Math.max(0,Math.sqrt(Math.max(0,x[0]))-1e-13),h=Math.sqrt(x[1])+1e-13; if((l&&sq(pt(l))[1]>x[0])||sq(pt(h))[0]<x[1])throw Error("unsigned sqrt endpoints");return [l,h];},
 L=(v,d=Z,e=Z)=>[v,d,e],plus=(a,b)=>a.map((v,i)=>A(v,b[i])),minus=(a,b)=>a.map((v,i)=>S(v,b[i])),sc=(a,s)=>a.map(v=>M(v,s)),times=(a,b)=>[M(a[0],b[0]),A(M(a[1],b[0]),M(a[0],b[1])),A(A(M(a[2],b[0]),M(pt(2),M(a[1],b[1]))),M(a[0],b[2]))],
 inv=a=>{const r=Q(O,a[0]),d=M(pt(-1),M(a[1],sq(r))),e=M(pt(-1),M(r,A(M(a[2],r),M(pt(2),M(a[1],d)))));return [r,d,e];},div=(a,b)=>times(a,inv(b)),sqrt=a=>{const r=root(a[0]),d=Q(a[1],M(pt(2),r)),e=Q(S(a[2],M(pt(2),sq(d))),M(pt(2),r));return [r,d,e];};
 const a=L(row[2],row[3],row[4]),p=L(row[3],row[4],row[5]),u=times(a,a),v=times(p,p),ell=sc(times(a,p),M(pt(-1),T2)),k=sc(a,T);
 const lu=ab(u[1]),luu=ab(u[2]),bu=5.705e-8,buu=3.847e-9,Ju=8.248e-7,Juu=4.136e-9,H=1.544e-11,Hu=2*Math.sqrt(H)*Ju+1e-15,Huu=2*(Ju*Ju+Math.sqrt(H)*Juu)+1e-15,
 beta=L(A(data.beta0,sym(bu*ab(u[0])+1e-14)),sym(bu*lu+1e-14),sym(buu*lu**2+bu*luu+1e-14)),
 hj=L([0,H],sym(Hu*lu+1e-15),sym(Huu*lu**2+Hu*luu+1e-15)),bc=times(beta,beta);
 const inU=sc(u,M(T2,pt(c*c)));let sf=L(D(1/362880));for(const z of [-1/5040,1/120,-1/6,1])sf=plus(L(D(z)),times(inU,sf));sf=sf.map(x=>A(x,sym(1e-13)));
 const prof=data.anchorsData[c===1?32:0].LR,fr=[],j0sq=.000063682,jx=ab(ell[0])*ab(ell[1])*.004896**2,jxx=(ab(ell[1])**2+ab(ell[0])*ab(ell[2]))*.004896**2,
 Jbar=L([0,.5*j0sq+1e-14],sym(j0sq*jx/4+1e-13),sym(j0sq*(jxx+jx*jx)/4+1e-13));
 let target=sc(times(v,Jbar),M(pt(-1),T2));const zero=L(Z),width=[[],[]];
 for(const [si,sub] of data.side.entries())for(let i=0;i<sub.tab.length;i++)for(const e of sub.tab[i].micro){
 const R=plus(plus(sc(beta,M(pt(2),e.qp)),sc(times(u,bc),sq(e.qp))),times(v,hj)),rho=sqrt(plus(L(O),times(u,R)));
 target=plus(target,sc(div(R,plus(L(O),rho)),Q(e.h,T2)));
 const ctrl=prof.map(rr=>{const cc=rr[si].C,ds=pt(cc[i+1]-cc[i]);return [A(pt(cc[i]),A(M(ds,e.v[1]),M(D(.0025),e.v[2]))),A(M(ds,e.dv[1]),M(D(.0025),e.dv[2]))];});
 width[si].push({m:e,ctrl,rho,wt:sc(rho,e.h)});}
 for(let j=0;j<2;j++){const zz=width[j],ma=zz.reduce((s,q)=>plus(s,sc(q.wt,q.m.v[3])),zero);
 const cor=[0,1].map(k=>div(minus(L(D((j===1?1:-1)*3*c/194)),zz.reduce((r,q)=>plus(r,sc(q.wt,q.ctrl[k][0])),zero)),ma));
 for(const w of zz){const z=cor.map((v,i)=>times(sf,plus(L(w.ctrl[i][0]),sc(v,w.m.v[3])))),zy=cor.map((v,i)=>M(sf[0],A(w.ctrl[i][1],M(v[0],w.m.dv[3]))));fr.push({...w,lo:z[0],diff:minus(z[1],z[0]),zy});}}
 let C=Z,B=Z,F=Z;for(const z of fr){C=A(C,M(z.wt[0],sq(z.lo[0])));B=A(B,M(z.wt[0],M(z.lo[0],z.diff[0])));F=A(F,M(z.wt[0],sq(z.diff[0])));}
 const xlow=(1+Math.sqrt(1-T[1]**2*1.4**2))-1e-12,Q0=S(M([xlow,2],target[0]),C),disc=A(sq(B),M(F,Q0));
 const raw=Q(Q0,A(B,root(disc))),tau=[Math.max(0,raw[0]),Math.min(1,raw[1])];if(!(tau[0]<=tau[1]))throw Error("amplitude root "+tau);
 function tauResidual(t,first){let energy=minus(zero,target),der=Z;for(const z of fr){const vv=plus(z.lo,times(t,z.diff)),ss=times(k,vv),co=sqrt(minus(L(O),times(ss,ss))),h=div(times(vv,vv),plus(L(O),co));energy=plus(energy,times(z.wt,h));if(first)der=A(der,M(z.wt[0],Q(M(vv[0],z.diff[0]),co[0])));}return [energy,der];}
 const [rr,dd]=tauResidual(L(tau),true),der=[Math.max(.26545,dd[0]),dd[1]],tx=Q(M(pt(-1),rr[1]),der),sx=tauResidual(L(tau,tx),false)[0],txx=Q(M(pt(-1),sx[2]),der),tauJ=L(tau,tx,txx);
 const yt=[ylo/.0097-1e-13,yhi/.0097+1e-13];let Cx=zero,Zx=zero;const ee=[];
 const right=ylo+yhi>0;
 for(const w of fr){const mi=w.m,edge=mi.yy,outer=right?edge[0]>=yt[1]:edge[1]<=yt[0],outside=right?edge[1]<yt[0]:edge[0]>yt[1];if(outside)continue;
 const vv=plus(w.lo,times(tauJ,w.diff)),zz=times(k,vv),co=sqrt(minus(L(O),times(zz,zz))),wh=outer?mi.h:[0,mi.h[1]],mass=M(wh,right?M(pt(-1),W):W);
 Cx=plus(Cx,sc(times(w.rho,co),mass));Zx=plus(Zx,sc(times(w.rho,zz),mass));
 if(!outer){const fy=A(w.zy[0],M(tau,S(w.zy[1],w.zy[0])));ee.push({zz,fy,rho:w.rho,co});}}
 if(!ee.length)throw Error("no transverse component");
 const absE=ell.map(ab),pp=.004896,p2=2.55364,P=.000094643,jmax=1+(.5*absE[0]**2*pp**2+1e-14),jac=[1,jmax],delta=M(ell[0],sym(pp)),bxY=M(ell[0],M(ell[1],[0,pp*pp+1e-15])),byy=sym(absE[0]**2*pp*p2+1e-14);
 const Yx=Q(A(Cx[1],sym(.0389*jx+1e-12)),jac),Yxx=Q(S(S(A(Cx[2],sym(.0389*jxx+1e-12)),M(pt(2),M(bxY,Yx))),M(byy,sq(Yx))),jac),
 vx=A(O,A(M(ell[1],sym(P)),M(delta,Yx))),axx=A(M(ell[2],sym(P)),A(M(pt(2),M(ell[1],M(sym(pp),Yx))),A(M(ell[0],M(sym(p2),sq(Yx))),M(delta,Yxx)))),
 V=[vx,Yx,Zx[1]],acc=[axx,Yxx,Zx[2]],dot=(a,b)=>a.reduce((s,v,i)=>A(s,M(v,b[i])),Z),cross=(a,b)=>[S(M(a[1],b[2]),M(a[2],b[1])),S(M(a[2],b[0]),M(a[0],b[2])),S(M(a[0],b[1]),M(a[1],b[0]))];
 const gauss=[],curv=[],LA=[],MA=[],CA=[];
 for(const o of ee){const z=o.zz[0],co=o.co[0],rho=o.rho[0],e=[Q(M(delta,co),jac),Q(co,jac),z],N=cross(V,e),ar2=dot(N,N),ar=root(ar2),nphi=[Q(O,jac),Q(M(pt(-1),delta),jac),Z],na=[Q(M(pt(-1),M(delta,z)),jac),Q(M(pt(-1),z),jac),co],
 phix=Q(A(M(ell[1],sym(pp)),M(ell[0],M(sym(p2),Yx))),sq(jac)),phiy=Q(M(ell[0],M(sym(p2),Q(M(rho,co),jac))),sq(jac));
 const an=dot(N,na),pn=dot(N,nphi),aa=dot(N,acc),mix=M(rho,A(M(an,Q(o.zz[1],co)),M(pn,M(co,phix)))),
 n=M(rho,A(M(an,Q(M(k[0],o.fy),co)),M(pn,M(co,phiy))));
 gauss.push(Q(S(M(aa,n),sq(mix)),M(sq(rho),sq(ar2))));curv.push(Q(n,M(sq(rho),ar)));LA.push(aa);MA.push(mix);CA.push(n);}
 return {K:hull(gauss),ky:hull(curv),II:[hull(LA),hull(MA),hull(CA)],tau,tx,txx,den:der,E:target,ny:ee.length};
}
function angularData(base,angle){
 let source=angle.referenceSource(base),i=source.indexOf("{\n const mats=(a,b,t)=>"),j=source.indexOf("\n const sincLower=",i);
 if(i<0||j<i||source.slice(i,j).split("return {maxP,maxSq,maxZ,maxDD,maxMoment").length!==2)throw Error("actual R414 angular reference marker");
 source=source.slice(0,i)+"{return {side,anchorsData,controlsSHA,beta0:iv(S2.times(m2).times(th2).over(q(2).times(B))),m2:iv(m2),Bq:iv(B)};}"+source.slice(j);
 const mark="micro.push({v,h:hi,qp});";if(source.split(mark).length!==2)throw Error("angular cell source");
 return source.replace(mark,"const xx=add(pt(.5),mul(pt(dir),iv(s))),yy=add(xx,[-hi[1]/2-1e-12,hi[1]/2+1e-12]);const xa=l/subpanels,xb=(l+1)/subpanels;\n function riseVal(z){z=Math.max(0,Math.min(1,z));return z*z*(3-2*z);}\n const mov=(x,d)=>riseVal(Math.min(x,1-x)/d)/(1-d),dH=[Math.min(mov(xa,.004),mov(xb,.004))-1e-11,Math.max(mov(xa,.004),mov(xb,.004),xa<=.5&&xb>=.5?1/.996:0)+1e-11];\n const sig=signI,bsg=(a,b)=>[Math.min(a,b)-1e-10,Math.max(a,b)+1e-10],near=iv(mid.u),u0=near[0]-hi[1]/2-1e-12,u1=near[1]+hi[1]/2+1e-12;\n const vt=(u)=>Math.min(u,1-u)/.476,sbLo=Math.min(vt(u0),vt(u1)),sbHi=u0<=.5&&u1>=.5?.5/.476:Math.max(vt(u0),vt(u1));\n const pulseDerivative=(z)=>riseVal(Math.min(z,1-z)/.015)/(.985*.476),ppLo=sbLo>=1||sbHi>=1?0:Math.min(pulseDerivative(sbLo),pulseDerivative(sbHi)),ppHi=sbHi<=0||sbLo>=1?0:Math.max(pulseDerivative(sbLo),pulseDerivative(sbHi),sbLo<=.5&&sbHi>=.5?1/(.985*.476):0);\n const db=mul(sig,bsg(ppLo,ppHi)),bprime=isBump[i]?add(iv(q(64*((Number(xx[0])>=0?1:-1)*dir)).times(q(2).times(mid.u).minus(Q)).times(Q.minus(q(2).times(mid.u).minus(Q))).times(Q.minus(q(2).times(q(2).times(mid.u).minus(Q))))),[-64*hi[1]-1e-11,64*hi[1]+1e-11]):zero;\n const dv=[zero,div(dH,iv(len)),db,bprime].map(z=>mul(div(pt(dir),iv(q(97,10000))),z));micro.push({v,h:hi,qp,yy,dv});");
}
function run(quick=false){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=(f,h)=>{const v=fs.readFileSync(path.join(__dirname,f),"utf8");if(crypto.createHash("sha256").update(v).digest("hex")!==h)throw Error("source "+f);return v;};
 const core=read("3f95_r262_unequal_cooriented_marked_strip.cjs","f1e54bce173d9ff8dab56cef066aa64be8e0d9075c2f459bc2bf40549eaac710"),
 ang=read("3f95_r262_spatial_implicit_moments.cjs","aeaf3b1f74cb256c03cc49fcdd52371ac4d9e1963df21da87db381ca3723f1be"),
 rd=read("3f95_r262_spatial_radial_controls.cjs","fccd65724e033fe42f51d72b9b59c838880df3513bfd8ff3c59f7d985282d7bb"),
 rat=read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),
 op=read("3f95_r262_unequal_elliptic_patch.cjs","45430183637388f223cf242da19f3171e2b9fd16da847456aec3fda045fe3986");
 const gen=Function("module","require",ang+"\nreturn {referenceSource};")({},undefined),data=Function("module","require","__dirname",angularData(core,gen)+"\nreturn run;")({},require,__dirname)(24),
   q=Function("module","require",rat+"\nreturn q;")({},undefined),I=Function("module","require",op+"\nreturn {D,pt,add,sub,mul,div,square};")({},undefined),
   rows=Function("module",rd+"\nreturn taperProof;")({})(q).filter(([j,i])=>quick?j===4&&i===4:j===3||j===4);
 const y=quick?[.01438,.014381]:[.01435,.014378],bounds=[[Infinity,-Infinity,Infinity,-Infinity],[Infinity,-Infinity,Infinity,-Infinity]];
 for(const r of rows){for(const [k,c] of [1,-1].entries()){const v=certifyCell(I,data,r,y[0],y[1],c),b=bounds[k];
 b[0]=Math.min(b[0],v.K[0]);b[1]=Math.max(b[1],v.K[1]);b[2]=Math.min(b[2],v.ky[0]);b[3]=Math.max(b[3],v.ky[1]);}}
 if(!(bounds[0][0]>0&&bounds[1][0]>0&&bounds[0][3]<0&&bounds[1][2]>0))throw Error("unresolved signed end comparison "+JSON.stringify(bounds));
 return {trueControls:data.controlsSHA,radial:rows.map(r=>r.slice(0,2)),y,initial:bounds[0],terminal:bounds[1]};
}
if(typeof module!=="undefined")module.exports={certifyCell,angularData,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(process.argv[2]==="quick")));
