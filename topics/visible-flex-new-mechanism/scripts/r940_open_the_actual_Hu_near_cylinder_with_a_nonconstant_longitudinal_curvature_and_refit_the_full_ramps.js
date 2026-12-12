'use strict';
const {buildClosedHuScrewTransition}=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js');
function makeHuLongitudinalNearBuild(gamma){
 const sweeping=gamma && !Array.isArray(gamma) && Number.isFinite(gamma.sweep) && gamma.sweep!==0;
 if(!sweeping&&(!Array.isArray(gamma)||gamma.length!==2||gamma.reduce((v,z)=>v+Math.abs(z),0)>1))throw Error('the near curvature range requires the two-mode sum at most one');
 return function buildVaryingHuCylinder(base,balanced,open,t,p){
  const baseline=buildClosedHuScrewTransition(base,balanced,open,t,p),old=balanced.make(0,22),K=base.elbow*(1-t),W=p.cut*base.bend;
  if(t===0||t===1||(!sweeping&&!gamma.some(v=>v!==0)))return baseline;
  const q=Math.PI/.4,amp=base.elbow*t*(1-t),cache=new Map();
  const turn=s=>sweeping?base.elbow*(s-Math.log1p(t*Math.expm1(gamma.sweep*s))/gamma.sweep):K*s+amp*(gamma[0]*Math.sin(q*s)/q+gamma[1]*Math.sin(2*q*s)/(2*q));
  const nd=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],wt=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
  function arc(s){if(cache.has(s))return cache.get(s);let x=0,y=0;
   for(let j=0;j<4;j++){const m=s*(j+.5)/4,h=s/8;
    for(let i=0;i<4;i++)for(const sign of [-1,1]){const angle=turn(m+sign*h*nd[i]);x+=h*wt[i]*Math.cos(angle);y+=h*wt[i]*Math.sin(angle);}}
   const a=turn(s),c=Math.cos(a),sn=Math.sin(a),T=[c,sn,0],N=[-sn,c,0],k=sweeping?base.elbow*(1-t)/(1+t*Math.expm1(gamma.sweep*s)):K+amp*(gamma[0]*Math.cos(q*s)+gamma[1]*Math.cos(2*q*s)),
    ks=sweeping?-gamma.sweep*k*(1-k/base.elbow):-amp*q*(gamma[0]*Math.sin(q*s)+2*gamma[1]*Math.sin(2*q*s));
   const ans={x,y,T,N,k,ks};cache.set(s,ans);return ans;
  }
  return {...baseline,at(v){
   const F=baseline.at(v),side=v<=base.straight+base.bend+base.straight/2?1:-1,u=side===1?v-base.straight:base.period-v;
   if(u>=W)return F;
   const h=u<=0?0:u/W,c=h*(1-h),g=1-h*h*h*(10-15*h+6*h*h),gv=-side*30*c*c/W,gvv=-60*c*(1-2*h)/(W*W),P=old.ring(v);
   return {J:F.J,at(s){
    const z=F.at(s),newArc=arc(s),sn=Math.sin(K*s),cc=Math.cos(K*s),oldArc={x:Math.sin(K*s)/K,y:2*Math.sin(K*s/2)**2/K,T:[cc,sn,0],N:[-sn,cc,0],k:K,ks:0};
    const curve=L=>{
     const j=1-L.k*P.x,xvv=-P.s*P.curvature[0];
     return [[L.x+P.x*L.N[0],L.y+P.x*L.N[1],P.z],L.T.map(v=>j*v),
       [P.c*L.N[0],P.c*L.N[1],P.s],
       L.T.map((v,i)=>-L.ks*P.x*v+j*L.k*L.N[i]),L.T.map(v=>-L.k*P.c*v),
       [xvv*L.N[0],xvv*L.N[1],P.c*P.curvature[0]]];
    };
    const a=curve(newArc),b=curve(oldArc),d=a.map((row,i)=>row.map((v,k)=>v-b[i][k]));
    for(let j=0;j<6;j++)for(let k=0;k<3;k++)z[j][k]+=g*d[j][k];
    for(let k=0;k<3;k++){z[2][k]+=gv*d[0][k];z[4][k]+=gv*d[1][k];z[5][k]+=2*gv*d[2][k]+gvv*d[0][k];}
    return z;
   }};
  }};
 };
}
module.exports={makeHuLongitudinalNearBuild};
if(require.main===module){
 const fs=require('fs');
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const bal=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const open=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js');
 const kernel=require('./r940_correct_both_principal_curvatures_and_the_complete_metric_in_the_moving_Cartesian_Hu_ramps.js');
 const J=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js');
 const S=require('./r940_correct_two_full_time_dependent_world_fields_against_every_metric_principal_rate_and_both_ordered_Hu_ramp_feet.js');
 const M=require('./r940_fit_a_strictly_positive_full_Hu_meridian_registration_to_the_changed_zero_yaw_world.js');
 const chartKernels=require('./r940_continue_the_physical_Hu_elbow_on_the_actual_two_jet_of_its_positive_meridian_registration.js');
 const {prepareHuTimeSlabs,advanceHuPhysicalMovie}=S;
 const seed=process.argv[4]?require('../computations/20261212-hu-nonuniform-near-curvature-world.json'):require('../computations/20261212-hu-zero-yaw-55-physical-ramp-updates.json'),reg=require('../computations/20261212-hu-positive-meridian-chart-for-the-55th-world.json');
 const near=process.argv[4] ? {sweep:Number(process.argv[4])} : [0,-.25];
 const cfg=process.argv[4]?{near,trainTimes:[.15,.33,.5,.66,.84,1],checkTimes:[.24,.4,.57,.73,.92,1],nx:7,ny:40,gScale:.72,floor:.974,top:16,audit:true}:{near,trainTimes:[.17,.33,.5,.68,.83,1],checkTimes:[.21,.42,.58,.74,.91,1],nx:9,ny:49,gScale:.72,floor:.974,top:20,audit:true};
 if(process.argv[4])seed.sideMid=seed.sideMid||Array(seed.x.length).fill(0);
 if(!M.certifyMeridianJacobian(reg).positive)throw Error('nonpositive global meridian bound');
 const build=makeHuLongitudinalNearBuild(cfg.near);
 const a=chartKernels.auditHuMeridianWorldColumns(base,bal,open,build,J.bernsteinJets,prepareHuTimeSlabs,seed,reg);
 if(a.some(([,first,second])=>first>1e-6||second>2e-4))throw Error('registered field failed its spatial jet audit');
 const assemble=(times,nx,ny,phase)=>chartKernels.installHuMeridianTwoJet(base,bal,prepareHuTimeSlabs(base,bal,open,build,J.bernsteinJets,seed,times,nx,ny,phase),seed,reg,J.bernsteinJets);
 const tr=assemble(cfg.trainTimes,cfg.nx,cfg.ny,.374),check=assemble(cfg.checkTimes,cfg.nx+2,cfg.ny+4,.698);
 const n=Number(process.argv[3]||20),o=advanceHuPhysicalMovie(kernel(base,bal,null,{diagonalFloor:.02}),tr,check,seed,n,cfg,seed.mid);
 Object.assign(o,{nd:seed.nd,md:seed.md,options:seed.options,near:cfg.near,registration:reg,inverseChartAudit:a});
 o.independentWorld=J.checkHuRampFilm(base,bal,open,build,o,13,145,15);
 o.independentMaterial=M.priceHuMeridianRegistration(base,bal,open,build,o,reg,13,15,145);
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(o));
 console.log(JSON.stringify({accepted:o.history.length,inverseChartAudit:a,independentWorld:o.independentWorld,independentMaterial:o.independentMaterial}));
}
