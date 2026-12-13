"use strict";
// Initial route from every lower edge point to the far side on the travelling twist.
// All elementary interval operations use binary64 with explicit padding.
// No functions of the host libm are trusted for transcendental enclosures.
function requireTrue(v,label) { if (!v) throw Error(label); }
function padded(l,r) {
    requireTrue(l<=r && l>-1e20 && r<1e20,"finite arithmetic");
    const d=(1+Math.max(Math.abs(l),Math.abs(r)))*2**(-48);
    return [l-d,r+d];
}
const point=x=>[x,x], dec=x=>padded(x,x);
const add=([a,b],[c,d])=>padded(a+c,b+d);
const neg=([a,b])=>[-b,-a];
function times([a,b],[c,d]) {
    const u=a*c,v=b*d,w=a*d,z=b*c;
    return padded(Math.min(u,v,w,z),Math.max(u,v,w,z));
}
const sub=(x,y)=>add(x,neg(y));
const div=(x,[a,b])=>{requireTrue(a>0,"denominator");return times(x,padded(1/b,1/a));};
const sq=x=>times(x,x),scale=(t,x)=>times(point(t),x);
const norm=([a,b])=>Math.max(Math.abs(a),Math.abs(b));
const mid=([a,b])=>(a+b)*.5;
function root(x){
    const l=Math.sqrt(x[0])-1e-12,r=Math.sqrt(x[1])+1e-12;
    requireTrue(l>0 && sq(point(l))[1]<x[0] && sq(point(r))[0]>x[1],"root enclosure");
    return [l,r];
}
const pi=[3.14159265358979,3.14159265358980],one=point(1),H=dec(2.9),b=dec(1.01);
const a=dec(1.74),B=dec(2.26),A=dec(.318),c=div(pi,scale(2,H)),half=scale(.5,pi);
const zero=point(0),err=[-1e-17,1e-17];
function trig(x,s){
  requireTrue(norm(x)<1.58,"range");
  const t=neg(sq(x));
  let d=one;
  for(let i=14;i>=1;i--){
    const n=2*i+s;
    d=add(one,div(times(t,d),point(n*(n-1))));
  }
  return add(s?times(x,d):d,err)
}
function arc(s){
  const v=dec(s),t=neg(sq(v));let x=point(0);
  requireTrue(norm(v)<.33,"atan");
  for(let k=22;k>=0;k--)x=add(div(one,point(2*k+1)),times(t,x));
  return add(times(v,x),err)
}
const sector=times(b,arc(.325));
const q=sub(div(A,c),dec(.01)),co=trig(q,0),sn=trig(q,1);
const endpoint=[[2.81424456,2.81424458],[3.21217692,3.21217695],[.62695102,.62695105]];
function chord(x,cu,su){
    const z=neg(add(B,times(b,cu)));
    const dx=sub(endpoint[0],add(times(x,co),times(z,sn)));
    const dy=add(endpoint[1],add(H,times(b,su)));
    const dz=sub(endpoint[2],sub(times(z,co),times(x,sn)));
    return root(add(add(sq(dx),sq(dy)),sq(dz)))
}
function speed(L,X,Z,P,Q,U,V,r){
    const [lambda,lp]=L;
    const R=add(times(Z,U),times(X,V));
    const v=times(lambda,R);
    const Rp=add(add(times(Q,U),times(P,V)),times(r,sub(times(Z,V),times(X,U))));
    const vp=add(times(lp,R),times(lambda,Rp));
    const W=root(add(one,sq(v))),s=div(b,W),T=div(times(s,vp),sq(W)),sp=neg(times(T,v));
    const x=add(X,times(s,U)),z=sub(Z,times(s,V));
    const dx=sub(add(add(P,times(sp,U)),times(times(s,r),V)),times(lambda,z));
    const dz=add(add(sub(Q,times(sp,V)),times(times(s,r),U)),times(lambda,x));
    return root(add(add(sq(dx),sq(dz)),sq(add(one,T))))
}
const N=2048;
function station(l,h){
   const width=sub(h,l),r=[];
   for(let i=0;i<N;i++){
      const t=[i/N,(i+1)/N],u=times(c,add(l,times(width,t)));
      r.push([t,[neg(times(A,trig(u,0))),times(times(A,c),trig(u,1))]]);
   }
   return {width,r}
}
function price(m,n){
   const e=station(neg(H),dec(m)),f=station(dec(m),dec(n)),g=station(dec(n),H);
   const rate=div(half,f.width),slope=div(sub(B,b),g.width);
   let v=zero,w=zero;
   for(const [t,L] of f.r){
       const u=times(half,t);
       v=add(v,speed(L,a,neg(B),zero,zero,trig(u,1),trig(u,0),rate));
   }
   for(const [t,L] of g.r){
       const Z=sub(times(sub(B,b),t),B);
       w=add(w,speed(L,a,Z,zero,slope,one,zero,zero));
   }
   const rest=add(sector,scale(1/N,add(times(f.width,v),times(g.width,w))));
   return x=>{
      const dx=sub(a,x),P=div(dx,e.width);
      let cost=zero;
      for(const [t,L] of e.r)
        cost=add(cost,speed(L,add(x,times(dx,t)),neg(B),P,zero,zero,one,zero));
      return add(rest,scale(1/N,times(e.width,cost)))
   }
}
const table=[[-1.74,-.75,.25,1.2],[-.75,.25,-.45,.8],[.25,1.25,-1.2,.5],[1.25,1.74,-1.95,.15]];
const S=128;
for(const [low,high,m,n] of table){
    let priceAt=price(m,n),gap=Infinity,ratio=Infinity,first=Infinity;
    for(let i=0;i<S;i++){
       const x=add(dec(low),times(sub(dec(high),dec(low)),[i/S,(i+1)/S]));
       const L=priceAt(x);
       const f=chord(x,zero,one),travel=add(L,times(half,b));
       gap=Math.min(gap,sub(f,travel)[0]);
       ratio=Math.min(ratio,div(f,travel)[0]);
       const h=dec(.52);
       first=Math.min(first,div(chord(x,trig(h,0),trig(h,1)),add(L,times(h,b)))[0]);
    }
    requireTrue(gap>.066 && ratio>1.008 && first>1.167,"edge margin");
    console.log({low,high,gap,ratio,first})
}
const x=zero,l=price(-.5,.8)(zero);
const t=dec(.01),r=root(add(one,sq(t)));
const side=add(l,times(b,arc(.01))),end=chord(x,div(one,r),div(t,r));
requireTrue(side[1]<6.655 && end[0]>8.364,"central foot");
console.log({side,end});
