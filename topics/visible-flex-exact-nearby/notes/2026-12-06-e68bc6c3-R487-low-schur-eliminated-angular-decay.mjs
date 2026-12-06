import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,one,two,zero,add,sub,div,mul,sq,ep,upper}=pairedFieldPrimitives();
function isq(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=a=>[isq(a[0]*ONE),isq(a[1]*ONE)+1n],hi=a=>upper(a[1]),lo=a=>Number(a[0])/2**128*(1-4e-15)-1e-15,exp=a=>[ep(a[0])[0],ep(a[1])[1]],tt=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
function geometry(s,whole=false){
 const r=I(whole?'.017':'.0145'),rw=I('.017'),rr=div(s,r),rwf=div(s,rw),T=sub(I(whole?'.38823':'.35177'),mul(I(whole?'.14498':'.27461'),rr)),W=sub(I(whole?'.63157':'.63100'),mul(I('.06267'),rwf)),Tmax=I(whole?'7.525':'7.736'),Wmax=I('7.001'),B=I(whole?'1.141':'1.21'),H=I('8.152'),K=I('9.582'),k=I('9.543'),w2=I('2.968'),iv=div(one,rt(W)),iv3=div(iv,W),iv5=div(iv3,W),D=mul(Tmax,iv3),E=mul(B,iv3),F=I('.000000027927'),G=whole?mul(add(H,div(F,T)),iv3):tt(mul(H,iv3),div(add(mul(sq(B),iv3),mul(K,iv)),T)),V=whole?add(mul(I(3),mul(w2,mul(F,iv5))),mul(two,mul(k,iv3))):add(mul(I(3),mul(w2,mul(add(mul(H,Tmax),sq(B)),iv5))),mul(k,iv3));
 return {T,W,Tmax,Wmax,B,D,E,G,V,iv3};
}
function multiplier(s,m,n,l){const b=I(1+3*(n+1));if(l!==0&&l!==1||n<m||mul(s,I(n+1))[0]<=ONE)throw Error('weight decreasing on tail');const factor=mul(exp(mul(s,I(-(n+1-m)))),rt(add(one,exp(mul(s,I(-4*m))))));return l?mul(b,factor):factor;}
export function priceBubbleSchur(m=46,n=2048,sText='.0055',baseDensity=2500,modeDensity=6000,whole=false){
 const s=I(sText),{T,W,Wmax,B,D,E,G,V,iv3}=geometry(s,whole),r=I(whole?'.017':'.0145'),rw=I('.017'),angle=mul(mul(I('1.570796326794897'),s),add(div(one,r),div(I('1.5'),rw)));
 if(angle[1]>I('1.55')[0])throw Error('right sector lost');
 const a2=sq(angle),a4=sq(a2),cs=sub(add(sub(one,div(a2,I(2))),div(a4,I(24))),div(mul(a4,a2),I(720))),Dmin=mul(div(T,mul(Wmax,rt(Wmax))),cs),h0=div(one,I(3*baseDensity)),h1=div(one,I(modeDensity)),pen=add(mul(two,mul(h1,E)),add(mul(sq(h1),G),mul(sq(h0),V))),coer=sub(one,div(pen,Dmin));
 if(coer[0]<=0n)throw Error('complex translated radial coercivity exhausted');
 const rootD=rt(Dmin),ct=add(rt(div(D,cs)),div(mul(h1,E),rootD)),ca=add(rt(div(mul(sq(B),iv3),mul(T,cs))),div(mul(h1,G),rootD)),cv=div(mul(h0,V),rootD),cross2=add(sq(ct),add(sq(ca),sq(cv))),correction=div(cross2,coer),b0=geometry(r,whole),p0=add(add(b0.D,add(mul(two,b0.E),b0.G)),div(b0.V,I(3*(n+1)))),direct=mul(p0,multiplier(r,m,n,0)),directOne=mul(p0,multiplier(r,m,n,1)),extra=mul(correction,multiplier(s,m,n,0)),extraOne=mul(correction,multiplier(s,m,n,1)),sum=add(direct,extra),sumOne=add(directOne,extraOne);
 return {m,n,physicalMaterialStrip:sText,baseDensity,modeDensity,complexAbsArgDUpper:hi(angle),realToComplexCoercivityRatioLower:lo(coer),complexUniformDerivativeCoercivityLower:lo(mul(coer,Dmin)),skeletonCorrectionAnalyticUpper:hi(correction),rawFar:hi(direct),rawFarOneLoss:hi(directOne),eliminatedRadialFar:hi(sum),eliminatedRadialFarOneLoss:hi(sumOne),symmetricTwoSidedProductWithOneLoss:hi(mul(sum,sumOne))};
}