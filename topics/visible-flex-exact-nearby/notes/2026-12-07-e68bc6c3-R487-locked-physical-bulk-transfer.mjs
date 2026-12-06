import {I,U,Z,rat,add,sub,mul,div,sq,sqrt,exp,abs,scale,toFloat,max} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...a)=>a.reduce(add,Z),pr=(...a)=>a.reduce(mul,U),negv=q=>[-q[1],-q[0]],ab=q=>[abs(q),abs(q)],mx=(a,b)=>a[1]>=b[1]?a:b;
function smoothWeight(X){
 const c=I(32),r=rat(32n,31n),u=mul(c,r),tail=exp(I(-28)),v1=mul(tail,sq(u)),v2=mul(tail,add(sq(sq(u)),add(scale(sq(u),2),scale(mul(sq(u),u),2))));
 if(X[1]<=rat(1n,32n)[1]||X[0]>=rat(31n,32n)[0])return [[0n,tail[1]],negpos(abs(v1)),negpos(abs(v2))];
 const q=div(U,mul(X,sub(U,X))),p=exp(sub(I(4),q)),z=sub(U,scale(X,2)),q2=sq(q),term=mul(z,q2);
 return [p,mul(p,term),mul(p,sub(sub(sq(term),scale(q2,2)),scale(mul(sq(z),mul(q,q2)),2)))];
}

function negpos(n){return[-n,n];}
export function lockedBulkTransfer({scalar='.00000002394898673',collar='.0000002040833',auxiliary='.00000000002722'}={}){
 const cm=I(scalar),s=I(collar),kap=I(auxiliary),length=I('11.970'),W0=I('.63157593'),M=I('1.141'),C=I('7.525'),X=I('8.152'),ST=I('15.677'),P=I('1.511'),A=I('.512'),R=I('4.425'),G2=add(sq(P),sq(A)),F=I('.000000001885'),wmax=I('2.966'),Kall=I('2.477'),len=I('2.45'),K=sq(I('.998')),us=sqrt(sub(U,K)),h=add(U,us);
 let sup=Z,kwsq=Z,supP=Z,supV=Z,deltaLoad=Z;
 function leaf(g,e,dd,w2,k,clo,dt){
  const E=exp(scale(g,2)),de=sub(E,U),dw=add(scale(cm,2),mul(de,G2)),wl=sub(W0,dw),J=div(U,mul(wl,sqrt(wl))),j5=div(J,wl),
   jd=scale(mul(dw,j5),3,2),j5d=scale(div(mul(dw,j5),wl),5,2),
   dx=add(mul(de,add(U,X)),pr(E,e,P)),dc=add(mul(de,add(U,C)),pr(E,e,P)),dm=add(mul(de,M),pr(E,e,A)),cc=sub(clo,dc);
  const dNoK=sum(pr(de,sum(pr(k,R),F,I(2),ST)),pr(E,e,add(mul(P,ST),scale(mul(M,A),2))),pr(E,sq(e),G2),mul(k,dw)),
   fw=add(pr(J,add(mul(de,F),mul(E,dNoK))),div(mul(E,dd),sqrt(wl))),
   difG=add(mul(add(X,div(F,clo)),jd),add(mul(J,dx),add(div(fw,cc),div(pr(J,F,dc),mul(cc,clo))))),
   difD=add(mul(C,jd),pr(J,dc)),difS=add(mul(M,jd),mul(J,dm)),prin=add(mx(difD,difG),difS),
   // w_s^2 K_s=w_b^2 (K - gamma''/w_b^2), and e^(2 gamma) F_s = F+Delt.
   pv=pr(w2,sum(pr(I(2),k,jd),pr(I(2),dd,J),pr(I(3),F,j5d),pr(I(3),dNoK,j5),pr(I(3),dd,J))),
   lrel=sum(scale(g,2),scale(div(dw,wl),1,2),scale(div(cm,sub(scale(W0,1,2),cm)),2),div(dc,cc)),
   kb=pr(I(2),w2,J,sub(exp(lrel),U));supP=mx(supP,prin);supV=mx(supV,pv);sup=mx(sup,mx(prin,pv));kwsq=add(kwsq,mul(dt,sq(kb)));
  const density=mul(w2,sum(mul(J,dNoK),div(dd,sqrt(wl)),mul(F,jd)));
  deltaLoad=add(deltaLoad,mul(dt,sq(density)));
 }
 leaf(Z,Z,Z,wmax,Kall,I('.05'),sub(length,len));
 for(let i=0;i<1024;i++){
  const xx=[rat(BigInt(i),1024n)[0],rat(BigInt(i+1),1024n)[1]],t=add(I('-2.5'),mul(len,xx)),[bb,bt,btt]=smoothWeight(xx),
   z=mul(sub(U,us),exp(scale(t,2))),u=div(sub(h,z),add(h,z)),w2=div(sub(U,sq(u)),K),w=sqrt(w2),k=mul(K,w2),
   d=ab(mul(w2,bb)),dp=ab(mul(w,add(mul(scale(u,2),bb),div(bt,len)))),
   dpp=ab(sum(mul(sub(scale(sq(u),4),scale(k,2)),bb),div(mul(scale(u,4),bt),len),div(btt,sq(len))));
  leaf(mul(s,d),mul(s,dp),mul(s,dpp),[0n,w2[1]],K,I('.38823342'),scale(len,1,1024));
 }
 const w=sub(W0,scale(cm,2)),J=div(U,mul(w,sqrt(w))),j5=div(J,w),deltaJ=scale(mul(cm,j5),3),deltaInv=mul(cm,J),g=I('1.234'),c1=I('13.261'),clo=I('.05'),globalF=add(F,pr(I(2),Kall,cm)),
  A0=sum(pr(I(2),g,add(ST,mul(R,Kall))),mul(c1,add(mul(ST,P),scale(mul(M,A),2)))),
  dc=add(scale(g,2),div(add(scale(g,2),mul(c1,P)),clo)),L=sum(scale(g,2),div(pr(I(3),g,G2),w),dc),
  deltaL=div(pr(I(6),g,G2,cm),sq(w)),
  H0=pr(wmax,sum(mul(A0,deltaJ),pr(I(4),J,g,Kall,cm),pr(F,deltaJ,L),pr(I(2),Kall,cm,J,L),pr(J,F,deltaL))),
  etaBase=scale(mul(sqrt(length),H0),1,16),deriv=scale(pr(sqrt(I('2.11')),I('2499.092'),deltaInv),1,16),
  eta=add(etaBase,deriv),Zkw=sqrt(kwsq),upper=x=>toFloat(x)[1];
 return {deltaBodyL2:upper(sqrt(deltaLoad)),principal:upper(supP),potential:upper(supV),fieldBlock:upper(sup),multiplierColumn:upper(Zkw),amplitudeColumn:upper(eta),amplitudeRegular:upper(etaBase),amplitudeCurvature:upper(deriv),oneWayUpper:upper(sqrt(add(sq(eta),sq(Zkw)))),parameterBox:[upper(cm),upper(s)],retainedAuxiliary:upper(kap)};
}