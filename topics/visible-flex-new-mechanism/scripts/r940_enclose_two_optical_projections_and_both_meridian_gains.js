// Directed real enclosures for the optical change of both planar resonances on the three-layer reference.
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
const db=q(p(8),p(5)), a0=q(p(9),p(5)), T1=q(p(11),p(40)),
      gamma=m(root(q(p(2),p(75)),2),pi), T=sub(s(2,gamma),T1);
// Strict bracket for the smaller speed in the double-resonance proof.
const beta=[.400087708999,.400087710001];
const layers=[[p(.5),zero,sq(a0)],[q(T1,db),db,minus(sq(db))],[q(T,beta),beta,minus(sq(beta))]];
function integrate(strip,Z,n,mode){
  let U=Z.map(t=>[t]);
  let [F,L,Y,R,B,X,J,H,C,S]=U;
  let V=[],b=[],K=[],G=[],P=[],FF=[],RY=[],co=[],si=[],TX=[],TJ=[],real=[],imag=[],l=[],y=[],W=[],Omega=[],Ga=[],G2=[],cross=[],B0=[],B1=[],B2=[],B3=[];
  function prod(x,y,k){
    let r=zero;
    for(let j=0;j<=k;j++)r=a(r,m(x[j],y[k-j]));
    return r;
  }
  for(let k=0;k<n;k++){
    V[k]=k===0?layers[strip][0]:zero;
    b[k]=k===0?layers[strip][1]:zero;
    K[k]=k===0?layers[strip][2]:zero;
    G[k]=a(k===0?one:zero,prod(L,L,k)); P[k]=prod(F,L,k);
    FF[k]=prod(Y,Y,k);
    RY[k]=s(.5,a(prod(K,FF,k),prod(R,R,k)));
    co[k]=prod(b,Y,k);
    TX[k]=a(prod(co,C,k),prod(R,S,k));
    TJ[k]=sub(prod(co,S,k),prod(R,C,k));
    real[k]=strip?minus(prod(G,TX,k)):zero;imag[k]=strip?minus(prod(G,TJ,k)):zero;
    l[k]=prod(K,F,k);y[k]=s(mode,prod(K,Y,k));
    W[k]=minus(prod(P,RY,k));
    Ga[k]=prod(b,G,k);G2[k]=sub(s(.5,prod(G,FF,k)),B[k]);
    cross[k]=sub(prod(imag,X,k),prod(real,J,k));
    Omega[k]=sub(prod(Ga,G2,k),s(mode/2,cross[k]));
    B0[k]=s(mode,prod(V,b,k));
    let rhs=[prod(V,L,k),prod(V,l,k),s(mode,prod(V,R,k)),prod(V,y,k),
      prod(V,W,k),prod(V,real,k),prod(V,imag,k),prod(V,Omega,k),
      minus(prod(B0,S,k)),prod(B0,C,k)];
    rhs.forEach((r,j)=>U[j][k+1]=q(r,p(k+1)));
  }
  return U;
}
function run(N,n,mode){
  let h=inv(p(N));
  let Z=[one,zero,one,zero,zero,zero,zero,zero,one,zero];
  for (const strip of [0,1,2])
  for(let j=0;j<N;++j){
    let box=Z.map(x=>a(x,[-.01,.01]));
    for(let r=0;r<=8;r++){
      let whole=integrate(strip,box,1,mode);
      let T=Z.map((x,t)=>a(x,m([0,h[1]],whole[t][1])));
      if(r===8)for(let t=0;t<Z.length;++t)verify(box[t],T[t]);
      let next=false;
      for(let t=0;t<Z.length;t++){
        if(T[t][0]<=box[t][0]||T[t][1]>=box[t][1]){
          next=true;
          let w=.5*(T[t][1]-T[t][0])+.001;
          box[t]=a(T[t],[-w,w]);
        }
      }
      if(!next)break;
    }
    let U=integrate(strip,Z,n-1,mode),R=integrate(strip,box,n,mode);
    Z=U.map((x,t)=>{
      let v=R[t][n];
      for(let i=n-1;i>=0;i--)v=a(x[i],m(h,v));
      return v;
    });
    if((strip===2&&j+1===44)||(strip===1&&j+1===165)){
      let [F,L,Y,R]=Z;
      let U=q(Y,s(mode*mode-1,F)),V=sub(m(L,U),q(R,p(mode*(mode*mode-1))));
      let gain2=s(4,a(sq(U),sq(V)));
      console.log(JSON.stringify({strip,step:j+1,mode,U,V,gain2}));
    }
  }
  let [F,L,Y,R,B,X,J,H,C,S]=Z;
  let cot=q(C,S),result=sub(H,s(mode/2,a(m(X,J),m(sq(X),cot))));
  verify(mode===2?[18.16863,18.16865]:[192.8534,192.8539],result);
  console.log(JSON.stringify({N,n,real:X,imag:J,H,cot,result,q:minus(q(R,Y)),Z:B}));
}
for(let l of [2,4])run(256,11,l);