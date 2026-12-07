import {I,U,add,sub,mul,div,sqrt,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...a)=>a.map(I).reduce(add),P=(...a)=>a.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1];
const pow=(v,n)=>P(1,...Array(n).fill(v));
const tau=I('.0008'),N=I(282),ratio=I('1.861'),logJ=I(90000),delta=I('1e6');
const cw=D(P('1.166','1.00001',D(5,54)),'.49');
const c1=D(P('2.646',A('2.389211','10.643272')),P(2,S(tau)));
const c2=D(P('1.5',A('6.084563','.387734')),P(tau,S(tau)));
const amin=P(D(2,3),S(2),'.0007979',S('.0007979'));
const pole=P(D(5,18),pow(D('3.142',2),3));
const outer=A(P(ratio,A(1228000000,P(146672,90000))),D(P('1.223',pole),P(pow('.733',3),pow(amin,2))));
const deltaRate=P(2,'1.60',D(5,36),A(D(P(D(4,3),50000),pow('.6395',3)),D(P(12,42,42),pow('.6395',4))));
function cost(j,dt){
 const J=I(2n**BigInt(j)),t=I(dt),ll=log(D(tau,t));let varU=outer;
 for(const [mu,mp,db] of [['20.35','115.62',8940],['2.1964','47.861',328]]){
  const mass=D(ratio,mu),atBoundary=A(D(P(mass,N),t),delta);
  const inner=P(mass,A(D(A(P(D(5,16),1264),P(N,A(1,D(P(tau,mp),mu)))),t),
                        P(A(20000,db,P(N,logJ)),ll)));
  varU=A(varU,atBoundary,inner,P(deltaRate,ll),P(2000,tau));
 }
 const root=A(P('2.646',A('2.389211','10.643272'),S(D(t,tau))),P(A('6.084563','.387734'),pow(S(D(t,tau)),3)));
 const omit=P(D(2,3),A(pow('1.21583',2),pow('1.166',2)),root);
 const wave=A(P(D(cw,J),A(D(c1,t),P(c2,ll))),P(1918,A(D(10,pow(J,2)),D(cw,P(J,tau,S(tau))))));
 return A(omit,P(D(2,3),A('1.21583','1.166'),wave),D(varU,P(18,S('.30'),J)));
}
const inputs=process.argv.includes('--intermediate')?[[24,'.000006339445'],[26,'.000002515810']]:[[39,'5.100481e-9'],[40,'3.964722e-9'],[41,'2.395609e-9'],[42,'1.541589e-9'],[43,'9.92022e-10'],[44,'5.99411e-10'],[45,'3.85725e-10'],[46,'2.48216e-10'],[47,'1.4998e-10'],[48,'9.6513e-11']];
console.log(JSON.stringify(inputs.map(([j,t])=>[j,t,up(cost(j,t))])));
