'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs');
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs');
const N=require('./3f95_root_paired_full_normal.cjs');
const R=require('./3f95_strong_waist_paired_krylov_checkpoint.cjs');
function check(){
 const time=T.spectral(8),cfg={end:.64,N:64,M:21,degree:27,cells:32,sub:7,b4:.015,arcWidth:.56,alpha:3.5,
  nr:1,mu:2,temporal:2,compact:true,generator:time.produce};
 const g=P.data(C.shooting(),cfg,2,7,3,.235,.24),op=N.make([g],P,{field:'uncorrected-complete-bearing-checkpoint-test',ridgeRelative:.001,hot:3});
 const binding='fixture original geometry and options',expected=N.solve(op,{maxIterations:64,tolerance:1e-8});
 const continuous=R.advance(op,R.create(op,binding),binding,64);
 const first=R.advance(op,R.create(op,binding),binding,19),snapshot={...first,x:first.x.slice(),r:first.r.slice(),p:first.p.slice(),history:first.history.slice()};
 let rejected=false;try{R.advance(op,snapshot,'foreign fixture',21);}catch(e){rejected=true;}
 if(!rejected)throw Error('checkpoint accepted a foreign normal operator');
 const mid=R.advance(op,snapshot,binding,40),last=R.advance(op,mid,binding,64);
 const max=(a,b)=>Math.max(...a.map((v,i)=>Math.abs(v-b[i])));
 const diff=max(last.x,continuous.x),original=max(last.x,expected.direction),recurrence=max(last.p,continuous.p),history=max(last.history,continuous.history);
 if(diff||original||recurrence||history||last.rz!==continuous.rz)throw Error('changed complete Krylov recurrence');
 return {unknowns:op.unknowns,metric_rows:op.metadata.metric_rows,split:[19,40,64],direction_difference:diff,
  original_solve_difference:original,conjugate_direction_difference:recurrence,history_difference:history,
  foreign_binding_rejected:rejected,audit:R.audit(op,last)};
}
module.exports={check};
if(require.main===module)console.log(JSON.stringify(check()));
