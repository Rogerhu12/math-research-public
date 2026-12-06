import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const P=(...a)=>a.reduce(mul,U),S=(...a)=>a.reduce(add,Z),hi=q=>toFloat(q)[1],lo=q=>toFloat(q)[0];
const c=I('8.959390e-11'),nu=I('7.860204e-10'),kap=I('5.019300e-14'),R=I(20000000),N=add(U,R);
const w2=I('2.966'),K=I('2.477'),xc=I('15.677'),M=I('1.141'),C=I('7.525'),p=I('1.511'),a=I('.512'),S0=add(sq(p),sq(a));
const posx=I('.24325'),Wfloor=I('.5689'),Wup=I('7.002'),F0=I('2.80e-8');
function tube(k){
 const n=mul(k,nu),q=mul(n,I('.313')),e=mul(n,I('1.108')),h=mul(n,I('10.45')),emu=exp(scale(q,2)),diff=sub(emu,U),
  dW=add(P(scale(k,2),c),mul(diff,S0)),dC=add(mul(diff,add(U,C)),P(emu,e,p)),Wlo=sub(Wfloor,dW),
  dF=S(mul(diff,S(U,xc,mul(K,Wup),F0)),diff,mul(emu,add(mul(e,add(mul(xc,p),P(I(2),M,a))),mul(sq(e),S0))),mul(K,dW),mul(h,add(Wup,dW)));
 return {dW,dC,Wlo,emu,F:mul(emu,add(F0,dF))};
}
const b=tube(U),t=tube(N),rel=div(add(b.dC,t.dC),sub(posx,b.dC)),factor=div(U,sub(U,rel)),
 ceiling=div(P(w2,t.emu,factor,t.F),mul(t.Wlo,sqrt(t.Wlo))),rem=div(ceiling,mul(R,sub(R,U))),
 ratio=div(b.dC,sub(posx,b.dC)),volReset=mul(I('7.608e-9'),ratio),T=I('11.970'),volume=mul(sqrt(T),rem),
 capMoved=P(sqrt(I(2)),I('1.000008'),c,add(mul(I('.227'),I('.000167')),mul(I('1.1'),I('4e-10')))),
 capDerivative=P(sqrt(I(2)),I('1.000008'),c,I('.23'),I('.000161')),
 total=S(I('2.251637e-11'),I('1e-15'),volume,volReset,capMoved,capDerivative);
if(t.Wlo[0]<=0n||t.dC[1]>=posx[0]||rel[1]>=U[0])throw Error('complex parameter continuation reaches branch');
console.log(JSON.stringify({complexRadius:20000000,minReW:lo(t.Wlo),minReNegativeBtt:lo(sub(posx,t.dC)),strongAnalyticCeiling:hi(ceiling),
 normalizedStrongSecondRemainder:hi(rem),realVolumeRemainderL2:hi(volume),oldStrongToSignedFactorCost:hi(volReset),
 actualCapMove:hi(capMoved),constantCapColumn:hi(capDerivative),allAngularResidualAfterThreeExplicitDirections:hi(total),
 barePartNorm:hi(add(mul(sqrt(T),c),kap)),responseErrorM3:hi(mul(I('4690.576'),total)),responseErrorM7:hi(mul(I('3091.614'),total))},null,2));