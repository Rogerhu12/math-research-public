import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {broaderRadialSector} from './2026-12-06-e68bc6c3-R487-low-schur-broader-radial-sector.mjs';
import {rawConormalFar} from './2026-12-06-e68bc6c3-R487-low-schur-complete-raw-polar-ports.mjs';
const {I,as,ONE,one,two,add,mul,div,sq,sub,neg,ep,upper}=pairedFieldPrimitives(),hi=x=>upper(x[1]);
function r(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}const rt=x=>[r(x[0]*ONE),r(x[1]*ONE)+1n],exp=x=>[ep(x[0])[0],ep(x[1])[1]];
export function jointLowKnots(m,n,strip,fine=1){
 const b=broaderRadialSector(m,n,strip);if(!b)return null;
 const sig=I(strip),R=I('.017'),frac=div(sig,R),W=sub(I('.63157'),mul(I('.06267'),frac)),T=sub(I('.38823'),mul(I('.14498'),frac)),
 A=div(one,mul(W,rt(W))),F=I('.000000027927'),D=mul(I('7.525'),A),E=mul(I('1.141'),A),raw=mul(I('8.152'),A),G=mul(add(I('8.152'),div(F,T)),A),V=mul(A,add(I('19.164'),div(mul(I(3),F),W))),Vconf=mul(A,add(I('19.086'),div(mul(I('8.904'),F),W))),
 W0=I('.56890'),corr=div(F,mul(I('.24325'),mul(W0,rt(W0)))),corrA=div(mul(I(3),corr),sub(R,sig)),
 Lt=add(mul(I(6*m),E),add(mul(I('1.001'),add(D,raw)),mul(mul(I('1.722'),I('1.510108')),V))),
 La=add(mul(I(3*m),G),add(mul(I('2.002'),E),add(mul(mul(I('1.722'),I('.511009')),V),corrA))),
 C=rt(add(sq(Lt),add(sq(La),sq(Vconf)))),h=div(one,I(3*fine*(4000+12000*m))),bound=mul(mul(h,C),as(b.normFromSourceRadialToNodalDual)),
 tails=mul(exp(neg(mul(sig,I(n+1-m)))),rt(add(one,exp(neg(mul(I(4*m),sig)))))),sc=mul(tails,bound),
 ann=add(as(b.bare),sc),cap=rawConormalFar({mRel:'.000032812390',mixed:'.000011441088',capConstant:'.225624',capError:'.000797577'},m,n),a=hi(ann)+cap.total,all=a*(1+1e-14)+1e-100,loss=all*(1+3*(n+1))*(1+1e-14)+1e-98;
 return {m,n,strip,fine,lowStrongCellBound:hi(C),lowMeridionalDual:hi(mul(C,h)),translatedRadialCorrection:hi(bound),bareAnnulus:b.bare,fromAllZeroNodal:hi(sc),trueRawPolar:cap.total,
 completeWeak:all,completeOneLoss:loss,completeSymmetricOneLossProduct:all*loss*(1+1e-14)+1e-270};
}

const chosen=[[497,'.01213'],[781,'.01300'],[978,'.01330'],[1119,'.01345'],[1574,'.01375'],[2048,'.01390'],[4096,'.01417']];
if(process.argv[1]?.endsWith('R487-low-schur-common-low-knots.mjs'))console.log(JSON.stringify(chosen.map(([n,s])=>jointLowKnots(46,n,s)),null,2));
