'use strict';
const {model,report,sin,cos,tan,d}=require('./r940_verify_the_negative_waist_and_its_supporting_center_curve.js');
// Compare the two projections on the whole starting quarter, in the
// enclosures of the constant-negative waist verifier.

function ring(end){
 const {sqrt,min,max}=Math,r=.292;
 const cut=(x,y=x)=>[x-1e-10,y+1e-10],iv=(x,e)=>cut(x-e,x+e),sc=x=>[x,x],add=([a,b],[c,d])=>cut(a+c,b+d),sub=([a,b],[c,d])=>cut(a-d,b-c),mul=([a,b],[c,d])=>cut(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d)),inv=([a,b])=>{if(!(a>0))throw Error("den");return cut(1/b,1/a)};
 const vec=(x,t,y,s)=>x.map((a,i)=>add(mul(a,t),mul(y[i],s)));
 const hull=(a,b)=>a.map(([x,y],j)=>[min(x,b[j][0]),max(y,b[j][1])]);
 function box(q){
  let [x,y,z,tx,ty,tz,vx,vy,vz,nx,ny,nz,w,u,v,h,F,e]=q;
  const T=[tx,ty,tz].map(x=>iv(x,.0017)),V=[vx,vy,vz].map(x=>iv(x,.0017)),N=[nx,ny,nz].map(x=>iv(x,.00028)),Y=[x-r*nx,y-r*ny,z-r*nz].map(x=>iv(x,.00048));
  const sn=(u*cos(e)+v*sin(e))/sqrt(u*u+v*v),b=iv(sn,.0038),c=iv(q[21],.0038);
  const p=cut(d*tan(F*.5-.0032),d*tan(F*.5+.0032)),a=mul(sc(d*d),inv(p)),m=mul(mul(b,c),add(p,a)),k=sub(mul(mul(c,c),p),mul(mul(b,b),a));
  const X=[x,y,z].map(x=>iv(x,.00038)),el=cut(1.5764,1.5765),ratio=mul(el,cut(.63661977,.63661978)),J=cut(1.04800,1.04808),jp=cut(.2917,.2918);
  const w0=vec(V,mul(J,k),T,mul(sc(-1),mul(J,m))),W=vec(w0,ratio,N,mul(sc(-1),mul(jp,ratio)));
  const clock=mul(ratio,J),P=X.slice();P[2]=sub(P[2],sc(1.3162));
  const tr=T.map((t,i)=>{let j=(i+1)%3,k=(i+2)%3;return sub(mul(t,clock),sub(mul(W[j],P[k]),mul(W[k],P[j])))});
  return [...tr,sub(W[2],sc(1))];
 }
 const all=end.map(q=>q.map(box).reduce(hull)),n=all.length;
 let g=99,f=99,z=99,w=99;
 for(let q of all){const [x,y,t,a]=q;
  if(y[0]<=0&&y[1]>=0)g=min(g,x[0]);if(a[0]<=0&&a[1]>=0)f=min(f,-t[1]);z=min(z,max(x[0],-x[1],y[0],-y[1]));w=min(w,max(a[0],-a[1],t[0],-t[1]));
 }
 return {g,f,z,w,start:all[0],end:all[n-1]}
}

// The limiting collision and the two additional one-wave visits.
function pulse(){
 const {min,max}=Math,cut=(x,y=x)=>[x-1e-10,y+1e-10],sc=x=>[x,x],add=([a,b],[c,d])=>cut(a+c,b+d),sub=([a,b],[c,d])=>cut(a-d,b-c),mul=([a,b],[c,d])=>cut(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d)),inv=([a,b])=>{if(!(a>0))throw Error("den");return cut(1/b,1/a)};
 const neg=x=>sub(sc(0),x),vec=(x,t,y,s)=>x.map((a,i)=>add(mul(a,t),mul(y[i],s)));
 const ratio=cut(1.0035,1.0037),J=cut(1.04800,1.04808),jp=cut(.2917,.2918),co=cut(.9960,.9962),sn=cut(.0885,.0887),B=cut(.3035,.3038),Z=cut(.3313,.3317),clk=mul(ratio,J),zero=sc(0),d0=sc(.93);
 const a=cut(.2970,.2973),b=cut(2.032,2.036);
 function points(al,ah){
  const e=cut(sin(al),sin(ah)),c=cut(cos(ah),cos(al)),X=[add(sub(cut(1.37907,1.37912),B),mul(mul(B,J),c)),neg(mul(mul(B,J),e)),sub(Z,sc(1.3162))],V=[mul(sn,c),neg(mul(sn,e)),co],T=[e,c,zero],N=[mul(co,c),neg(mul(co,e)),neg(sn)];
  return [[a,a],[a,b],[b,b],[b,a]].map(([u,v])=>{
   const ik=inv(add(u,v)),k=mul(sc(1.86),ik),m=mul(d0,mul(sub(u,v),ik)),w=vec(vec(V,mul(J,k),T,neg(mul(J,m))),ratio,N,neg(mul(jp,ratio)));
   const tr=T.map((t,i)=>{let j=(i+1)%3,k=(i+2)%3;return sub(mul(t,clk),sub(mul(w[j],X[k]),mul(w[k],X[j])))});
   return [tr[0],tr[1],sub(w[2],sc(1)),tr[2]];
  });
 }
 const quarter=points(.108,.115);
 function cross(p,q){return [0,2].map(j=>sub(mul(p[j],q[j+1]),mul(p[j+1],q[j]))[0])}
 return {quarter,crosses:quarter.map((q,i)=>cross(q,quarter[(i+1)%4])),aliases:[points(.72,.75),points(.49,.53)].map(([p,q])=>cross(p,q))}
}

function check(modelOutput){
 const {end,yAlias}=modelOutput,b=ring(end),p=pulse();
 if(!(yAlias<.35&&b.g>.23&&b.f>.50&&b.z>.21&&b.w>.41&&b.start[0][0]>.66&&b.end[1][1]<-3.44&&b.start[3][1]<-.61&&b.end[3][0]>2.23&&p.crosses.flat().every(v=>v>.36)&&p.aliases.flat().every(v=>v>2)))throw Error('degree check');
 return {yAlias,ray:b,crosses:p.crosses,aliases:p.aliases};
}
const s=model(8192,true);
report(s);
console.log(JSON.stringify(check(s)));
