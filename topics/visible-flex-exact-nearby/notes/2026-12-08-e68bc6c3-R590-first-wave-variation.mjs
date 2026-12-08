import {I,U,add,sub,mul,div,sqrt,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...a)=>a.map(I).reduce(add),P=(...a)=>a.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1];
const pow=(v,n)=>P(1,...Array(n).fill(v));

const densityRate=A(48,P(6,'1.223',A(D(D(2,'.0072'),P('.9926651','.729')),D('5.38',pow('.9926651',2)))));
if(up(densityRate)>=3000)throw Error('P46 density derivative');
const tau=I('.0008'),N=I(310),ratio=I('1.846'),logJ=I(3000),delta=I('1e6');
const cw=D(P('1.166','1.00001',D(5,54)),'.49');
const collar=[['20.35','20.54','115.62','4.303','1.0069','1.0071','.65153486','1.23844405','10.335965','7752.265091','.022922','24.549','66.065','.340'],['2.1964','2.27355','47.861','1e-9','.9194','.9196','.87443078','1.11321189','6.964910','5525.569021','.026126','2.504','4.288','.153']].map(([ml,mh,m1,m2,ql,qh,m,M,b,c,h,ht,B,ha])=>{
 const E=D(1,sub(U,P(3,h,tau))),lin=D(m1,P(2,ml)),ld=A(D(m2,ml),P(2,pow(lin,2))),rt=S(tau);
 const eps=D(P(S(mh),ha,17,E),pow('.14',2)),drift=P('.4',eps,E),ratio=P(S(D(mh,ml)),E),b1=A(lin,h);
 const b2=A(ld,ht,P(b1,A(b1,P(eps,tau,rt)))),en=A(P(D(4,35),ratio,b2),P('.4',ratio,eps,rt));
 const dr=A(P('.4',b1),P(tau,en)),inv=D(1,sub(U,P(dr,tau))),rmin=D(sub(U,P(h,tau)),qh),rmax=D(E,ql);
 const fine=A(D(ld,2),D(pow(lin,2),4),D(P(h,lin),2),B,P(D(5,16),A(P(2,en),P(3,pow(dr,2),pow(inv,4)),P(pow(drift,2),pow(tau,3),pow(inv,2)))));
 const body=D(P(2,S(D(tau,ml)),M,rmax,fine),P(pow(rmin,2),pow(m,2)));
 const face=P(D(2,3),tau,rt,S(mh),M,rmax,D(5,36),A(D(A(P(12,M,c),P(9,pow(b,2))),pow(m,4)),pow('4.59',2)));
 return [body,face];
});
const body=A(collar[0][0],collar[1][0]),face=A(collar[0][1],collar[1][1]);
const c1=D(body,P(2,S(tau))),c2=D(P('1.5',face),P(tau,S(tau)));
const endpointCost=mu=>D(P('1.223',D(5,36)),P(pow('.733',3),pow(P(D(2,3),S(mu),'.0007979',S('.0007979')),2)));
const poleVariation=A(endpointCost("20.35"),endpointCost("2.1964"));
const outer=A(P(ratio,A(1224536000,P(146495,logJ))),poleVariation);
const deltaRate=P(2,'1.60',D(5,36),A(D(P(D(4,3),70000),pow('.6395',3)),D(P(12,42,42),pow('.6395',4))));
// Positive 3 sqrt(y)/2 collar average in the physical curvature coordinates.
const rt=S(tau),er=I(2880),rmu=I('1.011'),w1=I(12),w1p=I(270),T=I('1.001');
const d2=A(P(D(4,35),rmu,A(w1p,P(w1,A(w1,P(er,tau,rt))))),P('.4',rmu,er,rt));
const d1=A(P('.4',w1),P(tau,d2)),iv=D(1,sub(U,P(tau,d1))),td=P('.4',er,T);
const dp=A(P('1.5',d2),P(w1,d1),P(A(1,P(tau,d1)),er,rt));
const p2=A(P(2,d2),P(3,pow(d1,2),pow(iv,4)),P(td,rt,pow(iv,2)));
const pp=A(P(T,er,rt,pow(iv,2)),P(2,T,dp,pow(iv,3)),P('.8',w1,A(P(td,tau,rt,pow(iv,3)),P(3,d1,pow(iv,4)))),P('.8',w1p));
if(up(A(pp,P(2,p2)))>=1504 || up(A(P(D(5,16),p2),120,D(121,4),P('.015',11),'66.065'))>=310)throw Error('root numerator');
function cost(j,dt){
 const J=I(2n**BigInt(j)),t=I(dt),ll=log(D(tau,t));let varU=outer;
 for(const [mu,mp,db] of [['20.35','115.62',28307],['2.1964','47.861',659]]){
  const mass=D(ratio,mu),atBoundary=A(D(P(mass,N),t),delta);
  const inner=P(mass,A(D(A(P(D(5,16),1504),P(N,A(1,D(P(tau,mp),mu)))),t),
                        P(A(20000,db,P(N,logJ)),ll)));
  varU=A(varU,atBoundary,inner,P(deltaRate,ll),P(2000,tau));
 }
 const root=A(P(body,S(D(t,tau))),P(face,pow(S(D(t,tau)),3)));
 const omit=P(D(2,3),A(pow('1.21583',2),pow('1.166',2)),root);
 const wave=A(P(D(cw,J),A(D(c1,t),P(c2,ll))),P(2107,A(D(10,pow(J,2)),D(cw,P(J,tau,S(tau))))));
 return A(omit,P(D(2,3),A('1.21583','1.166'),wave),D(varU,P(18,S('.30'),J)));
}
const inputs=[[15,"0.00049737"],[16,"0.00031937"],[17,"0.00020471"],[18,"0.00013083"],[19,"0.000083347"],[20,"0.000052935"],[21,"0.000033537"],[22,"0.000021208"],[23,"0.000013394"],[24,"0.0000084514"],[25,"0.0000053296"],[26,"0.0000033597"],[27,"0.0000021174"],[28,"0.0000013342"],[29,"8.4065e-7"],[30,"5.2963e-7"],[31,"3.3367e-7"],[32,"2.1021e-7"],[33,"1.3243e-7"],[34,"8.3425e-8"],[35,"5.2555e-8"],[36,"3.3108e-8"],[37,"2.0857e-8"],[38,"1.3139e-8"],[39,"8.2770e-9"],[40,"5.2142e-9"],[41,"3.2847e-9"],[42,"2.0693e-9"],[43,"1.3035e-9"],[44,"8.2118e-10"],[45,"5.1731e-10"],[46,"3.2589e-10"],[47,"2.0530e-10"],[48,"1.2933e-10"],[49,"8.1472e-11"],[50,"5.1324e-11"]];
console.log(JSON.stringify({collars:collar.map(row=>row.map(up)),first:inputs.map(([j,t])=>[j,t,up(cost(j,t))])}));

// Minimum homogeneous gap on the actual finite Fourier head, including both signs.
const alpha=D(sub(I(1114),P(3,S(3))),1693),unit=U[0];let minGap=unit,winner=0n;
for(let k=1n;k<=870000n;k++){
 const r=k*alpha[0]%unit, width=k*(alpha[1]-alpha[0]);
 const bound=r<unit-r-width?r:unit-r-width;
 if(bound<minGap){minGap=bound;winner=k;}
}
if(winner!==383982n || minGap<=I('.00000025059780')[1])throw Error('finite arithmetic spacing');
function gate(j,T,e,dt){
 const J=I(2n**BigInt(j));if(up(D(P(2,A(T,'.708')),J))>=.00000025059780)throw Error('overlapping exceptional heads');
 const F=cost(j,dt),capDiag=A(D(1,S(3)),D(P('3.142',A(T,'.708')),J));
 const h=A(F,P(e,capDiag),'.00001'),o=A(938,F,D(P(2,e),S(3)),'.00001');
 const den=sub(P('6.28318',T),o),margin=sub(I('.5714555'),A(h,D(pow(o,2),den)));
 if(margin[0]<=0n)throw Error('Schur margin');return up(D(pow(A(1,D(o,den)),2),margin));
}
console.log(JSON.stringify({uniformCapGate: [[42,540000,'.35'],[44,1900000,'.35'],[46,6800000,'.35']].map(([j,T,e])=>[j,T,e,gate(j,T,e,inputs.find(r=>r[0]===j)[1])])}));
