"use strict";
// Run with Node, no dependencies. Block-limit arithmetic only.
const D=10n**36n;
const lo=(x,y)=>x<y?x:y,hi=(x,y)=>x>y?x:y;
const rat=(n,d=1)=>{let z=D*BigInt(n),b=BigInt(d);
  if(b<=0n||z%b!==0n)throw Error("nondecimal");return [z/b,z/b]};
const n=a=>[-a[1],-a[0]], plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],minus=(a,b)=>plus(a,n(b));
function mult(a,b){
  const v=a.flatMap(x=>b.map(y=>x*y));
  return [v.reduce(lo)/D-1n,v.reduce(hi)/D+1n];
}
function div(a,b){
  if(b[0]<=0n)throw Error("denominator");
  const v=a.flatMap(x=>b.map(y=>x*D/y));
  return [v.reduce(lo)-1n,v.reduce(hi)+1n];
}
const sq=a=>mult(a,a),cube=a=>mult(a,sq(a));
function root(a){
  function rt(x){
    if(x<=0n)throw Error("root");
    let v=1n;while(v*v<x)v*=2n;
    for(;;){let w=(v+x/v)/2n;if(w>=v)return v;v=w}
  }
  return [rt(a[0]*D),rt(a[1]*D)+1n]
}
const zero=rat(0),one=rat(1),two=rat(2);
function trig(x,sign){
  if(x[0]<=0n||x[1]>3n*D)throw Error("argument");
  let c=one,s=zero,t=one;
  for(let j=1;j<=57;j++){
    t=div(mult(x,t),rat(j));
    if(sign<0&&j%4>=2){if(j%2)s=minus(s,t);else c=minus(c,t)}
    else{if(j%2)s=plus(s,t);else c=plus(c,t)}
  }
  return [c,s].map(t=>plus(t,[-1n,1n]));
}
const label=a=>{let v=(a[0]+a[1])*1000000000n/(2n*D),r=v*(D/1000000000n);
  if(a[0]<r-D/100000000n||a[1]>r+D/100000000n)throw Error("enclosure");
  return Number(v)/1e9};
const print=(tag,...X)=>console.log(tag,...X.map(label));
let Y=[[one,zero],[one,zero],[one,zero]],height=zero,curv=one;
function advance(d,t,sign){
  let prev=Y[0][0],start=curv;
  Y=Y.map(([y,v],i)=>{
    let [c,s]=trig(mult(rat(i+1),t),sign);
    let term=mult(y,mult(d,s));
    return [plus(mult(c,y),mult(v,div(s,d))),plus(mult(c,v),sign>0?term:n(term))];
  });
  let [f,p]=Y[0],[u,v]=Y[1],[w,z]=Y[2];
  height=plus(height,div(trig(t,sign)[1],mult(d,mult(prev,f))));
  curv=div(f,root(plus(one,sq(p))));
  print("f,p,Z,n,merStart,merEnd",f,p,height,curv,mult(sq(d),cube(start)),mult(sq(d),cube(curv)));
  print("pair2,pair3",u,v,w,z);
  let A=div(u,mult(rat(3),f)),B=div(w,mult(rat(8),f));
  print("r2,z2,r3,z3",A,minus(mult(p,A),div(v,rat(6))),B,minus(mult(p,B),div(z,rat(24))));
}
const dec=j=>rat(j,10000);
advance(dec(21642),mult(dec(21642),dec(1721)),1);
for(let [d,t,sign] of [[28853,1842,1],[40369,2400,1],[39942,1558,-1],[29395,924,-1],[21502,1098,-1]])
  advance(dec(d),dec(t),sign);
let [u,v]=Y[1],[w,z]=Y[2],T=dec(9249),[c,s]=trig(T,-1);
let A=mult(mult(u,w),s), B=mult(minus(mult(v,w),mult(u,z)),c), C=mult(mult(v,z),s);
let b=div(minus(root(minus(sq(B),mult(rat(4),mult(A,C)))),B),mult(two,A));
print("A,B,C,b",A,B,C,b);
advance(b,T,-1);
let [F,P]=Y[0],[U,V]=Y[1],q=div(n(V),U);
let L=plus(height,div(one,mult(F,plus(mult(q,F),P))));
print("q,nPole,L,capTest",q,div(one,q),L,minus(plus(one,sq(P)),sq(mult(q,F))));
