'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs'),T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs');
const R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs'),W=require('./3f95_strong_waist_paired_wing_full_gn_observer.cjs');
const Q=require('./3f95_strong_waist_paired_wing_project_full_gn.cjs');
const N=require('./3f95_root_paired_full_normal.cjs'),S=require('./3f95_root_paired_tensor_spatial.cjs');
function prepare(field){
 const time=T.spectral(8),grids=W.makeGrids(field,time,R.grids.slice(0,2)),p=W.extras(grids);
 const exactPair=Q.witnessed(field,time);p.rows.push({a:exactPair.a,residual:exactPair.value()-2.65,weight:.00018,kind:'specified-normal-pair'});
 const op=N.make(grids,P,{field:field.sha,spatialKernel:S,hot:4,ridgeRelative:.001,rows:p.rows});
 return {op,grids,time,base:p.summary,exactPair};
}
function check(op){
 const z=op.project(Float64Array.from({length:op.unknowns},(_,i)=>Math.cos(.713*i+.12)+.43*Math.sin(.433*i+.37)));
 const t=Date.now(),a=op.normalDense(z),dense=Date.now()-t,k=Date.now(),b=op.normal(z),fast=Date.now()-k;
 const relative=N.norm(Float64Array.from(a,(v,i)=>v-b[i]))/N.norm(a);
 if(relative>1e-12)throw Error('complete normal operators differ');
 return {relative,original_ms:dense,tensor_ms:fast};
}
function solve(state,warm,source,progress=()=>{},maxIterations=1600){
 const op=state.op,bn=N.norm(op.project(op.rhs)),apply=op.normal;let calls=0;
 op.normal=x=>{const y=apply(x);calls++;if(calls%105===0){
   const rel=N.norm(op.project(Float64Array.from(y,(v,i)=>v-op.rhs[i])))/bn;
   progress({iteration:100*calls/105,projected_stationarity:rel});
  }return y;};
 // The original solver recomputes the true residual on the iterate every
 // twentieth iteration. Every 105th normal call here is exactly the
 // hundredth-iteration audit, regardless of the earlier warm dense evaluation.
 try{return N.solve(op,{maxIterations,tolerance:1e-8,initialDirection:warm,initialField:source});}
 finally{op.normal=apply;}
}
function accept(field,state,direction){
 const original=state.exactPair.value(),z=W.accept(field,state,direction);
 if(z.accepted){
  const pair=Q.witnessed({...field,c:z.accepted.c},state.time).value();
  z.point_pair={parent:original,child:pair};
  if(pair>original+.0005)z.accepted=null;
 }return z;
}
module.exports={prepare,check,solve,accept};