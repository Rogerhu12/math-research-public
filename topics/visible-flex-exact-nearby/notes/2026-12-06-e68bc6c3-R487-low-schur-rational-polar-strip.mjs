import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalPathPolarWiener} from './2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.mjs';
const {I,as,ONE,one,two,add,sub,div,mul,sq,ep,upper}=pairedFieldPrimitives();
const hi=x=>upper(x[1]),iv=(l,h)=>[I(l)[0],I(h)[1]],pt=x=>[x,x];
function root(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[root(x[0]*ONE),root(x[1]*ONE)+1n];
function power(a,n){let z=one;while(n){if(n%2)z=mul(z,a);n=Math.floor(n/2);if(n)a=sq(a);}return z;}
/* At very large exponents, the two factors must be multiplied before
 * taking integer powers: debited reciprocal factors never round to zero. */
function continuation(R,V,cut,degree,growth){
 const r=I('1.01'),a=as(.43),B=div(sub(V,mul(a,sq(r))),mul(r,sub(one,mul(a,V)))),ratio=div(R,V),
  split=power(div(R,r),cut),rest=div(mul(power(mul(B,power(ratio,2)),degree),power(ratio,cut+1-2*degree)),rt(sub(one,sq(ratio))));
 return add(split,mul(power(div(V,r),growth),rest));
}
export function widerActualPolarCharts(){
 return [0,1].map(side=>{const n=side===1,R=I(n?'1.0205':'1.01325'),v=I(n?'1.297':'1.332'),M=n?270:276,
  ratio=continuation(R,v,M,98,0),T0=I(n?'.000139511':'.001181175'),T=mul(ratio,T0),
  w=n?iv('.0097332741','.0097333034'):ep(I(-4)[0]),u=n?iv('.9999809303','.9999809304'):rt(sub(one,sq(mul(I('.998'),w)))),
  rho=n?rt(sub(one,sq(u))):mul(I('.998'),w),d0=n?iv('2.10326932','2.10326933'):iv('2.10317548','2.10317550'),
  old=mul(mul(pt(w[0]),mul(pt(rho[0]),pt(d0[0]))),mul(I('.042347'),div(I(n?'.00013950':'.00118117'),I('.989153')))),
  trial=pt(sub(mul(sq(w),I(n?'.000007973326':'.000106352376')),old)[1]),trialTheta=mul(trial,ratio),
  pp=physicalPathPolarWiener(side,null,{T,trialTheta});
  const capA=n?I('.143435'):I('.225624'),err=as(pp.trueDNRelativeToPrincipal),K=add(mul(add(capA,err),as(pp.rawConversionRelative)),as(pp.rawConversionMixed));
  const separated=[497,781,978,1119,1574,2048,4096].map(n0=>{const m=46,g=n0+1-m,q=div(one,R),e=power(q,g),d=power(q,4*m),
   sym=rt(add(one,mul(d,ep(div(I(2*m),I(g))[1])))),lift=rt(mul(I(3*g),ep(div(one,I(3*g))[1]))),
   fee=mul(mul(I('1.000016'),e),add(mul(rt(add(one,d)),err),mul(mul(sym,lift),K)));
   return {m,n:n0,weak:hi(fee),oneLoss:hi(mul(I(1+3*(n0+1)),fee))};
  });return {separated,weight:n?'1.0205':'1.01325',exteriorCircle:n?'1.297':'1.332',cutIndex:M,poleOrder:98,normContinuation:hi(ratio),trueScalarChartInput:hi(T),baseTrialAngularDefect:hi(trial),transportedTrialAngularDefect:hi(trialTheta),...pp};
 });
}
if(process.argv[1]?.endsWith('R487-low-schur-rational-polar-strip.mjs'))console.log(JSON.stringify(widerActualPolarCharts(),null,2));
