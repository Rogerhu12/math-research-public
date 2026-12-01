'use strict';
const cubic=require('./3f95_short_waist_d2_cubic_marked_gram.cjs');
const gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const reference=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const {up,down,ua}=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
function setup(field,physical,chart,n,panels,goal){
 const o=cubic.create(field,physical,chart,n,panels),allow=gram.markAllowance(o,goal);
 const t0=down(7/120),t1=up(13/120),band=reference.lookup(o.ref,4,t0,t1).q;
 let tight=down(goal-allow.extra);
 while(ua(tight,allow.extra)>goal)tight=down(tight);
 if(tight<=0)throw Error('invalid mark budget');
 return {o,goal,tight,allow,band,t0,t1};
}
function check(state,row){
 const {o,tight,goal,allow,band,t0,t1}=state,[j,i,l,r]=row;
 const current=reference.lookup(o.ref,j,l,r).q;
 const shifted=[down(current[0]-allow.shift),up(current[1]+allow.shift)];
 const direct=j===4&&l<=t1&&r>=t0, pulled=shifted[0]<=band[1]&&shifted[1]>=band[0];
 const threshold=direct||pulled?tight:goal;
 const score=cubic.bound(o,j,i,l,r,threshold).score;
 if(!Number.isFinite(score))throw Error('nonfinite signed Rayleigh certificate');
 return {paid:score<=threshold,score,threshold,charged:direct||pulled};
}
module.exports={setup,check};
