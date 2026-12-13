'use strict';
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {pole3Tools}=require('./r940_keep_a_third_pole_with_the_enlarged_two_pole_return_and_the_moving_screw.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');

function witness(hnum=-245,snum=595){
 const {base,cfg}=certifiedBase(),F=2304,n=16,B=makeSharedLatitudeTable(base,F,n),{Q,I,add,sub,mul,scale,sq,root,trig}=base.g;
 const h=Q(hnum,1000),t=relativeTongueTable(B,cfg,h[0],h[1],F,n,1,768),tools=pole3Tools(base),{D,E,N,O,Q0,A}=tools.poses(t),s=Q(snum,1000),ang=mul(t.H.om,s),cs=trig(ang,true),sn=trig(ang,false),R=Q(87,100),r=add(Q(88,100),R),ell=Q(9,100);
 const i=327*6+3,C=t.midpoints[i].v[2],p=[sub(mul(cs,C[0]),mul(sn,C[1])),add(mul(sn,C[0]),mul(cs,C[1])),add(C[2],mul(s,h))],Z=tools.minus(p,O),a=tools.dot(Z,N),d=tools.dot(Z,D),e=tools.dot(Z,E);
 const av=[d[0]*d[1]<=0?0:Math.min(Math.abs(d[0]),Math.abs(d[1])),Math.max(Math.abs(d[0]),Math.abs(d[1]))],dx=sub(av,ell),rho=root(add(sq(a),sq([Math.max(dx[0],0),Math.max(dx[1],0)])));
 return {index:i,F,hnum,snum,delta:root(add(sq(e),sq(sub(rho,r)))),a,d,e,rho};
}

if(require.main===module){const z=witness();console.log(JSON.stringify(z));if(z.delta[1]>=1.563)throw Error('missing strict opposition');}
module.exports={witness};
