'use strict';
function huMeasuredPatches(base, far, waist){
 const centers=[];const include=(s,v)=>{if(!centers.some(p=>Math.hypot(s-p[0],v-p[1])<.012))centers.push([s,v]);};
 for(const a of [far.metric,waist.metric]){include(a.registered[2],a.registered[3]);include(a.originalMaterial[2],a.originalMaterial[3]);}
 for(const a of [far.geometry,waist.geometry]){include(a.focal[2],a.focal[3]);include(a.ordinary[2],a.ordinary[3]);include(a.ordinary[4],a.ordinary[5]);}
 for(const [s,v] of centers.slice()){include(-s,base.period+base.straight-v>base.period?base.straight-v:base.period+base.straight-v);if(Math.abs(s)<.20){include(-.28,v);include(.28,v);}}
 const patches=[];
 for(const [s,v] of centers){const side=v<=base.straight+base.bend+base.straight/2?1:-1,u=side===1?v-base.straight:base.period-v,remaining=.985*base.bend-u;
  if(u<=.002||remaining<=.002)continue;
  for(const [rs,rv] of [[.16,Math.min(.091,.82*u,.82*remaining)],[.27,Math.min(.157,.90*u,.90*remaining)]]){
   for(const powers of [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]])patches.push({s,v,rs,rv,i:powers[0],j:powers[1]});}}
 return patches;
}
function huPatchJets(patches,s,v){
 const jets=new Float64Array(6*patches.length);let active=false;
 for(let k=0;k<patches.length;k++){
  const {s:a,v:b,rs,rv,i,j}=patches[k],x=(s-a)/rs,y=(v-b)/rv,p=1-x*x-y*y;if(p<=0)continue;active=true;
  const p4=p**4,px=-8*x*p**3,py=-8*y*p**3,pxx=48*x*x*p*p-8*p**3,pyy=48*y*y*p*p-8*p**3,pxy=48*x*y*p*p;
  const m=x**i*y**j,mx=i?i*x**(i-1)*y**j:0,my=j?j*x**i*y**(j-1):0,mxx=i>1?i*(i-1)*x**(i-2)*y**j:0,myy=j>1?j*(j-1)*x**i*y**(j-2):0,mxy=i&&j?i*j*x**(i-1)*y**(j-1):0;
  const z=rv*rv,o=6*k;jets[o]=z*p4*m;
  jets[o+1]=z*(px*m+p4*mx)/rs;jets[o+2]=z*(py*m+p4*my)/rv;
  jets[o+3]=z*(pxx*m+2*px*mx+p4*mxx)/(rs*rs);jets[o+4]=z*(pxy*m+px*my+py*mx+p4*mxy)/(rs*rv);jets[o+5]=pyy*m+2*py*my+p4*myy;
 }
 return active?jets:null;
}
function prepareHuPhysicalPatchMesh(base,seed,initial,bernstein,readGauge,compose,evaluate,patches,times,nx,ny,phase,extra){
 const points=[],keys=new Set();function add(s,v){if(Math.abs(s)>.4||v<0||v>base.period)return;const k=s.toFixed(11)+','+v.toFixed(11);if(keys.has(k))return;keys.add(k);points.push({s,v,b:huPatchJets(patches,s,v)});}
 const ss=Array.from({length:nx},(_,i)=>-.4+.8*(i+phase)/nx);ss.push(-.4,.4,0);
 const vv=Array.from({length:ny},(_,i)=>base.period*(i+phase)/ny);
 for(const u of [0,.15,.3,.46,.5,.7,.85,.985,1])vv.push(base.straight+base.bend*u,base.period-base.bend*u);
 for(const v of vv)for(const s of ss)add(s,v);
 const sites=new Map();for(const {s,v,rs,rv} of patches){const key=s+','+v+','+rs+','+rv;if(!sites.has(key))sites.set(key,[s,v,rs,rv]);}
 for(const [s,v,rs,rv] of sites.values())for(const [a,b] of [[0,0],[0,.24],[0,-.24],[.24,0],[-.24,0],[.42,.42],[-.42,.42],[.42,-.42],[-.42,-.42],[0,.67],[0,-.67]])add(s+a*rs,v+b*rv);
 for(const [s,v] of extra)add(s,v);
 const sheets=times.map(t=>{const E=evaluate(t),map=new Map();return {t,alpha:[t,4*t*(1-t)],pts:points.map(p=>{
  const {s,v,b}=p;if(!map.has(v))map.set(v,E.at(v));const x=map.get(v).at(s),g=readGauge(base,seed.registration,seed.options,s,v,t,initial,bernstein);
  const coords=[0,1,2].map(i=>compose(x.map(z=>z[i]),g));let A=null;if(b){A=new Float64Array(b.length);for(let i=0;i<b.length;i+=6)A.set(compose(b.subarray(i,i+6),g),i);}
  return {s,v,side:1,J:g.J,orig:x.map((_,i)=>coords.map(z=>z[i])),b:A};})};});
 return {sheets,n:patches.length};
}
function evaluateHuMeasuredPatches(parent,patches,field,t){
 const n=patches.length;return {at(v){const frame=parent.at(v);return {...frame,at(s){const z=frame.at(s),B=huPatchJets(patches,s,v);if(!B)return z;
  for(let k=0;k<n;k++)for(let a=0;a<3;a++){const coef=t*field.x[a*n+k]+4*t*(1-t)*field.mid[a*n+k];for(let i=0;i<6;i++)z[i][a]+=coef*B[6*k+i];}return z;}};}};
}
module.exports={huMeasuredPatches,huPatchJets,prepareHuPhysicalPatchMesh,evaluateHuMeasuredPatches};
if(require.main===module){
 const fs=require('fs'),base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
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
 const patches=huMeasuredPatches(base,pose.changed,{metric:parent.metric,geometry:parent.geometry});
 const cfg={gScale:.63,floor:.965,top:20,audit:true,nx:7,ny:32,trainTimes:[.25,.5,.75,1],checkTimes:[.1875,.375,.5625,.8125,1]};
 const mesh=(times,nx,ny,phase)=>prepareHuPhysicalPatchMesh(base,seed,initial,J.bernsteinJets,W.huRegisteredGaugeAt,W.composeHuGaugeJet,create,patches,times,nx,ny,phase,parent.retained);
 let result;
 if(process.argv[3])result=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
 else{
  const zero=Array(3*patches.length).fill(0);
  const tr=mesh(cfg.trainTimes,7,32,.361),te=mesh(cfg.checkTimes,8,38,.617);
  result=S.advanceHuPhysicalMovie(K(base,bal,null,{diagonalFloor:.02}),tr,te,{x:zero},14,cfg,zero);
  Object.assign(result,{cfg,patches});
 }
 if(JSON.stringify(result.patches)!==JSON.stringify(patches)||result.x.length!==3*patches.length||result.mid.length!==result.x.length)throw Error('incompatible physical field');
 const film=(a,b,c,d,e,t)=>evaluateHuMeasuredPatches(physical(a,b,c,d,e,t),patches,result,t);
 result.metric=G.independentlyPriceChangedHuMetric(base,bal,open,build,seed,reg,initial,J.bernsteinJets,film,17,145,15);
 const geo=J.checkHuRampFilm(base,bal,open,build,seed,17,145,15,true,film);
 result.geometry={focal:geo.focal,ordinary:geo.ordinary,orderedPairs:geo.orderedPairs};
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify({accepted:result.history.length,metric:result.metric,geometry:result.geometry}));
}
