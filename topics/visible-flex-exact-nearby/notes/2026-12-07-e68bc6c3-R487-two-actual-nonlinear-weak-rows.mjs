import {I,U,add,sub,mul,div,scale,sqrt,sq,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function twoNonlinearWeakRows(){
 const sum=(...a)=>a.reduce(add),prod=(...a)=>a.reduce(mul),r=I('.2'),d=I('.312483'),mp=I('1.1070'),mpp=I('10.45'),p=I('1.511'),a=I('.512'),C=I('7.525'),Cm=I('.38823342'),X=I('8.152'),M=I('1.141'),K=I('2.477'),w2=I('1.005'),W=I('.63157593'),v2=I('4.4311'),Umax=I('2.105'),length=I('2.45'),t=I('.000000002'),slope=I('.000022976836'),f0=I('.0000000000000002105886'),
  norm=add(sq(p),sq(a)),E=exp(prod(I(2),r,d)),err=sub(E,U),diffW=mul(err,norm),Wmin=sub(W,diffW),Wmax=add(v2,diffW),
  Xr=sum(X,mul(err,add(U,X)),prod(E,r,mp,p)),Cr=sum(C,mul(err,add(U,C)),prod(E,r,mp,p)),Mr=prod(E,add(M,prod(r,mp,a))),
  Fr=sum(mul(Xr,Cr),sq(Mr),prod(E,add(K,mul(r,mpp)),Wmax)),maximum=div(prod(length,Umax,w2,E,Fr),mul(Wmin,sqrt(Wmin))),
  ratio=div(t,r),quad=div(maximum,prod(sq(r),sub(U,ratio))),
  // Derivative of the coefficient tail of the Taylor series, from degree two on.
  primeTail=div(prod(maximum,t,sub(I(2),ratio)),prod(sq(r),sq(sub(U,ratio)))),
  E0=exp(prod(I(2),t,d)),epsE=sub(E0,U),epsW=div(mul(epsE,norm),W),
  epsC=div(add(mul(epsE,add(U,C)),prod(E0,t,mp,p)),Cm),
  epsB=sub(prod(E0,add(U,epsW),add(U,epsC)),U),
  axDen=sub(I('1.13737218'),mul(I('4.001'),epsB)),rK=prod(I('71.006041'),E0,add(U,epsC)),
  // Uniform relative derivatives at |nu|<=t, estimated in absolute logarithmic value.
  wdot=div(prod(I(2),d,E0,norm),mul(W,sub(U,epsW))),
  cdot=div(prod(E0,sum(prod(I(2),d,add(C,U)),prod(I(2),d,t,mp,p),mul(mp,p))),mul(Cm,sub(U,epsC))),
  bdot=sum(scale(d,2),scale(wdot,1,2),cdot),
  bPrime=prod(I('4.001'),add(U,epsB),bdot),rkPrime=prod(rK,sum(scale(d,2),scale(wdot,2),cdot)),
  f=add(f0,add(mul(slope,t),mul(quad,sq(t)))),kap=div(f,axDen),
  kapPrime=div(sum(slope,primeTail,mul(kap,bPrime)),axDen),
  baseArea=add(I('.000000000004896412'),mul(prod(Umax,Umax,Umax),add(I('.000000000000846263'),I('.000000000028357894')))),
  margin=sub(mul(I('.198888282'),t),add(baseArea,mul(kap,rK))),
  monotone=sub(I('.198888282'),add(mul(kapPrime,rK),mul(kap,rkPrime)));
 return Object.fromEntries(Object.entries({complexParameterRadius:r,complexWLower:Wmin,complexAxialIntegrandIntegralUpper:maximum,axialQuadraticCharge:quad,axialDerivativeTail:primeTail,relativeMultiplierWeightError:epsB,axialMultiplierLower:axDen,meanMultiplierUpper:rK,axialMultiplierDerivativeUpper:bPrime,meanMultiplierDerivativeUpper:rkPrime,axialResidualUpper:f,multiplierUpper:kap,multiplierDerivativeUpper:kapPrime,completeAreaResidualAtZero:baseArea,oppositeFaceMargin:margin,strictDecreasingSlope:monotone}).map(([k,v])=>[k,toFloat(v)]));}
console.log(JSON.stringify(twoNonlinearWeakRows(),null,2));