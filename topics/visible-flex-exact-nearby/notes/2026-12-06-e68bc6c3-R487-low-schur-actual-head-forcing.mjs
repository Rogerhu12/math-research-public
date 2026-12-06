import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,ONE,one,two,add,sub,mul,div,sq,upper}=pairedFieldPrimitives(),hi=z=>upper(z[1]),lo=z=>Number(z[0])/2**128*(1-1e-14)-1e-16;
function isqrt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(n/x+x)>>1n;if(y>=x)return x;x=y;}}
const rt=z=>[isqrt(z[0]*ONE),isqrt(z[1]*ONE)+1n];
export function portHeadReducedSource(m){
 if(m!==3&&m!==7)throw Error('not the measured material head');
 const w=I('.63157593'),W=I('7.000362'),z=I('.38823342'),F=I('.000000001885'),fac=div(one,mul(w,rt(w))),H=I('1.722'),h2=I('2.966'),S=mul(I('1.140087'),fac),D=mul(I('7.524385'),fac),A=mul(I('8.151067'),fac),G=add(A,div(mul(F,fac),z)),V=mul(fac,add(I('19.086'),div(mul(I(3),mul(h2,F)),w))),U=mul(fac,add(I('19.164'),div(mul(I(3),F),w))),lt=add(mul(I(6*m),S),add(mul(I('1.001'),add(D,A)),mul(U,mul(H,I('1.510108'))))),
  la=add(mul(I(3*m),G),add(mul(I('2.002'),S),add(mul(U,mul(H,I('.511009'))),I('.000002451')))),
  L=rt(add(sq(lt),add(sq(la),sq(V)))),h=div(one,mul(I(1449),I('3.14159265358979'))),b=mul(I(3*m),h),vfloor=div(z,mul(W,rt(W))),slope=div(I('1.140087'),z),
  ang=add(div(I('9.582'),mul(z,rt(w))),div(mul(F,fac),z)),eps=I('.000002452'),coerc=sub(sub(mul(vfloor,sq(sub(one,mul(b,slope)))),add(mul(ang,sq(b)),mul(V,sq(h)))),mul(eps,mul(h,rt(add(one,add(sq(h),sq(b))))))),
  C=add(mul(h,L),mul(eps,rt(add(one,add(sq(h),sq(b)))))),kw=mul(mul(I('.00000000000004362'),I('42.218')),rt(I(12))),
  f=I('.000000007608'),zdual=mul(h,f),rad=div(zdual,coerc),back=mul(C,rad),kwRad=mul(kw,div(mul(C,h),coerc)),signedExtra=add(add(back,kwRad),kw);
 return {m,fullAngleFineMeshesAllowed:true,certifiedCommonLowMeshDensity:1449,lowPanelStrongNorm:hi(L),radialCoercivity:lo(coerc),mixedNorm:hi(C),fullGaussRadialNorm:hi(rad),signedGaussFeedback:hi(back),extraFrozenKWIncludingBare:hi(add(kwRad,kw)),additionToSignedGaussAndPolarBound:hi(signedExtra)};
}
if(process.argv[1]?.endsWith('R487-low-schur-actual-head-forcing.mjs'))console.log(JSON.stringify([portHeadReducedSource(3),portHeadReducedSource(7)],null,2));
