import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,as,ONE,one,two,zero,add,neg,sub,mul,div,sq,absTop,ep,hull,upper}=pairedFieldPrimitives();
const pt=x=>[x,x],abs=x=>[0n,absTop(x)],iv=(l,h)=>[I(l)[0],I(h)[1]],hi=x=>upper(x[1]);
function isqrt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[isqrt(x[0]*ONE),isqrt(x[1]*ONE)+1n],exp=x=>[ep(x[0])[0],ep(x[1])[1]],rec=x=>div(one,x);
export function physicalPathPolarWiener(side,tailOfA=null,broad=null){
 const N=side===1,r=broad?I('.007'):I(N?'.00030':'.0025'),ec=I(N?'.000022':'0'),et=I(N?'.00005':'0'),c0=I('.9997'),u=N?iv('.9999809303','.9999809304'):rt(sub(one,sq(mul(I('.998'),exp(I(-4)))))),
 w=N?iv('.0097332741','.0097333034'):exp(I(-4)),rho=N?rt(sub(one,sq(u))):mul(I('.998'),w),H=N?iv('.634496','.634498'):I('.998'),
 d0=N?iv('2.1032693152','2.1032693348'):iv('2.1031754752','2.1031755048'),inv=rec(d0),rel=mul(d0,mul(w,rho)),c=I('.00000001'),
 aStar0=N?iv('.1434297179','.1434301499'):iv('.225620997','.2256209996'),change=mul(I('.0000000048'),inv),aStar=div(aStar0,sq([sub(one,change)[0],add(one,change)[1]])),
 traceT=broad?broad.T:I(N?'.000139511':'.001181175'),x=div(traceT,I('.989153')),Dcut=mul(I('.000343201'),x),bCut=mul(I('1.0315'),x),aCut=mul(I('1.013'),x),
 phiP=div(traceT,sub(I(3),u)),phi=div(phiP,I(3)),meanErr=mul(x,add(I('.013'),Dcut)),h0=div(add(neg(mul(w,inv)),mul(rho,add(one,[-meanErr[1],meanErr[1]]))),u),
 hosc=add(mul(mul(u,rho),phi),div(mul(rho,mul(bCut,add(one,Dcut))),I(3))),XiCut=add(abs(h0),add(hosc,mul(rho,phiP))),
 L=div(w,c0),T=div(mul(H,add(one,ec)),sub(one,r)),angle=mul(T,L),p=exp(angle),im=rec(p),ch=div(add(p,im),two),sh=div(sub(p,im),two),
 d0hist=add(mul(Dcut,ch),add(mul(XiCut,sh),mul(add(one,div(inv,T)),sub(ch,one)))),
 errShape=add(et,div(add(ec,add(r,sq(r))),sub(one,r))),X=mul(L,add(abs(sub(H,inv)),add(mul(H,errShape),mul(T,d0hist)))),
 d=add(Dcut,div(mul(T,mul(w,X)),mul(two,c0))),gdiff=add(et,sub(rec(sq(sub(one,d))),one)),
 matric=div(one,sub(one,r)),G=add(div(sq(r),sub(one,r)),mul(ec,r)),nonlin=mul(I('6.42'),G),
 rem=add(mul(gdiff,matric),add(nonlin,div(add(ec,sq(r)),sub(one,r)))),ea=sub(div(add(one,errShape),sq(sub(one,d))),one),
 P=div(mul(two,mul(H,sq(w))),mul(d0,mul(sq(sub(one,d)),sub(one,d)))),YY=add(ea,div(P,mul(I(4),sq(c0)))),JY=add(ea,div(P,mul(mul(two,c0),rt(mul(two,c0))))),
 tail=tailOfA===null?x:I(tailOfA),JJ=add(tail,add(rem,div(P,mul(two,c0)))),cap=mul(aStar,add(JJ,div(sq(JY),sub(one,YY)))),
 oldD=N?iv('2.10326932','2.10326933'):iv('2.10317548','2.10317550'),zBase=mul(oldD,mul(w,rho)),charge=div(mul(I(N?'.00013950':'.00118117'),I('.042347')),I('.989153')),
 XB=I(N?'.000141040':'.001194127'),db=mul(I('.000343201'),XB),Enew=add(G,mul(db,add(one,add(mul(two,XB),mul(I('1.401'),G))))),
 grad0=add(sub(mul(sq(w),I(N?'.000007973326':'.000106352376')),mul(pt(zBase[0]),pt(charge[0]))),mul(pt(zBase[1]),Enew)),
 gap=add(I(N?'.0000000002076':'.000000003212'),mul(c,add(I(N?'.00002863':'.00015940'),I(N?'.000000002573':'.00000001433')))),
 derGap=broad?add(broad.trialTheta,mul(rel,add(G,mul(Dcut,add(one,add(mul(two,x),mul(I('1.401'),G))))))):add(grad0,mul(c,I(N?'.000000007719':'.00000004298'))),X0=div(broad?add(gap,div(derGap,I(3))):gap,sq(w)),X1=div(derGap,sq(w)),wp=mul(w,X0),pd=mul(d0,add(abs(h0),hosc)),ins=div(inv,sub(one,Dcut)),tW=mul(add(mul(two,mul(pd,wp)),sq(wp)),sq(ins)),
 iC=div(w,mul(d0,mul(mul(sub(one,Dcut),rho),sub(one,aCut)))),tB=mul(mul(u,X0),iC),ff=div(one,mul(sub(one,tW),rt(sub(one,tW)))),
 m=sub(mul(ff,add(one,tB)),one),n=mul(mul(mul(sq(ins),ins),ff),add(X1,mul(mul(u,X0),div(bCut,sub(one,aCut))))),
 extra=mul(I(8),add(mul(m,add(aStar,cap)),n)),reference=I(N?'.143429934':'.225620999'),ref=add(abs(sub(aStar,reference)),add(cap,extra));
 if(traceT[1]>=I('.00296745')[0]||YY[1]>=ONE||r[1]<mul(two,x)[1]+mul(I('6.42'),G)[1]||tW[1]>=I('.1')[0]||X1[0]<0n)throw Error('polar invariant ranges failed');
 return {side:N?'north':'south',completeNormalRelative:hi(d),tangentHistoryRelative:hi(X),actualNonlinearHarmonicInputUpper:hi(x),assumedHighCurvatureTail:hi(tail),nonlinearResidual:hi(nonlin),matrixAfterLinearRemainder:hi(rem),poissonDiagonalBlock:hi(JJ),zeroBlock:hi(YY),mixedBlock:hi(JY),trueDNRelativeToPrincipal:hi(cap),fullNormalizedDerivativeGap:hi(X1),rawConversionRelative:hi(m),rawConversionMixed:hi(n),rawConversion:hi(extra),trueRawFromFixedCoreReference:hi(ref)};
}
if(process.argv[1]?.endsWith('R487-low-schur-poisson-polar-harmonics.mjs'))console.log(JSON.stringify([physicalPathPolarWiener(0),physicalPathPolarWiener(1)],null,2));
