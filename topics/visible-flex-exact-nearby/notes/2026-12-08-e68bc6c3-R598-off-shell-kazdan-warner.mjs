/* R598: new wide-curvature axial estimates and an off-shell physical KW test.
   Q160 directed primitives are imported from the immutable R487 algebra.
   This does not rerun the physical profile observer or a completed root. */
import {I,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}
 from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const k=I('.95'),kp=I('1.05'),delta=I('.05'),zeta=I('1.644935'),t0=I('.03'),c=I('.175');
const et=exp(scale(t0,-2)),C=div(scale(log(sub(U,et)),-1),scale(et,3));
const initBound=div(mul(mul(exp(U),C),kp),scale(mul(k,sqrt(k)),2));
const t1=scale(log(div(mul(mul(C,kp),sq(I('1.6'))),I(2))),1,2);
const cproof=mul(div(sqrt(I(2)),I(9)),add(U,div(sub(zeta,U),I(6))));
let a=I('1.6');const first=[];
for(let j=0;j<14;j++){
 a=div(exp(div(mul(mul(kp,sq(a)),zeta),I(18))),sqrt(k));
 first.push(toFloat(a));
}
const ab=[];let b;
for(let j=0;j<16;j++){
 b=div(mul(mul(c,delta),sq(a)),sub(U,scale(mul(c,sq(a)),2)));
 a=div(exp(b),sqrt(k));ab.push({a:toFloat(a),b:toFloat(b)});
}
const g1=mul(I('.741'),mul(sq(a),add(delta,scale(b,2)))),S=scale(add(U,g1),2);
const q=mul(kp,add(U,scale(mul(exp(scale(b,2)),sq(b)),2)));
const sig=div(k,q),xi=sub(div(q,k),U),logk=scale(log(k),-1),logq=log(q);
const maxlog=[logk[0]>logq[0]?logk[0]:logq[0],logk[1]>logq[1]?logk[1]:logq[1]];
const D=add(add(b,scale(maxlog,1,2)),div(mul(xi,log(I(2))),sq(sig)));
const V=I('.59809448'),E=I('1.64342564'),mu=I('2.090094');
const gap=sub(scale(mul(exp(scale(D,-2)),V),6),E);
const pair=scale(sqrt(div(gap,I(6))),2);
const energyLoss=mul(sub(exp(scale(D,2)),U),sqrt(scale(E,4,3)));
const cutoffLoss=mul(S,I('.000186'));
const profileLoss=scale(mul(mul(sub(exp(I('.0002')),U),S),mu),2);
const lower=sub(mul(I('1.99947'),sub(sub(pair,energyLoss),cutoffLoss)),profileLoss);
const rmax=I('2.106'),wmax=I('1.723'),T=I('11.971');
const amin=div(sqrt(I('.630')),rmax);
const gradS=sqrt(div(scale(mul(kp,sq(a)),8),amin));
const B=sqrt(add(sq(mul(mul(rmax,S),sqrt(T))),
 sq(add(mul(rmax,gradS),mul(mul(S,wmax),sqrt(T))))));
const jbound=add(
 add(scale(add(I('.0000085'),I('.0000000000051')),2),
 div(I('.0001201'),scale(sub(I('.63144'),I('.0001201')),2))),
 div(scale(I('.0000085004'),2),sub(I('.5873'),I('.0000085004'))));
const curvature=div(mul(sq(sq(rmax)),I('.000879112')),sq(I('.630')));
const vals={cproof,initBound,t1,a,b,g1,S,q,sig,xi,D,gap,pair,energyLoss,
 cutoffLoss,profileLoss,lower,amin,gradS,B,kappaFactor:div(B,lower),jbound,curvature};
const upper=(name,s)=>{if(vals[name][1]>=I(s)[0])throw Error(name+' upper gate');};
const lowerGate=(name,s)=>{if(vals[name][0]<=I(s)[1])throw Error(name+' lower gate');};
upper('cproof','.175');upper('initBound','1.6');lowerGate('t1','.03');
upper('a','1.041811933');upper('b','.015314794');upper('g1','.064847210');
upper('S','2.129694420');upper('D','.130632703');
lowerGate('lower','.8414939');upper('B','27.790433');
upper('kappaFactor','33.1');upper('jbound','.0002');upper('curvature','.05');
console.log(JSON.stringify({scope:'R598 wide-curvature off-shell KW; original full profile moments',
 first,ab,vals:Object.fromEntries(Object.entries(vals).map(([name,v])=>
 [name,{decimal:toFloat(v),Q160:v.map(String)}]))}));
