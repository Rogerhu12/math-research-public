'use strict';
function squareRootDisk(N=4096){
 const {sqrt,max,min}=Math;
 const I=(a,b=a)=>[a,b],pad=(a,b)=>[a-1e-12,b+1e-12],add=([a,b],[c,d])=>pad(a+c,b+d),sub=([a,b],[c,d])=>pad(a-d,b-c),mul=([a,b],[c,d])=>pad(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d)),div=(a,[c,d])=>{if(c<=0)throw Error('denominator');return mul(a,pad(1/d,1/c))},root=([a,b])=>{if(!(a>0))throw Error('root');return pad(sqrt(a),sqrt(b))},sq=a=>mul(a,a),twice=a=>add(a,a),hull=([a,b],[c,d])=>[min(a,c),max(b,d)];
 function rhs(t,Y,Q){
  const [S,D,U]=Y,one=I(1),τ=root(sub(one,t)),W=root(sub(one,mul(t,Q))),Z=add(mul(S,τ),mul(t,U)),B=sub(sq(U),sq(mul(D,τ))),C=twice(mul(τ,Z)),K=div(B,C),g=mul(W,τ);
  const St=div(add(mul(S,U),mul(mul(t,sq(D)),τ)),mul(g,Z));
  const Dt=div(mul(D,add(one,mul(Q,sq(τ)))),mul(g,add(one,g)));
  const Ut=add(div(K,W),div(add(mul(S,U),mul(τ,sub(sq(D),sq(U)))),C));
  const τt=div(I(-.5),τ),Zt=add(add(mul(St,τ),mul(S,τt)),add(U,mul(t,Ut)));
  const Bt=sub(twice(mul(U,Ut)),twice(mul(mul(D,τ),add(mul(Dt,τ),mul(D,τt)))));
  const Ct=twice(add(mul(τt,Z),mul(τ,Zt))),Kt=div(sub(Bt,mul(Ct,K)),C);
  const x=I(-1,1),P=root(mul(I(.5),add(S,mul(mul(t,D),x))));
  const trace=div(add(add(mul(W,St),U),mul(mul(D,sub(div(one,τ),τ)),x)),twice(P));
  const bound=add(trace,div(sub(I(0),I(min(0,K[0]))),trace));
  return {K,St,Dt,Ut,W,Kt,trace,bound}
 }
 let Y=[I(2),pad(1.05,1.05),pad(.95,.95)],sum=I(0),step=.25/N,maxima={},end;
 for(let j=0;j<N;j++){
  let h=I(0,step),t=I(step*j,step*(j+1)),Q0=I(-.07,.06),box=Y.map(q=>add(q,I(-.001,.001))),q=rhs(t,box,Q0);
  if(q.K[0]<=Q0[0]||q.K[1]>=Q0[1])throw Error("K slab "+j);
  if([q.St,q.Dt,q.Ut].some(x=>Math.max(-x[0],x[1])*step>=.0009))throw Error("slab");
  let Q=j?hull(div(sum,I(j*step)),q.K):q.K;
  q=rhs(t,box,Q);
  for(let [key,u] of Object.entries(q))maxima[key]=maxima[key]?hull(maxima[key],u):u;
  Y=[q.St,q.Dt,q.Ut].map((f,i)=>add(Y[i],mul(f,I(step))));
  sum=add(sum,mul(q.K,I(step)));end=q.K;
 }
 return {maxima,end,Y,sum}
}
console.log(JSON.stringify(squareRootDisk()));