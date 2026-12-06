import {I,U,Z,fromFloat,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const S=(...q)=>q.reduce(add,Z),P=(...q)=>q.reduce(mul,U),up=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
export function frozenPhysicalBorder(){
 const e=I('.00001'),cm=I('.00000002394898673'),nu=I('.0000002040833'),q=mul(nu,I('.312483')),grad=exp(scale(q,2)),phase=I('.0055'),Cb=I('.38823342'),Cs=I('.388'),Cc=I('.2432'),w=I('1.723'),u=I('1.002'),
  dx=div(mul(grad,e),Cs),weight=mul(mul(grad,e),add(div(u,Cs),div(U,scale(mul(Cc,phase),4)))),
  LD=div(I(2),phase),dv=mul(w,I('.512')),Rang=add(scale(LD,1,2),div(scale(dv,2),I('.5873'))),
  dc=I('.00022001'),dW=I('.0001201'),wc=add(scale(cm,2),mul(sub(grad,U),add(sq(I('1.511')),sq(I('.512'))))),
  stateR=add(scale(div(add(dW,wc),I('.63144')),1,2),scale(div(add(cm,e),I('.5873')),2)),
  lrel=div(dc,sub(Cb,dc)),L=S(weight,mul(add(LD,Rang),dx),scale(add(e,q),2),stateR,lrel),
  z=I('1.99948'),zd=I('.360958'),err=add(mul(z,sub(exp(L),U)),P(exp(L),zd,dx)),zall=mul(z,exp(L)),kspan=mul(I('.000098'),zall),
  profileToOld=add(err,mul(z,sub(exp(I('.000137')),U))),measure=I('2.090094'),divX=I('2.00153'),pair=sub(I('2.2611'),P(measure,divX,profileToOld)),
  field=add(I('.000053461625'),I('.000004339902')),eta=add(I('.000139916220'),I('.000000000008150')),kw=I('.000008652355'),whole=sqrt(S(sq(field),sq(eta),sq(kw))),inv=[I('4678.08'),I('3086.18')].map(a=>up(div(a,sub(U,mul(a,whole)))));
 return {realDisplacement:up(dx),flowLogWeight:up(weight),logCSpatial:up(LD),logRSpatial:up(Rang),pointLogRChange:up(stateR),logGeometricRatio:up(L),profileDifference:up(err),absoluteEffectiveProfile:up(zall),curvaturePinch:up(kspan),differenceFromComparedR503Profile:up(profileToOld),actualPairingLower:lo(pair),lockedWeakOperatorChange:up(whole),lowInverse:inv};
}
if(import.meta.url===`file://${process.argv[1]}`) console.log(JSON.stringify(frozenPhysicalBorder(),null,2));