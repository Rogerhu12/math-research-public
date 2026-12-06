import {I,U,Z,rat,add,sub,mul,div,sq,sqrt,exp,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function machinPi(){
 function atan(q){const x=rat(1n,BigInt(q)),xx=sq(x);let y=x,s=Z;for(let j=0;j<47;j++){const t=scale(y,1,2*j+1);s=(j%2?sub:add)(s,t);y=mul(y,xx);}const tail=scale(y,1,95);return [s[0]-tail[1],s[1]];}return sub(scale(atan(5),16),scale(atan(239),4));
}
export function physicalOddKAMGate(radius='.0006'){
 const r=I(radius),g=I('.09615'),pi=machinPi(),s=scale(r,1,3),
  d0=div(pi,mul(sqrt(I(6)),g)),d1=div(pi,mul(sqrt(I(2)),g)),eps=div(sq(s),scale(d1,16));
 if(r[0]<=0n||s[1]>U[0])throw Error('positive radius bounded by 3 required');
 let q=rat(1n,2n),qsum=Z;for(let j=0;j<6;j++){qsum=add(qsum,q);q=sq(q);}qsum=add(qsum,div(q,sub(U,q)));
 const out=scale(qsum,1,8),inC=mul(out,add(U,div(U,d1))),
  upperExp=x=>toFloat(exp(x))[1],lowerProduct=x=>toFloat(sub(U,x))[0];
 if(upperExp(inC)>=7/6||upperExp(out)>=7/6||toFloat(div(d0,scale(d1,16)))[1]>=1/16)throw Error('inverse or output launch strip');
 return {alpha:'(-1114+3 sqrt(3))/1693',normalizedRadius:radius,gamma:.09615,
  cohomologyValueNumerator:toFloat(d0)[1],cohomologyDerivativeNumerator:toFloat(d1)[1],
  sufficientWholeComplexEvenDefect:toFloat(eps)[0],measurableFinalStrip:toFloat(scale(r,1,7))[0],limitingDefectStrip:toFloat(scale(r,1,6))[0],
  realOutputDerivativeMultiplier:[lowerProduct(out),upperExp(out)],realInputDerivativeMultiplier:[lowerProduct(inC),upperExp(inC)],
  complexOutputDerivativeDistanceFromOne:toFloat(sub(exp(out),U))[1],complexInputDerivativeDistanceFromOne:toFloat(sub(exp(inC),U))[1]};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-locked-odd-supremum-kam.mjs'))console.log(JSON.stringify(physicalOddKAMGate(),null,2));