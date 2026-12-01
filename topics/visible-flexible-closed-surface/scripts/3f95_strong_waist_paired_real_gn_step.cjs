'use strict';
const crypto=require('node:crypto'),R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs');
const W=require('./3f95_strong_waist_paired_wing_full_gn_observer.cjs');
const N=require('./3f95_root_paired_full_normal.cjs');
const digest=a=>crypto.createHash('sha256').update(Buffer.from(a.buffer,a.byteOffset,a.byteLength)).digest('hex');
function build(parent=R.replay(4).b){
 const id=digest(parent.c),p=W.prepare(parent,id),fd=W.differential(p.grids,p.op),
  linear=N.solve(p.op,{maxIterations:240,tolerance:1e-8});
 p.op=null;
 const trial=W.accept(parent,p,linear.direction);
 if(trial.accepted)trial.accepted.digest=digest(trial.accepted.c);
 return {id,fd,base:p.base,linear,trial};
}
module.exports={build};
if(require.main===module){
 const r=build(),a=r.trial.accepted;
 console.log(JSON.stringify({parent:r.id,fd:r.fd,base:r.base,linear:r.linear.report,
  direction_digest:digest(r.linear.direction),history:r.trial.history,
  accepted:a?{...a,c:undefined}:null}));
}