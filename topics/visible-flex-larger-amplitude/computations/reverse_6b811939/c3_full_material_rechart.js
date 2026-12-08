'use strict';
// Material coordinates x=s/L, y=p/(2pi/3). Each time map is a composition
// of a boundary-fixed increasing interval map and a degree-one circle map.
const period=2*Math.PI/3;
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function spline(t,k){
 const a=Math.abs(t),sg=t<0?-1:1;
 if(a>=2)return [0,0,0];
 if(a<1)return [2/3-a*a+a*a*a/2,sg*k*a*(-2+1.5*a),k*k*(3*a-2)];
 const u=2-a;return [u**3/6,-sg*k*u*u/2,k*k*u];
}
function layout(K,J,M){
 const cols=[[],[]];let id=0;
 for(let c=0;c<2;c++)for(let l=1;l<=M;l++)for(let i=2;i<=K-2;i++)
 for(let j=0;j<=J;j++)for(let odd=0;odd<=Math.min(1,j);odd++){
  const even=!!odd===!!c;
  cols[c].push({id:id++,i,j,l,odd,even,pin:even&&l%2===1&&odd===0});
 }
 return {K,J,M,n:id,cols};
}
function basis(def,c,x,y,time,mark){
 const out=[],K=def.K,a=Math.max(K,2/Math.min(mark,1-mark)+.1),
 C=spline(a*(x-mark),a).map(v=>1.5*v),r=new Map(),fm=new Map();
 for(const m of def.cols[c]){
  let z=r.get(m.i);
  if(!z){z=[spline(K*x-m.i,K),spline(K*mark-m.i,K)[0]];r.set(m.i,z);}
  const [b,bm]=z;
  const k=2*Math.PI*m.j,d=(m.j%2)*2*Math.PI,
   phi=m.odd?Math.sin(k*y):Math.cos(k*y),dy=k*(m.odd?Math.cos(k*y):-Math.sin(k*y)),
   c0=m.pin?Math.cos(d*y):0,c1=m.pin?-d*Math.sin(d*y):0;
  const idx=2*m.l+(m.even?0:1);
  if(!fm.has(idx)){const om=Math.PI*m.l*time;fm.set(idx,m.even?1-Math.cos(om):Math.sin(om));}
  const f=fm.get(idx);
  const row=[b[0]*phi-bm*C[0]*c0,b[1]*phi-bm*C[1]*c0,b[0]*dy-bm*C[0]*c1,b[2]*phi-bm*C[2]*c0,b[1]*dy-bm*C[1]*c1];
  if(f&&row.some(v=>v!==0))out.push([m.id,row.map(v=>f*v)]);
 }
 return out;
}
function sum(cols,v){const a=[0,0,0,0,0];for(const [i,r] of cols)if(v[i])for(let j=0;j<a.length;j++)a[j]+=v[i]*r[j];return a;}
function bound(def,v,mark,bins=96){
 const K=def.K,a=Math.max(K,2/Math.min(mark,1-mark)+.1);
 function sc(lo,hi,i,k){lo=lo*k-i;hi=hi*k-i;
  if(hi < -2-1e-12||lo > 2+1e-12)return [0,0];
  const p=[lo,hi,...[-2,-1,-2/3,0,2/3,1,2].filter(t=>t>=lo-1e-12&&t<=hi+1e-12)];
  const b=p.map(t=>spline(t,k));return [Math.max(...b.map(z=>Math.abs(z[0])))+1e-12,Math.max(...b.map(z=>Math.abs(z[1])))+1e-11];
 }
 let maxX=0,maxY=0;
 for(let i=0;i<bins;i++){const lo=i/bins,hi=(i+1)/bins,chi=sc(lo,hi,a*mark,a),r=new Map();let dx=0,dy=0;
  for(let c=0;c<2;c++)for(const m of def.cols[c]){
   if(!r.has(m.i))r.set(m.i,sc(lo,hi,m.i,K));const b=r.get(m.i),bm=m.pin?spline(K*mark-m.i,K)[0]:0,f=Math.abs(v[m.id])*(m.even?2:1);
   if(c===0)dx+=f*(b[1]+1.5*bm*chi[1]);else dy+=f*(2*Math.PI*m.j*b[0]+1.5*bm*(m.j%2)*2*Math.PI*chi[0]);}
  maxX=Math.max(maxX,dx);maxY=Math.max(maxY,dy);
 }
 return {ux:maxX+1e-10,vy:maxY+1e-10,detLower:(1-maxX-1e-10)*(1-maxY-1e-10)};
}
function map(def,x,y,time,mark,v,jac=false){
 const ac=basis(def,0,x,y,time,mark),u=sum(ac,v),X=x+u[0],Xx=1+u[1],Xy=u[2],
 bc=basis(def,1,X,y,time,mark),w=sum(bc,v),Y=y+w[0],Yx=w[1]*Xx,Yy=1+w[2]+w[1]*Xy;
 const result={X,Y,Xx,Xy,Yx,Yy,det:Xx*(1+w[2])};if(!jac)return result;
 result.cols=[];
 for(const [id,[z,zx,zy]] of ac)result.cols.push([id,z,w[1]*z,zx,zy,w[3]*z*Xx+w[1]*zx,w[4]*z+w[3]*z*Xy+w[1]*zy]);
 for(const [id,[z,zx,zy]] of bc)result.cols.push([id,0,z,0,0,zx*Xx,zy+zx*Xy]);
 return result;
}
function world(raw,L,x,y){
 const a=raw(L*x,period*y),Y=[9,12,17,20,23].map((k,i)=>a.slice(k,k+3).map(v=>v*[L,period,L*L,L*period,period*period][i]));
 return Y;
}
function mix(a,b,c,d){return a.map((v,i)=>c*v+d*b[i]);}
function pull(raw,L,m){
 const [A,B,AA,AB,BB]=world(raw,L,m.X,m.Y),X=mix(A,B,m.Xx,m.Yx),Y=mix(A,B,m.Xy,m.Yy);
 const metric=[dot(X,X),dot(X,Y),dot(Y,Y)];
 function direction(row){const [,x,y,xx,xy,yx,yy]=row,da=mix(AA,AB,x,y),db=mix(AB,BB,x,y),
  u=mix(da,db,m.Xx,m.Yx),v=mix(da,db,m.Xy,m.Yy),ua=mix(A,B,xx,yx),va=mix(A,B,xy,yy);
  for(let i=0;i<3;i++){u[i]+=ua[i];v[i]+=va[i];}
  return [2*dot(X,u),dot(X,v)+dot(Y,u),2*dot(Y,v)];}
 return {metric,direction};
}
function whiten(g,w){
 const [e,f,G]=g,D=e*G-f*f,a=w[0]/e;
 if(!(D>1e-14))throw Error('singular target metric');
 return [a,(w[1]-f*a)/Math.sqrt(D),(e*w[2]-2*f*w[1]+f*f*a)/D];
}
function norm(v){return Math.abs((v[0]+v[2])/2)+Math.hypot((v[0]-v[2])/2,v[1]);}
module.exports={period,layout,basis,sum,bound,map,world,pull,whiten,norm};
