'use strict';
function huWaistBasis(base,s,v,ns,nv,span,bernstein){
 const d=((v-base.straight/2+1.5*base.period)%base.period)-base.period/2;
 if(Math.abs(d)>=span)return null;
 const A=bernstein(ns,(s+.4)/.8,.8),B=bernstein(nv,(d+span)/(2*span),2*span);
 const count=(ns+1)*(nv-5),mid=new Float64Array(6*count),end=mid.slice();
 const width=.20,abs=Math.abs(d)-base.straight/2,q=Math.max(0,Math.min(1,abs/width)),z=q*(1-q),eta=q**3*(10-15*q+6*q*q),ep=Math.sign(d)*30*z*z/width,epp=60*z*(1-2*q)/(width*width);
 for(let i=0;i<=ns;i++)for(let j=3;j<=nv-3;j++){const o=6*(i*(nv-5)+j-3),[a,as,ass]=A[i],[b,bv,bvv]=B[j],p=a*b,ps=as*b,pv=a*bv;
  mid.set([p,ps,pv,ass*b,as*bv,a*bvv],o);
  end.set([eta*p,eta*ps,eta*pv+ep*p,eta*ass*b,eta*as*bv+ep*ps,eta*a*bvv+2*ep*pv+epp*p],o);}
 return {mid,end};
}
function huRegisteredGaugeAt(base,registration,options,s,v,t,initial,bernstein){
 const cut=options.cut*base.bend,side=v<=base.straight+base.bend+base.straight/2?1:-1,dist=side===1?v-base.straight:base.period-v;
 const {ns,nv,coefficients}=registration,n=(ns+1)*(nv-5);
 let w=v,ws=0,wv=1,wss=0,wsv=0,wvv=0;
 if(dist>0&&dist<cut){const A=bernstein(ns,(side*s+.4)/.8,.8),B=bernstein(nv,dist/cut,cut);
  for(let i=0;i<=ns;i++)for(let j=3;j<=nv-3;j++){const id=i*(nv-5)+j-3,q=t*coefficients[id]+4*t*(1-t)*coefficients[n+id],[a,as,ass]=A[i],[b,bv,bvv]=B[j];
   w+=side*q*a*b;ws+=q*as*b;wv+=q*a*bv;wss+=side*q*ass*b;wsv+=side*q*as*bv;wvv+=side*q*a*bvv;}}
 const g=initial(w),vs=-ws/wv,vz=1/(wv*g.H);
 return {w,ws,wv,wss,wsv,wvv,J:g.J,vs,vz,vss:-(wss+2*wsv*vs+wvv*vs*vs)/wv,vsz:-(wsv+wvv*vs)/(wv*wv*g.H),vzz:-wvv/(wv**3*g.H**2)-g.H1/(wv*g.H**3)};
}
function composeHuGaugeJet(row,g){const [p,s,v,ss,sv,vv]=row;return [p,s+g.vs*v,g.vz*v,ss+2*g.vs*sv+g.vs*g.vs*vv+g.vss*v,g.vz*(sv+g.vs*vv)+g.vsz*v,g.vz*g.vz*vv+g.vzz*v];}
function prepareHuWaistRelease(base,balanced,open,build,evaluate,bernstein,initial,seed,ns,nv,span,times,nx,ny,phase,retained=[]){
 const ss=Array.from({length:nx},(_,i)=>.8*(i+phase)/nx-.4);ss.push(-.4,0,.4);
 const vs=Array.from({length:ny},(_,i)=>base.period*(i+phase)/ny);for(const u of [0,.15,.3,.46,.5,.7,.85,seed.options.cut,1])vs.push(base.straight+base.bend*u,base.period-base.bend*u);vs.push(base.straight/2,base.straight+base.bend+base.straight/2);
 const physical=vs.flatMap(v=>ss.map(s=>({s,v,b:huWaistBasis(base,s,v,ns,nv,span,bernstein)})));
 for(const [s,v] of retained){
  if(!(s>=-.4&&s<=.4&&v>=0&&v<=base.period))throw Error('invalid material contact');
  if(!physical.some(p=>p.s===s&&p.v===v))physical.push({s,v,b:huWaistBasis(base,s,v,ns,nv,span,bernstein)});
 }
 const sheets=times.map(t=>{const F=evaluate(base,balanced,open,build,seed,t),frames=new Map();return {t,alpha:[t,4*t*(1-t)],pts:physical.map(x=>{
  const {s,v,b}=x,g=huRegisteredGaugeAt(base,seed.registration,seed.options,s,v,t,initial,bernstein);
  if(!frames.has(v))frames.set(v,F.at(v));
  const physicalJet=frames.get(v).at(s),coords=[0,1,2].map(j=>composeHuGaugeJet(physicalJet.map(r=>r[j]),g));
  const convert=a=>{if(!a)return null;const out=new Float64Array(a.length);for(let i=0;i<a.length;i+=6)out.set(composeHuGaugeJet(a.subarray(i,i+6),g),i);return out;};
  return {s,v,side:1,J:g.J,orig:physicalJet.map((r,i)=>coords.map(z=>z[i])),b:convert(b?.mid),bEnd:convert(b?.end)};
 })};});
 return {sheets,n:(ns+1)*(nv-5),nd:ns,md:nv};
}
function evaluateHuWaistReleasedFilm(base,balanced,open,build,seed,load,t,bernstein,evaluate){
 const F=evaluate(base,balanced,open,build,seed,t),{nd,md,span}=load,n=(nd+1)*(md-5);return {at(v){
  const row=F.at(v);return {J:row.J,at(s){const p=row.at(s),q=huWaistBasis(base,s,v,nd,md,span,bernstein);
   if(q)for(let j=0;j<3;j++)for(let i=0;i<n;i++){const id=j*n+i;for(let h=0;h<6;h++)p[h][j]+=t*load.x[id]*q.end[6*i+h]+4*t*(1-t)*load.mid[id]*q.mid[6*i+h];}
   return p;
  }};
 }};
}
module.exports={huWaistBasis,prepareHuWaistRelease,evaluateHuWaistReleasedFilm,huRegisteredGaugeAt,composeHuGaugeJet};
if(require.main===module){
 const fs=require('fs'),base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const bal=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const open=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js');
 const K=require('./r940_correct_both_principal_curvatures_and_the_complete_metric_in_the_moving_Cartesian_Hu_ramps.js');
 const J=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js'),S=require('./r940_correct_two_full_time_dependent_world_fields_against_every_metric_principal_rate_and_both_ordered_Hu_ramp_feet.js');
 const C=require('./r940_continue_the_physical_Hu_elbow_on_the_actual_two_jet_of_its_positive_meridian_registration.js'),M=require('./r940_fit_a_strictly_positive_full_Hu_meridian_registration_to_the_changed_zero_yaw_world.js'),B=require('./r940_open_the_actual_Hu_near_cylinder_with_a_nonconstant_longitudinal_curvature_and_refit_the_full_ramps.js');
 const G=require('./r940_change_the_Hu_initial_meridian_inside_its_true_hull_and_refit_both_ramps_against_its_induced_metric.js');
 const seed=require('../computations/20261212-hu-hull-preserving-initial-meridian-and-its-two-physical-ramp-fields.json'),reg=seed.registration;
 const initial=G.modifyHuInitialSection(base,bal.make(0,22),...seed.initialShoulder);
 const build=G.buildHuClosedShoulderAverage(B.makeHuLongitudinalNearBuild(seed.near),initial,seed.initialShoulder);
 const ns=6,nv=17,span=.032+.985*base.bend,n=(ns+1)*(nv-5),rounds=Number(process.argv[3]||22);
 let cfg={trainTimes:[.15,.33,.5,.66,.84,1],checkTimes:[.24,.4,.57,.73,.92,1],nx:8,ny:42,gScale:.72,floor:.974,top:18,audit:true};
 if(!M.certifyMeridianJacobian(reg).positive)throw Error('nonpositive material meridian');
 const previous=process.argv[5]?JSON.parse(fs.readFileSync(process.argv[5],'utf8')):null,retained=[];
 if(previous){
  if(!previous.metric||!previous.geometry||previous.nd!==ns||previous.md!==nv||previous.span!==span)throw Error('complete whole-waist parent required');
  cfg={...cfg,gScale:.79,top:24,trainTimes:[.15,.33,.5,2/3,5/6,1],checkTimes:[.24,.4,7/12,.73,.92,1]};
  const feet=[[previous.metric.registered[2],previous.metric.registered[3]],[previous.geometry.focal[2],previous.geometry.focal[3]],[previous.geometry.ordinary[4],previous.geometry.ordinary[5]],[seed.metric.registered[2],seed.metric.registered[3]]];
  for(const [s,v] of feet)for(const [ds,dv] of [[0,0],[.025,0],[-.025,0],[0,.012],[0,-.012],[.018,.009],[-.018,-.009]]){
   const x=Math.max(-.4,Math.min(.4,s+ds));if(!retained.some(z=>z[0]===x&&z[1]===v+dv))retained.push([x,v+dv]);}
 }
 const mesh=(times,nx,ny,phase)=>prepareHuWaistRelease(base,bal,open,build,J.evaluateHuCartesianFilm,J.bernsteinJets,initial,seed,ns,nv,span,times,nx,ny,phase,retained);
 let result;
 if(process.argv[4]&&process.argv[4]!=='-'){
  result=JSON.parse(fs.readFileSync(process.argv[4],'utf8'));
  if(result.nd!==ns||result.md!==nv||result.span!==span)throw Error('wrong waist basis');
 }else{
  const tr=mesh(cfg.trainTimes,cfg.nx,cfg.ny,.374),te=mesh(cfg.checkTimes,cfg.nx+2,cfg.ny+4,.698),zero=Array(3*n).fill(0);
  result=S.advanceHuPhysicalMovie(K(base,bal,null,{diagonalFloor:.02}),tr,te,previous||{x:zero},rounds,cfg,previous?previous.mid:zero);
  Object.assign(result,{nd:ns,md:nv,span,cfg,retained});
 }
 const evaluate=(a,b,c,d,e,t)=>evaluateHuWaistReleasedFilm(a,b,c,d,e,result,t,J.bernsteinJets,J.evaluateHuCartesianFilm);
 result.metric=G.independentlyPriceChangedHuMetric(base,bal,open,build,seed,reg,initial,J.bernsteinJets,evaluate,13,145,15);
 const geometry=J.checkHuRampFilm(base,bal,open,build,seed,13,145,15,true,evaluate);
 result.geometry={focal:geometry.focal,ordinary:geometry.ordinary,orderedPairs:geometry.orderedPairs};
 if(result.metric.initialError>1.e-8)throw Error('changed frozen initial world');
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify({accepted:result.history.length,metric:result.metric,geometry:result.geometry}));
}
