import {repricePositiveForms} from './2026-12-08-e68bc6c3-R594-layered-comparison.mjs';
import { I, U, add, sub, mul, div, sqrt, sq, toFloat } from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const A = (...xs) => xs.map(I).reduce(add);
const P = (...xs) => xs.map(I).reduce(mul);
const D = (x,y) => div(I(x),I(y));
const hyp = (x,y) => sqrt(A(sq(I(x)),sq(I(y))));
const norm = x => toFloat(I(x))[1];
const lt = (x,y) => { if(I(x)[1] >= I(y)[0]) throw Error('upper gate '+norm(x)); };
const iw=I('1.112'), w=I('1.726'), u=I('1.003'), K=I('5.11');
const b=I('.386'), X=I('8.37'), M=I('1.15'), C=I('7.54');
const p=P('1.517',w), a=P('.517',w), beta=D(1,b);
const g=I('1.236'), g1=I(23), g2=I(2500), c1=I('8.1');
const inverseA=I(375), mixedA=I(118), tauInv=D(A(mixedA,P(u,A(X,C)),P(K,p)),sq(b));
const H=P(sq(iw),beta), Ha=P(sq(iw),inverseA), Ht=P(sq(iw),A(tauInv,P(2,u,beta)));
const dH=hyp(A(Ht,P(c1,H)),Ha);
const q=A(P(2,g,A(1,beta)),P(g1,p,H));
const pt=A(P(sq(w),A(1,X)),P(u,p)), pa=A(P(sq(w),M),P(u,a));
const qt=A(P(2,g1,A(1,beta)),P(2,g,tauInv),P(g2,p,beta),P(g1,pt,H),P(g1,p,Ht));
const qa=A(P(2,g,inverseA),P(g1,pa,H),P(g1,p,Ha));
const dq=hyp(A(qt,P(c1,q)),qa);
let sum=I(0);
for(let j=1;j<=46;j++){
  const n=I(3*j);
  sum=A(sum,D(P(2,sq(n)),sqrt(A(1,sq(n)))));
}
const trace=sqrt(P('.503',sum)),f=I('1.8e-11'),kap=I('8.699e-12'),B=I(13);
const field=A(P(f,trace,A(P(277,H),dH)),P(kap,B,H));
const metric=D(A(P(f,A(q,dq)),P(kap,B,q,sqrt(I('2.82')))),16);
const price=hyp(field,metric),inverse=D(1,sub(D(1,209199),price));
lt(trace,'57.112'); lt(field,'2.288130e-6'); lt(metric,'1.170897e-7');
lt(price,'2.291124e-6'); lt(inverse,'401766');
console.log(JSON.stringify({trace:norm(trace),H:norm(H),dH:norm(dH),field:norm(field),
  metric:norm(metric),difference:norm(price),inverse:norm(inverse)}));

const delta=(f,k)=>D(f,sub(P(k,'.630'),I(f)));
const treatment=(f,k,old)=>D(sub(U,I(old)),sub(sub(U,I(old)),delta(f,k)));
lt(delta('.000140464','.99'),'.000226');
lt(delta('.000052512','.01339'),'.006264');
lt(treatment('.000140464','.99','.000127'),'1.007');
lt(treatment('.000052512','.01339','.009167'),'1.007');
const layered=repricePositiveForms('1.007');
if(layered.margin<=.2362290 ||layered.inverse>=5.674752)throw Error('compact cutoff layers');
console.log(JSON.stringify(layered));
