import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,Z,U,add,sub,mul,div,sq,sqrt,scale,toFloat}=Q;
const plus=(...v)=>v.reduce(add,Z),times=(...v)=>v.reduce(mul,U),norm=(...v)=>sqrt(plus(...v.map(sq)));
const input=[
 ['9.35216e-18','7.20559e-19','2.05499e-15','1.431269e-11','9.66670e-12','7.70379e-16','1.53700e-13','7.75567e-13','4.57661e-14'],
 ['7.93623e-18','3.77416e-19','1.15716e-15','1.684833e-11','1.159031e-11','7.44750e-16','1.94037e-13','3.41361e-13','5.05783e-14'],
 ['1.001194e-17','7.20777e-19','2.05588e-15','1.942403e-11','1.351391e-11','7.28502e-16','2.34313e-13','6.78633e-13','5.62406e-14']
];
// The directed integration in R596-centered-meridian-rotation supplies these
// physical partial-differential bounds on the full original compact rectangle.
const [dd,ds,dg,dv,et]=['4.144172e-9','7.923140e-10','1.653365e-7','3.816640e-7','3.201247e-9'].map(I);
export function posterior(rows=input){
 const values=rows.map(row=>{
  const [r,b,W,H,P,C,v,dt,da]=row.map(I);
  const compact=add(norm(add(mul(dt,dd),mul(da,ds)),add(mul(dt,ds),mul(da,dg)),mul(v,dv)),mul(P,et));
  const trueRaw=plus(I('1.699061e-20'),mul(I('1.1821e-10'),H),I('1e-27'));
  // W is solely a test-space lift in the fifth-order centered argument.
  // Keep its full joint-reference conversion even though its scalar rows vanish.
  const residual=plus(mul(I('1.000461'),r),b,mul(I('.000128161'),W),mul(I('.000130'),C),
      trueRaw,compact,I('6.491e-19'),I('9.491e-19'));
  const Y=plus(W,I('4.954e-14'),mul(I(209199),residual));
  return [Y,add(Y,C),add(Y,H),residual];
 });
 const up=x=>toFloat(x)[1],largest=(x,y)=>x[1]>y[1]?x:y;
 function hull(x,column){
  const [a,b,c]=values.map(v=>v[column]);
  const evalAt=t=>{const u=sub(U,t);return plus(times(a,u,u),times(I(2),b,u,t),times(c,t,t));};
  const t=scale(add(U,div(x,I('2.1709999999e-7'))),1,2);
  if(sub(add(a,c),scale(b,2))[0]<=0n)return largest(largest(a,b),c);
  return largest(evalAt(t),evalAt(sub(U,t)));
 }
 let x=I('1.84630601e-7');
 for(let i=0;i<8;i++)x=div(add(I('2.535e-10'),mul(I('31.509222160'),hull(x,2))),I('.00517906290'));
 return {distanceToQuadratic:hull(x,0),distanceToTwoQuintics:hull(x,1),energy:hull(x,2),xi:x,
     vertices:values.map(v=>v.map(up))};
}
if(import.meta.url.endsWith(process.argv[1])){
 const result=posterior();
 console.log(JSON.stringify({vertices:result.vertices,
     ...Object.fromEntries(['distanceToQuadratic','distanceToTwoQuintics','energy','xi'].map(k=>[k,toFloat(result[k])[1]]))}));
}
