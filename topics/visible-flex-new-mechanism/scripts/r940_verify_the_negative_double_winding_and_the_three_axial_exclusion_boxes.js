'use strict';
const {model,sin,cos,tan,d}=require('./r940_verify_the_negative_waist_and_its_supporting_center_curve.js');
function ring(end,H,disk){
 const {sqrt,min,max}=Math;
 const cut=(x,y=x)=>[x-1e-10,y+1e-10],iv=(x,e)=>cut(x-e,x+e),sc=x=>[x,x],add=([a,b],[c,d])=>cut(a+c,b+d),sub=([a,b],[c,d])=>cut(a-d,b-c),mul=([a,b],[c,d])=>cut(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d)),inv=([a,b])=>{if(!(a>0))throw Error("den");return cut(1/b,1/a)};
 const dot=(x,y)=>x.map((t,i)=>mul(t,y[i])).reduce(add);
 const hull=(a,b)=>a.map(([x,y],j)=>[min(x,b[j][0]),max(y,b[j][1])]);
 function box(q){
  let [x,y,z,tx,ty,tz,vx,vy,vz,nx,ny,nz,w,u,v,h,F,e]=q;
  const T=[tx,ty,tz].map(x=>iv(x,.0017)),V=[vx,vy,vz].map(x=>iv(x,.0017)),N=[nx,ny,nz].map(x=>iv(x,.00028));
  const sn=(u*cos(e)+v*sin(e))/sqrt(u*u+v*v),b=iv(sn,.0038),c=iv(q[21],.0038);
  const p=cut(d*tan(F*.5-.0032),d*tan(F*.5+.0032)),a=mul(sc(d*d),inv(p)),m=mul(mul(b,c),add(p,a)),k=sub(mul(mul(c,c),p),mul(mul(b,b),a));

  const eta=cut(1.0518,1.05183),r=cut(.29277,.29280),s=cut(.95616,.95620);
  const X=[x,y,z].map(t=>iv(t,.00038)),P=g=>[X[0],X[1],sub(X[2],g)];
  let W=P(cut(-.2,H)),A=dot(W,T),Y=P(sc(H)),C=dot(Y,V),B=dot(Y,N),D=sub(add(mul(s,B),mul(r,C)),eta),L=add(mul(s,N[2]),mul(r,V[2]));
  let U=P(sc(1.3162)),Z=sub(sc(0),U[2]),u0=mul(eta,mul(dot(U,T),inv(Z))),v0=mul(add(mul(eta,V[2]),mul(r,Z)),inv(dot(U,N)));
  return [k,add(dot(W,W),sc(0)),A,D,L,u0,v0]
 }
 const all=end.map(q=>q.map(box).reduce(hull)),n=all.length;
 function ext(a,b,fun){let r=1e6,i=-1;for(let j=a;j<b;j++){let s=fun(all[j]);if(s<r){r=s;i=j}}return [r,i]}
 return {
  weakK:ext(0,900,q=>.453-q[0][1]),weakP:ext(0,900,q=>1.65**2-q[1][1]),
  mid:ext(900,7900,q=>q[2][0]-disk),strong:ext(7900,n,q=>q[3][0]-disk),slope:ext(7900,n,q=>q[4][0]),
  start:ext(0,3700,q=>.7-q[5][1]),above:ext(3700,5000,q=>q[6][0]-1.10),far:ext(5000,5770,q=>q[5][0]-.7),
  below:ext(5770,n,q=>1.10-q[6][1]),sgn:ext(0,n,q=>q[5][0]+.7)
 };
}
let q=model(8192,true).end;
let out=[[1.46,.07],[1.52,.05],[1.75,.005]].map(([H,r])=>ring(q,H,r));
for(let row of out)for(let a of Object.values(row))if(!(a[0]>0))throw Error('comparison');
console.log(JSON.stringify(out));
