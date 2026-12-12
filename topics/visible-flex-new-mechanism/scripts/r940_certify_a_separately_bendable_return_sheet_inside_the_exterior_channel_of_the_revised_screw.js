'use strict';
const {input}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const {certifiedBase,phaseCells,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');
const positions=[[654,3267],[654,3033],[654,3500],[785,3500],[1309,3267],[1309,3267],[1178,2800],[1178,3033],[1309,2800],[1571,1400],[1309,1633],[393,3267],[131,3500]];
const extra=[[1309,1633],[1080,1842],[687,2395],[491,2947],[491,2947],[491,2947],[491,2947],[491,2947],[491,2947],[491,2947],[491,2947],[491,2947],[393,3267]];

function checkCylinderPatch(base,table,ca,cb,p0,p1,from,to,number,priceInitial=false){
 const {I,Q,add,sub,neg,mul,div,sq,scale,trig,root}=base.g,zero=I(0),fq=[from,to],z0=Q(0,1);
 const dot=(a,b)=>a.reduce((s,v,k)=>add(s,mul(v,b[k])),zero),sumSq=a=>a.reduce((s,v)=>add(s,sq(v)),zero),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],interp=(x,y)=>add(x,mul(fq,sub(y,x))),unit=v=>{const len=root(sumSq(v));return v.map(q=>div(q,len));},ref=ca.p.map((x,i)=>interp(x,cb.p[i])),axis=unit(ca.e.map((x,i)=>interp(x,cb.e[i]))),i=unit([axis[1],neg(axis[0]),zero]),j=cross(axis,i);
 const alpha=interp(Q(p0[0],1000),Q(p1[0],1000)),shift=interp(Q(p0[1],1000),Q(p1[1],1000)),L=Q(35,100),theta=Q(65,100),rad=Q(1747,1000),lower=(a,b)=>Math.max(0,a[0]-b[1],b[0]-a[1]),upper=(a,b)=>Math.max(Math.abs(a[0]-b[1]),Math.abs(a[1]-b[0])),sa=add(shift,[-L[1],L[1]]);
 const frame=(c,k)=>{const v=c.centers[k],si=trig(c.phase,false),co=trig(c.phase,true),a=[sub(mul(v[0],co),mul(v[1],si)),add(mul(v[0],si),mul(v[1],co)),v[2]].map((u,k)=>sub(u,ref[k]));return [dot(a,i),dot(a,j),dot(a,axis)];};
 let oldPlus=table.cells.map(c=>frame(c,1)),oldMinus=priceInitial?table.cells.map(c=>frame(c,2)):[],samples=table.midpoints.map(c=>frame(c,2)),min=Infinity,maxD=0,minJoin=Infinity,join=null,gate=1.77,initialD=6.94;
 for(let k=0;k<number;k++){
  const xt=Q(-number+2*k,number),yt=Q(-number+2*k+2,number),ang=add(alpha,mul(theta,[xt[0],yt[1]])),xy=[mul(rad,trig(ang,true)),mul(rad,trig(ang,false)),sa];
  for(const p of oldPlus){const d=lower(p[0],xy[0])**2+lower(p[1],xy[1])**2+lower(p[2],xy[2])**2;min=Math.min(min,d);}
  for(const p of oldMinus){const d=upper(p[0],xy[0])**2+upper(p[1],xy[1])**2+upper(p[2],xy[2])**2;maxD=Math.max(maxD,d);}
 }
 // A single pair of true centers suffices to exhibit an intersection of two open inner balls.
 for(let k=0;k<=number;k++){
  const ang=add(alpha,mul(theta,Q(-number+2*k,number))),xy=[mul(rad,trig(ang,true)),mul(rad,trig(ang,false))];
  for(let wi=0;wi<samples.length;wi++){
    const p=samples[wi],d=upper(p[0],xy[0])**2+upper(p[1],xy[1])**2;
    if(d>minJoin)continue;for(let t=-1;t<=1;t++){
      const trueZ=add(shift,scale(L,t)),value=d+upper(p[2],trueZ)**2;
      if(value<minJoin){minJoin=value;join=[wi,k,t];}
    }
  }
 }
 const lo=Math.max(0,Math.sqrt(min)*(1-1e-12)-1e-12),hi=Math.sqrt(maxD)*(1+1e-12)+1e-12,con=Math.sqrt(minJoin)*(1+1e-12)+1e-12;
 return{min:lo,maxD:hi,overlap:con,join,pass:lo>gate&&con<1.72&&(!priceInitial||hi<initialD)};
}
function splitChannelControls(base,lines,positions,extra){
 const {I,Q,add,sub,mul}=base.g,out=[];
 for(let k=0;k+1<lines.length;k++){
  const a=lines[k],b=lines[k+1],rows=k===10?extra:[positions[k],positions[k+1]],s=rows.length-1;
  const state=j=>{const t=Q(j,s),field=key=>a[key].map((v,i)=>add(Q(v,1000),mul(t,Q(b[key][i]-v,1000))));return {e:field('e'),p:field('p')};};
  for(let j=0;j<s;j++)out.push({ha:a.h*s+(b.h-a.h)*j,hb:a.h*s+(b.h-a.h)*(j+1),den:1000*s,a:state(j),b:state(j+1),p0:rows[j],p1:rows[j+1]});
 }
 return out;
}
function exteriorAccess(base,table,a,b,lo,hi){
 const {I,Q,sub,mul,add,sq,div,root,trig}=base.g,t=[lo,hi],e=a.e.map((x,i)=>add(Q(x,1000),mul(t,Q(b.e[i]-x,1000)))),p=a.p.map((x,i)=>add(Q(x,1000),mul(t,Q(b.p[i]-x,1000)))),sum=v=>v.reduce((s,x)=>add(s,sq(x)),I(0)),den=sum(e);let best=Infinity,foot=-1;
 for(let i=0;i<table.midpoints.length;i++){const c=table.midpoints[i],z=c.centers[1],co=trig(c.phase,true),si=trig(c.phase,false),d=[sub(mul(co,z[0]),mul(si,z[1])),add(mul(si,z[0]),mul(co,z[1])),z[2]].map((x,k)=>sub(x,p[k])),cr=[sub(mul(d[1],e[2]),mul(d[2],e[1])),sub(mul(d[2],e[0]),mul(d[0],e[2])),sub(mul(d[0],e[1]),mul(d[1],e[0]))],v=root(div(sum(cr),den))[1];if(v<best){best=v;foot=i;}}
 return {best,foot};
}
function verify(){
 const {base}=certifiedBase(),cache=new Map(),{Q}=base.g;
 function get(f,s){
  const key=f+'x'+s;
  if(!cache.has(key))cache.set(key,makeSharedLatitudeTable(base,f,s));
  return cache.get(key);
 }
 const controlsBySpan=splitChannelControls(base,controls,positions,extra);
 const first=controlsBySpan[0],initialBase=get(320,64),init=checkCylinderPatch(initialBase,phaseCells(initialBase,input,...Q(-245,1000),320,64),first.a,first.b,first.p0,first.p1,0,0,40,true);
 if(!init.pass)throw Error('initial center hull did not close');
 const out=controlsBySpan.map((span,i)=>{
  const accept=[];let visits=0,mass=0;
  function walk(k,d){
   const n=2**d,delta=span.hb-span.ha,lo=Q(span.ha*n+delta*k,span.den*n)[0],hi=Q(span.ha*n+delta*(k+1),span.den*n)[1];
   const f=d<=2?128:d<=5?320:480,s=d<=2?24:d<=5?48:64,local=get(f,s);
   const table=phaseCells(local,input,lo,hi,f,s);
   const row=checkCylinderPatch(local,table,span.a,span.b,span.p0,span.p1,k/n,(k+1)/n,32);
   visits++;
   if(row.pass){accept.push([k,d,row.min,row.overlap,f,row.join]);mass+=1/n;return;}
   if(d>=12)throw Error('unresolved cylinder pitch '+[i,k,d]);
   walk(2*k,d+1);walk(2*k+1,d+1);
  }
  walk(0,0);if(mass!==1)throw Error('incomplete pitch cover');
  return {i,visits,accept,fail:[]};
 });
 const exterior=controls.slice(0,-1).map((a,i)=>{
  const b=controls[i+1],rows=[],local=get(160,24);let visits=0,mass=0;
  function walk(k,d){
   const n=2**d,dh=b.h-a.h,lo=Q(a.h*n+dh*k,1000*n)[0],hi=Q(a.h*n+dh*(k+1),1000*n)[1];
   const table=phaseCells(local,input,lo,hi,160,24),row=exteriorAccess(local,table,a,b,k/n,(k+1)/n);visits++;
   if(row.best<1.72){rows.push([k,d,row.foot,row.best]);mass+=1/n;return;}
   if(d>=12)throw Error('unresolved exterior connection '+[i,k,d]);
   walk(2*k,d+1);walk(2*k+1,d+1);
  }
  walk(0,0);if(mass!==1)throw Error('incomplete exterior connection cover');
  return {i,visits,rows};
 });
 return {init,out,exterior};
}
if(require.main===module)console.log(JSON.stringify(verify()));
module.exports={positions,extra,checkCylinderPatch,splitChannelControls,exteriorAccess,verify};
