import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,one,two,zero,add,sub,mul,div,sq,upper}=pairedFieldPrimitives();
function isq(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[isq(x[0]*ONE),isq(x[1]*ONE)+1n],hi=x=>upper(x[1]),lo=x=>Number(x[0])/2**128*(1-4e-15)-1e-15,min=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]<b[1]?a[1]:b[1]];
export function wholeFinalRadial(){
 const F=I('.000000001885'),W=I('.63100457'),Wh=I('7.000933'),ws=I('.47'),scaleLow=I('1.440'),scaleHi=I('1.441'),Bs=I('8.152'),wmax=I('1.722'),k=I('9.543'),W32=mul(W,rt(W)),W32hi=mul(Wh,rt(Wh)),bf=sub(sub(I('.3886175'),I('.000185489')),div(mul(I('.036660127'),I('.9987')),I('.4699'))),K=div(sub(I('.835'),mul(I('.795'),sq(div(ws,scaleLow)))),sq(scaleHi)),T=div(sub(mul(K,W),F),Bs),detD=sub(div(K,mul(Bs,rt(Wh))),div(F,mul(Bs,W32))),D=min(div(bf,W32hi),detD),tt=min(T,bf),
 G=div(add(Bs,div(F,tt)),W32),V=add(div(mul(two,k),W32),div(mul(I(3),mul(sq(wmax),F)),mul(W,W32))),speed=sub(rt(D),mul(I('.01'),rt(G))),e=sub(sq(speed),div(V,I(2250000))),ee=min(e,I('.0134844'));
 if(speed[0]<=0n||ee[0]<=0n)throw Error('whole meridional complement failed');
 return {nearPolePhysicalGaussianCurvatureLower:lo(K),nearPoleNegativeBttLower:lo(T),nearPoleMeridionalCoefficientLower:lo(detD),radiusAtLeastPoint47NegativeBttLower:lo(bf),externalDLower:lo(D),externalThetaEnergyUpper:hi(G),wholeOffShellPotentialUpper:hi(V),externalMeridionalCoercivityLower:lo(e),wholeMeridionalCoercivityLower:lo(ee),wholeMeridionalInverseUpper:hi(div(one,ee))};
}
if(process.argv[1]?.endsWith('R487-low-schur-final-complete-radial.mjs'))console.log(JSON.stringify(wholeFinalRadial(),null,2));
