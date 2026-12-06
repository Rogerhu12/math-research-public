// R519 proof and source inputs: ../results/R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md.
// Output: 2026-12-07-e68bc6c3-R487-raw-to-natural-polar-response-receipt.json.
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const sum=(...x)=>x.reduce(add,Z), product=(...x)=>x.reduce(mul,U);
const upper=x=>toFloat(x)[1], lower=x=>toFloat(x)[0];
function check(test,label){if(!test)throw Error(label);}
const lockedConstant=I('8.959391e-11'), nu=I('8e-10');
const wMax=I('1.723'), w2max=I('2.966'), Wmax=I('4.426'), Wmin=I('.6315');
const cMin=I('.388'), mixed=I('1.142'), uEnd=I('.38956');
const q=mul(nu,I('.313')), e=mul(nu,I('1.108')), h=mul(nu,I('10.45'));
const exponential=exp(mul(I(2),q)), eDef=sub(exponential,U), grad2=sum(sq(I('1.511')),sq(I('.512')));
const dW=sum(mul(I(2),lockedConstant),mul(eDef,grad2));
const f0=I('1.885e-9');
const F=mul(exponential,sum(f0,mul(eDef,sum(U,I('15.677'),mul(I('2.477'),I('4.425')),f0)),eDef,
 mul(exponential,sum(mul(e,sum(mul(I('15.677'),I('1.511')),product(I(2),I('1.141'),I('.512')))),mul(sq(e),grad2))),
 mul(I('2.477'),dW),mul(h,Wmax)));
check(F[1]<I('1e-7')[0],'shifted determinant');
const wTurn=mul(I('1.19166555'),exp(mul(I('.33434490'),sub(I('6.23092033'),I('5.44979217')))));
check(wTurn[0]>I('1.54')[1],'north turn radius');
const error=mul(mul(I('5.75'),F),sum(div(I('1.001'),sq(cMin)),div(product(wMax,I('1.512')),mul(cMin,Wmin))));
const northLog=sum(error,mul(sq(div(mixed,cMin)),log(div(wMax,I('1.54')))),
 div(mul(Wmax,sq(uEnd)),product(I(2),sq(cMin),sq(I('1.54')))));
const perp=div(sqrt(I(10)),mul(I(3),I('.13')));
const cap=(side,wLo,wHi,rhoRatioLo,rhoRatioHi,traceA,base0,base1,dc0,dc1,astar,lc,ground,action,range)=>{
 const w=I(wHi),wl=I(wLo),ratio=I(rhoRatioLo),ratioHi=I(rhoRatioHi),A=I(traceA),d=I('2.1031');
 const Delta0=sum(I(base0),div(product(lockedConstant,sum(I(dc0),div(I(dc1),I(3)))),sq(wl)));
 const Delta1=sum(I(base1),div(mul(lockedConstant,I(dc1)),sq(wl)));
 const D=mul(I('.000343201'),A),z=mul(I('1.013'),A),inv=div(U,mul(d,sub(U,D)));
 const dP=mul(w,Delta0),tW=mul(sum(product(I(2),I('.08'),dP),sq(dP)),sq(inv));
 const tB=div(Delta0,product(d,sub(U,D),ratio,sub(U,z)));
 const fac=div(U,product(sub(U,tW),sqrt(sub(U,tW))));
 const m=sub(mul(fac,add(U,tB)),U);
 const n=product(inv,sq(inv),fac,add(Delta1,mul(Delta0,div(mul(I('1.0315'),A),sub(U,z)))));
 const capD=product(ratioHi,add(U,z),sq(inv));
 const raw=mul(I(8),add(mul(m,I(lc)),n));
 const rawMean=product(m,capD,sum(I(dc0),div(I(dc1),I(3))));
 const Qcut=div(product(wl,ratio,sub(U,z),sub(U,tB)),sqrt(add(U,tW)));
 const trace0=div(product(I(range),wMax,Wmax,exp(action)),product(Qcut,sq(I(ground))));
 const delta=mul(sum(mul(raw,sqrt(perp)),mul(rawMean,sqrt(trace0))),sqrt(add(trace0,perp)));
 const transfer=div(delta,sub(U,delta));
 check(delta[1]<I('.11')[0],side+' contraction');
 check(div(mul(I('1.024'),I(astar)),I(lc))[1]<U[0],side+' conormal');
 return {side,p0:upper(Delta0),p1:upper(Delta1),angularMultiplier:upper(m),derivativeMultiplier:upper(n),capD:upper(capD),fullRaw:upper(raw),constantRaw:upper(rawMean),Qbridge:lower(Qcut),
  logJacobianLoss:upper(action),zeroTurnL2Squared:upper(trace0),nonmeanTraceSquared:upper(perp),relativeRaw:upper(delta),rawVersusNaturalPoissonExcess:upper(transfer)};
};
const result={proof:'../results/R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md',calculator:'2026-12-07-e68bc6c3-R487-raw-to-natural-polar-response.mjs',state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
 constantAbs:upper(lockedConstant),nuAbs:upper(nu),shiftedF:upper(F),northTurningRadiusLower:lower(wTurn),caps:[
 cap('south','.01831563','.01831565','.998','.998','.00120','.000068764247','.000106352377','.00015940','4.298e-8','.2257','.232','.402',error,'4.672'),
 cap('north','.0097332741','.0097333034','.6343','.634689','.000142','.000007193740','.000007973326','.00002863','7.719e-9','.1436','.148','.232',northLog,'5.75')]};
console.log(JSON.stringify(result,null,2));