import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const M=(...x)=>x.reduce(mul,U),A=(...x)=>x.reduce(add,Z),rt=sqrt,up=x=>toFloat(x)[1],bmax=(a,b)=>a[1]>=b[1]?a:b;
export function lockedSeparatedRows(bulk,options={}){
 const c=I(options.scalar??'.00000002394898673'),nu=I(options.collar??'.0000002040833'),kap=options.frozenProfile?Z:I(options.auxiliary??'.00000000002722'),starw2=I('2.967'),w2=I('2.966'),L=I('11.970'),lh=I('2.11'),d=I('.312483'),d1=I('1.107'),d2=I('10.45'),K=I('2.477'),P=I('1.511'),A0=I('.512'),B=I('8.152'),C=I('7.525'),Y=I('1.141'),W=I('7.001'),Wl=I('.5689083'),Cl=I('.2432555'),f=I('.000000027927'),S=add(sq(P),sq(A0)),g=mul(nu,d),e=mul(nu,d1),h=mul(nu,d2),ex=exp(scale(g,2)),de=sub(ex,U),dw=add(scale(c,2),mul(de,S)),wl=sub(Wl,dw),cc=sub(Cl,add(mul(de,add(U,C)),M(ex,e,P))),J=div(U,mul(wl,rt(wl))),wc=add(W,dw),st=add(B,C),normB=A(C,M(de,add(C,U)),M(ex,e,P)),normM=A(Y,mul(de,Y),M(ex,e,A0)),normA=A(B,M(de,add(B,U)),M(ex,e,P)),
 F=mul(ex,A(f,M(de,A(I(2),st,mul(K,W),f)),M(ex,e,A(mul(P,st),scale(mul(Y,A0),2))),M(ex,sq(e),S),mul(K,dw),mul(h,wc))),
 vv=scale(add(wc,mul(ex,S)),1,2),vmin=I('.5823'),chiKW=I('1.00002'),bWidth=div(mul(I(2),rt(wc)),scale(sq(vmin),4)),strip=I('.0168'),outer=I('.017'),stp=div(I(3),sub(outer,strip)),bw=mul(bWidth,starw2),cor=M(kap,chiKW,A(I(105),div(A(mul(bWidth,I('1.002')),mul(bWidth,stp),div(M(bWidth,stp,normB),cc)),cc))),
 coeff=add(mul(J,add(bmax(normB,add(normA,div(F,cc))),normM)),cor),pot=mul(starw2,J),vpot=mul(pot,add(scale(mul(ex,add(K,h)),2),scale(div(F,wl),3))),field=bmax(coeff,add(vpot,cor)),
 // The weak metric column is -c1 W^-1/2 d_tau plus a complete zeroth-order term.
 gain=I('1.234'),c1=I('13.261'),w=I('1.723'),Fs=add(f,scale(mul(K,c),2)),ec=div(U,Cl),
 massG=mul(w2,J),g0=M(gain,massG,A(scale(A(st,scale(mul(K,vv),2)),2),mul(Fs,A(I(4),div(scale(S,3),wl),scale(ec,2))))),
 // |delta C/C| <= 2|g| + [2|g|+ |c1/w||P|]/|C|.
 m1=M(c1,massG,A(mul(P,C),mul(A0,Y),M(Fs,P,ec))),s1=div(mul(c1,w),rt(wl)),
 eta=add(scale(A(mul(rt(L),g0),mul(rt(lh),add(m1,s1))),1,16),I('.003')),kw=M(rt(L),chiKW,bw),
 capHi=mul(I('1.000016'),add(mul(div(c,sub(I('.04'),c)),I(6100)),I('.0000000001'))),capLo=I(31),
 // Homothetic north parameter column contributes less than .003 in the eta bound.
 // The two gauge rows use the unshifted material traces. Only the anchor sees high modes.
 gauge=I(4),rhs=I(options.lowRhs??'.000006270'),analyticSource=I(options.analyticRhs??'.000650'),lowToHigh=rt(A(sq(add(field,capHi)),sq(eta),sq(kw))),highToLow=rt(add(sq(add(field,capHi)),sq(gauge))),R=[];
 for(const m of [3,7])for(const j of [498,979,1120,1575,2049,4097]){
  const n=I(j-m),x=mul(rt(I(2)),exp(scale(mul(strip,n),-1))),xc=mul(rt(I(2)),exp(scale(mul(I('.04'),n),-1))),bc=mul(capLo,xc),out=up(add(mul(x,lowToHigh),bc)),inn=up(add(mul(x,highToLow),bc)),iv=(options.inverse??[16212,5816])[m===3?0:1];
  const weak=iv*out*inn*(1+1e-14),loss=Math.sqrt(1+9*j*j)*(1+1e-14),direct=up(mul(rt(I(2)),add(mul(analyticSource,exp(scale(mul(strip,I(j)),-1))),mul(I('.010'),exp(scale(mul(I('.04'),I(j)),-1)))))),effective=(direct+out*iv*up(rhs))*(1+1e-14);R.push({m,tailFirst:j,headToTail:out,tailToHead:inn,feedback:weak,oneAngularLoss:weak*loss,directTrueForcing:direct,reducedTrueForcing:effective,reducedTrueForcingWithOneLoss:effective*loss});
 }
 if(!(bulk.deltaBodyL2<up(rhs)))throw Error('locked signed-source transfer identity');
 return {deltaRealBody:bulk.deltaBodyL2,fullRealLowRHS:up(rhs),analyticDirectRhs:up(analyticSource),strip:up(strip),F:up(F),J:up(J),Cfloor:toFloat(cc)[0],Wfloor:toFloat(wl)[0],absV:up(vv),absoluteBPerW2:up(bWidth),augmentedFirstOrder:up(cor),field:up(field),eta:up(eta),kw:up(kw),capVariation:up(capHi),lowToHighConstant:up(lowToHigh),highToLowConstant:up(highToLow),rows:R};
}
import {lockedBulkTransfer} from './2026-12-07-e68bc6c3-R487-locked-physical-bulk-transfer.mjs';
if(import.meta.url===`file://${process.argv[1]}`) console.log(JSON.stringify(lockedSeparatedRows(lockedBulkTransfer()),null,2));