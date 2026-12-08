import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {fileURLToPath} from 'node:url';
// New angular-output and Cauchy-retraction consumers of the proved R597/R600 bounds.
// No original cap, physical field, moment or matching producer is rerun.
export function polarAngularRemainder(A){
const {I,U,Z,add,sub,mul,div,sq,exp,scale,toFloat}=A;
const S=(...x)=>x.reduce(add,Z),C=x=>I(String(x)),enc=x=>({Q160:x.map(String),range:toFloat(x)});
const pa=(...x)=>[0,1,2].map(i=>S(...x.map(t=>t[i])));
const pm=(p,q)=>[mul(p[0],q[0]),S(mul(p[0],q[1]),mul(p[1],q[0])),S(mul(p[0],q[2]),mul(p[1],q[1]),mul(p[2],q[0]))];
const ps=(p,x)=>p.map(y=>mul(x,y)),pc=x=>[x,Z,Z];
const xA=C(".003"),rho=C(".02"),iu=div(U,C(".9997")),third=div(U,C(3));
const d=C(".0000012"),db=C("1.0315"),da=C(".013"),dA=C(".000343201"),dx=C(".0000004128");
const beta=mul(xA,db),alpha=mul(xA,add(U,da)),LL=C(".004033"),hh=C(".040044");
const Ld=S(U,alpha,scale(beta,1,3)),LA=S(U,mul(d,add(U,da)),scale(mul(db,add(U,d)),1,3));
const NA=S(scale(LA,3,8),mul(db,add(U,d)),mul(S(scale(Ld,3,8),beta),dA));
const ND=S(scale(Ld,3,8),beta),N0=S(scale(LL,3,8),mul(beta,add(U,d)));
const invE=div(U,C(".989153")),iv=div(U,C(".99919716")),mT=C(".000426"),x1=C(".003000411"),Dc=C(".000050410");
const B2=C("10.877100321"),a02=C("4.361717229");
const firstM=mul(iv,S(mul(NA,x1),N0,mul(ND,dx)));
const firstU=S(mul(NA,invE),mul(firstM,mT));
function evaluate(inU,inM){
 const xx=mul(iv,add(inM,mul(mT,inU))),aa=add(mul(invE,inU),mul(x1,xx));
 const AP=[xA,aa,Z],A0=[mul(xA,da),mul(da,aa),scale(mul(a02,sq(aa)),1,2)];
 const BP=[beta,mul(db,aa),scale(mul(B2,sq(aa)),1,2)],aP=pa(AP,A0);
 const qp=[rho,mul(rho,xx),scale(mul(rho,sq(xx)),1,2)],d1=add(mul(dA,aa),mul(dx,xx));
 function make(d2){
  const DP=[d,d1,d2],oneD=pa(pc(U),DP),inner=pa(pc(U),A0,pm(AP,DP)),bd=pm(BP,oneD);
  const L=pa(AP,DP,pm(aP,DP),ps(bd,third));
  const H=pa(ps(qp,iu),ps(inner,mul(rho,iu)),ps(L,scale(rho,1,8)),ps(bd,scale(rho,1,3)));
  const TD=pa(ps(pm(BP,H),scale(rho,1,3)),ps(pm(pa(pc(U),aP),L),scale(sq(rho),1,8)));
  const NP=pa(ps(L,C(".375")),bd);
  return {L,H,TD,NP};
 }
 const d2=div(make(Z).TD[2],sub(U,Dc)),v=make(d2);
 const F1=add(mul(C("1.010847"),aa),mul(mul(Ld,dx),xx));
 const angle2=S(v.L[2],mul(xx,F1),scale(mul(sq(xx),C(".00296745")),1,2));
 const ph0=scale(LL,3,8),ph1=scale(v.L[1],3,8),ph2=scale(v.L[2],3,8);
 const M0=scale(S(U,sq(hh),mul(sq(rho),sq(ph0)),sq(d)),1,2);
 const M1=S(mul(hh,v.H[1]),mul(sq(rho),mul(ph0,ph1)),mul(d,d1));
 const M2=S(mul(hh,v.H[2]),scale(sq(v.H[1]),1,2),mul(sq(rho),add(mul(ph0,ph2),scale(sq(ph1),1,2))),mul(d,d2),scale(sq(d1),1,2));
 const mean2=S(M2,scale(mul(xx,M1),2),scale(mul(sq(xx),M0),2));
 const xi2=mul(iv,add(mean2,mul(mT,angle2))),A2=add(mul(invE,angle2),mul(x1,xi2));
 const direct=S(v.NP[2],mul(xx,v.NP[1]),scale(mul(sq(xx),v.NP[0]),1,2));
 const total=S(direct,mul(NA,A2),mul(add(v.NP[0],mul(ND,dx)),xi2));
 return {local:enc(total),A2:enc(A2),xi2:enc(xi2)};
}
const uu=evaluate(U,Z),mm=evaluate(Z,U),all=evaluate(U,U);
const corner=all.local.Q160.map(BigInt),fac=div(C("1.002"),sq(sq(C(".998"))));
const fixed=mul(fac,corner),cross=sub(sub(corner,uu.local.Q160.map(BigInt)),mm.local.Q160.map(BigInt));
const r=C(".0002"),E=exp(scale(r,2)),Em=sub(E,U),Er=sub(Em,scale(r,2)),T=C(".001181283716"),M=C(".500802");
const uArg=add(mul(E,r),mul(Em,T)),mArg=add(mul(E,r),mul(Em,M));
const u1=add(r,scale(mul(r,T),2)),m1=add(r,scale(mul(r,M),2));
const u2=add(mul(Er,T),mul(Em,r)),m2=add(mul(Er,M),mul(Em,r));
const lm=div(firstM,C(".998")),L=(u,m)=>add(mul(firstU,u),mul(lm,m));
const qArg=mul(fac,S(mul(uu.local.Q160.map(BigInt),sq(uArg)),mul(cross,mul(uArg,mArg)),mul(mm.local.Q160.map(BigInt),sq(mArg))));
const joint=S(mul(Er,N0),mul(Em,L(u1,m1)),mul(E,S(L(u2,m2),qArg)));
if(cross[0]<=0n||fixed[1]>=C("12.5")[0]||div(joint,sq(r))[1]>=C("22.2")[0])throw Error("angular rounded bound");
return {first:{U:enc(firstU),mean:enc(lm),anchor:enc(N0)},uu,mm,cross:enc(cross),all,centerFactor:enc(fac),fixed:enc(fixed),joint:enc(div(joint,sq(r)))};
}
export function cauchyRetractionPrices(A){
const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A;
const C=x=>I(String(x)),enc=x=>({Q160:x.map(String),range:toFloat(x)}),pw=(x,n,d=1)=>exp(scale(log(x),n,d));
const ell=div(U,C(64)),I0=div(U,C(252)),I1=div(C(3),C(35));
const g2=mul(ell,I1),v2=mul(mul(ell,sq(ell)),I0),H1=sqrt(add(g2,v2));
const u=C("1.002"),ratio=mul(C("2.12"),exp(scale(mul(u,ell),2)));
const f=C("8.01"),f1=C("12.5"),j=C(45),j1=C("22.2");
const strongF=mul(ratio,add(mul(add(C(384),u),f),scale(f1,6)));
const strongJ=mul(ratio,add(mul(add(C(384),u),j),scale(j1,6)));
const pair=sqrt(add(sq(C(".000709759271")),sq(C(".000127475002"))));
const eF=mul(H1,mul(f,pair)),eJ=mul(H1,mul(j,pair));
const op=sqrt(add(mul(sq(C(25)),g2),mul(sq(C(200)),v2)));
const weakF=mul(op,mul(f,pair)),weakJ=mul(op,mul(j,pair));
const pBound=div(C("9.4"),pw(C(".55"),3,2));
const uBound=scale(add(div(C("19.4"),pw(C(".55"),3,2)),div(C(3),pw(C(".55"),5,2))),3);
if(strongF[1]>=C(7000)[0]||strongJ[1]>=C(38300)[0]||weakF[1]>=C(".0053")[0]||weakJ[1]>=C(".0298")[0]||pBound[1]>=C(25)[0]||uBound[1]>=C(200)[0])throw Error("rounded retraction bound");
return {widthParameter:64,chiIntegrals:{value:enc(I0),derivative:enc(I1)},H1:enc(H1),metricRatio:enc(ratio),strongFixed:enc(strongF),strongJoint:enc(strongJ),H1Fixed:enc(eF),H1Joint:enc(eJ),operatorGradientBound:enc(pBound),operatorPotentialBound:enc(uBound),completeWeakFixed:enc(weakF),completeWeakJoint:enc(weakJ)};
}
if(process.argv[1]===fileURLToPath(import.meta.url)) process.stdout.write(JSON.stringify({angular:polarAngularRemainder(A),retraction:cauchyRetractionPrices(A)})+'\n');
