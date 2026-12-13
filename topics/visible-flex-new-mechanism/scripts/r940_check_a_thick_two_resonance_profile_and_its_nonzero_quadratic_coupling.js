// No dependencies. The fixed inputs are exact. The printed intervals
// refer to the piecewise constant reference before smoothing.
'use strict';
const scale=10n**36n;
function floor(a,b) {
  if(b<0n) return floor(-a,-b);
  return a/b-(a%b<0n ? 1n:0n);
}
function lowerRoot(a){
  if(a<0n) throw Error('root');
  if(a===0n)return 0n;
  let b=a,c;
  while((c=(b+a/b)>>1n)<b)b=c;
  return b;
}
const L=x=>Array.isArray(x)?x:[BigInt(x)*scale,BigInt(x)*scale];
const neg=x=>[-L(x)[1],-L(x)[0]];
const plus=(...x)=>x.map(L).reduce(([a,b],[c,d])=>[a+c,b+d]);
const mul=(...x)=>x.map(L).reduce(([a,b],[c,d])=>{
  let k=[a*c,a*d,b*c,b*d].sort((p,q)=>p<q?-1:p>q?1:0);
  return [floor(k[0],scale),-floor(-k[3],scale)];
});
const div=(x,y)=>{
  let [a,b]=L(y);if(a<=0n&&b>=0n)throw Error('zero');
  return mul(x,[floor(scale**2n,b),-floor(-(scale**2n),a)]);
};
const sq=x=>mul(x,x);
const root=x=>[lowerRoot(scale*L(x)[0]),1n+lowerRoot(scale*L(x)[1])];
const sym=x=>[neg(x)[0],L(x)[1]];
function atanRecip(k){
  let s=L(0),w=div(1,k);
  for(let i=0;i<30;i++){
    s=plus(s,div(w,2*i+1));w=div(neg(w),k*k);
  }
  return plus(s,sym(w));
}
const pi=plus(mul(16,atanRecip(5)),mul(-4,atanRecip(239)));

function pair(t,j,h){
  if(t[0]<=0n||t[1]>=scale)throw Error('angle');
  let y=L(0),w=j?t:L(1);
  for(let k=j;k<40;k+=2){
    y=plus(y,w);w=div(mul(h?1:-1,w,t,t),(k+1)*(k+2));
  }
  return plus(y,sym(mul(2,w)));
}
function blocks(t,h=false){
  let x=pair(t,0,h),y=pair(t,1,h),A=[[x,y]];
  for(let i=1;i<=2;i++){
    [x,y]=[plus(sq(x),mul(h?1:-1,y,y)),mul(2,x,y)];
    A.push([x,y]);
  }
  return A;
}
function step(data,g,a,h=false){
  return g.map(([c,s],i)=>{
    let [u,v]=data[i];
    return [plus(mul(c,u),div(mul(s,v),a)),
            plus(mul(c,v),mul(h?1:-1,a,s,u))];
  })
}
const a=div(9,5),d=div(8,5),t1=div(11,40);
const t=plus(mul(2,pi,root(div(2,75))),neg(t1));
const g1=blocks(div(a,2),true),g2=blocks(t1),g3=blocks(t);
const y0=[[L(1),L(0)],[L(1),L(0)],[L(1),L(0)]];
const y1=step(y0,g1,a,true),y2=step(y1,g2,d);
const [[f2,p2],[u,v],[w,z]]=y2,[c,s]=g3[1];
const A2=mul(u,w,s),A1=mul(plus(mul(v,w),neg(mul(u,z))),c),A0=mul(v,z,s);
const b=div(plus(neg(A1),root(plus(sq(A1),mul(-4,A0,A2)))),mul(2,A2));
const y3=step(y2,g3,b);
const [[F,P],[Y,U],[Y4,V]]=y3,q=div(neg(U),Y);
function Q(B,[[f,p],_,[y,v]]){
  return plus(mul(4,v,plus(sq(f),div(mul(5,p,p),B))),mul(-16,f,p,y));
}
let N=L(0);const contrib=[];
for(let [l,r,B] of [[y0,y1,sq(a)],[y1,y2,neg(sq(d))],[y2,y3,neg(sq(b))]]){
   let [h,k]=l[1];
   let J=plus(mul(B,h,h),neg(sq(k)));
   let x=div(mul(J,plus(Q(B,r),neg(Q(B,l)))),8);
   contrib.push(x);N=plus(N,x);
}
const I4=div(N,-4),Nend=div(N,Y4);
const [f1,p1]=y1[0];
const Z1=div(g1[0][1],mul(a,f1)),Z2=plus(Z1,div(g2[0][1],mul(d,f1,f2)));
const Z=plus(Z2,div(g3[0][1],mul(b,f2,F)));
const height=plus(Z,div(1,mul(F,plus(P,mul(q,F)))));
const radius=(f,z)=>root(plus(div(1,sq(f)),sq(z)));
const angular=(f,p)=>div(f,root(plus(1,sq(p))));
const n1=angular(f1,p1),n2=angular(f2,p2),n3=angular(F,P),np=div(1,q);
const meridian=(g,n)=>mul(g,g,n,n,n);
const checks={t,f1,p1,f2,p2,u,v,w,z,A2,A1,A0,b,F,P,Y,U,Y4,V,q,Z1,Z2,Z,height,
       r1:radius(f1,Z1),r2:radius(f2,Z2),r3:radius(F,Z),n1,n2,n3,np,
       k1:meridian(a,n1),k2:meridian(d,n2),k3:meridian(b,n3),k4:meridian(q,n3),
       N1:contrib[0],N2:contrib[1],N3:contrib[2],N,Nend,I4};
function write(v){
 let w=(v<0n?-v:v).toString().padStart(10,'0');
 return (v<0n?'-':'')+w.slice(0,-9)+'.'+w.slice(-9);
}
for(let [name,[lo,hi]] of Object.entries(checks)){
 let a=floor(lo,10n**27n),b=-floor(-hi,10n**27n);
 console.log(name,write(a),write(b));
}
