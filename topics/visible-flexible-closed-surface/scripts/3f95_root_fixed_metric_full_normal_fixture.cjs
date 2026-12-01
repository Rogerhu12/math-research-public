'use strict';
const K=require('./3f95_root_paired_full_normal.cjs');
const F=require('./3f95_root_paired_full_normal_fixture.cjs');
function run(){
 const g=F.fixture(),P={getB:(g,j)=>g.b[j]},id='fixture-immutable-metric';
 const refs=K.referenceSamples([g],id);
 const op=K.make([g],P,{field:'fixed-fixture',metricIdentity:id,references:refs,ridgeRelative:.003});
 const d=Float64Array.from({length:op.unknowns},(_,i)=>Math.sin(.73*i+.19)*.04),h=2e-6;
 function shifted(alpha){
  const q=F.fixture();
  for(let k=0;k<q.y.length;k++)for(let j=0;j<q.b.length;j++)for(let jet=0;jet<6;jet++)for(let w=0;w<3;w++){
   let z=0;for(let t=0;t<3;t++)for(let b=0;b<3;b++)z+=q.time[k][t]*q.b[j][3*jet+b]*d[(3*t+b)*3+w];
   q.y[k][j][3*jet+w]+=alpha*z;
  }
  return K.make([q],P,{metricIdentity:id,references:refs,ridgeRelative:.003}).residual;
 }
 const pp=shifted(h),mm=shifted(-h),dd=op.apply(d);
 const er=Float64Array.from(dd,(v,i)=>(pp[i]-mm[i])/(2*h)-v);
 const fd=K.norm(er)/(1+K.norm(dd)),initialNorm=Math.hypot(...dd.subarray(0,12));
 const solved=K.solve(op,{tolerance:2e-10,maxIterations:180});
 let differentCoordinatesRejected=false,changedMetricRejected=false;
 const bad=K.referenceSamples([g],id);bad[0].positions[1][1]+=.001;
 try{K.make([g],P,{metricIdentity:id,references:bad});}catch(e){differentCoordinatesRejected=/different actual material coordinates/.test(e.message);}
 try{K.make([g],P,{metricIdentity:id+'-changed',references:refs});}catch(e){changedMetricRejected=/foreign immutable metric reference/.test(e.message);}
 const report={rows:op.residual.length,finite_difference:fd,
  initial_phase_direction_norm:initialNorm,different_material_coordinates_rejected:differentCoordinatesRejected,
  changed_metric_identity_rejected:changedMetricRejected,solve:solved.report};
 if(fd>2e-8||!solved.report.linear_converged||!(initialNorm>1e-4)||op.residual.length!==48||
   !differentCoordinatesRejected||!changedMetricRejected)throw Error(JSON.stringify(report));
 return report;
}
if(require.main===module)console.log(JSON.stringify(run()));
module.exports={run};
