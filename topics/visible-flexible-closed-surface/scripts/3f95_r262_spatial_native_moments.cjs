"use strict";
function nativeGramBounds(q,I){
 const {D,pt,add,sub,mul,div,square}=I,o=q(1),z=q(0),T=q(203,5000),R=q(673,1000),W=q(97,10000),iv=x=>D(Number(x.n)/Number(x.d)),abs=x=>Math.max(-x[0],x[1]),zero=pt(0),one=pt(1);
 const S2=o.plus(R.times(R)).over(q(4)),soft=q(3,200),rise=q(119,250),T2=T.times(T);
 function pulse(u){const v=(u.less(q(1,2))?u:o.minus(u)).over(rise);if(!v.less(o))return o;
 const x=v.less(soft)?v.over(soft):o.minus(v).over(soft);if(v.less(soft)||o.minus(soft).less(v)){const b=soft.times(x).times(x).times(x).times(o.minus(x.over(q(2))));return v.less(soft)?b.over(o.minus(soft)):o.minus(b.over(o.minus(soft)));}
 return v.minus(soft.over(q(2))).over(o.minus(soft));}
 const N=1024,P=[],Q=[],P2=[],h=iv(q(1,N));
 for(let i=0;i<N;i++){const [a,b]=[iv(pulse(q(i,N))),iv(pulse(q(i+1,N)))],p=[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 P.push(p);const e=mul(pt(4),mul(p,sub(one,p)));Q.push([Math.max(0,e[0]),Math.min(1,e[1])]);P2.push(square(p));}
 const integral=A=>A.reduce((v,p)=>add(v,mul(h,p)),zero),mm=integral(P2),B=integral(Q),b0=div(mul(iv(T2.times(S2)),mm),mul(pt(2),B));
 const J2Integral=Array(8*N).fill(0).map(()=>zero);let J0=0;
 for(let j=0;j<48;j++){const [c,s]=I.trig(mul(D(Math.PI),iv(q(j,48)))),cf=[c,s,mul(iv(R.times(q(-1))),s),mul(iv(R.times(q(-1))),c)];let A=zero,Z=zero;
  for(let k=0;k<8*N;k++){const packet=k<N*4?3-Math.floor(k/N):Math.floor(k/N)-4,dir=k<N*4?-1:1,slot=dir===1?k%N:N-1-k%N,am=mul(iv(T.times(q(dir))),cf[packet]),v=mul(am,P[slot]);
  const u0=mul(iv(W),sub(mul(pt(2),mul(b0,Q[slot])),mul(square(am),P2[slot]))),v0=mul(iv(W),v),da=mul(h,u0),dz=mul(h,v0);
  const AA=add(A,[Math.min(0,da[0]),Math.max(0,da[1])]),ZZ=add(Z,[Math.min(0,dz[0]),Math.max(0,dz[1])]);
  const J=add(AA,mul(v,ZZ));J0=Math.max(J0,abs(J));J2Integral[k]=add(J2Integral[k],div(square(J),pt(48)));A=add(A,da);Z=add(Z,dz);}}
 const direct=integral(J2Integral)[1],squp=Math.max(...J2Integral.map(z=>z[1]));
 // On |u|<=400 take |a|<=20 and |a theta|<=.812, cosh<=1.35, sinh<=.91, sinh(z)/z<=1.12 (Taylor-geometric).
 const cosh=q(135,100),sinh=q(91,100),sinhc=q(112,100),den=o.times(q(2)).minus(cosh);
 const beta=.5*1.12*iv(T2.times(S2))[1]*mm[1]/(B[0]*den.number())+1e-12,b=400*beta,lambda=1+b;
 const ba=1.12*(iv(T2.times(S2))[1]*mm[1]+b*B[1]*iv(T2.times(S2))[1])/(B[0]*den.number())+1e-12;
 const gh=.038801*(ba*1.35+lambda*iv(T2)[1]*1.12),gz=.038801*(20*ba*.91+lambda*iv(T)[1]*1.35);
 const Jcomplex=(gh*1.35+gz*iv(T)[1]*1.12)*lambda+1e-12;
 const Ju=Jcomplex/399+1e-12,Juu=2*Jcomplex/(399**2)+1e-12,Ju0=J0+Ju+1e-12;
 const Jsq=d=>Math.sqrt(d)+1e-12,JMeanSq=(Jsq(squp)+Ju)**2+1e-13,JintSq=(Jsq(direct)+Math.sqrt(8)*Ju)**2+1e-13;
 const bu=b0[1]*iv(T2.times(S2))[1]/2+2.02*beta/400**2+1e-12,buu=2*beta/399**2+1e-12;
 return {J0,meanJ0sq:squp,integralJ0sq:direct,complexBeta:beta,beta_u:bu,beta_uu:buu,complexJ:Jcomplex,J_u:Ju,J_uu:Juu,J_abs:Ju0,J_mean_sq:JMeanSq,J_integral_sq:JintSq};
}
module.exports={nativeGramBounds};
