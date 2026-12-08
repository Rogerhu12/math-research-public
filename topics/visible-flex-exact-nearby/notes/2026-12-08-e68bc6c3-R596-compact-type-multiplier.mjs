/* At the exact R596 root the material projection removes all radial
 * accelerations from the L2 estimate of the compact type-fixing multiplier. */
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function compactMultiplier(){
const A=(...v)=>v.map(I).reduce(add,Z),T=(...v)=>v.map(I).reduce(mul,U),D=(x,y)=>div(I(x),I(y)),R=x=>sqrt(I(x));
const H0=['1.223687e-11','3.532460e-14','1.812999e-14'],H1=['8.714168e-6','6.407019e-9','2.528823e-9'];
const n=[72,117,138],V=I('8.093e-12'),xi=I('2.170103e-7'),eta=I('1.350335e-12'),kappa=I('8.136326e-12');
const band=(h,m)=>sqrt(A(...h.map((e,i)=>sq(T(e,m?n[i]:1)))));
const z=A(band(H0,0),T(xi,band(H1,0)),V);
const ztheta=A(band(H0,1),T(xi,band(H1,1)),T(138,V));
const length=R('2.82'),rw=I('1.11'),u=I('.815');
const G=T('1.235',eta),g1=T('1.00000000001',14,eta),g2=T('1.00000000001','2499.092',eta),e=exp(T(2,G)),de=sub(e,U);
const rawh=(B,base)=>A(T(de,base,length),T(e,A(T(sq(rw),A(ztheta,T(u,z))),T(g1,A(T(B,length),T(rw,z))))));
const M=rawh('.52','1.143'),C=rawh('1.52','8.531'),X=A(T(de,'9.154',length),T(e,g1,'1.52',length));
const v=sqrt(A(sq(I('1.52')),sq(I('.52'))));
const W=A(T(2,z),T(de,sq(v),length),T(e,A(T(2,v),'.00001'),rw,z)),
 K=T(length,A(T(de,'5.0'),T(e,g2)));
const F0=A(D(T('1.885e-9',length),'.388'),D(T(A(T('1.965','1.885e-9'),T('.00494',xi)),R('.0142')),'.098'));
const r=A(F0,X,T('9.64',C),T('1.37',M),D(T('.0001',M),'.388'),D(A(T('4.428',K),T('5.01',W)),'.388'));
const result=T('1.965',A(T(sqrt(D('3.211','.0984')),r),D(T(kappa,66,sq(rw),length),'.0984')));
const entry={z,ztheta,M,C,X,W,K,F0,r,phiL2:result};
return Object.fromEntries(Object.entries(entry).map(([k,b])=>[k,toFloat(b)[1]]));
}
console.log(JSON.stringify(compactMultiplier()));
