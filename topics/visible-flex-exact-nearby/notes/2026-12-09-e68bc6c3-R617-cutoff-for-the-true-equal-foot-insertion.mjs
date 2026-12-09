import {I,U,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const A=(...xs)=>xs.map(I).reduce(add), P=(...xs)=>xs.map(I).reduce(mul);
const D=(a,b)=>div(I(a),I(b)), minus=(a,b)=>sub(I(a),I(b));
const pw=(a,b,c)=>exp(P(D(b,c),log(I(a))));
const T=I('.0008'), m=I('.7369748'), ray=I('1.341647'), nu=D(1,6);
const omega=I('4.59'), chordFloor=I('.99999995');
const retainedPrefix=[I('297.44020'),I('336.35855')];
const root=[[I('20.35'),I('7.129497'),I('21.209019')],
            [I('2.1964'),I('23.448799'),I('.728640')]];
const Ls=[170000,2**23,2**28,2**32,2**34,2**36,2**37,2**38,2**42,2**48];
const results=[];
for(const L of Ls){
  const den=A(1,D(3*L,omega)), delta=D(P(nu,minus(1,nu)),den), amp=A(1,delta);
  // 1/(Omega*(1+3L/Omega))=1/(Omega+3L).  The denominator below
  // uses only Omega>4.5; den above is for the amplitude bound.
  const inv2=D(P(nu,pw(2,1,6),minus(1,nu)),A('4.5',3*L));
  const inner1=D(P(nu,amp),chordFloor),inner2=D(inv2,P(chordFloor,chordFloor));
  const sides=[];
  for(const [e,[mu,B,C]] of root.entries()){
    const s0=P(D(2,3),m,sqrt(mu),T,sqrt(T));
    if(P(omega,omega,s0,s0)[1]>P(6,minus(1,chordFloor))[0])throw Error('sine floor');
    const split=D(inner2,P(inner1,s0));
    if(split[0]<=0n||split[1]>=U[0])throw Error('primitive split');
    const xthird=pw(split,1,3), xinv=pw(split,-2,3);
    const f13=A(P(3,inner1,xthird),P(D(3,2),D(inner2,s0),minus(xinv,1)));
    const f1=A(P(inner1,split),P(D(inner2,s0),minus(0,log(split))));
    const inside=P(ray,A(P(B,f13),P(C,f1)));
    const outside=P(retainedPrefix[e],D(inv2,s0));
    sides.push(P(2,amp,A(inside,outside)));
  }
  const midpoint=P('38.91836',A(P(2,delta),P(delta,delta)));
  const remainder=P(3,'.000012005');
  const weights=P(sqrt(I(3)),D(A(1,3*L),6*L));
  const total=P(weights,A(...sides,midpoint,remainder));
  results.push({L,south:toFloat(sides[0])[1],north:toFloat(sides[1])[1],
                trueStandardPorts:toFloat(total)[1]});
}
console.log(JSON.stringify(results));
