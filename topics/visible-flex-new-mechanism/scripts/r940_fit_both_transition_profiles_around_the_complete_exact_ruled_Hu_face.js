'use strict';
const {fitHuSampledWorldCoefficients,evaluateHuPhysicalKnotCorrections}=require('./r940_price_both_feet_on_the_full_selection_mesh_before_accepting_each_true_Hu_shoulder_correction.js');
const {constructHuFlatFace}=require('./r940_install_an_exactly_flat_Hu_near_face_with_nonconstant_ruling_direction_and_reprice_both_shoulders.js');
function huTransitionWeight(base,v,width){const side=v<=base.straight+base.bend+base.straight/2?1:-1,d=side===1?v-base.straight:base.period-v;if(d<=0)return [1,0,0];if(d>=width)return [0,0,0];const x=d/width,f=x*(1-x);return [1-x**3*(10-15*x+6*x*x),-side*30*f*f/width,-60*f*(1-2*x)/(width*width)];}
function huCutoffTwoJet(delta,coef){const [h,hv,hvv]=coef,out=delta.map(z=>z.map(x=>h*x));for(let j=0;j<3;j++){out[2][j]+=hv*delta[0][j];out[4][j]+=hv*delta[1][j];out[5][j]+=2*hv*delta[2][j]+hvv*delta[0][j];}return out;}
function fitHuFlatTransition(base,t,old,raw,gauge,sites,params={}){
 const ell=.270259,K=8,bankSize=14,where=[],partials=[],widths=[.16,.24,.42,.53],baseWidth=.32;
 const zero=Array(K).fill(0);const add=(s,v)=>{if(v>=0&&v<base.period&&Math.abs(s)<=.4000001)where.push([s,v]);};
 const vs=Array.from({length:145},(_,j)=>base.period*(j+.30972)/145);
 for(const q of [0,.15,.3,.46,.5,.7,.85,.985,1])vs.push(base.straight+base.bend*q,base.period-base.bend*q);
 for(const v of vs)for(let j=0;j<15;j++)add(.4*(2*j/14-1),v);
 for(const [s,v] of sites)for(const [a,b] of [[0,0],[-.034,0],[.034,0],[0,-.009],[0,.009],[.022,.016],[-.022,-.016]])add(Math.max(-.4,Math.min(.4,s+a)),v+b);
 const frames=new Map();for(const [s,v] of where){
  if(!frames.has(v))frames.set(v,[old.at(v),raw.at(v)]);const [F,D]=frames.get(v),z=F.at(s),d=D.at(s),cols=[],id=[];
  if(d){const c=huTransitionWeight(base,v,baseWidth),common=huCutoffTwoJet(d,c);for(let i=0;i<6;i++)for(let j=0;j<3;j++)z[i][j]+=common[i][j];
    const side=v<=base.straight+base.bend+base.straight/2?0:4;
    for(let k=0;k<4;k++){const w=huTransitionWeight(base,v,widths[k]).map((x,j)=>x-c[j]);if(w.every(x=>x===0))continue;id.push(side+k);cols.push(Float64Array.from(huCutoffTwoJet(d,w).flat()));}}
  partials.push({z:Float64Array.from(z.flat()),cols,id,g:gauge(s,v,t)});}

 return fitHuSampledWorldCoefficients(t,where,partials,K,{...params,ridge:.00025,cap:.8});
}

function evaluateHuFlatTransition(base,t,old,raw,clock) {
 const j=clock.findIndex(x=>x.t>=t);if(j<0)throw Error('unexpected time');const l=Math.max(0,j-1),a=clock[l],b=clock[j],q=a.t===b.t?0:(t-a.t)/(b.t-a.t),co=a.c.map((x,i)=>(1-q)*x+q*b.c[i]),widths=[.16,.24,.42,.53];
 return {at(v){const F=old.at(v),D=raw.at(v),z=huTransitionWeight(base,v,.32),side=v<=base.straight+base.bend+base.straight/2?0:4,w=z.slice();
  for(let k=0;k<4;k++){const h=huTransitionWeight(base,v,widths[k]);for(let i=0;i<3;i++)w[i]+=co[side+k]*(h[i]-z[i]);}
  return {...F,at(s){const p=F.at(s),d=D.at(s);if(!d)return p;const x=huCutoffTwoJet(d,w);return p.map((u,i)=>u.map((v,j)=>v+x[i][j]));}};}};
}
module.exports={huTransitionWeight,huCutoffTwoJet,fitHuFlatTransition,evaluateHuFlatTransition,loadHuTransitionWorld};
function loadHuTransitionWorld(){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const bal=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const open=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js');
 const J=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js'),S=require('./r940_correct_two_full_time_dependent_world_fields_against_every_metric_principal_rate_and_both_ordered_Hu_ramp_feet.js');
 const C=require('./r940_continue_the_physical_Hu_elbow_on_the_actual_two_jet_of_its_positive_meridian_registration.js'),M=require('./r940_fit_a_strictly_positive_full_Hu_meridian_registration_to_the_changed_zero_yaw_world.js'),B=require('./r940_open_the_actual_Hu_near_cylinder_with_a_nonconstant_longitudinal_curvature_and_refit_the_full_ramps.js');
 const G=require('./r940_change_the_Hu_initial_meridian_inside_its_true_hull_and_refit_both_ramps_against_its_induced_metric.js');
 const W=require('./r940_release_the_middle_Hu_waist_and_both_seams_as_one_registered_Cartesian_field.js'),seed=require('../computations/20261212-hu-hull-preserving-initial-meridian-and-its-two-physical-ramp-fields.json');
 const parent=require('../computations/20261212-hu-two-seam-world-after-the-independent-contact-exchange.json'),reg=seed.registration;
 const initial=G.modifyHuInitialSection(base,bal.make(0,22),...seed.initialShoulder);
 const build=G.buildHuClosedShoulderAverage(B.makeHuLongitudinalNearBuild(seed.near),initial,seed.initialShoulder);
 const parentWorld=(a,b,c,d,e,t)=>W.evaluateHuWaistReleasedFilm(a,b,c,d,e,parent,t,J.bernsteinJets,J.evaluateHuCartesianFilm);
 const T=require('./r940_move_the_far_Hu_shell_by_true_six_parameter_relative_poses_and_reprice_the_complete_shoulder.js');
 const K=require('./r940_correct_both_principal_curvatures_and_the_complete_metric_in_the_moving_Cartesian_Hu_ramps.js');
 const pose=require('../computations/20261212-hu-nine-physical-rigid-poses-and-direct-seventeen-time-tube-pricing.json');
 const physical=(a,b,c,d,e,t)=>T.evaluateHuRelativePose(a,b,c,d,e,pose.clock,t,parentWorld);
 const create=t=>physical(base,bal,open,build,seed,t);

 const P=require('./r940_fit_the_actual_Hu_contact_locations_with_compact_quadratic_spatial_fields_in_both_ramps.js'),partial=require('../computations/20261212-hu-actual-two-shoulder-quadratic-jet-controls.json');
 const patches=P.huMeasuredPatches(base,pose.changed,{metric:parent.metric,geometry:parent.geometry});
 const sites=[[-0.34285714285714286,0.7889161565849985],[-0.4,0.8435632074030364],[-0.4,0.861778891009049],[-0.2857142857142857,0.807131840191011],[0.05714285714285712,2.5922688335802513],[0.05714285714285712,2.574053149974239]],centers=[[0.05714285714285712,2.5922688335802513],[-0.4,0.8435632074030364],[-0.2857142857142857,0.807131840191011],[0.2857142857142857,1.9000728565517702]];
 const previous=t=>P.evaluateHuMeasuredPatches(create(t),patches,partial,t),gauge=(s,v,t)=>W.huRegisteredGaugeAt(base,seed.registration,seed.options,s,v,t,initial,J.bernsteinJets);

 const frames=require('../computations/20261212-hu-seventeen-contact-priced-moving-ramp-frames.json'),ruled=require('../computations/20261212-hu-flat-near-face-with-varying-mixed-second-form.json');
 const sites2=sites.concat([[.4,2.3736806303080997],[-.34285714285714,.20601428119259346],[.4,2.391896313914112],[.3428571428571429,2.319033579490062]]);
 const frame=t=>evaluateHuPhysicalKnotCorrections(base,t,create(t),previous(t),frames.table,partial,centers,P.huPatchJets);
 const raw=(t,F)=>constructHuFlatFace(base,ruled.clock,t,F,parent,W.huWaistBasis,J.bernsteinJets,.53,1,true);
 return {base,bal,open,build,seed,reg,initial,J,G,frame,raw,gauge,sites2};
}
if(require.main===module){
 const fs=require('fs');
 const {base,bal,open,build,seed,reg,initial,J,G,frame,raw,gauge,sites2}=loadHuTransitionWorld();
 const table=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3],'utf8')).table:Array.from({length:17},(_,k)=>{const t=k/16,o=frame(t);return fitHuFlatTransition(base,t,o,raw(t,o),gauge,sites2,{steps:5});});
 if(table.length!==17||table.some((x,i)=>x.t!==i/16||x.c.length!==8))throw Error('different true transition clock');
 const film=(a,b,c,d,e,t)=>{const o=frame(t);return evaluateHuFlatTransition(base,t,o,raw(t,o),table);};
 const metric=G.independentlyPriceChangedHuMetric(base,bal,open,build,seed,reg,initial,J.bernsteinJets,film,33,173,19);
 const g=J.checkHuRampFilm(base,bal,open,build,seed,33,173,19,true,film),geometry={focal:g.focal,ordinary:g.ordinary,orderedPairs:g.orderedPairs};
 const result={table,metric,geometry};if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));console.log(JSON.stringify({metric,geometry}));
}
