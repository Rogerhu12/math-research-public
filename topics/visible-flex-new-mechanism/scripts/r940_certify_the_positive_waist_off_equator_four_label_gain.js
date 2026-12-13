// Directed real enclosures for the four-label gain at a station of the positive-waist reference.
// Run with node. Arrays in series arithmetic contain Taylor coefficients.
"use strict";
const guard=Math.pow(2,-49), tiny=1.e-200;
function pad(x,y) {
  const h=Math.max(Math.abs(x),Math.abs(y))*guard+tiny;
  return [x-h,y+h];
}
const p=x=>[x,x], zero=p(0),one=p(1);
const minus=x=>[-x[1],-x[0]], a=(x,y)=>pad(x[0]+y[0],x[1]+y[1]);
const sub=(x,y)=>a(x,minus(y));
function m(x,y){
  let u=x[0]*y[0],v=x[0]*y[1],w=x[1]*y[0],z=x[1]*y[1];
  return pad(Math.min(u,v,w,z),Math.max(u,v,w,z));
}
function inv(x){
  if(!(x[0]>0||x[1]<0))throw Error("singular");
  return pad(1/x[1],1/x[0]);
}
const q=(x,y)=>m(x,inv(y)), s=(x,y)=>m(p(x),y), sq=x=>m(x,x);
function verify(x,y){if(!(x[0]<y[0]&&y[1]<x[1]))throw Error("outside "+JSON.stringify([x,y]))}
function bound(x){return pad(x,x)}
// pi from the arctangent series
function arc(n){
  let x=inv(p(n)),r=zero;
  for(let k=40;k>=0;k--)r=sub(inv(p(2*k+1)),m(sq(x),r));
  return a(m(x,r),[-1.e-56,1.e-56]);
}
const pi=sub(s(16,arc(5)),s(4,arc(239)));
function root(x,n){
  let lo=0,hi=10;
  function power(v){let w=one;for(let i=0;i<n;++i)w=m(w,p(v));return w}
  for(let i=0;i<60;i++){
    let c=(lo+hi)/2;
    if(power(c)[1]<x[0])lo=c;else hi=c;
  }
  let left=0,right=10;
  for(let i=0;i<60;i++){
    let c=(left+right)/2;
    if(power(c)[0]>x[1])right=c;else left=c;
  }
  if(!(power(lo)[1]<x[0]&&power(right)[0]>x[1]))throw Error("root");
  return [lo,right]
}
const beta=q(p(7),p(10)), a0=q(p(21),p(10)), E=q(p(173),p(100)),
      gamma=m(q(p(7),p(100)),m(root(p(5),2),pi));
function logE(){
  const t=q(sub(E,one),a(E,one));
  let z=zero;
  for(let k=62;k>=0;k--)z=a(inv(p(2*k+1)),m(sq(t),z));
  return a(s(2,m(t,z)),[0,1.e-60]);
}
function integrate(strip,Z,n){
  let U=Z.map(t=>[t]);
  let [F,L,Y,R,B,X,J,H,C,S]=U;
  let V=[],b=[],K=[],G=[],P=[],FF=[],RY=[],co=[],si=[],TX=[],TJ=[],real=[],imag=[],l=[],y=[],W=[],Omega=[],Ga=[],G2=[],cross=[],B0=[],B1=[],B2=[],B3=[];
  function prod(x,y,k){
    let r=zero;
    for(let j=0;j<=k;j++)r=a(r,m(x[j],y[k-j]));
    return r;
  }
  for(let k=0;k<n;k++){
    V[k]=k===0?(strip?q(s(2,gamma),beta):q(logE(),a0)):zero;
    b[k]=k===0&&strip?beta:zero;
    K[k]=k===0?(strip?minus(sq(beta)):sq(a0)):zero;
    G[k]=a(k===0?one:zero,prod(L,L,k)); P[k]=prod(F,L,k);
    FF[k]=prod(Y,Y,k);
    RY[k]=s(.5,a(prod(K,FF,k),prod(R,R,k)));
    co[k]=prod(b,Y,k);
    TX[k]=a(prod(co,C,k),prod(R,S,k));
    TJ[k]=sub(prod(co,S,k),prod(R,C,k));
    real[k]=strip?minus(prod(G,TX,k)):zero;imag[k]=strip?minus(prod(G,TJ,k)):zero;
    l[k]=prod(K,F,k);y[k]=s(2,prod(K,Y,k));
    W[k]=minus(prod(P,RY,k));
    Ga[k]=prod(b,G,k);G2[k]=sub(s(.5,prod(G,FF,k)),B[k]);
    cross[k]=sub(prod(imag,X,k),prod(real,J,k));
    Omega[k]=sub(prod(Ga,G2,k),cross[k]);
    B0[k]=s(2,prod(V,b,k));
    let rhs=[prod(V,L,k),prod(V,l,k),s(2,prod(V,R,k)),prod(V,y,k),
      prod(V,W,k),prod(V,real,k),prod(V,imag,k),prod(V,Omega,k),
      minus(prod(B0,S,k)),prod(B0,C,k)];
    rhs.forEach((r,j)=>U[j][k+1]=q(r,p(k+1)));
  }
  return U;
}
function run(N,n){
  let h=inv(p(N));
  let Z=[one,zero,one,zero,zero,zero,zero,zero,one,zero];
  for (const strip of [false,true])
  for(let j=0;j<N;++j){
    let box=Z.map(x=>a(x,[-.5,.5]));
    let whole=integrate(strip,box,1);
    for(let t=0;t<Z.length;++t)verify(box[t],a(Z[t],m([0,h[1]],whole[t][1])));
    let U=integrate(strip,Z,n-1),R=integrate(strip,box,n);
    Z=U.map((x,t)=>{
      let v=R[t][n];
      for(let i=n-1;i>=0;i--)v=a(x[i],m(h,v));
      return v;
    });
    if(strip && j+1===230){
      let [F,L,Y,R]=Z;
      let U=q(Y,s(3,F)),V=sub(m(L,U),q(R,p(6)));
      let gain2=s(4,a(sq(U),sq(V)));
      verify([3.1497927384,3.1497927386],gain2);
      console.log(JSON.stringify({U,V,gain2}));
    }
  }
  let [F,L,Y,R,B,X,J,H,C,S]=Z;
  let cot=q(C,S),result=sub(sub(H,m(X,J)),m(sq(X),cot));
  verify([3.05775214,3.05775216],result);
  console.log(JSON.stringify({N,n,real:X,imag:J,H,cot,result,q:minus(q(R,Y)),Z:B}));
}
run(512,10);