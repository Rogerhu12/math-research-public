'use strict';
/** True north-oriented polar height data on the circumferential-r=.12 circle of the
 * it2 receiving disk. Polar height increases in +z; the central point and frame are fixed.
 * Columns of heightS are z,z_s,z_q,z_ss,z_sq,z_qq. heightR uses chart (r,q).
 */
const {FFT}=require('../reverse_6b811939/r389_receiver_core');
const {rayWorld,makeSpin}=require('../reverse_6b811939/r389_inner_m_disk');
const {capMetric,fit,liftSpin}=require('./south_two_peak');
const {solvePole,poleD}=require('./south_pole_port');
function cut(cap,metric,R=.12,Q=256,steps=150) {
 if(!Number.isSafeInteger(Q)||Q<8||(Q&(Q-1)))throw Error('Q must be a power of two');
 let l=0,h=.25;if(h*cap.metric(h)<R)throw Error('inner circumferential root not bracketed');
 for(let i=0;i<60;i++){let x=(l+h)/2;if(x*cap.metric(x)<R)l=x;else h=x;}
 let X=(l+h)/2,[L,p,,K]=metric(X*X);if(p<=0)throw Error('cut beyond equator');
 const small={metric:t=>X*cap.metric(t*X),coeff:t=>cap.coeff(t*X),KAt:t=>cap.KAt(t*X)};
 const f=rayWorld(small,Q,steps),ft=new FFT(Q),C=cap.coeff(X);
 const dq=[0,1,2].map(k=>ft.op(Float64Array.from(f.rim,a=>a[k]),1)),du=[3,4,5].map(k=>ft.op(Float64Array.from(f.rim,a=>a[k]),1)),dqq=dq.map(t=>ft.op(t,1));
 let rows=[],maxResidual=0,maxEdgeIIResidual=0,minNz=1;
 for(let j=0;j<Q;j++){let q=j*2*Math.PI/Q,F=f.rim[j],ell=0,m=0,n=0;
   for(let k=0;k<C.length;k++){ell+=C[k][0]*Math.cos(2*k*q);m+=C[k][1]*Math.sin(2*k*q);n+=C[k][2]*Math.cos(2*k*q);}
   let Fs=F.slice(3,6),Fq=dq.map(v=>v[j]),Fss=F.slice(9,12).map(v=>v*ell),Fsq=du.map(v=>v[j]),Fqq=dqq.map(v=>v[j]);
   let heightS=[F[2],Fs[2],Fq[2],Fss[2],Fsq[2],Fqq[2]],zr=Fs[2]/p,zrr=(Fss[2]+K*R*zr)/(p*p),zrq=Fsq[2]/p,heightR=[F[2],zr,Fq[2],zrr,zrq,Fqq[2]];
   let E=1/(p*p),Er=2*K*R/(p**4),nz2=1-zr*zr/E-Fq[2]**2/R**2,hrr=zrr-Er*zr/(2*E),hrq=zrq-Fq[2]/R,hqq=Fqq[2]+R*zr/E,Nz=Math.sqrt(nz2);
   minNz=Math.min(minNz,Nz);maxResidual=Math.max(maxResidual,Math.abs((hrr*hqq-hrq*hrq)/(E*R*R)-K*nz2));
   maxEdgeIIResidual=Math.max(maxEdgeIIResidual,Math.abs(hrr/(E*Nz)-ell),Math.abs(hrq/(R*Math.sqrt(E)*Nz)-m),Math.abs(hqq/(R*R*Nz)-n));
   rows.push({q,X:Array.from(F.slice(0,3)),U:Array.from(Fs),T:Array.from(F.slice(6,9)),Nu:Array.from(F.slice(9,12)),heightS,heightR,II:[ell,m,n]});
 }
 return {R,x:X,lambda:L,p,K,E:1/(p*p),Er:2*K*R/(p**4),Q,steps,minNz,maxResidual,maxEdgeIIResidual,rows};
}
function build(w,weights,mode,J=13,N=26,Q=256){
 let metric=capMetric(w.R,w.p,w.K,{weights}),old=null,first=0;
 for(let j=7;j<=J;j+=2){let nr=j===J?N:j===7?17:j===9?20:23,d=makeSpin(metric,j,nr,mode),data=Array.from({length:j},(_,k)=>(mode==='n'?w.n[k+1]:w.m[k])||0),c;
   if(!old){let s=solvePole(w,metric,j,nr,mode,makeSpin,fit);c=s.cap;data[0]=s.rows.at(-1).first;}
   else {data[0]=first;c=fit(d,data,liftSpin(metric,makeSpin,old.c,old.j,old.nr,j,nr));}
   for(let it=0;it<8;it++){let z=poleD(c);if(Math.abs(z)<5e-13)break;let a=data.slice();a[0]+=.00003;let t=d.fit(a,c.y),grad=(poleD(t)-z)/.00003;data[0]-=z/grad;c=d.fit(data,c.y);}
   if(Math.abs(poleD(c))>=5e-13)throw Error('unresolved polar isotropy row');
   first=data[0];old={c,j,nr};
 }
 return {mode,J,N,first,d:poleD(old.c),...cut(old.c,metric,.12,Q,180)};
}
if(require.main===module){const fs=require('node:fs'),read=p=>JSON.parse(fs.readFileSync(p,'utf8'));let w=read(process.argv[2]),weights=read(process.argv[3]),mode=process.argv[4]||'n',Q=Number(process.argv[5]||256);console.log(JSON.stringify(build(w,weights,mode,13,26,Q)));}
module.exports={cut,build};
