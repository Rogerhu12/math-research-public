'use strict';
// An exactly specified scalar experiment, not a nonlinear surface solver.
const R=require('./explicit_flat_tail_response');
const INPUT=Object.freeze({j:4,t:.01954074257930159,target:{r:.12,f:-2.98846e-8,fr:-9.98428e-7}});
function audit(o={}){
 const j=o.j??INPUT.j,t=o.t??INPUT.t,target=o.target||INPUT.target,
  h=o.h??3.125e-6,boundaryH=o.boundaryH??5e-5,tailPeak=o.tailPeak??3,quadPanels=o.quadPanels??16;
 R.setQuadraturePanels(quadPanels);
 const a=R.regular(j,tailPeak,boundaryH),
  b=R.transfer(j,R.yy(target.r),R.yy(R.R2),R.fromHeight(j,target.r,target.f,target.fr),1,boundaryH);
 function at(t){const z=R.transfer(j,R.yy(R.R1),R.yy(R.R2),a.state,t,h),
  det=z.state[0]*b.state[1]-z.state[1]*b.state[0],
  dot=z.state[0]*b.state[0]+z.state[1]*b.state[1];
  return {t,det,angle:Math.atan2(det,dot),steps:z.steps};}
 let design;
 if(o.design){
  let lo=.01950,hi=.01958,fl=at(lo).det,fh=at(hi).det;
  if(fl*fh>=0)throw Error('the literal experimental bracket does not enclose this target');
  for(let k=0;k<(o.bisections||44);k++){const m=(lo+hi)/2,fm=at(m).det;if(fl*fm<=0){hi=m;fh=fm;}else{lo=m;fl=fm;}}
  design={bracket:[lo,hi],actual:at((lo+hi)/2)};
 }
 return {input:{j,t,target,tailPeak,boundaryH,h,quadPanels,blocks:R.BLOCKS},
  left:R.heightLine(j,R.R1,a.state),right:R.heightLine(j,R.R2,b.state),fixed:at(t),...(design?{design}:{}),
  scope:'One literal homogeneous angular Jacobi line on an explicit positive slope. No nonlinear, closed-body, material or reach claim.'};
}
module.exports={INPUT,audit};
if(require.main===module)console.log(JSON.stringify(audit(JSON.parse(process.argv[2]||'{}'))));
