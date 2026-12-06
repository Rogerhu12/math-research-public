import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const P=(...x)=>x.reduce(mul,U),S=(...x)=>x.reduce(add,Z),up=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
export function actualLockedRotationCovector(){
 const d=I('.00000000008959390'),L=I('3.12'),w=I('1.722'),wlo=I('.9987'),W=I('.63157'),C=I('.38823'),m=sqrt(I('9.543')),J=div(U,mul(W,sqrt(W))),P0=I('1.511'),A=I('.512'),M=I('1.141'),u=I('1.001'),v=I('2.213'),
  db=div(m,P(wlo,C,sqrt(W))),dA=P(m,J,add(A,div(mul(P0,M),C))),b0=P(w,m,J),b1=add(mul(u,db),P(m,P0,J)),b2=div(P(m,J,P0,M),C),dB=sqrt(S(sq(b0),sq(b1),sq(b2))),
  ob=I('.63234425'),Omax=mul(I('2.966'),I('7.525')),sl=S(I('24.582827'),P(d,dB,exp(I('1.056490')),sqrt(div(mul(scale(L,2),Omax),P(ob,ob,ob))))),
  Kscalar=mul(sl,exp(P(I('1.5'),L,dA,d))),metric=(g,du,old)=>{
   const Breg=add(P(du,w,P0,db),P(I(2),g,add(P(w,m,add(div(U,sqrt(W)),mul(v,J))),mul(sq(w),db)))),
   integ=P(L,d,Breg,exp(I('.829237')),div(U,ob));
   return mul(add(mul(old,add(U,div(d,W))),integ),exp(P(L,dA,d)));
  },Km=[metric(I('1.234'),mul(I('13.261'),w),I('2681.419')),metric(U,I('4.2'),I('309.713415'))],
  H=I('3.352917'),H32=mul(H,sqrt(H)),piHi=I('3.1415926535897932384630'),piLo=I('3.1415926535897932384626'),
  minC=scale(I('.84620892'),2,3),maxC=scale(I('2.21134513'),2,3),rad=mul(Kscalar,H32),ra=mul(H,Km[0]),rl=mul(H,Km[1]);
 const head=sqrt(add(sq(rad),sq(scale(ra,1,16)))),inv=I('3091.614'),
 lowReturn={};for(const [first,edge] of [[1120,'.0000003694490314'],[1575,'.000000000176932459'],[2049,'6.157916e-14'],[4097,'7.029494e-29']])lowReturn[first]=up(P(head,inv,I(edge)));
 return {headRowBound:up(head),lowReturn,sameInput:true,maxSpeedShiftDerivative:up(db),maxFluxLogChangeDerivative:up(dA),maxScalarCoefficientChangeDerivative:up(dB),physicalVolumeScalar:up(Kscalar),physicalVolumeEta:up(Km[0]),physicalVolumeLambda:up(Km[1]),trueBaseDensityMax:up(H),trueWeightL2:up(H32),angularRadianPerScalarH1:up(rad),angularRadianPerUnitEta:up(ra),angularRadianPerUnitLambda:up(rl),absoluteRadianPerConstant:[lo(minC),up(maxC)],dimensionlessPerConstant:[lo(div(I('.84620892'),piHi)),up(div(I('2.21134513'),piLo))],constantEliminationPerH1:up(div(rad,minC)),constantEliminationPerEta:up(div(ra,minC)),constantEliminationPerLambda:up(div(rl,minC))};
}
if(import.meta.url===`file://${process.argv[1]}`) console.log(JSON.stringify(actualLockedRotationCovector(),null,2));