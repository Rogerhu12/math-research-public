// Directed real enclosures for the optical change of coupled optical matrix on the two-belt double resonance.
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
function trig(x,hyper,sine){
 let t=sine?x:one,S=t;
 for(let i=1;i<=19;i++){
   let h=2*i+(sine?1:0);
   t=q(m(t,sq(x)),p(h*(h-1)));
   S=hyper||i%2===0?a(S,t):sub(S,t);
 }
 return a(S,[-1.e-28,1.e-28]);
}
let A=q(p(11),p(10)),a1=q(p(31),p(20)),s1=q(p(53),p(125)),s2=q(p(27),p(50)),s3=q(p(199),p(500));
function initial(l){
 let t=s(l,s1),T=s(l,s2),u=trig(t,false,false),v=minus(m(A,trig(t,false,true))),c=trig(T,true,false),b=trig(T,true,true);
 return [a(m(c,u),q(m(b,v),a1)),a(m(m(a1,b),u),m(c,v))];
}
let [u,v]=initial(2),[w,z]=initial(4),sn=trig(s(2,s3),false,true),cs=trig(s(2,s3),false,false);
function poly(b){return a(m(sn,a(m(m(u,w),sq(b)),m(v,z))),m(m(b,cs),sub(m(v,w),m(u,z))))}
const beta=[1.6407553457,1.6407553461];
if(poly(p(beta[0]))[0]<=0||poly(p(beta[1]))[1]>=0)throw Error("bracket");
const layers=[[q(s1,A),A,minus(sq(A))],[q(s2,a1),zero,sq(a1)],[q(s3,beta),beta,minus(sq(beta))]];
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
    real[k]=strip!==1?minus(prod(G,TX,k)):zero;imag[k]=strip!==1?minus(prod(G,TJ,k)):zero;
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
  let endpoints=[Z.slice(0,4)],optical=[];
  for (const strip of [0,1,2]){
  Z.splice(5,5,zero,zero,zero,one,zero);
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
  }
  let [F,L,Y,R,B,X,J,H,C,S]=Z;
  endpoints.push(Z.slice(0,4));
  if(strip!==1)optical.push(sub(H,s(mode/2,a(m(X,J),m(sq(X),q(C,S))))));
 }
 return {optical,endpoints}
}
function calc(N=168,n=10){
 let a2=run(N,n,2),a4=run(N,n,4),[C11,C21]=a2.optical,[C12,C22]=a4.optical,det=sub(m(C11,C22),m(C12,C21));
 let x=a2.endpoints,b=a4.endpoints,top=zero,total=zero,Z=[],N0=[],c0=[],end=[];
 for(let i=0;i<3;i++){
   let [f,p0,Y,R]=x[i],B=layers[i][2];
   let J=sub(m(B,sq(Y)),sq(R));
   function Q([f,P,Y,R]){return sub(m(s(4,R),a(sq(f),s(5,q(sq(P),B)))),s(16,m(m(f,P),Y)))}
   total=a(total,m(J,sub(Q(b[i+1]),Q(b[i]))));
   let speed=[A,a1,beta][i],time=[s1,s2,s3][i];
   let diff=q(trig(time,i===1,true),m(speed,m(f,x[i+1][0])));
   top=a(top,diff);Z.push(top);
   end.push(sub(top,q(x[i+1][1],x[i+1][0])));
 }
 let [F,P,Y,R]=x[3],t=minus(q(R,Y)),H=a(top,inv(m(F,a(m(t,F),P))));
 for(let i=0;i<=3;i++){
   let [f,p0]=x[i],B=i===3?sq(t):layers[i][2];
   let nf=sub(sq(f),q(sq(p0),B));
   N0.push(sub(a(one,sq(p0)),m(B,sq(f))));
   c0.push(m(sq(B),m(nf,sq(nf))));
 }
 verify([.00028849,.00028850],det);
 verify([-.01629559,-.01629558],q(minus(total),p(32)));
 for(let a of c0)verify([0,4.132],a);
 let mat={C11,C12,C21,C22,det,I4:q(minus(total),p(32)),t,F,P,Y,R,N0,c0,H,Z,end,x,b,u,v,w,z};
 console.log(JSON.stringify(mat));
}
calc();
