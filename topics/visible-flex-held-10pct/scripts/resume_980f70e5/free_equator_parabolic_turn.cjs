'use strict';
// Every interval operation inflates each computed endpoint. Physical Fourier words are dyadic.
const pad=x=>8*Number.EPSILON*(Math.abs(x)+1), I=x=>[x,x],inflate=(l,h)=>[l-pad(l),h+pad(h)];
const plus=(a,b)=>inflate(a[0]+b[0],a[1]+b[1]),minus=(a,b)=>inflate(a[0]-b[1],a[1]-b[0]);
function times(a,b){const t=a[0]*b[0],u=a[0]*b[1],v=a[1]*b[0],w=a[1]*b[1];return inflate(Math.min(t,u,v,w),Math.max(t,u,v,w))}
function over(a,b){if(b[0]<=0&&b[1]>=0)throw Error('Interval divisor includes zero');return times(a,inflate(1/b[1],1/b[0]))}
const abs=a=>Math.max(Math.abs(a[0]),Math.abs(a[1])),scale=(a,b)=>times(a,I(b)),box=(x,e)=>inflate(x-e,x+e);
const hull=v=>[Math.min(...v.map(x=>x[0])),Math.max(...v.map(x=>x[1]))],sq=a=>{const b=times(a,a);return[Math.max(0,b[0]),b[1]]};
function root(a){if(a[0]===0&&a[1]===0)return [0,0];if(a[1]<0)throw Error('Negative square root');let out=inflate(Math.sqrt(Math.max(0,a[0])),Math.sqrt(a[1]));out[0]=Math.max(0,out[0]-1e-12);out[1]+=1e-12; if(out[0]!==0 && out[0]*out[0]*(1+4*Number.EPSILON)>a[0])out[0]=0;if(out[1]*out[1]*(1-4*Number.EPSILON)<a[1])throw Error("Square root upper check");return out}
function trig(x,cos){ // only abs(x)<=1.6, with the alternating remainder bounded in absolute value
 if(abs(x)>1.6)throw Error('Angle too large');let t=cos?I(1):x,s=t;const z=scale(sq(x),-1);
 for(let k=1;k<=14;k++){const p=2*k+(cos?0:1);t=over(times(t,z),I(p*(p-1)));s=plus(s,t)}
 return plus(s,box(0,1e-17))}
function curveData(meta){const p=I(meta.frozen_peak),k=I(meta.turn_caps[0]),b=I(.1),l1=over(times(b,p),times(k,minus(I(1),b))),l2=over(p,k),acc=over(k,l1),th1=scale(times(k,l1),.5);
 function firstRadius(s,t){let term=t,out=I(1);for(let j=0;j<5;j++){out=plus(out,over(times(s,term),I(4*j+3)));term=over(times(term,scale(sq(t),-1)),I((2*j+2)*(2*j+3)))}return plus(out,box(0,1e-18))}
 const r1=firstRadius(l1,th1),cs1=trig(th1,true);
 function physical(s,part){const angle=part?plus(th1,times(k,minus(s,l1))):scale(times(acc,sq(s)),.5),rp=trig(angle,false),cs=trig(angle,true),r=part?plus(r1,over(minus(cs1,cs),k)):firstRadius(s,angle),rr=times(cs,part?k:times(acc,s)),q=times(r,rr);
 return {r,rp,q,a:root([Math.max(0,q[0]),q[1]])}}
 return {l1,l2,physical,acc}}
function angleTable(intervals,degree){const out=[];for(let j=0;j<=intervals;j++){const t=over(I(j),I(intervals)),t2=sq(t),den=plus(I(1),t2),cx=over(minus(I(1),t2),den),sx=over(scale(t,2),den);
 const c2=minus(sq(cx),sq(sx)),s2=scale(times(sx,cx),2),C=[I(1)],S=[I(0)];
 for(let m=1;m<=degree;m++){C.push(minus(times(C[m-1],c2),times(S[m-1],s2)));S.push(plus(times(S[m-1],c2),times(C[m-1],s2)))}
 out.push([C,S])}return out}

const {equatorProduct,bound}=require('./free_equator_first_turn.cjs');
function certificate(eq,tr,meta,na=4096,nr=512) {
 if(!tr.M_even||tr.M_even.length!==tr.order||tr.M_even.some(w=>!/^[-+]?0x0(?:\.0*)?p[+-]?\d+$/.test(w)))throw Error('Initial M must vanish identically');
 const {J,n,denN,c}=equatorProduct(eq,tr),D=1n<<160n;
 const rat=(v,d)=>inflate(Number(v)/Number(d)-2e-15,Number(v)/Number(d)+2e-15);
 const jc=J.map(v=>rat(v,D)),nc=n.map(v=>rat(v,denN));
 const cc=c.map(v=>rat(v,D)),curve=curveData(meta),p=I(meta.frozen_peak),k=I(meta.turn_caps[0]);
 const l1=curve.l1,l2=curve.l2,l3=plus(l1,l2),dt1=over(l1,I(nr)),dt2=over(minus(l2,l1),I(nr)),dt3=dt1;
 const integral=(A,h,y)=>plus(A,times(h,y)),one=I(1),zero=I(0);
 function fourierDer(coeff,order) {
   return coeff.slice(1).reduce((v,c,i)=>plus(v,scale(I(abs(c)),(2*i+2)**order)),zero);
 }
 const dJ=fourierDer(jc,1),dN=fourierDer(nc,1),ddN=fourierDer(nc,2);
 let rhoLo=Infinity,rhoHi=0,H0=0,Jlo=Infinity,Nlo=Infinity;
 for(const [C,S] of angleTable(na,Math.max(jc.length,nc.length)-1)){
   let j=jc[0],v=nc[0],vx=zero;
   for(let i=1;i<jc.length;i++)j=plus(j,times(jc[i],C[i]));
   for(let i=1;i<nc.length;i++){v=plus(v,times(nc[i],C[i]));vx=minus(vx,scale(times(nc[i],S[i]),2*i))}
   j=plus(j,box(0,over(dJ,I(na))[1]));v=plus(v,box(0,over(dN,I(na))[1]));
   vx=plus(vx,box(0,over(ddN,I(na))[1]));if(v[1]>=0||j[0]<=0)throw Error('Initial chart or N loses sign');
   const rho=over(I(-1),v),gradient=over(scale(vx,2),times(j,times(v,sq(v))));
   rhoLo=Math.min(rhoLo,rho[0]);rhoHi=Math.max(rhoHi,rho[1]);H0=Math.max(H0,abs(gradient));Jlo=Math.min(Jlo,j[0]);Nlo=Math.min(Nlo,-v[1]);
 }
 function normalized(P){return {z:over(I(rhoLo),P.r),Z:over(one,times(P.r,root(minus(over(one,sq(I(rhoHi))),sq(P.rp)))))}}
 let I_L=zero,I_T=zero,I_n=zero,I_neg=zero;
 for(const part of [0,1]){
   const start=part?l1:zero,step=part?dt2:dt1;
   for(let j=0;j<nr;j++){
     const P=curve.physical(plus(start,times(step,[j,j+1])),part),{z,Z}=normalized(P),L=times(P.q,Z);
     const M=over(times(P.a,minus(Z,z)),times(plus(Z,z),P.r));
     I_L=integral(I_L,step,L);I_T=integral(I_T,step,M);I_n=integral(I_n,step,root(plus(sq(L),sq(M))));
   }
 }
 const firstTwo={I_L:I_L[1],I_T:I_T[1],I_n:I_n[1]};
 const E=curve.physical(l2,1),{z,Z}=normalized(E);
 let amplitude=times(E.a,Z)[1],der=over(times(E.a,I(H0)),times(scale(z,2),times(sq(E.r),sq(minus(one,times(sq(I(rhoHi)),sq(E.rp)))))))[1];
 let wMin=scale(z,2)[0],wMax=scale(Z,2)[1],center=scale(times(E.a,minus(Z,z)),.5)[1];
 const initial={amplitude,der,wMin,wMax,center};
 const t2=minus(p,scale(times(k,l1),.5)),l1inv=over(one,l1),dNumerator=minus(l1inv,I(3))[0];
 if(!(dNumerator>0))throw Error('Third dissipative interaction lost');
 let r=E.r,curvature=0,globalNMin=2/wMax,globalNMax=2/wMin,thirdL=0;
 for(let j=0;j<nr;j++){
   const h=times(dt3,[j,j+1]),angle=plus(t2,minus(times(k,h),scale(times(curve.acc,sq(h)),.5))),rp=trig(angle,false);
   const rr=[Math.max(0,minus(k,times(curve.acc,h))[0]),Math.max(0,minus(k,times(curve.acc,h))[1])],kcos=times(rr,trig(angle,true));
   const nextR=plus(r,times(dt3,rp)),R=hull([r,nextR]);r=nextR;
   const Q=times(R,kcos),A=root(Q),rs=times(R,rp),lam=over(rp,R),dt=dt3[1];
   const positive=v=>[0,Math.max(0,v[1])];
   // Constant-coefficient cubic comparison on each small slab; dropping negative damping is safe.
   const sa=over(I(amplitude),root(minus(one,times(scale(dt3,2),times(rs,sq(I(amplitude)))))));
   const maxA=sa[1],A2=sq(I(maxA)),C=positive(minus(scale(times(rs,A2),3),scale(lam,2)));
   // z'=H^2+CH has the upper solution H exp(Ch)/(1-H integral exp(Cs)ds).
   const dh=over(I(der),minus(one,times(dt3,plus(C,I(der)))));
   if(!(dh[0]>0&&maxA<12&&dh[1]<60))throw Error('Gradient comparison requires subdivision or a sharper initial bound');
   const growth=plus(plus(lam,times(rs,A2)),I(dh[1])),dec=minus(one,times(dt3,growth));
   if(dec[0]<=0)throw Error('Conormal comparison lost');
   const wm=times(I(wMin),dec)[0],wM=over(I(wMax),dec)[1];
   const Cz=positive(minus(scale(times(times(rs,Q),sq(I(wM))),.25),scale(lam,2))),Bz=scale(times(times(A,I(wM)),I(dh[1])),.5);
   const zz=Math.min(maxA,over(plus(I(center),times(dt3,Bz)),minus(one,times(dt3,Cz)))[1]);
   const Lminus=over(scale(sq(I(zz)),2),I(wm)),Lplus=scale(times(Q,I(wM)),.5);
   const L=I(Math.max(Lminus[1],Lplus[1])),M=over(scale(I(zz),2),times(R,I(wm))),N=over(I(2),I(wm));
   I_L=integral(I_L,dt3,L);I_T=integral(I_T,dt3,M);I_n=integral(I_n,dt3,root(plus(sq(L),sq(M))));I_neg=integral(I_neg,dt3,Lminus);
   const op=plus(I(Math.max(L[1],over(N,sq(R))[1])),M);
   curvature=Math.max(curvature,op[1]);thirdL=Math.max(thirdL,L[1]);globalNMin=Math.min(globalNMin,over(I(2),I(wM))[0]);globalNMax=Math.max(globalNMax,N[1]);
   [amplitude,der,wMin,wMax,center]=[maxA,dh[1],wm,wM,zz];
 }
 const first=bound(eq,tr,meta),eta=over(I(Number(first.upper.eta)),I(Number(first.rounded_integer_denominator)));
 const sumV=fun=>cc.reduce((a,x,i)=>plus(a,scale(I(abs(x)),fun(i))),zero);
 const shift=times(eta,plus(I(11/7+1e-15),plus(one,sumV(i=>2*i+3))));
 const hmin=minus(minus(one,sumV(()=>1)),shift),hp=plus(sumV(i=>2*i+2),shift);
 if(!(I_n[1]<1.55&&I_L[1]<1.55&&I_T[1]<1.55))throw Error('Normal rotation lost');
 const cosN=trig(I(I_n[1]),true),sinN=trig(I(I_n[1]),false),cosT=trig(I(I_T[1]),true);
 const sector=minus(sq(cosN),sq(I(I_T[1]))),loss=times(l1,I(I_neg[1])),hred=minus(hmin,loss);
 const jn=minus(minus(times(hmin,cosN),times(hp,I(I_T[1]))),loss);
 const polar=minus(times(hred,cosT),times(plus(hp,times(l3,times(I(I_L[1]),I(I_T[1])))),I(I_T[1])));
 const support=minus(jn,times(l3,sinN));
 if(Math.min(sector[0],jn[0],polar[0],support[0])<=0)throw Error('Embedding comparison lost '+[sector[0],jn[0],polar[0],support[0],I_L[1],I_T[1],I_n[1],der]);
 return {na,nr,ell3:l3,rhoLo,rhoHi,H0,Jlo,Nlo,firstTwo,initial,thirdEnd:{amplitude,der,wMin,wMax,center},N_magnitude:[globalNMin,globalNMax],thirdCurvatureUpper:curvature,thirdL,I_L:I_L[1],I_T:I_T[1],I_n:I_n[1],I_neg:I_neg[1],horizontalSector:sector[0],heightAngleJacobian:jn[0],polarNumerator:polar[0],support:support[0]};
}
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto'),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
 const b=process.argv.slice(2,5).map(p=>fs.readFileSync(p)),[eq,tr,meta]=b.map(x=>JSON.parse(x));if(sha(b[0])!==tr.support_sha256||tr.order!==24||tr.canonical!=='988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278')throw Error('Incorrect actual free equator');
 console.log(JSON.stringify({source:sha(fs.readFileSync(__filename)),inputs:b.map(sha),...certificate(eq,tr,meta)},null,2));
}
module.exports={certificate};
