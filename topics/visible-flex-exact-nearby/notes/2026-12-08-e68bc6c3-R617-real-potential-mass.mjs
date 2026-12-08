import {I,U,add,sub,mul,div,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...x)=>x.map(I).reduce(add),P=(...x)=>x.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),minus=(a,b)=>sub(I(a),I(b));
const sqr=x=>P(x,x),root=x=>sqrt(I(x)),hi=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0];
const T=I('.0008'),u=I('.03'),g=I('.41'),qe=I('1.3700900');
const tables=[
 ['20.35','20.54','115.62','4.303','1.0069','1.0071','.653927','1.233977','21.352','22228','95.124','2.389210','.6395','1.262','13.665','5535','199.392019','24.786253','335.923091','13.839406','.872','3.80'],
 ['2.1964','2.27355','47.861','.000000001','.9194','.9196','.877642','1.109188','4.591','8506','7.745','10.643271','.8583','1.134','9.635','3906','1171.352359','4.101002','78.210935','.731171','1','2.05']];
const E=D(1,minus(1,P(3,u,T)));
const Lcap=I('.256966'),rate=I('1.009'),e0=I('3e-11');
const change=exp(A(e0,P(minus(rate,1),Lcap))),reach=P(change,change,change,change);
const delta=P(4,e0,exp(P(4,e0)),exp(P(4,rate,Lcap)));
const oldShape=(m,M,B,C)=>[minus(sqr(D(M,m)),1),D(A(P(12,M,C),P(9,B,B)),sqr(m)),D(P(12,M,B),sqr(m))];
const result=tables.map(row=>{
 const [mu0,mu1,M1,M2,Qm,QM,m,M,B,C,gt,oldPart,mo,Mo,Bo,Co,radial,field,geom,regular,dfac,gfac]=row.map(I);
 const lin=D(M1,P(2,mu0)),ld=A(D(M2,mu0),P(2,lin,lin)),K=P(root(D(mu1,mu0)),E);
 const eps=D(P(root(mu1),'1.07',17,E),sqr('.16')),b1=A(lin,u);
 const b2=A(ld,38,P(b1,A(b1,P(eps,T,root(T)))));
 const en=A(D(P(4,K,b2),35),P('.4',K,eps,root(T)),D(P('.4',K,'.0034'),'.00002'));
 const dr=A(P('.4',b1),P(T,en)),inv=D(1,minus(1,P(dr,T))),drift=P('.4',eps,E);
 const rmin=D(minus(1,P(u,T)),QM),rmax=D(E,Qm),pref=D(P(2,root(T),M,rmax),P(root(mu0),sqr(m),sqr(rmin)));
 const fine=A(D(ld,2),D(sqr(lin),4),D(P(u,lin),2),D(gt,2),D(sqr(g),4),D(P(u,g),2),
  P(D(5,16),A(P(2,en),P(3,sqr(dr),sqr(inv),sqr(inv)),P(sqr(drift),T,T,T,sqr(inv)))));
 const bulk=A(P(pref,fine),P('1.01',oldPart));
 const diag=P(D(5,36),A(D(A(P(12,M,C),P(9,B,B)),P(sqr(m),sqr(m))),sqr('4.59')));
 const face=P(D(2,3),T,root(T),root(mu1),M,rmax,diag);
 const orig=oldShape(mo,Mo,Bo,Co),now=oldShape(m,M,B,C);
 const ratios=now.map((v,i)=>P(D(v,orig[i]),i===1?sqr(change):i===2?change:U,reach));
 if(Math.max(...ratios.map(hi),hi(P(rate,reach)))>=lo(gfac))throw Error('all secant branches');
 // The old geometric reach uses a smaller squared-action divisor only through A(t0).
 const poleExcess=D(P(D(5,36),qe,delta),P(D(2,3),T,root(P(mu0,T))));
 const whole=A(P(dfac,A(radial,field,P(gfac,geom))),regular,poleExcess);
 return {bulk,face,whole};
});
const Ex=P('1.112','1.112','3.461998e-12'),Et=P('1.112','1.112','1.346285e-11');
const fieldExtra=P(2,29,A(P(A(4000,D(P(30,7,29,29),4)),Ex),P(50,Et)));
const all=A(...result.flatMap(x=>[x.bulk,x.face,x.whole]),fieldExtra,'49.906141');
const weighted=A(...result.map(x=>A(P(10,A(x.bulk,x.face)),P(5,x.whole))),P(root(29),fieldExtra),'268.768147');
console.log(JSON.stringify({halves:result.map(x=>Object.fromEntries(Object.entries(x).map(([k,v])=>[k,hi(v)]))),fieldExtra:hi(fieldExtra),mass:hi(all),weight:hi(weighted)}));