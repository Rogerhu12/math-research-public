'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');
const cuts=[-245,-100,0,150,300,450,600,750,900,1050,1150,1250,1350,1420,1480,1520,1557];
function prepare(g,firstDegree=155){
 const {I,Q,zero,one,pi,add,sub,neg,mul,div,root,sq,scale,trig}=g,R=Q(87,100);
 const P=[Q(-16,10),Q(2,10),Q(42,10)],O=[I(2),zero,I(2)],Y=[zero,one,zero];
 const dot=(v,w)=>v.map((q,i)=>mul(q,w[i])).reduce(add),diff=(v,w)=>v.map((q,i)=>sub(q,w[i])),norm=v=>root(v.map(sq).reduce(add));
 const cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
 const unit=v=>v.map(q=>div(q,norm(v))),u=unit(diff(P,O)),a=scale(norm(diff(P,O)),.5),mid=P.map((q,i)=>scale(add(q,O[i]),.5));
 const v0=unit(diff(Y,u.map(q=>mul(q,u[1])))),v1=cross(v0,u),v=v0.map((q,i)=>add(mul(q,trig(Q(14,100),true)),mul(v1[i],trig(Q(14,100),false)))),B=cross(v,u);
 const end=mul(pi,Q(firstDegree,180)),ce=trig(end,true),se=trig(end,false);
 function compare(world,oldSign,initial,extra=zero){
  const c=world.map(q=>I((q[0]+q[1])/2)),eps=add(norm(diff(world,c)),extra),l=add(one,scale(R,initial?-1:-oldSign));
  const D=diff(c,mid),X=neg(dot(D,u)),Y=dot(D,v),Z=dot(D,B);
  const change=q=>initial?neg(q):q,join=(x,y)=>initial?Math.max(x,y):Math.min(x,y);
  function distance(p,t){const radial=root(add(sq(sub(p,a)),sq(Z))),other=initial?add(radial,l):sub(radial,l);return root(add(sq(t),sq(other)))[initial?1:0];}
  const p0=add(mul(X,ce),mul(Y,se)),t0=sub(mul(Y,ce),mul(X,se));
  let val=join(distance(p0,t0),distance(neg(X),neg(Y)));
  if(change(Y)[1]>=0&&change(t0)[1]>=0)val=join(val,distance(change(root(add(sq(X),sq(Y)))),zero));
  const d=diff(c,P),dn=norm(d),pr=dot(d,v),support=change(pr)[0]>0?norm(cross(v,d)):dn;
  const sphere=root(add(add(sq(dn),sq(l)),scale(mul(l,support),initial?2:-2)))[initial?1:0];
  return initial?add(I(join(val,sphere)),eps)[1]:sub(I(join(val,sphere)),eps)[0];
 }
 function fixed(initial){
  let bound=initial?0:100;const take=(p,sign,r)=>{const w=compare(p,sign,initial,r);bound=initial?Math.max(bound,w):Math.min(bound,w);};
  for(let j=0;j<160;j++){
   const t=mul(pi,[Q(j,320)[0],Q(j+1,320)[1]]),y=[Q(198*j,16000)[0],Q(198*(j+1),16000)[1]];
   for(const s of initial?[-1]:[-1,1]){
    const rr=add(one,scale(R,s)),ax=mul(y,s<0?[Q(-1093,1000)[0],Q(-99,100)[1]]:[Q(-913,1000)[0],Q(-88,100)[1]]);
    take([scale(trig(t,false),2),zero,scale(sub(one,trig(t,true)),2)],s,rr);
    take([ax,zero,zero],s,add(rr,mul(Q(57,1000),sq(y))));
    take([[Q(-2225913,1000000)[0],Q(-2225563,1000000)[1]],zero,zero],s,add(Q(123027,100000),scale(R,s)));
   }
  }return bound;
 }
 function moving(t,initial){
  const N=t.anchor.N,E=t.anchor.T.map(x=>div(x,norm(t.anchor.T))),J=cross(E,N),O=diff(t.anchor.v[0],N),rows=[100,100];let ceiling=0,count=0;
  for(let i=0;i<t.world.length;i++)for(const s of initial?[-1]:[-1,1]){
   const a=diff(t.midpoints[i].v[s<0?2:1],O),T=t.world[i].T,Np=t.world[i].Np,nr=div(norm(T),Q(92,100))[1];
   const v=[E,N,J].map(q=>{const der=dot(q,Np),clip=[Math.max(-nr,der[0]),Math.min(nr,der[1])];return add(dot(q,a),mul(add(dot(q,T),mul(scale(R,s),clip)),scale([-t.dt[1],t.dt[1]],.5)));});
   const price=compare(v,s,initial);if(initial)ceiling=Math.max(ceiling,price);else{const k=s<0?0:1;rows[k]=Math.min(rows[k],price);}count++;
  }return {rows,ceiling,count};
 }
 return {fixed,moving,compare};
}
function runRange(first=0,last=16,F=768,subdivision=16,nb=48,maxStep=20,firstDegree=155){
 const {cfg,base}=certifiedBase(),{Q}=base.g,shared=makeSharedLatitudeTable(base,F,subdivision),{moving}=prepare(base.g,firstDegree),rows=[];
 for(let i=first;i<last;i++){let minima=[100,100],count=0;const a=cuts[i],b=cuts[i+1],n=Math.ceil((b-a)/maxStep);
  for(let j=0;j<n;j++){const lo=Q(a*n+(b-a)*j,1000*n)[0],hi=Q(a*n+(b-a)*(j+1),1000*n)[1],t=relativeTongueTable(shared,cfg,lo,hi,F,subdivision,121,192);
   for(const table of [t,projectedStrip(t,base.g,F,nb,[311,348,805])]){const v=moving(table,false);minima=minima.map((x,k)=>Math.min(x,v.rows[k]));count+=v.count;}
  }rows.push({i,minima,count});
 }return rows;
}
function initial(F=1536,subdivision=20,nb=48,firstDegree=155){
 const {cfg,base}=certifiedBase(),{Q}=base.g,shared=makeSharedLatitudeTable(base,F,subdivision),p=prepare(base.g,firstDegree),h=Q(-245,1000),t=relativeTongueTable(shared,cfg,...h,F,subdivision,121,192);
 const z=[t,projectedStrip(t,base.g,F,nb,[311,348,805])].map(v=>p.moving(v,true));
 return {initialScrew:Math.max(...z.map(x=>x.ceiling)),count:z.reduce((s,x)=>s+x.count,0),fixedRadius:p.fixed(false),fixedDiameter:p.fixed(true)};
}
if(require.main===module){const i=initial(),v=runRange();console.log(JSON.stringify({i,v},null,2));if(i.initialScrew>=6.9177||i.fixedDiameter>=6.9177||i.fixedRadius<=1.74||v.some(q=>Math.min(...q.minima)<=1.74))throw Error('complete round polar collar');}
module.exports={prepare,initial,runRange,cuts};