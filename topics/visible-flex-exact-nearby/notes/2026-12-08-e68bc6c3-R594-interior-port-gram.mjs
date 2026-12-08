import {I,U,add,sub,mul,div,sqrt,log,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...xs)=>xs.map(I).reduce(add),P=(...xs)=>xs.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),pw=(x,q)=>exp(P(log(I(x)),q)),up=x=>toFloat(I(x))[1];
const lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error('upper gate: '+up(x));};
function interior(j,k){
 const n=1+j,st=sub(I('.00384'),D(1,n));
 const incident=A(P('2.4e7',pw(n,D(1,6))),P(13500,pw(n,D(5,6))));
 const recover=D(P('2.443',130),P(pw('2e-9',D(1,4)),S('.00175')));
 const upper=D(P(128,1550,incident,recover,exp(A('10.7',P('-.00384',j),P('.04112',k)))),S(P(sub(U,exp(P(-2,st))),sub(U,exp(I('-.08224'))))));
 const reverse=D(upper,n), defect=P(upper,reverse);
 return [up(upper),up(reverse),up(defect)];
}

for(const [j,k,g1,g2,g3] of [
 [20480,46,'3.392e-8','1.656e-12','5.616e-20'],
 [20480,354,'.010733','5.241e-7','5.625e-9'],
 [22528,354,'4.269e-6','1.895e-10','8.088e-16'],
 [24576,354,'1.694e-9','6.893e-14','1.168e-22'],
 [65536,4119,'2.183e-10','3.331e-15','7.270e-25']]){
  const [a,b,c]=interior(j,k);
  lt(a,g1);lt(b,g2);lt(c,g3);
  console.log(JSON.stringify({j,k,forward:a,reverse:b,defect:c}));
}
