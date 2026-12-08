import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {actualPolarTracePrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {pathToFileURL} from 'node:url';

// The floating polynomial is only a trial. The two subsequent functions
// check its exact dyadic coefficients on the entire radial half-line.
function approximateRadial(A,which,ucut,J=6,K=24,it=14){
 const blank=()=>Array.from({length:2*J+1},()=>new Float64Array(K+1)), zer=()=>new Float64Array(K+1);
 function inv(p){let q=zer();q[0]=1/p[0];for(let k=1;k<=K;k++){let h=0;for(let l=1;l<=k;l++)h+=p[l]*q[k-l];q[k]=-h/p[0];}return q}
 function cm(p,q){let y=zer();for(let i=0;i<=K;i++)if(p[i])for(let k=0;k<=K-i;k++)y[i+k]+=p[i]*q[k];return y}
 function prod(a,b){let c=blank();for(let i=-J;i<=J;i++)for(let j=Math.max(-J,-J-i);j<=Math.min(J,J-i);j++){let d=cm(a[i+J],b[j+J]);for(let k=0;k<=K;k++)c[i+j+J][k]+=d[k];}return c}
 const den=zer(),num=zer(),ed=zer(),en=zer();den[0]=1;num[0]=1;
 if(!which){const r=(1-ucut)/(1+ucut);den[2]=r;num[2]=-r;ed[0]=1;}
 else {const a=(.5825+.75)*Math.exp(10.4)/2,b=(.5825-.75)*Math.exp(-10.4)/2;den[2]=.4175/a;den[4]=b/a;num[4]=-b/a;ed[0]=1;ed[2]=den[2]-.3975/(a*.835);ed[4]=den[4];en[2]=-.3975/(a*.835);}
 const u=cm(num,inv(den)),e=cm(en,inv(ed)),tt=e.slice();tt[0]+=2;const la=cm(u,tt);la[0]-=2;
 let U=blank(),G=blank(),rh=blank();for(let j=1;j<=J;j++)U[j+J][3*j-2]=A[j-1]??0;
 for(let pass=0;pass<it;pass++){const ar=U.map((p,i)=>p.map((x,k)=>(x+U[2*J-i][k])/2)),rr=prod(U,U.slice().reverse());
 for(let j=-J;j<=J;j++){const a=cm(ar[j+J],e);for(let k=0;k<=K;k++)rr[j+J][k]-=a[k];}
 G=rr;for(let i=0;i<5;i++){const q=prod(G,ar);G=q.map((p,j)=>p.map((v,k)=>rr[j][k]-v));}
 const Uc=blank();for(let j=-J;j<=J;j++){const n=3*j,d=n-2,ug=cm(u,G[j+J]),lc=cm(la,U[j+J]);for(let k=0;k<=K;k++){let f=ug[k]-n*G[j+J][k]-lc[k];rh[j+J][k]=f;if(k!==d)Uc[j+J][k]=f/(k-d);}}
 for(let j=1;j<=J;j++){let s=A[j-1]??0;for(let k=0;k<=K;k++)s-=Uc[J+j][k]+Uc[J-j][k];Uc[J+j][3*j-2]=s;}
 U=Uc;
 }
 const cut=U.map(r=>r.reduce((a,b)=>a+b,0)),B=Array.from({length:J},(_,j)=>cut[J+j+1]-cut[J-j-1]);return {U:U.map(v=>Array.from(v)),G:G.map(v=>Array.from(v)),a0:cut[J],B,BminusA:B.map((x,i)=>x-(A[i]??0)),ignoredResonant:Math.max(...Array.from({length:J},(_,i)=>Math.abs(rh[J+i+1][3*(i+1)-2])))};
}
function verifyRadialTrial(P,C,side,metric,weight){
 const {I,zero,one,two,add,sub,mul,div,absTop,neg,hex,floatHex,upper}=P;
 const {U,G,J}=C,r=weight===101?I('1.01'):I('1.04'),wt=[one],bi=n=>hex(floatHex(n)),abs=x=>[absTop(x),absTop(x)];
 for(let j=1;j<=4*J+4;j++)wt.push(mul(wt[j-1],r));
 function plus(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]??zero,b[i]??zero))}
 function scale(a,k){return a.map(x=>mul(x,k))}
 function conv(a,b){const f=Array.from({length:a.length+b.length-1},()=>zero);for(let i=0;i<a.length;i++)if(absTop(a[i]))for(let j=0;j<b.length;j++)if(absTop(b[j]))f[i+j]=add(f[i+j],mul(a[i],b[j]));return f}
 const qsum=a=>a.reduce(add,zero),norm=v=>qsum(v.map(abs));
 function spec(x,y){const a=[...x.keys()],b=[...y.keys()],s=new Map();for(const i of a)for(const j of b){const z=conv(x.get(i),y.get(j));s.set(i+j,plus(s.get(i+j)??[],z));}return s}
 const Uj=new Map(),Gj=new Map(),ar=new Map(),rev=new Map(),cut=new Map();
 for(let j=-J;j<=J;j++){Uj.set(j,U[J+j].map(bi));Gj.set(j,G[J+j].map(bi));rev.set(j,U[J-j].map(bi));ar.set(j,scale(plus(Uj.get(j),rev.get(j)),I('.5')));cut.set(j,qsum(Uj.get(j)));if(absTop(Uj.get(j)[0])||absTop(Gj.get(j)[0]))throw Error('radial polar decay');}
 const o=I(1),den=[o,zero,metric.a,zero,metric.b],num=[o,zero,zero,zero,neg(metric.b)],fe=[o,zero,add(metric.a,metric.e),zero,metric.b],se=[zero,zero,metric.e];
 // South numerator includes its -a*x^2 term.
 if(!side)num[2]=neg(metric.a);
 const epsD=add(abs(metric.a),abs(metric.b)),epsF=add(abs(add(metric.a,metric.e)),abs(metric.b)),loD=sub(one,epsD),loF=sub(one,epsF),den2=conv(den,fe),la=conv(num,plus(scale(fe,two),se)),nume=conv(num,fe);
 const gu=spec(ar,Gj),squ=spec(Uj,rev);let rg=zero,dr=zero,tn=zero,Xt=zero;
 for(let j=-2*J;j<=2*J;j++){
 let z=plus(plus(gu.get(j)??[],Gj.get(j)??[]),scale(squ.get(j)??[],I(-1)));z=plus(conv(fe,z),conv(se,ar.get(j)??[zero]));rg=add(rg,mul(wt[Math.abs(j)],norm(z)));
 if(Math.abs(j)>J)continue;
 const n=I(3*j),u=Uj.get(j),g=Gj.get(j),z1=conv(den2,u.map((c,k)=>mul(I(k-3*j),c)));
 const raw=plus(plus(z1,conv(la,u)),conv(plus(scale(den2,n),scale(nume,I(-1))),g));
 const qr=mul(wt[Math.abs(j)],norm(raw));
 dr=add(dr,mul(qr,j===0?div(one,I('2.4994')):j>0?div(two,sub(n,I('2.5'))):div(I(4),sub(I('2.4994'),n))));
 tn=add(tn,mul(wt[Math.abs(j)],mul(j===0?one:two,norm(u))));Xt=add(Xt,mul(wt[Math.abs(j)],norm(ar.get(j))));
 }
 if(tn[1]>=I('.007')[0])throw Error('R478 trial outside ball');
 rg=div(rg,mul(loF,sub(one,Xt)));dr=div(dr,mul(loD,loF));
 const defect=div(add(mul(I('6.42'),rg),dr),I('.909'));
 return {cut,defect,diagnostic:{trialNorm:upper(tn[1]),Gdefect:upper(rg[1]),linearDefect:upper(dr[1]),curvatureOutputError:upper(defect[1])}};
}
function verifyScalarTrial(P,cap,cutRow,C,cur,met,side,weight) {
 const {I,ONE,one,zero,two,mul,div,sub,add,neg,sq,hex,floatHex,absTop,upper,cd}=P;
 const {sc,S,N,power,trace}=cap,r=weight===101?I('1.01'):I('1.04'),d=hex(floatHex(C.d)),{w,u,rho}=met,abs=t=>[absTop(t),absTop(t)],times=mul(w,mul(rho,d)),wd=mul(w,d),absRel=abs(times),sg=side?-1n:1n;
 const sum=v=>v.reduce(add,zero),jmax=p=>(p.length-1)/2;
 const get=(p,j)=>p[j+jmax(p)]??zero,each=(J,fn)=>Array.from({length:2*J+1},(_,k)=>fn(k-J));
 const plus=(a,b)=>each(Math.max(jmax(a),jmax(b)),j=>add(get(a,j),get(b,j))),scale=(a,x)=>a.map(z=>mul(z,x)),om=a=>{a=a.slice();a[jmax(a)]=zero;return a;};
 function timesPoly(a,b){const na=jmax(a),nb=jmax(b),c=each(na+nb,()=>zero);for(let i=-na;i<=na;i++){const v=get(a,i);if(!absTop(v))continue;for(let l=-nb;l<=nb;l++){const u=get(b,l);if(absTop(u))c[i+l+na+nb]=add(c[i+l+na+nb],mul(v,u));}}return c;}
 const wt=[one];for(let j=1;j<=N+1;j++)wt.push(mul(r,wt.at(-1)));
 const wrnorm=a=>sum(a.map((c,k)=>mul(wt[Math.abs(k-jmax(a))],abs(c))));
 const J=C.J,A=each(J,j=>j?div(add(cur.cut.get(j),cur.cut.get(-j)),two):zero),b=each(J,j=>div(sub(cur.cut.get(j),cur.cut.get(-j)),two)),a0=cur.cut.get(0),q=plus(A,[add(one,a0)]),a=plus(A,[a0]),Int=f=>f.map((v,k)=>k===jmax(f)?zero:div(neg(v),I(3*(k-jmax(f)))));
 function geom(D) {
  const AD=timesPoly(A,D),bD=timesPoly(b,plus(D,[one])),L=plus(plus(A,D),plus(om(timesPoly(a,D)),scale(Int(bD),neg(u))));
  const phi=L.map((v,k)=>k===jmax(L)?zero:div(v,sub(sq(u),I(9*(k-jmax(L))**2)))),phip=phi.map((v,k)=>mul(v,I(-3*(k-jmax(phi)))));
  const h0=div(add(div(w,d),mul(rho,add(add(one,a0),get(AD,0)))),u),h=plus([h0],plus(scale(phi,mul(u,rho)),scale(Int(bD),rho)));
  const dm=scale(Int(plus(scale(timesPoly(b,h),rho),scale(timesPoly(q,phip),sq(rho)))),I(-1));return {D,L,phi,phip,h,dm};
 }
 let g=geom([zero]);for(let i=0;i<4;i++)g=geom(g.dm);
 const dt=cur.defect,eD=div(add(wrnorm(plus(g.D,scale(g.dm,I(-1)))),mul(I('.001'),dt)),sub(one,I('.000050410'))),
 eL=add(mul(I('.335'),dt),mul(I('1.006'),eD)),eh=add(mul(I('.029'),dt),mul(I('.003'),eD)),ep=mul(I('.375'),eL);
 if(wrnorm(g.D)[1]>=I('.0000012')[0]||wrnorm(A)[1]>=I('.003')[0]||wrnorm(b)[1]>=I('.0031')[0]||wrnorm(g.h)[1]>=I('.040044')[0]||wrnorm(g.phip)[1]>=I('.00152')[0])throw Error('R484 scalar verification tube');
 const diffSquare=(v,e)=>mul(e,add(mul(two,v),e)),D2=get(timesPoly(g.D,g.D),0),h2=get(timesPoly(g.h,g.h),0),p2=neg(get(timesPoly(g.phip,g.phip),0));
 const vm=div(mul(sq(d),add(one,add(D2,add(h2,mul(sq(rho),p2))))),two);
 const evm=div(mul(sq(d),add(diffSquare(wrnorm(g.D),eD),add(diffSquare(wrnorm(g.h),eh),mul(sq(rho),diffSquare(wrnorm(g.phip),ep))))),two);
 const v=trace(cutRow.slice(0,97)),p=trace(cutRow.slice(97,194));const V=v.v.map(x=>[sc(x-v.round)[0],sc(x+v.round)[1]]),B=p.v.map(x=>[sc(sg*x-p.round)[0],sc(sg*x+p.round)[1]]);
 const tail=(t,k)=>sc(cd(t.tailM*power(BigInt(weight),140n,N+1)*BigInt(3*(N+1))**BigInt(k)*100n,(weight===101?26n:25n)*S));
 const qmu=add(abs(sub(V[0],vm)),evm),b0=sub(B[0],mul(wd,get(g.h,0))),osc=[];
 let qv=add(tail(v,2),mul(absRel,eL)),traceNorm=tail(v,2),y0=add(tail(p,0),tail(v,1));
 for(let j=1;j<=N;j++){const n=I(3*j),n2=mul(n,sub(n,u)),fact=div(n,add(n,u));
  const target=mul(V[j],n2),induced=mul(mul(two,times),mul(fact,get(g.L,j)));qv=add(qv,mul(wt[j],abs(add(target,induced))));traceNorm=add(traceNorm,mul(wt[j],abs(target)));
  const vstar=mul(mul(two,times),get(g.phi,j)),pst=mul(mul(two,wd),get(g.h,j)),gap=sub(sub(B[j],mul(n,V[j])),sub(pst,mul(n,vstar)));osc.push(gap);y0=add(y0,mul(wt[j],abs(gap)));
 }
 if(div(add(traceNorm,qv),mul(mul(w,rho),I('2.09')))[1]>=I('.00296745')[0]||sub(V[0],qmu)[0]<=I('2.19')[1]||add(V[0],qmu)[1]>=I('2.23')[0])throw Error('interpolating mean/Dirichlet tube');
 if(C.d >= -2.09 || C.d <= -2.12)throw Error("center outside R484 tube");
 const bosc=add(mul(abs(wd),eh),add(mul(absRel,ep),add(mul(div(I('.0431'),I(3)),qv),mul(mul(div(I('.00027'),I(3)),div(mul(w,rho),I('2.09'))),qmu))));
 const bmean=add(mul(abs(wd),eh),add(mul(div(I('.0141'),u),qv),mul(div(I('1.001'),u),mul(div(mul(w,rho),I('2.09')),qmu))));
 const invw=div(one,sq(w));let vo=tail(v,0),va=tail(v,1),vaa=tail(v,2),po=tail(p,0);for(let j=1;j<=N;j++){const n=I(3*j),z=mul(wt[j],abs(V[j]));vo=add(vo,z);va=add(va,mul(n,z));vaa=add(vaa,mul(sq(n),z));po=add(po,mul(wt[j],abs(B[j])));}
 const W0=sub(mul(two,V[0]),mul(invw,sq(B[0]))),cw=sub(mul(invw,mul(u,B[0])),one),dw=add(mul(two,vo),mul(invw,add(mul(po,add(mul(two,abs(B[0])),po)),sq(va)))),dc=mul(invw,add(vaa,mul(u,po)));
 function srt(n){let y=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let z=(y+n/y)>>1n;if(z>=y)return y;y=z}}
 const rt=a=>[srt(a[0]*ONE),srt(a[1]*ONE)+1n];const base=sub(W0,dw);if(base[0]<=I(4)[0])throw Error('analytic trial W');const A0=div(cw,mul(W0,rt(W0))),jm=div(one,mul(base,rt(base))),ad=mul(jm,add(dc,mul(div(mul(I('1.5'),abs(cw)),base),dw)));
 const fAll=add(mul(abs(A0),add(bmean,bosc)),mul(ad,add(add(abs(b0),y0),add(bmean,bosc))));
 const rawH=add(add(abs(b0),y0),add(bmean,bosc)),rawPrimitiveRemainder=div(mul(I('.112'),sq(rawH)),mul(two,sq(w)));
 const total=add(mul(abs(A0),add(abs(b0),y0)),fAll),mean=mul(A0,b0),me=add(mul(abs(A0),bmean),mul(ad,add(add(abs(b0),y0),add(bmean,bosc))));
 const oerr=sub(fAll,mul(abs(A0),bmean)); // shared put in an upper endpoint below (rounding only).
 const eo=[-oerr[1],oerr[1]],em=[-me[1],me[1]],intervals=[add(mean,em)];
 for(let j=1;j<=24;j++)intervals.push(div(add(mul(A0,osc[j-1]),div(eo,wt[j])),two));
 const wide={};if(weight===104){
  const ci=sub(neg(cw),dc);if(ci[0]<=0n)throw Error('cut angular Hessian crosses zero');
  let bp=tail(p,1);for(let j=1;j<=N;j++)bp=add(bp,mul(I(3*j),mul(wt[j],abs(B[j]))));
  wide.angularPivotLower=Number(ci[0])/2**128*(1-1e-9);
  wide.oldMixedUpper=upper(div(add(bp,mul(abs(u),va)),sq(w))[1]);
  wide.oldSlopeUpper=upper(add(abs(B[0]),po)[1]);wide.oldThetaUpper=upper(va[1]);
  wide.oldTraceInput=upper(div(traceNorm,mul(mul(w,rho),I('2.09')))[1]);
 }
 return {...wide,rawWeakWiener:upper(total[1]),normalMismatch:upper(rawH[1]),primitiveRemainder:upper(rawPrimitiveRemainder[1]),rawNormalMeanWidth:upper(bmean[1]),ellipticOnlyOsc:upper(bosc[1]),physicalMeanMisfit:upper(qmu[1]),physicalAngularMisfit:upper(qv[1]),completeScalarCenterError:upper(eD[1]),trialMean:[String(mean[0]),String(mean[1])],momentMeanError:upper(me[1]),momentOscShared:upper(oerr[1]),intervals:intervals.map(a=>a.map(String)),curvature:cur.diagnostic};
}
function fixedCutMetrics(P){
 const {I,zero,one,two,div,mul,ep,sub,sq,add,ONE}=P;
 function isqrt(n){let k=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let h=(k+n/k)>>1n;if(h>=k)return k;k=h;}}
 const rt=a=>[isqrt(a[0]*ONE),isqrt(a[1]*ONE)+1n],ex=a=>[ep(a[0])[0],ep(a[1])[1]];
 const w=ex(I(-4)),rs=mul(I('.998'),w),us=rt(sub(one,sq(rs))),cl=ex(I('10.4')),A=div(mul(I('1.3325'),cl),two),B=div(I('-.1675'),mul(two,cl)),X=div(one,add(A,add(I('.4175'),B))),rn=rt(mul(X,sub(I('.835'),mul(I('.3975'),X))));
 return [{w,u:us,rho:rs,a:div(sub(one,us),add(one,us)),b:zero,e:zero},
 {w:["3312066147000273019922233541979523467","3312066147000278903333586311955077264"].map(BigInt),u:rt(sub(one,sq(rn))),rho:rn,a:div(I('.4175'),A),b:div(B,A),e:div(I('-.3975'),mul(I('.835'),A))}];
}
const selectedData=[{"d":-2.1031754919783023,"ac":[0.0011693004590207202,5.751725355736238e-10,4.3626825363179457e-16,-9.926672533264611e-17,1.0896775737019035e-16,-9.353014432353125e-17,1.0346589548095664e-16]},{"d":-2.103269320623463,"ac":[0.000138107718735215,4.856229083198787e-14,6.179827442698578e-17,-9.989082336123589e-18,3.9618792203092895e-17,-3.194900776526842e-17,3.41896465360158e-17]}];
export function selectedCurvatureHeads(){
 const P=pairedFieldPrimitives(),m=fixedCutMetrics(P);
 return selectedData.map(({ac},i)=>{const C=approximateRadial(ac,i,Number(m[i].u[0])/2**128,7,28,12);let er=P.zero;
  for(let j=2;j<=7;j++){const a=[...C.U[7+j],...C.U[7-j]].map(P.as).reduce(P.add,P.zero);let w=P.one;for(let l=0;l<j;l++)w=P.mul(w,P.I('1.01'));er=P.add(er,P.mul(w,P.abs(a)));}
  return {tail:er,w:m[i].w,rho:m[i].rho};
 });
}
export function physicalPolarMoments(state,weight=101){
 if(weight!==101&&weight!==104)throw Error("unpriced polar weight");
 if(state.degree!==96||state.warp!==.43)throw Error('wrong original state');
 const P=pairedFieldPrimitives(),cap=actualPolarTracePrimitives(),m=fixedCutMetrics(P);
 const ac=selectedData;
 return ac.map(({d,ac},side)=>{
  const J=7,K=28,u=Number(m[side].u[0])/2**128,C=approximateRadial(ac,side,u,J,K,12);Object.assign(C,{J,K,d});
  const curve=verifyRadialTrial(P,C,side,m[side],weight);
  return verifyScalarTrial(P,cap,state.Z[side?state.Z.length-1:0],C,curve,m[side],side,weight);
 });
}

if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const input=readVerifiedPhysicalCache(process.argv[2],'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
 console.log(JSON.stringify({state:input.stateSha256,clock:input.timesSha256,rows:physicalPolarMoments(input.current)}));
}
