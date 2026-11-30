"use strict";
const atlas=require("./3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs");
const model=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
function dot(a,b){return a.reduce((v,x,i)=>v+x*b[i],0);}
function add(...s){return [0,1,2].map(i=>s.reduce((v,a)=>v+a[i],0));}
function scale(a,r){return a.map(x=>x*r);}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
function turn(v,w){const n=Math.hypot(...w);if(!n)return v.slice();const a=Math.sin(n)/n,b=.5*(Math.sin(n/2)/(n/2))**2;
return add(v,scale(cross(w,v),a),scale(cross(w,cross(w,v)),b));}
function metricLine(S,N,y=.005){
 const a=.110999,b=.42,dx=(b-a)/N,rows=Array.from({length:N},()=>Array(6).fill(0));
 for(let j=0;j<48;j++){const q=atlas.nativePhase(S,j*Math.PI/48,[y],4,5);for(let i=0;i<N;i++){
  const [p,V,D,Pxx,H]=q.sample(a+(i+.5)*dx)[0],z=[dot(V,V),dot(D,D),dot(V,D),dot(H,D),dot(H,V),dot(H,H)];for(let k=0;k<6;k++)rows[i][k]+=z[k]/48;}}
 return rows.map(([e,g,f,f1,b1,m2])=>{const L=Math.sqrt(g),A=f/L,B=Math.sqrt(e-A*A),Ld=f1/L,
  m=(b1/L-A*Ld/L)/B,n2=(m2-Ld*Ld)/g-m*m;
 if(n2< -1e-14)throw Error("native transverse variance");
 return {L,A,B,m,n:Math.sqrt(Math.max(0,n2)),omega:Math.sqrt(Math.max(0,(m2-Ld*Ld)/g))};});
}
function endpoint(rows,angle,reverse=false){const a=.110999,b=.42,N=rows.length,dx=(b-a)/N;let frame=[[1,0,0],[0,1,0],[0,0,1]],p=[a,0,0],sphereLength=0,centralLength=0;
 for(let i=0;i<N;i++){const {A,B,m,n,omega}=rows[i],s=(i+.5)/N,h=angle*6*s*(1-s)/(b-a);
 // Columns (v,dhat,N) advance with v'=-m dhat+hN, dhat'=m v+nN.
 const w=[(reverse?-1:1)*n,-h,-m],toWorld=q=>[0,1,2].map(k=>dot(frame.map(v=>v[k]),q)),W=scale(toWorld(w),dx);
 const vd=turn(frame[0],scale(W,.5)),dd=turn(frame[1],scale(W,.5));
 p=add(p,scale(vd,dx*B),scale(dd,dx*A));frame=frame.map(v=>turn(v,W));sphereLength+=omega*dx;centralLength+=Math.hypot(A,B)*dx;}
 // From the positive-wing port reconstruct the unique rigid exterior. A
 // common left/right exterior would also have to pass this negative-wing test.
 const center=add(p,scale(frame[0],-b)),leftOrb=add(center,scale(frame[0],-b)),leftGrip=[-a,0,0],
 negativePathDefect=dot(add(leftOrb,scale(leftGrip,-1)),add(leftOrb,scale(leftGrip,-1)))-centralLength**2;
 function mounted(x,y,z){return add(center,scale(frame[0],x),scale(frame[1],y-.005),scale(frame[2],z));}
 return {angle,reverse,sphereLength,centralLength,p,frame,center,leftOrb,negativePathDefect,farBottom:mounted(0,.70960,-.228),farSide:mounted(.54,0,-.114)};}
function run(N=1024){const S=model.source(),r=metricLine(S,N);return {N,y:.005,reference:"native 69d true 48-phase transverse plateau; numerical quadrature",rightWing:[0,.02,-.02,.04,-.04,.08,-.08].map(v=>endpoint(r,v))};}
if(require.main===module)console.log(JSON.stringify(run(+(process.argv[2]||1024))));
module.exports={run,metricLine,endpoint};
