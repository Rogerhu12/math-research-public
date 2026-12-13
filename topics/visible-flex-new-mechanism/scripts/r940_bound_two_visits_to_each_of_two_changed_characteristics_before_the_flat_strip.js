'use strict';
const {model,report,sin,cos,tan,d}=require('./r940_verify_the_negative_waist_and_its_supporting_center_curve.js');

function verify(end){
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
  const X=[x,y,z].map(x=>iv(x,.00038)),el=cut(1.5764,1.5765),ratio=mul(el,cut(.63661977,.63661978)),J=cut(1.04800,1.04808),jp=cut(.2917,.2918);
  const w0=vec(V,mul(J,k),T,mul(sc(-1),mul(J,m))),W=vec(w0,ratio,N,mul(sc(-1),mul(jp,ratio)));
  return [...W,...X,...T,...V,...N];
 }

 const all=end.map(v=>v.map(box).reduce(hull));
 const wx=all.reduce(hull)[0],h=2.6/8192;
 function visit(c,dir){
   const region=[];
   for(let i=0;i<end.length;i++)for(const q of end[i])if(Math.abs(i*h+dir*q[15]-c)<.0004){
    const v=q[13]/q[14];if(Math.abs(v)>.026)throw Error('atan domain');
    const eta=q[17]+v*(1-v*v*(1/3-v*v/5));
    region.push([iv(q[16]/2-eta,.0071),iv(q[16]/2+eta,.0071),...box(q).slice(3)])
   }
   return region.reduce(hull)
 }
 const positive=visit(.068,-1),negative=visit(-.068,-1),returning=visit(1.383,1);
 return {wx,positive,negative,returning}
}

const out=model(8192,true);
report(out);
const s=verify(out.end);
if(!(out.minor>1.331 && out.small>2.591 && s.wx[0]>-.833 && s.wx[1]<.833))
 throw Error('strip bound');
console.log(JSON.stringify({minor:out.minor,small:out.small,...s}));
