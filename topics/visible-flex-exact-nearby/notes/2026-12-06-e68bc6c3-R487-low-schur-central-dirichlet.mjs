import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,as,ONE,one,add,mul,div,sub,sq,max,upper}=pairedFieldPrimitives();
function root(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const sqrt=x=>[root(x[0]*ONE),root(x[1]*ONE)+1n],lo=x=>Number(x[0])/2**128*(1-8e-15)-1e-16;
export function posteriorCentralRadial(report,shiftIndex){
 const r=report.gap[shiftIndex],m=report.angularModes;if(r.negativeLowerEnvelope!==r.negativeUpperEnvelope)throw Error('inertias do not agree');
 const err=Math.max(r.roundLower,r.roundUpper),gap=sub(mul(I(2),as(r.a)),div(as(err),as(r.lumpedMassLower))),c=I('.01348'),bd=as(Math.max(report.maxima.bd,report.maxima.bt,report.maxima.bv)),h=as(report.maxElement),
  q=div(mul(h,sqrt(I(1+9*m*m))),I(3)),v=sqrt(div(bd,c)),T2=add(one,add(mul(add(one,sq(q)),sq(v)),mul(I(2),mul(q,v)))),
  zz=div(add(one,sq(q)),c);if(gap[0]<=0n)throw Error('the posterior signed shifts still overlap');
 return {m,negative:r.negativeLowerEnvelope,shift:r.a,posteriorNodalH1GapLower:lo(gap),homogeneousExtensionNormSquaredUpper:upper(T2[1]),radialInverseInH1Upper:upper(zz[1]),wholeMeridionalDirichletInverseH1Upper:upper(add(div(T2,gap),zz)[1])};
}
