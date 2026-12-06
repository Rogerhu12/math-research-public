import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,one,two,add,sub,mul,div,sq,upper}=pairedFieldPrimitives();
function isq(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=a=>[isq(a[0]*ONE),isq(a[1]*ONE)+1n],lo=a=>Number(a[0])/2**128*(1-4e-15)-1e-15,hi=a=>upper(a[1]);
export function returnedPhaseRow(){
 const U=I('1.001'),T=I('.35177'),w=I('.9987'),wMax=I('1.722'),W=I('.631'),Wmax=I('7.001'),B=I('1.21'),G=I('7.7'),S=I('8.152'),P=I('1.511'),Y=I('.512'),m=rt(I('9.543')),sqrtW=rt(W),c=div(add(B,div(mul(m,rt(Wmax)),w)),T), omega=mul(sq(w),T),omegaMax=mul(sq(wMax),G),qW=mul(wMax,mul(G,rt(Wmax))),sr=div(S,T),
 density=add(mul(U,add(one,sr)),div(mul(m,add(Y,mul(c,P))),sqrtW)),b0=div(mul(wMax,m),sqrtW),bt=add(mul(U,c),div(mul(m,P),sqrtW)),ba=add(mul(U,sr),div(mul(m,mul(c,P)),sqrtW)),row=rt(add(sq(b0),add(sq(bt),sq(ba)))),scale=div(omegaMax,omega),u0=rt(sub(one,sq(I('.998')))),act=div(sub(I('.33434490'),u0),m),pivot=div(mul(two,act),qW),cycle=div(mul(I(3),pivot),I('6.283185307179587')),physicalAction=I('.646945126466551'),measured=div(mul(two,physicalAction),I('35.084')),allConstants=div(mul(two,physicalAction),I('36.33')),cycleMeasured=div(mul(I(3),measured),I('6.283185307179587'));
 if(omega[0]<=I('.350')[1]||density[1]>=I(186)[0]||row[1]>=I(190)[0]||scale[1]>=I(66)[0]||pivot[0]<=I('.005002')[1])throw Error('phase row pricing failed');
 return {omegaLower:lo(omega),omegaRatioUpper:hi(scale),cUpper:hi(c),absoluteLogDensityRateUpper:hi(density),scalarCoefficientUpper:hi(row),negativeActionLower:lo(act),trueQWUpper:hi(qW),frozenConstantPivotRadiansLower:lo(pivot),trueConjugacyPivotCyclesIfApplicableLower:lo(cycle),fullNegativeActionLower:lo(physicalAction),physicalPointPivotRadiansLower:lo(measured),commonConstantIntervalPivotRadiansLower:lo(allConstants),trueConjugacyAtPointCyclesIfApplicableLower:lo(cycleMeasured)};
}
if(process.argv[1]?.endsWith('R487-low-schur-first-order-optical-return.mjs'))console.log(JSON.stringify(returnedPhaseRow(),null,2));
