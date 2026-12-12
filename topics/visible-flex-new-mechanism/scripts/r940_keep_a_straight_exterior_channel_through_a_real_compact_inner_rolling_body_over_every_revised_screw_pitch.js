'use strict';
const {input}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const {certifiedBase,phaseCells,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const controls=[{"h":-245,"p":[1337,-1462,4213],"e":[816,408,-408]},{"h":0,"p":[1379,-1624,4133],"e":[816,408,-408]},{"h":300,"p":[564,-1816,4128],"e":[894,0,-447]},{"h":600,"p":[428,-2021,3856],"e":[894,0,-447]},{"h":900,"p":[-637,-637,2721],"e":[707,-707,0]},{"h":1100,"p":[-839,-420,2408],"e":[447,-894,0]},{"h":1250,"p":[-1022,-511,2394],"e":[447,-894,0]},{"h":1350,"p":[-1170,0,1926],"e":[0,-1000,0]},{"h":1420,"p":[-1180,0,2035],"e":[0,-1000,0]},{"h":1470,"p":[-926,-401,1272],"e":[-408,-816,408]},{"h":1510,"p":[-1149,126,955],"e":[-667,-667,333]},{"h":1540,"p":[-1217,220,786],"e":[-816,-408,408]},{"h":1557,"p":[-1241,287,806],"e":[-816,-408,408]}];
function boreMinimum(base,table,a,b,xlo,xhi,threshold){
 const {I,Q,add,sub,neg,mul,div,sq,scale,trig,root}=base.g,range=[xlo,xhi],zero=I(0);
 const interp=(key)=>a[key].map((v,k)=>add(Q(v,1000),mul(range,Q(b[key][k]-v,1000))));
 const e=interp('e'),p=interp('p'),sum=v=>v.reduce((s,x)=>add(s,x),zero),e2=sum(e.map(sq));
 const cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],dot=(a,b)=>sum(a.map((v,i)=>mul(v,b[i])));
 function data(c,tangent){
  const si=trig(c.phase,false),co=trig(c.phase,true),rot=([x,y,z])=>[sub(mul(x,co),mul(y,si)),add(mul(x,si),mul(y,co)),z],x=rot(c.centers[2]).map((v,k)=>sub(v,p[k])),z=cross(e,x);
  const val=div(sum(z.map(sq)),e2);
  return[tangent?div(scale(dot(z,cross(e,rot(c.tangents[2]))),2),e2):null,val];
 }
 let bound=Infinity,residual=0,stationary=0;const gate=sq(Q(threshold,1000))[1];
 for(let i=0;i<table.cells.length;i++){
  const [slope,val]=data(table.cells[i],true);
  if(val[0]>gate){bound=Math.min(bound,val[0]);continue;}
  if(slope[0]>0||slope[1]<0){stationary++;continue;}
  const [,mid]=data(table.midpoints[i],false),cost=scale(mul(I(Math.max(-slope[0],slope[1])),table.dt),.5),min=Math.max(val[0],sub(mid,cost)[0]);bound=Math.min(bound,min);
  if(min<=gate)residual++;
 }
 return {lower:root([Math.max(0,bound),Math.max(0,bound)])[0],residual,stationary};
}
function movingBore(base,cfg,table,a,b,xlo,xhi,F,width){
 const {I,Q,add,sub,neg,mul,div,sq,scale,trig,root}=base.g,lambda=[xlo,xhi],R=Q(87,100),ds=[-width,width],
 vector=(key)=>a[key].map((x,k)=>add(Q(x,1000),mul(lambda,Q(b[key][k]-x,1000)))),
 e=vector('e'),p=vector('p'),sum=v=>v.reduce((s,x)=>add(s,x),I(0)),e2=sum(e.map(sq)),prod=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
 let lower=Infinity;const projected=[];
 for(const c of table.cells){const ph=add(c.phase,mul(table.om,ds)),si=trig(ph,false),co=trig(ph,true),s=c.centers[2],v=[sub(mul(s[0],co),mul(s[1],si)),add(mul(s[0],si),mul(s[1],co)),add(s[2],mul(table.h,ds))].map((z,k)=>sub(z,p[k]));
  const de=div(sum(prod(v,e).map(sq)),e2);lower=Math.min(lower,de[0]);
  if(a.h===-245&&b.h===-245)projected.push([sub(v[0],scale(v[1],2)),neg(add(add(scale(v[0],2),v[1]),scale(v[2],5)))]);
 }
 return {lower:root([Math.max(0,lower),Math.max(0,lower)])[0],projected};
}
function boreWinding(rectangles){
 const n=rectangles.length,den=2**40,points=[];
 for(let i=0;i<n;i++){
  const p=rectangles[(i+n-1)%n],q=rectangles[i];
  if(q.every(z=>z[0]<=0&&z[1]>=0))throw Error('rectangular homotopy reaches the line');
  points.push(q.map((v,k)=>{const l=Math.max(v[0],p[k][0]),u=Math.min(v[1],p[k][1]),x=Math.ceil(l*den);if(!Number.isSafeInteger(x)||x>u*den)throw Error('no common dyadic vertex');return BigInt(x);}));
 }
 let winding=0;for(let i=0;i<n;i++){
  const a=points[i],b=points[(i+1)%n],cross=a[0]*b[1]-a[1]*b[0];
  if(a[1]<=0n&&b[1]>0n&&cross>0n)winding++;if(b[1]<=0n&&a[1]>0n&&cross<0n)winding--;
 }
 return winding;
}

function verify(){
 const {base}=certifiedBase(),cache=new Map(),rows=[];const get=(F,s)=>{let k=F+'x'+s;if(!cache.has(k))cache.set(k,makeSharedLatitudeTable(base,F,s));return cache.get(k);};
 for(let i=0;i+1<controls.length;i++){
  const a=controls[i],b=controls[i+1],accepted=[];let visits=0,total=0;
  function walk(j,d){
   const n=2**d,hlen=b.h-a.h,lo=base.g.Q(a.h*n+hlen*j,1000*n)[0],hi=base.g.Q(a.h*n+hlen*(j+1),1000*n)[1];
   const F=d<4?160:d<7?320:640,s=d<4?24:d<7?64:96,local=get(F,s),table=phaseCells(local,input,lo,hi,F,s),r=boreMinimum(local,table,a,b,j/n,(j+1)/n,1760);
   visits++;if(!r.residual){accepted.push([j,d,r.lower]);total+=1/n;return;}
   if(d===12)throw Error('a true pitch/angle interval is still unresolved');
   walk(2*j,d+1);walk(2*j+1,d+1);
  }
  walk(0,0);if(total!==1)throw Error('incomplete binary pitch interval');
  rows.push({i,visits,accepted,minimum:Math.min(...accepted.map(x=>x[2]))});
 }
 const a=controls[0],h=base.g.Q(a.h,1000),b=get(160,24),table=phaseCells(b,input,...h,160,24);
 const q=movingBore(b,input,table,a,a,0,0,160,.006),winding=boreWinding(q.projected);
 if(winding!==1)throw Error('wrong winding of the true initial inner-center curve');
 return{winding,segments:rows,visits:rows.reduce((n,x)=>n+x.visits,0),positive:rows.reduce((n,x)=>n+x.accepted.length,0)};
}
if(require.main===module){const out=verify();console.log(JSON.stringify(out));}
module.exports={controls,verify};
