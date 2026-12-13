'use strict';
const {records,hull}=require('./r940_six_explicit_equal_perimeter_convex_profiles_for_the_second_closed_meridian_on_the_three_pole_handle.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
function checker(F=384,subdivision=8,spans=16){
 const {base,cfg}=certifiedBase(),g=base.g,{I,Q,pi,zero,one,add,sub,mul,div,sq,scale,root,trig}=g,
  b=makeSharedLatitudeTable(base,F,subdivision),R=Q(866,1000),Rold=Q(87,100),a=Q(9,10),cs=trig(div(pi,I(60)),true),sn=trig(div(pi,I(60)),false),
  parts=records.map(z=>hull(z.vertices)),S=2**18;
 const factors=parts.map(z=>div(sub(Q(855,100),scale(mul(pi,a),2)),z.map((p,i)=>{const q=z[(i+1)%z.length];const n=(p[0]-q[0])**2+(p[1]-q[1])**2;if(!Number.isSafeInteger(n))throw Error('edge');return root(I(n));}).reduce(add)));
 const vert=parts.map((z,j)=>z.map(p=>p.map(v=>scale(factors[j],v))));
 const dot=(v,w)=>v.map((x,i)=>mul(x,w[i])).reduce(add),norm=x=>root(x.map(sq).reduce(add)),unit=x=>x.map(v=>div(v,norm(x))),
  cross=(v,w)=>v.map((_,k)=>sub(mul(v[(k+1)%3],w[(k+2)%3]),mul(v[(k+2)%3],w[(k+1)%3]))),
  maxAbs=x=>Math.max(-x[0],x[1]),mid=x=>(x[0]+x[1])/2;
 function active(lo,hi,den){
  for(let j=1;j<records.length;j++)if(lo>=records[j].first*den&&hi<=records[j-1].last*den){
   const k=records[j-1].last-records[j].first;return[j-1,j,[Q(lo-records[j].first*den,k*den)[0],Q(hi-records[j].first*den,k*den)[1]]];}
  const j=records.findIndex((v,i)=>lo>=(i?records[i-1].last:0)*den&&hi<=(i+1<records.length?records[i+1].first:24)*den);
  if(j<0)throw Error('split at a profile knot');return[j,j,zero];
 }
 function polygon(lo,hi,den){
  const [j,k,t]=active(lo,hi,den),points=[],m=I(mid(t)),dt=sub(t,m);let err=0;
  const center=(p,q)=>{const v=p.map((x,i)=>j===k?x:add(x,mul(m,sub(q[i],x))));
   const z=v.map(x=>Math.round(S*mid(x)));points.push(z);const dif=v.map((u,i)=>sub(u,I(z[i]/S)));err=Math.max(err,norm(dif)[1]);};
  if(j===k)for(const p of vert[j])center(p,p);
  else for(const p of vert[j])for(const q of vert[k])center(p,q);
  const p=hull(points);
  for(const z of p)if(z.some(x=>Math.abs(x)>2*S))throw Error('polygon coordinates');
  // Both endpoint hulls contain the origin and lie in a disk of radius 1.3.
  // Hence a time interpolation with coefficient error u costs at most 1.3|u| in Hausdorff distance.
  for(const i of [j,k])for(const x of vert[i])if(norm(x)[1]>1.3)throw Error('support-radius budget');
  const dH=add(I(err),mul(Q(13,10),I(maxAbs(dt))));
  return {p,dH};
 }
 function planar(p,x){
  // All dot products and signs below are exact integers.
  if(x.some(v=>!Number.isSafeInteger(v)||Math.abs(v)>16*S))throw Error('query coordinate');
  let positive=false,bestLo=Infinity,bestHi=Infinity;
  for(let i=0,j=p.length-1;i<p.length;j=i++){
   const ex=p[i][0]-p[j][0],ey=p[i][1]-p[j][1],vx=x[0]-p[j][0],vy=x[1]-p[j][1],
    n=ex*ex+ey*ey,t=vx*ex+vy*ey,d=ex*vy-ey*vx;
   if(!Number.isSafeInteger(d)||!Number.isSafeInteger(t)||!Number.isSafeInteger(n)||n<=0)throw Error('integer geometry');
   if(d<0)positive=true;const dx=t>=n?vx-ex:vx,dy=t>=n?vy-ey:vy,corner=dx*dx+dy*dy;
   if(!Number.isSafeInteger(corner))throw Error('integer corner');
   const v=t<=0||t>=n?root(I(corner)):div(I(Math.abs(d)),root(I(n)));
   bestLo=Math.min(bestLo,v[0]);bestHi=Math.min(bestHi,v[1]);
  }
  return scale(positive?[bestLo,bestHi]:[-bestHi,-bestLo],1/S);
 }
 function run(lo,hi,den,initial=false,wide=true,bare=false){
  const c=j=>Q(-245*24*den+1802*j,24000*den),t=relativeTongueTable(b,cfg,c(lo)[0],c(hi)[1],F,subdivision,88,192),{p,dH}=polygon(lo,hi,den);
  const N=t.anchor.N,T=t.anchor.T,np=t.anchor.Np,V=unit(T.map((x,i)=>sub(x,mul(Rold,np[i])))),U=cross(V,N),
   E=V.map((x,i)=>add(mul(cs,x),mul(sn,U[i]))),e=U.map((x,i)=>sub(mul(cs,x),mul(sn,V[i]))),center=t.anchor.v[0].map((x,i)=>sub(x,mul(a,N[i])));
  const coords=v=>{const d=v.map((x,i)=>sub(x,center[i]));return [dot(e,d),dot(N,d),dot(E,d)];};
  const bad=[],least=[Infinity,Infinity];let visited=0,diameter=0;
  function look(i,side,s,range){
   const f=t.world[i],d=side?1:-1,dr=mul(I(d),sub(R,Rold)),pos=f.v[side?1:2].map((v,k)=>add(v,mul(dr,f.N[k])));
   let dst=pos;if(range){const angle=mul(t.H.om,range),co=trig(angle,true),si=trig(angle,false);
    dst=[sub(mul(co,pos[0]),mul(si,pos[1])),add(mul(si,pos[0]),mul(co,pos[1])),add(pos[2],mul(t.H.h,range))];}
   const q=coords(dst);if(initial){
    for(const v of p){const l=norm([sub(q[0],I(v[0]/S)),sub(q[1],I(v[1]/S))]);
     diameter=Math.max(diameter,norm([add(add(l,dH),sub(a,R)),q[2]])[1]);}
   }else{
    const cc=q.slice(0,2).map(x=>Math.round(mid(x)*S)),err=add(dH,norm(q.slice(0,2).map((x,j)=>sub(x,I(cc[j]/S)))));
    const dm=planar(p,cc),sd=add(dm,[-err[1],err[1]]),rad=add(a,scale(R,-d)),low=norm([sub(sd,rad),q[2]])[0];
    least[side]=Math.min(least[side],low);
    if(low<=2*R[1])bad.push([i,side,s,low]);
   }
   visited++;
  }
  if(wide)for(let k=0;k<spans;k++){const range=mul(Q(805,1000),[Q(k,spans)[0],Q(k+1,spans)[1]]);
   for(let i=311*F/384;i<348*F/384;i++)for(let side=0;side<=(initial?0:1);side++)look(i,side,k,range);}
  if(bare)for(let i=0;i<F;i++)for(let side=0;side<=(initial?0:1);side++)look(i,side,-1,null);
  return{lo,hi,den,initial,visited,minimum:least,diameter,bad:bad.length,example:bad.slice(0,5)};
 }
 return{run};
}
function cover(group,check=checker()){
 const s={checked:0,poses:0,leaves:0,depth:0,minimum:[Infinity,Infinity]}; 
 function visit(lo,hi,den,level){s.poses++;let r;
  try{r=check.run(lo,hi,den);}catch(e){if(!/division by zero|no interval unit/.test(e.message))throw e;}
  if(r&&!r.bad){s.leaves++;s.depth=Math.max(s.depth,level);s.checked+=r.visited;
   for(const j of [0,1])s.minimum[j]=Math.min(s.minimum[j],r.minimum[j]);return;}
  if(level>=14)throw Error('unclosed sweeping material '+JSON.stringify(r));
  visit(2*lo,lo+hi,2*den,level+1);visit(lo+hi,2*hi,2*den,level+1);
 }
 visit(group,group+1,1,0);return {group,...s};
}
if(require.main===module){const check=checker(),group=Number(process.argv[2]);
 if(!Number.isInteger(group)||group<0||group>=24)throw Error('clock group required');
 console.log(JSON.stringify({group,wide:cover(group,check),initial:group===0?check.run(0,0,1,true,true,true):null}));
}
module.exports={checker,cover};
