// R544: complete raw-to-natural interface at the actual R540 double locks.
// All angular output modes of the genuine R484 caps are retained.
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U);
const hi=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
const assert=(p,m)=>{if(!p)throw Error(m);};
export function priceR544(){
 const wMax=I('1.723'),Wmax=I('4.426'),Wmin=I('.6315'),bmin=I('.388');
 const F=I('2.012546e-8'),mixed=I('1.142'),uEnd=I('.38956');
 const error=prod(I('5.75'),F,sum(div(I('1.001'),sq(bmin)),div(prod(wMax,I('1.512')),mul(bmin,Wmin))));
 const northLoss=sum(error,mul(sq(div(mixed,bmin)),log(div(wMax,I('1.54')))),
  div(mul(Wmax,sq(uEnd)),prod(I(2),sq(bmin),sq(I('1.54')))));
 const q=I('2.849424e-12'),qp=I('2.047814e-11'),qa=I('2.436718e-12');
 const weight=exp(mul(I(7),log(I('1.01')))),st=mul(weight,sqrt(I(15))),sa=mul(weight,sqrt(I(14)));
 const meanT=div(q,sq(I('2.09'))),iv=div(U,sub(U,I('.00080284'))),chartInv=div(U,sub(U,I('.010847')));
 const perp=div(sqrt(I(10)),mul(I(3),I('.13')));
 const cap=(side,wLow,wHigh,rhoRatioLow,rhoRatioHigh,traceLimit,oldTraceT,centerLow,centerHigh,base0,base1,astar,lc,ground,action,length)=>{
  const wl=I(wLow),wh=I(wHigh),rl=I(rhoRatioLow),rh=I(rhoRatioHigh),rhoL=mul(wl,rl),rhoH=mul(wh,rh);
  const angularQ=prod(sa,wh,qa),annularP=prod(st,wh,qp),angular2Q=mul(I(21),angularQ);
  const inputU=div(angular2Q,prod(wl,rhoL,I('2.09')));
  const centerXi=mul(iv,sum(meanT,mul(I('.000426'),inputU))),centerMove=mul(I('2.12'),centerXi);
  const curvatureMove=sum(mul(chartInv,inputU),mul(I('.003000411'),centerXi));
  const curvatureTotal=sum(mul(I(oldTraceT),chartInv),curvatureMove);
  assert(curvatureTotal[1]<I(traceLimit)[0],side+' actual cap angular chart');
  assert(sub(I(centerLow),centerMove)[0]>I('2.1031')[1],side+' current true center lower');
  assert(add(I(centerHigh),centerMove)[1]<I('2.104')[0],side+' current true center upper');
  const polarFactor=prod(wh,rhoH,I('2.12'));
  const polarMean=prod(div(polarFactor,I('.9997')),sum(mul(I('1.001'),meanT),mul(I('.0141'),inputU)));
  const polarRemainder=prod(polarFactor,sum(mul(I('.0431'),inputU),mul(I('.00027'),meanT)));
  const polarNormal=sum(polarMean,angularQ,div(polarRemainder,I(3))),polarAngular=sum(angular2Q,polarRemainder);
  const Delta0=sum(I(base0),div(add(annularP,polarNormal),sq(wl)));
  const Delta1=sum(I(base1),div(add(mul(I(21),annularP),polarAngular),sq(wl)));
  const A=I(traceLimit),d=I('2.1031'),D=mul(I('.000343201'),A),z=mul(I('1.013'),A),B=mul(I('1.0315'),A);
  const L=sum(A,D,mul(z,D),div(mul(B,add(U,D)),I(3)));
  const h=sum(div(sum(div(wh,d),prod(rhoH,sum(U,mul(I('.013'),A),mul(A,D)))),I('.9997')),
    div(mul(rhoH,L),I(8)),div(prod(rhoH,B,add(U,D)),I(3)));
  const pc=mul(I('2.104'),h);assert(pc[1]<I('.08')[0],side+' true current normal slope');
  const inv=div(U,mul(d,sub(U,D))),dP=mul(wh,Delta0);
  const tW=mul(sum(prod(I(2),I('.08'),dP),sq(dP)),sq(inv));
  const tB=div(Delta0,prod(d,sub(U,D),rl,sub(U,z)));
  const fac=div(U,prod(sub(U,tW),sqrt(sub(U,tW))));
  const m=sub(mul(fac,add(U,tB)),U);
  const n=prod(inv,sq(inv),fac,add(Delta1,mul(Delta0,div(B,sub(U,z)))));
  const capD=prod(rh,add(U,z),sq(inv));
  const dc0=div(prod(I('1.001'),wh,rhoH),mul(I('.9997'),d)),dc1=div(prod(I('.00027'),wh,rhoH),d);
  const raw=mul(I(8),add(mul(m,I(lc)),n)),rawMean=prod(m,capD,sum(dc0,div(dc1,I(3))));
  const Qcut=div(prod(wl,rl,sub(U,z),sub(U,tB)),sqrt(add(U,tW)));
  const trace0=div(prod(I(length),wMax,Wmax,exp(action)),prod(Qcut,sq(I(ground))));
  const delta=mul(sum(mul(raw,sqrt(perp)),mul(rawMean,sqrt(trace0))),sqrt(add(trace0,perp)));
  const transfer=div(delta,sub(U,delta));
  assert(delta[1]<I('.06')[0],side+' complete zero-turn Neumann contraction');
  assert(mul(I('1.024'),I(astar))[1]<I(lc)[0],side+' full natural cap norm');
  return {side,analyticNormFromPointwise:{all:hi(st),meanFree:hi(sa)},
   angularInput:hi(inputU),centerMove:hi(centerMove),curvatureChange:hi(curvatureMove),curvatureTotal:hi(curvatureTotal),
   annularNormalChange:hi(annularP),polarNormalChange:hi(polarNormal),polarAngularNormalChange:hi(polarAngular),
   currentPolarSlope:hi(pc),p0:hi(Delta0),p1:hi(Delta1),
   angularMultiplier:hi(m),derivativeMultiplier:hi(n),capD:hi(capD),
   constantMeanDerivative:hi(dc0),constantAngularDerivative:hi(dc1),
   fullRaw:hi(raw),constantRaw:hi(rawMean),Qbridge:lo(Qcut),logJacobianLoss:hi(action),
   zeroTurnL2Squared:hi(trace0),nonmeanTraceSquared:hi(perp),relativeRaw:hi(delta),rawVersusNaturalPoissonExcess:hi(transfer)};
 };
 return {scope:'actual R540 q_3 and q_7; all angular orders, whole genuine cap and all intermediate modes',
  baseState:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
  currentPositiveF:hi(F),caps:[
   cap('south','.01831563','.01831565','.998','.998','.00120','.001181174','2.10317548','2.10317550',
    '.000068764247','.000106352377','.2257','.232','.402',error,'4.672'),
   cap('north','.0097332741','.0097333034','.6343','.634689','.000142','.000139510','2.10326932','2.10326933',
    '.000007193740','.000007973326','.1436','.148','.232',northLoss,'5.75')]};
}
if(typeof process!=='undefined'&&process.argv?.[1]?.endsWith('.mjs'))console.log(JSON.stringify(priceR544(),null,2));
