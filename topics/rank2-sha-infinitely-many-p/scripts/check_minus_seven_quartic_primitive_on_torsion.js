"use strict";

// Finite fields are encoded as u+p*v, with i^2 equal to the first nonsquare.
function verify(p) {
  const mod = n => (n % p + p) % p;
  const squares = new Set(Array.from({length:p}, (_, n) => n*n % p));
  let non = 2;
  while (squares.has(non)) ++non;
  const size = p*p;
  const fp = mod;
  const add = (x,y) => mod(x%p+y%p)+p*mod(Math.floor(x/p)+Math.floor(y/p));
  const neg = x => mod(-x%p)+p*mod(-Math.floor(x/p));
  const sub = (x,y) => add(x,neg(y));
  const mul = (x,y) => {
    const u=x%p,v=Math.floor(x/p),r=y%p,s=Math.floor(y/p);
    return mod(u*r+non*v*s)+p*mod(u*s+v*r);
  };
  const pow=(x,n)=>{let a=1;while(n){if(n%2)a=mul(a,x);x=mul(x,x);n=Math.floor(n/2)}return a};
  const div=(x,y)=>{if(!y)throw Error("zero denominator");return mul(x,pow(y,size-2))};
  const a=fp(231),b=fp(13552),c1=div(a,4),c2=div(neg(b),4),c3=div(neg(mul(a,b)),fp(16));
  const shift=div(c1,3), A=sub(c2,div(pow(c1,2),3));
  const B=add(sub(div(mul(2,pow(c1,3)),fp(27)),div(mul(c1,c2),3)),c3);
  const oldB=[sub(shift,c1),0];
  function sum(P,Q){
    if(!P)return Q;if(!Q)return P;
    const [x,y]=P,[u,v]=Q;
    if(x===u&&add(y,v)===0)return null;
    const l=x===u?div(add(mul(3,pow(x,2)),A),mul(2,y)):div(sub(v,y),sub(u,x));
    const h=sub(sub(pow(l,2),x),u);return [h,sub(mul(l,sub(x,h)),y)];
  }
  const plus=(x,y)=>[add(x[0],y[0]),add(x[1],y[1])];
  const minus=(x,y)=>[sub(x[0],y[0]),sub(x[1],y[1])];
  const times=(x,y)=>[mul(x[0],y[0]),add(mul(x[0],y[1]),mul(x[1],y[0]))];
  const inv=x=>{const z=div(1,x[0]);return [z,neg(mul(pow(z,2),x[1]))]};
  const cp=x=>[fp(x),0], kk=x=>[x,0];
  const dp=(x,n)=>{let a=cp(1);while(n-- >0)a=times(a,x);return a};
  const scal=(n,x)=>times(cp(n),x);
  function markedSlope(P){
    const [x0,y0]=P, x=[x0,mul(2,y0)], y=[y0,add(mul(3,pow(x0,2)),A)];
    const A2=mul(A,A),B2=mul(B,B);
    let psi3=plus(plus(scal(3,dp(x,4)),times(kk(mul(6,A)),dp(x,2))),
                 minus(times(kk(mul(fp(12),B)),x),kk(A2)));
    let f=plus(plus(dp(x,6),times(kk(mul(5,A)),dp(x,4))),times(kk(mul(fp(20),B)),dp(x,3)));
    f=minus(minus(minus(minus(f,times(kk(mul(5,A2)),dp(x,2))),times(kk(mul(4,mul(A,B))),x)),kk(mul(8,B2))),kk(pow(A,3)));
    const memo = new Map([[0,cp(0)],[1,cp(1)],[2,scal(2,y)],[3,psi3],[4,scal(4,times(y,f))]]);
    function d(n){
      if(memo.has(n))return memo.get(n);
      const k=Math.floor(n/2);
      const z=n%2?minus(times(d(k+2),dp(d(k),3)),times(d(k-1),dp(d(k+1),3)))
        :times(times(d(k),inv(d(2))),minus(times(d(k+2),dp(d(k-1),2)),times(d(k-2),dp(d(k+1),2))));
      memo.set(n,z);return z;
    }
    const m=p+2,[value,derivative]=d(m);
    return div(derivative,mul(fp(m*(1-m)),value));
  }
  let H=[1];
  for(let j=0;j<(p-1)/2;j++){
    const next=Array(H.length+4).fill(0);
    H.forEach((h,i)=>{for(const [k,v] of [[0,1],[2,a],[4,b]])next[i+k]=add(next[i+k],mul(h,v))});
    H=next;
  }
  if(H[p-1]!==0)throw Error("ordinary input");
  const c=div(neg(H[p+1]),2);
  const wroots=new Map();
  for(let w=1;w<size;w++)wroots.set(pow(w,2),w);
  let checked=0,nonzero=0;
  for(let t=1;t<size;t++){
    const w=wroots.get(add(1,add(mul(a,pow(t,2)),mul(b,pow(t,4)))));
    if(!w)continue;
    const x0=div(add(1,w),mul(2,pow(t,2))),y0=neg(div(add(x0,c1),t));
    const Q=[add(x0,shift),y0],N=sum(sum(Q,Q),oldB);
    if(!N||!N[1])continue;
    let T=0;
    H.forEach((h,i)=>{if(h&&i!==p-1)T=add(T,div(mul(h,pow(t,i+1)),fp(i+1)))});
    const left=div(T,pow(w,p));
    const right=div(pow(markedSlope(N),p),mul(2,c));
    if(left!==right)throw Error(JSON.stringify({p,t,w,N,left,right,c}));
    checked++;if(left)nonzero++;
  }
  return {p,checked,nonzero};
}
for(const p of [13,17,19]) console.log(verify(p));
