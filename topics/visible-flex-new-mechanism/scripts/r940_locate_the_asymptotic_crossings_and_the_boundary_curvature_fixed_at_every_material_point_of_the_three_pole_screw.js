'use strict';
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');

function verify(timeSteps=1024,latitudeSteps=256) {
 const {base,cfg}=certifiedBase(),{I,Q,pi,add,sub,mul,div,neg,sq,scale}=base.g;
 const records=[[160,179],[324,350]].map(([left,right])=>({left,right,endpoint:[[Infinity,-Infinity],[Infinity,-Infinity]],minusK:Infinity}));
 for(let i=0;i<timeSteps;i++) {
   const h=[Q(-245*timeSteps+1802*i,1000*timeSteps)[0],Q(-245*timeSteps+1802*(i+1),1000*timeSteps)[1]];
   const a=base.analytic.extrema(I(Math.max(0,h[0],-h[1]))),b=base.analytic.extrema(I(Math.max(-h[0],h[1])));
   const H={h,h2:sq(h),om:[a.omega[0],b.omega[1]],peak:[b.peak[0],a.peak[1]]};
   for(const line of records) for(let side=0;side<2;side++){
     const w=mul(pi,Q(side?line.right:line.left,100)),v=localTongueFrame(base,cfg,H,w);
     const normalized=div(v.Np.map((x,j)=>mul(x,v.T[j])).reduce(add),v.T.map(sq).reduce(add));
     const q=line.endpoint[side];q[0]=Math.min(q[0],normalized[0]);q[1]=Math.max(q[1],normalized[1]);
   }
 }
 for(const line of records)for(let i=0;i<latitudeSteps;i++){
    const w=mul(pi,[Q(line.left*latitudeSteps+(line.right-line.left)*i,100*latitudeSteps)[0],Q(line.left*latitudeSteps+(line.right-line.left)*(i+1),100*latitudeSteps)[1]]);
    const d=base.analytic.evaluate(w);
    const minusK=div(sub(d.jpp,div(mul(d.jp,d.Kp),scale(d.K,2))),mul(d.j,d.K));
    line.minusK=Math.min(line.minusK,minusK[0]);
 }
 return records;
}
const {deflatedCenterJet}=require('./r940_certify_two_disjoint_complete_material_meridians_and_two_compression_disks_on_the_same_rolling_screw.js');
function swept(cells=256) {
 const {base,cfg}=certifiedBase(),{Q,pi,sq,add,mul,div}=base.g;
 return [[165,175],[328,337],[110,115],[383,391]].map(([left,right])=>{
   const signs=[];
   for(const clock of [-245,1557]) {
     const h=Q(clock,1000),z=base.analytic.extrema(clock<0?[-h[1],-h[0]]:h),H={h,h2:sq(h),om:z.omega,peak:z.peak};
     let minimum=Infinity,maximum=-Infinity;
     for(let i=0;i<cells;i++){
       const w=mul(pi,[Q(left*cells+(right-left)*i,100*cells)[0],Q(left*cells+(right-left)*(i+1),100*cells)[1]]);
       const v=localTongueFrame(base,cfg,H,w),d=deflatedCenterJet(base,w,H,base.g.zero,-1);
       const np=d?v.Np.map((x,j)=>[Math.max(x[0],d.firstNormal[j][0]),Math.min(x[1],d.firstNormal[j][1])]):v.Np;
       if(np.some(x=>x[0]>x[1]))throw Error("inconsistent normal jet");
       const a=div(np.map((x,j)=>mul(x,v.T[j])).reduce(add),v.T.map(sq).reduce(add));
       minimum=Math.min(minimum,a[0]);maximum=Math.max(maximum,a[1]);
     }
     signs.push([minimum,maximum]);
   }
   return {left,right,signs};
 });
}
if(require.main===module){const cuts=verify(),material=swept();console.log(JSON.stringify({cuts,material},null,2));if(cuts[0].endpoint[0][0]<=0||cuts[0].endpoint[1][1]>=0||cuts[1].endpoint[0][1]>=0||cuts[1].endpoint[1][0]<=0||cuts.some(x=>x.minusK<=0)||material[0].signs[0][1]>=0||material[0].signs[1][0]<=0||material[1].signs[0][0]<=0||material[1].signs[1][1]>=0||material[2].signs[0][1]>=0||material[2].signs[1][0]<=0||material[3].signs[0][0]<=0||material[3].signs[1][1]>=0)throw Error('unresolved curvature crossing');}
module.exports={verify,swept};