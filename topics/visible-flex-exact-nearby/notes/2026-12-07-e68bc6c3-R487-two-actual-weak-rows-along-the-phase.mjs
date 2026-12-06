import {I,U,Z,rat,add,sub,mul,div,sq,sqrt,exp,abs,max,min,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sym=x=>[-x,x];
function smoothWeight(X){
 const c=I(32),r=rat(32n,31n),u=mul(c,r),tail=exp(I(-28)),v1=mul(tail,sq(u)),v2=mul(tail,add(sq(sq(u)),add(scale(sq(u),2),scale(mul(sq(u),u),2))));
 if(X[1]<=rat(1n,32n)[1]||X[0]>=rat(31n,32n)[0])return [[0n,tail[1]],sym(abs(v1)),sym(abs(v2))];
 const q=div(U,mul(X,sub(U,X))),p=exp(sub(I(4),q)),z=sub(U,scale(X,2)),q2=sq(q),term=mul(z,q2);
 return [p,mul(p,term),mul(p,sub(sub(sq(term),scale(q2,2)),scale(mul(sq(z),mul(q,q2)),2)))];
}

const sum=(...q)=>q.reduce(add),prod=(...q)=>q.reduce(mul),upper=q=>[abs(q),abs(q)],K=sq(I('.998')),W=I('.63157593'),r2=I('4.4311'),F0=I('.000000001884828'),axis=I('2.105'),slope=I('.000022976836'),P=I('1.511'),A=I('.512'),S=add(sq(P),sq(A)),Tsum=I('15.677'),M=I('1.141');
export function priceTwoRows(cmax,nuMax,n=1024,{terminalRadius=false}={}) {
 if(n!==1024)throw Error("the directed collar transfer fixes 1024 closed cells");
 const c=I(cmax),v=I(nuMax),len=I('2.45'),step=scale(len,1,n),u0=sqrt(sub(U,K)),north=add(U,u0);
 let second=Z,mixed=Z,weight=Z;
 for(let j=0;j<n;j++){
  const x=[rat(BigInt(j),BigInt(n))[0],rat(BigInt(j+1),BigInt(n))[1]],t=add(I('-2.5'),mul(len,x)),[b,bt,btt]=smoothWeight(x),
   z=mul(sub(U,u0),exp(scale(t,2))),u=div(sub(north,z),add(north,z)),w2=div(sub(U,sq(u)),K),w=sqrt(w2),k=mul(K,w2),
   d=upper(mul(w2,b)),e=upper(mul(w,add(mul(scale(u,2),b),div(bt,len)))),
   h=upper(add(mul(sub(scale(sq(u),4),scale(k,2)),b),add(div(mul(scale(u,4),bt),len),div(btt,sq(len))))),
   E=exp(prod(I(2),v,d)),we=mul(sub(E,U),S),wlo=sub(sub(W,scale(c,2)),we),whi=sum(r2,scale(c,2),we),
   w1=prod(I(2),d,E,S),wss=prod(I(2),d,w1),
   a=sum(mul(K,r2),F0,Tsum,U),b1=mul(e,add(mul(P,Tsum),prod(I(2),M,A))),b2=mul(sq(e),S),
   q0=sum(a,mul(v,b1),mul(sq(v),b2)),q1=add(b1,prod(I(2),v,b2)),km=add(K,mul(v,h)),
   d1=sum(mul(E,sum(prod(I(2),d,q0),q1,scale(d,2))),mul(h,whi),mul(km,w1)),
   d2=sum(mul(E,sum(prod(I(4),sq(d),q0),prod(I(4),d,q1),scale(b2,2),scale(sq(d),4))),prod(I(2),h,w1),mul(km,wss)),
   d0=sum(F0,prod(I(2),K,c),mul(v,d1)),wr=div(w1,wlo),common=div(prod(step,axis,upper(w2)),mul(wlo,sqrt(wlo))),
   dd=sum(d2,prod(I(3),d1,wr),mul(d0,add(scale(div(wss,wlo),3,2),scale(sq(wr),15,4)))),
   dc=sum(scale(h,2),scale(div(d1,wlo),3),prod(I(3),km,wr),scale(div(mul(d0,wr),wlo),15,2));
  second=add(second,mul(common,dd));mixed=add(mixed,mul(common,dc));weight=add(weight,mul(step,upper(w2)));
 }
 const d=I('.312483'),e=I('1.107'),E=exp(prod(I(2),v,d)),epsC=div(add(mul(sub(E,U),I('8.525')),prod(E,v,e,P)),I('.38823342')),
  epsW=div(add(mul(sub(E,U),S),scale(c,2)),W),vRatio=div(U,sub(U,div(scale(c,2),W))),
  factor=prod(E,add(U,epsC),add(U,epsW),sq(vRatio)),B=sub(I('1.13737218'),mul(I('4.001'),sub(factor,U))),
  R=prod(I('4.001'),r2,E,add(U,epsC),sq(add(U,epsW)),sq(vRatio)),
  wd=div(prod(I(2),d,E,S),mul(W,sub(U,epsW))),
  cd=div(prod(E,sum(prod(I(2),d,I('8.525')),prod(I(2),d,v,e,P),mul(e,P))),mul(I('.38823342'),sub(U,epsC))),
  Bp=prod(I('4.001'),factor,sum(scale(d,2),scale(wd,1,2),cd)),Rp=mul(R,sum(scale(d,2),scale(wd,2),cd)),
  wmin=sub(W,scale(c,2)),area=prod(I('2.966'),I('11.970')),Kall=I('2.477'),
  A_cc=div(prod(axis,area,sum(prod(I(12),Kall),scale(div(add(F0,prod(I(2),Kall,c)),wmin),15))),prod(sq(wmin),sqrt(wmin))),
  capL=sum(prod(I('.3'),I('.0002')),prod(I('1.426'),I('.000000000202'))),
  cSlope=sum(I('.000174515'),prod(I(2),axis,capL),scale(mul(A_cc,c),1,2)),
  a0=sum(I('.0000000000000002105886'),mul(c,cSlope)),a1=add(slope,mul(c,mixed)),
  abound=sum(a0,mul(v,a1),scale(mul(second,sq(v)),1,2)),kap=div(abound,B),kp=div(sum(a1,mul(second,v),mul(kap,Bp)),B),
  area0=terminalRadius?add(I('.000000000004896412'),prod(I('2.105'),sq(I('2.105')),add(I('.000000000000846263'),I('.00000000000004828840')))):I('.0000000002772926'),
  mean0=add(area0,mul(c,add(I(4),prod(I('.3'),axis,axis,axis,I('.0002'))))),
  speed=I('.473974'),margin=sub(mul(v,speed),add(mean0,mul(kap,R))),
  mono=sub(speed,add(mul(kp,R),mul(kap,Rp))),
  nuStar=div(add(mean0,div(mul(a0,R),B)),mono);
 return Object.fromEntries(Object.entries({scalarRange:c,positiveMetricRange:v,integralSupportWeight:weight,axialMetricSecond:second,axialScalarMetricMixed:mixed,axialAnnularScalarSecond:A_cc,axialBaseScalarSlope:cSlope,axialMetricSlopeAtZero:a1,axialMultiplierMin:B,areaMultiplierMax:R,areaAtZero:mean0,multiplierMax:kap,multiplierDerivativeMax:kp,oppositeFaceMargin:margin,decreasingLower:mono,nuRootByDerivative:nuStar}).map(([k,q])=>[k,toFloat(q)]));}

if(typeof process!=='undefined' && process.argv[1]?.endsWith('two-actual-weak-rows-along-the-phase.mjs')){
 const rows=[['.00000001','.0000001'],['.00000004465','.0000004'],['.0000001','.0000009']];
 console.log(JSON.stringify(rows.map(pair=>priceTwoRows(...pair)),null,2));
}
