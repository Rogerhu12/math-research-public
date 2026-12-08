'use strict';
const root=Math.sqrt(11),R=1.25/(1-1/root),zc=2-R,yp=R*Math.sqrt(10/11),zs=zc-R/2,ys=R*Math.sqrt(3)/2;
const ap=Math.sqrt(53)/6,aq=Math.sqrt(107)/6,M=Math.sqrt(40/9),k=Math.sqrt(10)/3;
// A scalar jet stores value, first x/y derivatives, and symmetric second derivatives.
const C=a=>[a,0,0,0,0,0], X=a=>[a,1,0,0,0,0],Y=a=>[a,0,1,0,0,0];
const plus=(a,b)=>a.map((v,i)=>v+b[i]),scale=(a,b)=>a.map(v=>v*b),minus=(a,b)=>plus(a,scale(b,-1));
function times(a,b){
 return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
 a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]];
}
const sq=a=>times(a,a);
function compose(a,f,d,dd){
 return [f,d*a[1],d*a[2],d*a[3]+dd*a[1]**2,d*a[4]+dd*a[1]*a[2],d*a[5]+dd*a[2]**2];
}
function sqrt(a){const v=Math.sqrt(a[0]);return compose(a,v,.5/v,-.25/v**3);}
const expB=x=>Math.abs(x)<.04?Math.exp(-1/(1-(25*x)**2)):0;
function sim(f,a,b){if(b<=a)return 0;const n=64,h=(b-a)/n;let v=f(a)+f(b);for(let i=1;i<n;i++)v+=(i%2?4:2)*f(a+i*h);return v*h/3;}
const mass=sim(expB,-.04,.04);
const lim=x=>Math.max(-.04,Math.min(.04,x));
function cut(t){
 if(t<=.01)return [1,0,0];if(t>=.99)return [0,0,0];
 const a=lim(t-.95),b=lim(t-.05);
 const m=(a>-.04||b<.04)?sim(expB,a,b):mass;
 const sx=a===-.04&&b===.04?0:sim(x=>x*expB(x),a,b);
 return [((.95-t)*m+sx)/(.9*mass)+sim(expB,b,.04)/mass,-m/(.9*mass),(expB(a)-expB(b))/(.9*mass)];
}
function cutoff(r){const a=scale(minus(r,C(.032)),1/.028),v=cut(a[0]);return compose(a,...v);}
function original(e,x,y){
 const x2=sq(x),y2=sq(y);
 const aa=plus(scale(x,2),scale(times(x,minus(x2,scale(y2,3))),2*e/3));
 const bb=plus(scale(y,2),scale(times(y,minus(y2,scale(x2,3))),2*e/3));
 const dd=scale(minus(x2,y2),2);
 if(e<0)return [aa,bb,minus(C(2),dd)];
 const a0=scale(minus(scale(aa,ap),scale(bb,aq)),1/M),b0=scale(plus(scale(aa,aq),scale(bb,ap)),1/M);
 return [b0,minus(scale(a0,k),scale(dd,1/3)),plus(C(yp),minus(scale(dd,k),scale(a0,1/3)))];
}
function inverseGraph(e,U,V){
 // Newton's linearization uses the numeric inverse matrix at the current point.
 // At the exact root two further jet sweeps recover the implicit first/second derivatives.
 let a=C(0),b=C(0);
 for(let it=0;it<10;it++){
  const t=original(e,a,b),D=original(e,X(a[0]),Y(b[0])),det=D[0][1]*D[1][2]-D[0][2]*D[1][1];
  const u=minus(t[0],U),v=minus(t[1],V);
  a=minus(a,scale(minus(scale(u,D[1][2]),scale(v,D[0][2])),1/det));
  b=minus(b,scale(minus(scale(v,D[0][1]),scale(u,D[1][1])),1/det));
 }
 return original(e,a,b)[2];
}
function graph(region,x,y){
 // y is a projected coordinate relative to the relevant center.
 const a=X(x),b=Y(y),d=plus(sq(a),sq(b));
 const height=(c,h)=>plus(C(c),sqrt(minus(C(R*R),plus(sq(a),sq(plus(C(h),b))))));
 const ref=region==='minus'?height(zc,0):height(0,(region==='plus'?.75:zs)-zc);
 if(d[0]>=.06**2)return ref;
 let donor;
 if(region==='third'){
  const u=plus(C(1/3),scale(b,1/9)),h=scale(times(u,sqrt(u)),6);
  donor=plus(C(ys-2/Math.sqrt(3)),sqrt(plus(sq(a),sq(h))));
 }else donor=inverseGraph(region==='plus'?1:-1,a,b);
 if(d[0]<=.032**2)return donor;
 return plus(ref,times(cutoff(sqrt(d)),minus(donor,ref)));
}
function coefficient(f){
 const [val,x,y,xx,xy,yy]=f, [s,ds]=cut((val/R-.73)/.10),j=2*s-1,jp=2*ds/(.10*R);
 const D=1+j*(x*x+y*y),K=(j*(xx*yy-xy*xy)+jp*(yy*x*x-2*xy*x*y+xx*y*y)/2)/D**2;
 const hx=-y*(j*xx+jp*x*x/2)/D, hxy=-y*(j*xy+jp*x*y/2)/D,hy=-y*(j*yy+jp*y*y/2)/D;
 const gap=j*y*y/D, det=(hx*hy-hxy*hxy)/D;
 return {gramDet:D,K,gradientSquared:1-gap,defect:det-K*gap};
}
function material(nx,nz,ny){
 // Input is a unit reference-sphere direction. Return fixed auxiliary XYZ and height u.
 const x=R*nx,z=zc+R*nz,y=R*ny;
 if(nz>0&&x*x+y*y<.06**2){const zz=graph('minus',x,y)[0];return {X:x,Z:zz,Y:y,u:zz,patch:'minus'};}
 if(ny>0)for(const [tag,center] of [['plus',.75],['third',zs]])if(x*x+(z-center)**2<.06**2){
  return {X:x,Z:z,Y:graph(tag,x,z-center)[0],u:z,patch:tag};
 }
 return {X:x,Y:y,Z:z,u:z,patch:'reference'};
}
function run(nr=40,na=96){
 let out={R,zc,zs,nr,na,donorMaxQ:0,referenceMaxQ:0,minUpperGramDet:Infinity,maxCorrectedSlope:0,thirdMaxK:-Infinity,
  thirdMinSupercritical:Infinity,positiveMinSupercritical:Infinity};
 for(const tag of ['plus','minus','third'])for(let i=0;i<=nr;i++)for(let j=0;j<na;j++){
  const q=2*Math.PI*j/na,r=.06*i/nr, f=graph(tag,r*Math.cos(q),r*Math.sin(q));
  if(tag==='minus')continue;
  const t=coefficient(f);
  out.donorMaxQ=Math.max(out.donorMaxQ,Math.abs(t.defect));
  out.maxCorrectedSlope=Math.max(out.maxCorrectedSlope,Math.hypot(f[1],f[2]));
  out.minUpperGramDet=Math.min(out.minUpperGramDet,t.gramDet);
  if(r<.032&&tag==='third'){out.thirdMaxK=Math.max(out.thirdMaxK,t.K);out.thirdMinSupercritical=Math.min(out.thirdMinSupercritical,t.gradientSquared-1);}
  if(r<.032&&tag==='plus')out.positiveMinSupercritical=Math.min(out.positiveMinSupercritical,t.gradientSquared-1);
 }
 for(let i=0;i<=nr;i++)for(let j=0;j<na;j++){
  const ny=.73+.27*i/nr,n=Math.sqrt(1-ny*ny),q=2*Math.PI*j/na,x=R*n*Math.cos(q),z=R*n*Math.sin(q),a=X(x),b=Y(z),f=sqrt(minus(C(R*R),plus(sq(a),sq(b))));
  const t=coefficient(f);out.referenceMaxQ=Math.max(out.referenceMaxQ,Math.abs(t.defect));out.minUpperGramDet=Math.min(out.minUpperGramDet,t.gramDet);
 }
 return out;
}
function curvatureScan(nr=80,na=32){
 const ranges={};for(const region of ['plus','third']){
  let lo=Infinity,hi=-Infinity;
  for(let i=0;i<=nr;i++)for(let j=0;j<na;j++){
    const r=.06*i/nr,q=2*Math.PI*j/na,K=coefficient(graph(region,r*Math.cos(q),r*Math.sin(q))).K;
    lo=Math.min(lo,K);hi=Math.max(hi,K);
  }ranges[region]=[lo,hi];
 }return {nr,na,ranges};
}
module.exports={R,zc,zs,cut,original,inverseGraph,graph,coefficient,material,run,curvatureScan};
if(require.main===module)console.log(JSON.stringify({sampling:run(),curvature:curvatureScan()}));