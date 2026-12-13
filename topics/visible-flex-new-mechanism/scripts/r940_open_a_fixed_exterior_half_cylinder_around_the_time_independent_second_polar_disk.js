'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');
function verify(F=384,subdivision=10,nb=24,step=40){
 const {cfg,base}=certifiedBase(),{I,Q,add,sub,mul,neg,div,sq,root,scale}=base.g,shared=makeSharedLatitudeTable(base,F,subdivision);
 const dot=(v,w)=>v.map((q,i)=>mul(q,w[i])).reduce(add),norm=v=>root(v.map(sq).reduce(add)),diff=(v,w)=>v.map((x,i)=>sub(x,w[i]));
 const cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
 const n=[4,7,-6].map(x=>div(I(x),root(I(101)))),R=Q(87,100);
 let min=100,count=0;const N=Math.ceil(1802/step);
 for(let k=0;k<N;k++){
  const lo=Q(-245*N+1802*k,1000*N)[0],hi=Q(-245*N+1802*(k+1),1000*N)[1],t=relativeTongueTable(shared,cfg,lo,hi,F,subdivision,121,192);
  const E=t.anchor.T.map(q=>div(q,norm(t.anchor.T))),Z=t.anchor.N,J=cross(E,Z),O=diff(t.anchor.v[0],Z);
  for(const tab of [t,projectedStrip(t,base.g,F,nb,[311,348,805])])for(let i=0;i<tab.world.length;i++)for(const d of [0]){
   const v=diff(tab.midpoints[i].v[d],O),T=tab.world[i].T;
   const c=[E,Z,J].map(q=>add(dot(q,v),mul(dot(q,T),scale([-tab.dt[1],tab.dt[1]],.5))));
   const y=sub(c[1],Q(2,10)),above=[Math.max(0,y[0]),Math.max(0,y[1])];
   const d2=add(sq(add(c[0],Q(16,10))),add(sq(above),sq(sub(c[2],Q(42,10)))));
   min=Math.min(min,root(d2)[0]);count++;
  }
 }return {min,count};
}
if(require.main===module){const v=verify();console.log(JSON.stringify(v));if(v.min<=1.66)throw Error('polar access ray');}
module.exports={verify};