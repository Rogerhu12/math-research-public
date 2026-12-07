import {I,Z,U,add,sub,mul,div,sq,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {fileURLToPath} from 'node:url';
export function ambientHead() {
 const val=x=>toFloat(x)[1],sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U),hyp=(a,b)=>sqrt(add(sq(a),sq(b))),raw=I('2420.841'),gap=sub(div(U,raw),I('.00014865504')),
  iw=I('1.111'),w=I('1.724'),iw2=sq(iw),b=I('.387'),ib=div(U,b),u=I('1.002'),p=mul(I('1.515'),w),a=mul(I('.515'),w),L=I('2.82'),
  K=I('5.1'),X=I('8.37'),M=I('1.15'),C=I('7.54'),gs=I('1.235'),g1=I('13.262'),g2=I('2499.092'),c1=I('8.1'),
  invAngle=div(I(3),prod(I(2),I('.24'),I('.017'))),mAngle=div(mul(I(3),I('2.474')),I('.06365')),invTime=div(sum(mAngle,prod(u,add(X,C)),mul(K,p)),sq(b)),
  R=mul(iw2,ib),Ra=mul(iw2,invAngle),Rt=mul(iw2,sum(invTime,prod(I(2),u,ib))),H=R,Ha=Ra,Ht=add(Rt,mul(c1,R)),dH=hyp(Ht,Ha),
  t0=I('1.00002'),omega=I(45);
 let traceSum=Z;for(let j=1;j<=15;j++){const n=I(3*j);traceSum=add(traceSum,div(mul(I(2),sq(n)),sqrt(add(U,sq(n)))));}
 const trace=mul(t0,sqrt(traceSum)),fieldTest=mul(trace,sum(mul(H,add(U,mul(I(2),omega))),dH)),f=I('4.448e-9'),kap=I('1.683e-9'),B=I('12.1'),field=add(mul(f,fieldTest),prod(kap,B,H)),
  pT=sum(mul(sq(w),add(U,X)),mul(u,p)),pA=add(mul(sq(w),M),mul(u,a)),
  Q=sum(prod(I(2),gs,add(U,ib)),prod(g1,p,R)),Qt=sum(prod(I(2),g1,add(U,ib)),prod(I(2),gs,invTime),prod(g2,p,ib),prod(g1,pT,R),prod(g1,p,Rt)),
  Qa=sum(prod(I(2),gs,invAngle),prod(g1,pA,R),prod(g1,p,Ra)),dQ=hyp(add(Qt,mul(c1,Q)),Qa),metric=div(add(mul(f,add(Q,dQ)),prod(kap,B,Q,sqrt(L))),I(16)),
  combo=hyp(field,metric),invg=div(U,sub(gap,combo)); return Object.fromEntries(Object.entries({trace,invAngle,mAngle,invTime,H,dH,fieldTest,field,Q,dQ,metric,combo,rawInverse:div(U,gap),inverse:invg}).map(([k,v])=>[k,val(v)])); }
if(process.argv[1]===fileURLToPath(import.meta.url))console.log(JSON.stringify(ambientHead(),null,2));
