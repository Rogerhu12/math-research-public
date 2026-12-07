// Complete full-mode raw polar response at the R556 nonlinear four-mode zero.
// All angular output modes of the genuine R484 caps are retained.
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U);
const hi=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
const assert=(p,m)=>{if(!p)throw Error(m);};
export function priceR559(){
 const wMax=I('1.724'),Wmax=I('4.427'),Wmin=I('.6315'),bmin=I('.388');
 const F=I('.000064895'),mixed=I('1.142'),uEnd=I('.38956');
 const error=prod(I('5.75'),F,sum(div(I('1.001'),sq(bmin)),div(prod(wMax,I('1.513')),mul(bmin,Wmin))));
 const northLoss=sum(error,mul(sq(div(mixed,bmin)),log(div(wMax,I('1.54')))),
  div(mul(Wmax,sq(uEnd)),prod(I(2),sq(bmin),sq(I('1.54')))));
 const q=I('2.849424e-12'),qp=I('2.047814e-11'),qa=I('2.436718e-12');
 const weight=prod(I('1.01'),I('1.01'),I('1.01')),st=mul(weight,sqrt(I(7))),sa=mul(weight,sqrt(I(6)));
 const energy=I('2.135727e-9'),iv=div(U,sub(U,I('.00080284'))),chartInv=div(U,sub(U,I('.010847')));
 const perp=div(sqrt(I(10)),mul(I(3),I('.13')));
 const cap=(side,wLow,wHigh,rhoRatioLow,rhoRatioHigh,traceLimit,oldTraceT,centerLow,centerHigh,base0,base1,astar,lc,ground,action,length)=>{
  const wl=I(wLow),wh=I(wHigh),rl=I(rhoRatioLow),rh=I(rhoRatioHigh),rhoL=mul(wl,rl),rhoH=mul(wh,rh);
  // The four entries bound normalized L2 trace quantities p,a,Y,Z before the R556 factor two.
  // They appear in polarDirectionalRows(...).cut of the R539 outer-polar Green calculation.
  const jet=(side==='south'?['.59891714e-7','.30954569e-7','.92863707e-7','.97199893e-7']:
     ['.52011703e-7','.33236510e-7','.99709530e-7','1.00594822e-7']).map(I);
  const G=side==='north'?div(mul(I('1.235'),energy),I(16)):Z;
  const dilation=exp(mul(I(2),G)),shift=sub(dilation,U);
  const change=(j,c,old)=>sum(prod(dilation,sum(j,prod(I(2),sq(wh),c))),mul(shift,old));
  const originalInput=prod(I('.00297'),wh,rhoH,I('2.12'));
  const angularQ=change(prod(sa,wh,qa),mul(sa,jet[1]),mul(I('.5'),originalInput));
  const angular2Q=change(prod(I(9),sa,wh,qa),mul(sa,jet[2]),mul(I('1.5'),originalInput));
  const annularP=change(prod(st,wh,qp),mul(st,jet[0]),add(mul(I('.08'),wh),prod(sq(wh),I(base0))));
  const annularAngular=change(prod(I(9),st,wh,qp),mul(sa,jet[3]),prod(sq(wh),I('1.001')));
  const meanT=div(sum(mul(dilation,add(q,mul(I('1.000008'),energy))),mul(shift,I('2.21212'))),sq(I('2.09')));
  const inputU=div(add(angular2Q,angularQ),prod(wl,rhoL,I('2.09')));
  const centerXi=mul(iv,sum(meanT,mul(I('.000426'),inputU))),centerMove=sum(mul(I('2.12'),centerXi),mul(I('2.12'),sub(exp(G),U)));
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
  const Delta1=sum(I(base1),div(add(annularAngular,polarAngular),sq(wl)));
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
  assert(delta[1]<I('.10')[0],side+' complete zero-turn Neumann contraction');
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
 return {scope:'R556 actual nonlinear four-mode zero with prescribed irrational rotation; both genuine raw caps, all angular orders and all intermediate modes',
  baseState:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
  currentPositiveF:hi(F),caps:[
   cap('south','.01831563','.01831565','.998','.998','.001202','.001181174','2.10317548','2.10317550',
    '.000068764247','.000106352377','.2258','.232','.402',error,'4.672'),
   cap('north','.009733273','.009733305','.63429','.63470','.000144','.000139510','2.10326932','2.10326933',
    '.000007193740','.000007973326','.1437','.148','.232',northLoss,'5.75')]};
}
if(typeof process!=='undefined'&&process.argv?.[1]?.endsWith('R556-raw-polar-response.mjs'))console.log(JSON.stringify(priceR559(),null,2));
