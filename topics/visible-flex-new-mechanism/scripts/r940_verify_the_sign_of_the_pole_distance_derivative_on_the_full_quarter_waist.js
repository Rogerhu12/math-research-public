'use strict';
const {model,sin,cos,tan,d}=require('./r940_verify_the_negative_waist_and_its_supporting_center_curve.js');
function ring(end){
 const {sqrt,min,max}=Math;
 const cut=(x,y=x)=>[x-1e-10,y+1e-10],iv=(x,e)=>cut(x-e,x+e),sc=x=>[x,x],add=([a,b],[c,d])=>cut(a+c,b+d),sub=([a,b],[c,d])=>cut(a-d,b-c),mul=([a,b],[c,d])=>cut(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d)),inv=([a,b])=>{if(!(a>0))throw Error("den");return cut(1/b,1/a)};
 const dot=(x,y)=>x.map((t,i)=>mul(t,y[i])).reduce(add);
 const hull=(a,b)=>a.map(([x,y],j)=>[min(x,b[j][0]),max(y,b[j][1])]);
 function box(q){
  let [x,y,z,tx,ty,tz,vx,vy,vz,nx,ny,nz,w,u,v,h,F,e]=q;
  const T=[tx,ty,tz].map(x=>iv(x,.0017)),V=[vx,vy,vz].map(x=>iv(x,.0017)),N=[nx,ny,nz].map(x=>iv(x,.00028));
  const sn=(u*cos(e)+v*sin(e))/sqrt(u*u+v*v),b=iv(sn,.0038),c=iv(q[21],.0038);
  const p=cut(d*tan(F*.5-.0032),d*tan(F*.5+.0032)),a=mul(sc(d*d),inv(p)),m=mul(mul(b,c),add(p,a)),k=sub(mul(mul(c,c),p),mul(mul(b,b),a));
  const U=[x,y,z-1.3162].map(x=>iv(x,.00038)),W=dot(U,T),C=dot(U,V),B=dot(U,N),F1=sub(sub(sc(1),mul(cut(.2783,.2784),C)),mul(k,B));return [W,F1]
 }
 const all=end.map(q=>q.map(box).reduce(hull)),n=all.length;

 function ext(a,b,fun){let r=1e6,i=-1;for(let j=a;j<b;j++){let s=fun(all[j]);if(s<r){r=s;i=j}}return [r,i]}
 return {mid:ext(200,7800,q=>q[0][0]),weak:ext(0,200,q=>q[1][0]),strong:ext(7800,8193,q=>-q[1][1])};
}
let out=ring(model(8192,true).end);
for(let a of Object.values(out))if(!(a[0]>0))throw Error('comparison');
console.log(JSON.stringify(out));
