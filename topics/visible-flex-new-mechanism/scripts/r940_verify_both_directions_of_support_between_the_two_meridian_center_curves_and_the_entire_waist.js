'use strict';
const {model,sin,cos,tan,d}=require('./r940_verify_the_negative_waist_and_its_supporting_center_curve.js');
const neg=([a,b])=>[-b,-a];
function ring(end){
 const {sqrt,min,max}=Math,r=.292;
 const cut=(x,y=x)=>[x-1e-10,y+1e-10],iv=(x,e)=>cut(x-e,x+e),sc=x=>[x,x],add=([a,b],[c,d])=>cut(a+c,b+d),sub=([a,b],[c,d])=>cut(a-d,b-c),mul=([a,b],[c,d])=>cut(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d)),inv=([a,b])=>{if(!(a>0))throw Error("den");return cut(1/b,1/a)};
 const dot=(x,y)=>x.map((t,i)=>mul(t,y[i])).reduce(add),vec=(x,t,y,s)=>x.map((a,i)=>add(mul(a,t),mul(y[i],s)));
 const hull=(a,b)=>a.map(([x,y],j)=>[min(x,b[j][0]),max(y,b[j][1])]);
 function box(q){
  let [x,y,z,tx,ty,tz,vx,vy,vz,nx,ny,nz,w,u,v,h,F,e]=q;
  const T=[tx,ty,tz].map(x=>iv(x,.0017)),V=[vx,vy,vz].map(x=>iv(x,.0017)),N=[nx,ny,nz].map(x=>iv(x,.00028)),Y=[x-r*nx,y-r*ny,z-r*nz].map(x=>iv(x,.00048));
  const sn=(u*cos(e)+v*sin(e))/sqrt(u*u+v*v),b=iv(sn,.0038),c=iv(q[21],.0038);
  const p=cut(d*tan(F*.5-.0032),d*tan(F*.5+.0032)),a=mul(sc(d*d),inv(p)),m=mul(mul(b,c),add(p,a)),k=sub(mul(mul(c,c),p),mul(mul(b,b),a));
  const dn=vec(T,k,V,m),dy=vec(T,sub(sc(1),mul(sc(r),k)),V,mul(sc(-r),m));
  const az=sub(mul(k,V[2]),mul(m,T[2])),g=sub(k,mul(sc(r),add(mul(k,k),mul(m,m))));
  const pt=dot(N,Y.map((a,i)=>sub(a,i===2?sc(1.024):i===1?[-.53,.53]:sc(0))));
  return [...N,...Y,...dn,...dy,az,g,k,pt,add(Y[2],mul(sc(.604),Y[0])),b,m,...T,...V]
 }
 const all=end.map(q=>q.map(box).reduce(hull)),n=all.length;

 const data=all.slice(0,4050);
 function crossLow(n){
 let r=1,b=-1,c=-1;
 for(let i=0;i<=n;i+=8){let A=data.slice(i,i+8).reduce(hull);for(let j=0;j<=n;j+=8){let B=data.slice(j,j+8).reduce(hull),s=dot(A.slice(6,9),B.slice(9,12))[0];if(s<r){r=s;b=i;c=j}}}
 return [r,b,c]
 }
 function ext(a,b,fun){let r=1e6,i=-1;for(let j=a;j<b;j++){let s=fun(all[j]);if(s<r){r=s;i=j}}return [r,i]}
 function gap(q){
  let X=q.slice(3,6).map((x,j)=>sub(x,[[-0.000001,.000001],[-.529190,-.529189],[.529281,.529283]][j]));
  return dot(q.slice(0,3),X)[0];
 }

 return {
 near:crossLow(600),gap:ext(600,4020,gap),
 weakSlope:ext(0,4020,q=>sub(mul(q[1],sc(.34)),q[2])[0]),
 far:ext(4020,8193,q=>sub(add(q[15],mul(sc(-.099),neg(q[1]))),mul(sc(.495),neg(q[2])))[0]),
 weakDerivative:ext(90,500,q=>q[10][0]),weakWidth:ext(500,8193,q=>q[4][0]+.52918),
 weakEnd:ext(0,90,q=>min(-q[23][1]-.87,-q[1][1]-.44)),
 strongWidth:ext(0,5350,q=>1.1027-q[3][1]-2.3*max(0,q[5][1]-.3573)),
 strongSlope:ext(0,5350,q=>-q[2][1]-.089*q[0][1])
 };
}
let out=ring(model(8192,true).end);
for(let a of Object.values(out))if(!(a[0]>0))throw Error('comparison');
console.log(JSON.stringify(out));
