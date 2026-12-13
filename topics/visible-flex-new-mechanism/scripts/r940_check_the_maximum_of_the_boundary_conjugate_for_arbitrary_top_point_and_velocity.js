'use strict';
const {model,sin,cos,tan,d}=require('./r940_verify_the_negative_waist_and_its_supporting_center_curve.js');
function ring(end){
 const {sqrt,min,max}=Math;
 const cut=(x,y=x)=>[x-1e-10,y+1e-10],iv=(x,e)=>cut(x-e,x+e),sc=x=>[x,x],add=([a,b],[c,d])=>cut(a+c,b+d),sub=([a,b],[c,d])=>cut(a-d,b-c),mul=([a,b],[c,d])=>cut(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d)),inv=([a,b])=>{if(!(a>0))throw Error("den");return cut(1/b,1/a)};
 const dot=(x,y)=>x.map((t,i)=>mul(t,y[i])).reduce(add);
 const hull=(a,b)=>a.map(([x,y],j)=>[min(x,b[j][0]),max(y,b[j][1])]);
 function box(q,i,H){
  let [x,y,z,tx,ty,tz,vx,vy,vz,nx,ny,nz,w,u,v,h,F,e]=q;
  const T=[tx,ty,tz].map(x=>iv(x,.0017)),V=[vx,vy,vz].map(x=>iv(x,.0017)),N=[nx,ny,nz].map(x=>iv(x,.00028));
  const sn=(u*cos(e)+v*sin(e))/sqrt(u*u+v*v),b=iv(sn,.0038),c=iv(q[21],.0038);
  const p=cut(d*tan(F*.5-.0032),d*tan(F*.5+.0032)),a=mul(sc(d*d),inv(p)),m=mul(mul(b,c),add(p,a)),k=sub(mul(mul(c,c),p),mul(mul(b,b),a));

  const eta=cut(1.0518,1.05183),r=cut(.29277,.29280);
  const X=[x,y,z].map(t=>iv(t,.00038)),P=g=>[X[0],X[1],sub(X[2],g)];

  const Y=X[1],Z=sub(sc(H),X[2]),den=sub(mul(k,V[2]),mul(m,T[2])),L=sub(mul(eta,den),mul(r,N[2]));
  const R=add(mul(Z,V[1]),mul(Y,V[2])),S=add(mul(Z,T[1]),mul(Y,T[2])),W=add(mul(Z,N[1]),mul(Y,N[2]));
  const intercept=sub(mul(eta,add(T[0],sub(mul(k,R),mul(m,S)))),mul(r,W));
  const deriv=add(Y,mul(Z,mul(sub(mul(k,V[1]),mul(m,T[1])),inv(den))));
  const low=sub(add(mul(eta,V[2]),mul(r,Z)),dot(P(sc(H)),N));
  return [L,intercept,deriv,R,S,add(R,mul(sc(.33),S)),iv(i*2.6/8192-h,.00032),iv(h,.00016),low,Y,N[1],X[0]]
 }
 let all=end.map((qs,i)=>qs.flatMap(q=>[.78,1.52].map(H=>box(q,i,H))).reduce(hull));
 function ext(a,b,fun){let r=1e6,i=-1;for(let j=a;j<b;j++){let s=fun(all[j]);if(s<r){r=s;i=j}}return [r,i]}
 return {tip:all[8192][11],low:all[4800][8],early:ext(0,5080,q=>1-q[0][1]),mid:ext(5080,5182,q=>q[1][0]),der:ext(5080,5350,q=>-q[2][1]),sign:ext(5080,5350,q=>-q[10][1]),front:ext(5182,5350,q=>q[6][0]),end:ext(5350,8193,q=>q[6][0]),yMax:ext(5182,5350,q=>.35-q[7][1]),rs:ext(5182,5350,q=>-q[5][1]),s:ext(5182,5350,q=>q[4][0])}
}
let res=ring(model(8192,true).end);
for(let [k,w] of Object.entries(res)){
 let bound={tip:1.39,low:.14,early:.079,mid:.092,der:.255,sign:.719,front:1.297,end:1.352,yMax:.0029,rs:.030,s:.292}[k];
 if(!(w[0]>bound))throw Error(k);
}
console.log(JSON.stringify(res));