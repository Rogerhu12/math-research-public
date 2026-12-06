import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,cd,ep,upper}=pairedFieldPrimitives(),mul=(x,y)=>cd(x*y,ONE),divide=(x,y)=>{if(y<=0n)throw Error('zero lower margin');return cd(x*ONE,y);};
const up=x=>{if(!Number.isFinite(x)||x<0)throw Error('finite nonnegative source bound required');return as(x)[1];};
/* All source norms refer to the same real canonical finite angular units.
 * T0 is an actual selected local trial transfer, with any finite arithmetic
 * error included in exponentialError.  B0=(T0_12)/h is signed and invertible.
 * Inputs A0,C0,D0 and inverseB0 bound the norms of its four scaled blocks
 * (using B0 inverse in place of its direct bound). */
export function priceLocalVariationalPort(parameters){
 const {width,hamiltonBound,instantDeviation,averageDeviation,exponentialError,
  A0,inverseB0,C0,D0}=Object.fromEntries(Object.entries(parameters).map(([k,x])=>[k,up(x)]));
 const widthLower=as(parameters.width)[0];if(widthLower<=0n)throw Error('positive element width required');
 const e=averageDeviation+mul(instantDeviation,ep(mul(width,hamiltonBound))[1]-ONE)+divide(exponentialError,widthLower);
 const loss=mul(inverseB0,e);if(loss>=ONE)throw Error('no local block inverse bound');
 const newB=divide(inverseB0,ONE-loss),oldP=mul(inverseB0,ONE+A0),deltaP=mul(newB,mul(e,oldP+ONE)),newP=oldP+deltaP;
 /* In x=(y_left,Delta), Delta=(y_right-y_left)/h, p_left=B^-1(Delta-A y_left).
  * |x_j|<=|x| for either component.  End flux increment/h=C y_left+D p_left.
  * h-normalized energy uses only p_left and this increment. */
 const incrementChange=e+mul(e,newP)+mul(D0,deltaP);
 const energyChange=deltaP+mul(ONE+width,incrementChange);
 return {stepErrorDividedByWidth:upper(e),trialPressureUpper:upper(oldP),trueLocalInverseUpper:upper(newB),pressureChange:upper(deltaP),energyErrorPerUnitNodalNorm:upper(energyChange),sourceUpperC:upper(C0)};
}
