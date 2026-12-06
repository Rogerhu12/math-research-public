import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,ONE,one,two,add,mul,div,sq,sub,ep,upper}=pairedFieldPrimitives();const pt=n=>[n,n],hi=x=>upper(x[1]);
function r(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}const rt=x=>[r(x[0]*ONE),r(x[1]*ONE)+1n];
export function sharpenPolarForceWithoutNewState(){
 const z=[0,1].map(n=>{
 const range=(a,b)=>[I(a)[0],I(b)[1]],w=n?range('.0097332741','.0097333034'):ep(I(-4)[0]),u=n?range('.9999809303','.9999809304'):rt(sub(one,sq(mul(I('.998'),w)))),
  rho=n?rt(sub(one,sq(u))):mul(I('.998'),w),d0=n?range('2.10326932','2.10326933'):range('2.10317548','2.10317550'),rel=mul(d0,mul(w,rho)),
  raw=I(n?'.000007193740':'.000068764247'),traceFloor=I(n?'.00013950':'.00118117'),oldA=div(traceFloor,I('.989153')),X=I(n?'.000141040':'.001194127'),ball=I(n?'.00030':'.0025'),e=I(n?'.000022':'0'),D=mul(I('.000343201'),X),
  bdiff=add(div(sq(ball),sub(one,ball)),mul(e,ball)),mean=mul(I('.401'),bdiff),meanAD=div(mul(X,D),two),
  eraw=add(bdiff,mul(add(one,add(add(X,mean),add(X,bdiff))),D)),
  oldOsc=div(mul(pt(rel[0]),mul(I('.042347'),oldA)),I(3)),margin=div(mul(pt(rel[0]),sub(mul(I('.013'),oldA),add(mean,meanAD))),pt(u[1])),
  newOsc=div(mul(pt(rel[1]),eraw),add(I(3),pt(u[0]))),p=add(sub(mul(raw,sq(pt(w[1]))),add(oldOsc,margin)),newOsc),
  f=mul(p,I(n?'.143492':'.226388'));
 if(p[0]<0n||margin[0]<=0n)throw Error('invalid interiority saving');
 return {side:n?'north':'south',oldAssignedAngularChargeLowerQ128:String(oldOsc[0]),certifiedMeanInteriorityLowerQ128:String(margin[0]),newFullTraceChargeUpper:hi(newOsc),improvedActualRaw:hi(p),improvedActualWeak:hi(f),wf:f};
 });
 const dual=rt(mul(I('1.000016'),add(sq(z[0].wf),sq(z[1].wf))));return {caps:z.map(({wf,...v})=>v),bothWeak:hi(dual),includingTrueReducedAnnular:hi(add(dual,I('.000000006409')))};
}
