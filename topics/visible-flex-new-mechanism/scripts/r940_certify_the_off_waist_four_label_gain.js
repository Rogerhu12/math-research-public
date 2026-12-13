// Directed real enclosures for the optical change of the two-sided Airy belt.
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
const gamma=q(pi,root(p(8),2)), rootA=root(s(1.5,gamma),3), A=sq(rootA),sig=q(p(3),p(10));
// When v=(sqrt(A)-sqrt(-t))/sqrt(A), dx/dv=2 A (1-v)/(sigma M^2).
function integrate(I,Z,n){
  let U=Z.map(t=>[t]);
  let [F,L,Y,R,B,X,J,H,C,S]=U;
  let t=[],M=[],D=[],V=[],invD=[],b=[],K=[],G=[],P=[],FF=[],RY=[],co=[],si=[],TX=[],TJ=[],real=[],imag=[],l=[],y=[],W=[],Omega=[],Ga=[],G2=[],cross=[],B0=[],B1=[],B2=[],B3=[];
  function coeff(x,i){return i<0?zero:x[i]}
  function prod(x,y,k){
    let r=zero;
    for(let j=0;j<=k;j++)r=a(r,m(x[j],y[k-j]));
    return r;
  }
  for(let k=0;k<n;k++){
    t[k]=k===0?sub(one,I):k===1?p(-1):zero;
    let t2=prod(t,t,k);
    M[k]=a(k===0?one:zero,s(2,m(A,sub(k===0?one:zero,t2))));
    D[k]=m(sig,prod(M,M,k));
    if(k===0)invD[k]=inv(D[0]);
    else{
      let r=zero; for(let j=1;j<=k;j++)r=a(r,m(D[j],invD[k-j]));
      invD[k]=minus(q(r,D[0]));
    }
    V[k]=s(2,m(A,prod(t,invD,k)));
    b[k]=m(rootA,prod(D,t,k));K[k]=minus(prod(b,b,k));
    G[k]=a(k===0?one:zero,prod(L,L,k)); P[k]=prod(F,L,k);
    FF[k]=prod(Y,Y,k);
    RY[k]=s(.5,a(prod(K,FF,k),prod(R,R,k)));
    co[k]=prod(b,Y,k);
    TX[k]=a(prod(co,C,k),prod(R,S,k));
    TJ[k]=sub(prod(co,S,k),prod(R,C,k));
    real[k]=prod(G,TX,k);imag[k]=prod(G,TJ,k);
    l[k]=prod(K,F,k);y[k]=s(2,prod(K,Y,k));
    W[k]=minus(prod(P,RY,k));
    Ga[k]=prod(b,G,k);G2[k]=sub(s(.5,prod(G,FF,k)),B[k]);
    cross[k]=sub(prod(imag,X,k),prod(real,J,k));
    Omega[k]=sub(prod(Ga,G2,k),cross[k]);
    B0[k]=s(6,m(gamma,t2));
    let rhs=[prod(V,L,k),prod(V,l,k),s(2,prod(V,R,k)),prod(V,y,k),
      prod(V,W,k),prod(V,real,k),prod(V,imag,k),prod(V,Omega,k),
      minus(prod(B0,S,k)),prod(B0,C,k)];
    rhs.forEach((r,j)=>U[j][k+1]=q(r,p(k+1)));
  }
  return U;
}
function run(N,n){
  let h=inv(p(N));
  let Z=[one,zero,zero,one,inv(p(12)),zero,zero,zero,one,zero];
  for(let j=0;j<N;++j){
    let iv=[j/N,(j+1)/N];
    let box=Z.map(x=>a(x,[-.5,.5]));
    let whole=integrate(iv,box,1);
    for(let t=0;t<Z.length;++t)verify(box[t],a(Z[t],m([0,h[1]],whole[t][1])));
    let U=integrate(p(iv[0]),Z,n-1),R=integrate(iv,box,n);
    Z=U.map((x,t)=>{
      let v=R[t][n];
      for(let i=n-1;i>=0;i--)v=a(x[i],m(h,v));
      return v;
    });
    if(j===159){
      let [F,L,Y,R]=Z;
      let radial=q(Y,s(3,F)),height=sub(m(L,radial),q(R,p(6)));
      verify([.53348726430,.53348726431],radial);
      verify([-.23285080749,-.23285080748],height);
      console.log(JSON.stringify({station:160,N,radial,height}));
    }
  }
  let [F,L,Y,R,B,X,J,H,C,S]=Z;
  let cot=minus(q(S,C)),avg=s(2,a(H,m(X,J))),result=sub(avg,s(2,m(sq(J),cot)));
  console.log(JSON.stringify({N,n,real:X,imag:J,H,cot,avg,result}));
  verify([-.08471,-.08464],result);
}
run(512,10);
