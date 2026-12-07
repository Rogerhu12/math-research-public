// Full normalized half-density pullbacks between the two true physical circles.
import {I,U,add,sub,mul,div,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function priceModeratePrincipalHeads() {
  const eps=I('3.392e-9'),wide=I('2.491e-7'),R=I('.00250');
  const derivative=div(mul(mul(exp(U),eps),log(div(wide,eps))),R);
  const real=mul(I('1.00002714'),eps);
  const d=div(add(mul(I('1.00002714'),derivative),mul(I('.05404'),mul(eps,I('1.000055')))),I('.99997286'));
  const lower=sqrt(sub(U,d)),amplitude=div(d,add(U,lower));
  const heads=[13,46,1120,1575,4096,6144,8192,16384].map(J=>{
    const whole=div(scale(add(amplitude,scale(real,J)),2),lower);
    return {J,fullOutput:toFloat(whole)[1],compressedHalfWeighted:toFloat(scale(whole,J))[1]};
  });
  return {positiveOrReflectedSingleFoot:{supremum:toFloat(real)[1],firstDerivativeDifference:toFloat(d)[1]},heads};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('moderate-principal-heads.mjs'))console.log(JSON.stringify(priceModeratePrincipalHeads(),null,2));
