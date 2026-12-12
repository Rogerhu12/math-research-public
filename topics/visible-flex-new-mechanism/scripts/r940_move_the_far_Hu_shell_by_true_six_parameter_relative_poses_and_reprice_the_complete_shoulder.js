'use strict';
function huPoseMatrix(w){
 const [a,b,c]=w,q=a*a+b*b+c*c,t=Math.sqrt(q),A=t<1.e-5?1-q/6+q*q/120:Math.sin(t)/t,B=t<1.e-4?.5-q/24+q*q/720:2*Math.sin(t/2)**2/q;
 return [[1-B*(b*b+c*c),B*a*b-A*c,B*a*c+A*b],[B*b*a+A*c,1-B*(a*a+c*c),B*b*c-A*a],[B*c*a-A*b,B*c*b+A*a,1-B*(a*a+b*b)]];
}
function huRigidBlendCut(base,v){
 const side=v<=base.straight+base.bend+base.straight/2?1:-1,d=side===1?v-base.straight:base.period-v,L=.985*base.bend,u=Math.max(0,Math.min(1,d/L)),f=u*(1-u);
 return [u**3*(10-15*u+6*u*u),side*30*f*f/L,60*f*(1-2*u)/(L*L)];
}
function huApplyRigidPose(z,M,b,cut){
 const [h,hv,hvv]=cut,delta=z.map((p,i)=>M.map((row,k)=>row[0]*p[0]+row[1]*p[1]+row[2]*p[2]-p[k]+(i===0?b[k]:0)));
 const X=z.map((p,i)=>p.map((x,k)=>x+h*delta[i][k]));for(let k=0;k<3;k++){X[2][k]+=hv*delta[0][k];X[4][k]+=hv*delta[1][k];X[5][k]+=2*hv*delta[2][k]+hvv*delta[0][k];}
 return X;
}
function evaluateHuRelativePose(base,balanced,open,build,seed,clock,t,evaluate){
 const j=Math.max(0,clock.findIndex(c=>c.t>=t)),A=clock[Math.max(0,j-1)],B=clock[j],f=B.t>A.t?(t-A.t)/(B.t-A.t):0;
 const p=A.pose.map((x,i)=>x+f*(B.pose[i]-x)),M=huPoseMatrix(p.slice(0,3)),b=p.slice(3),old=evaluate(base,balanced,open,build,seed,t);
 return {at(v){const cut=huRigidBlendCut(base,v),frame=old.at(v);return {...frame,at(s){return huApplyRigidPose(frame.at(s),M,b,cut);}};}};
}
function huFitRelativePoses(base,balanced,open,build,seed,initial,bernstein,evaluate,readGauge,times,extras,rounds=10){
 const R=.270259,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],minus=(a,b)=>a.map((x,i)=>x-b[i]);
 const cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],zero=()=>[0,0,0,0,0,0];
 function sample(t,index){
  const V=Array.from({length:34+4*index},(_,i)=>base.period*(i+.314+.36*index)/(34+4*index));for(const a of [0,.3,.5,.67,.8,.985,1])V.push(base.straight+base.bend*a,base.period-base.bend*a);
  const S=Array.from({length:9+index},(_,i)=>-.4+.8*(i+.28+index*.19)/(9+index));S.push(-.4,0,.4);
  const q=V.flatMap(v=>S.map(s=>[s,v]));q.push(...extras);const F=evaluate(base,balanced,open,build,seed,t),cache=new Map();
  return q.map(([s,v])=>{if(!cache.has(v))cache.set(v,F.at(v));return {s,v,z:cache.get(v).at(s),h:huRigidBlendCut(base,v),g:readGauge(base,seed.registration,seed.options,s,v,t,initial,bernstein)};});
 }
 function surface(points,pose){
  const M=huPoseMatrix(pose.slice(0,3)),b=pose.slice(3);return points.map(p=>{
   const [z,u,v,xx,xy,yy]=huApplyRigidPose(p.z,M,b,p.h),{J,vs,vz}=p.g;
   const E=dot(u,u),F=dot(u,v),G=dot(v,v),nn=cross(u,v),area=Math.hypot(...nn);if(area<1.e-9)throw Error('singular Hu rigid pose trial');
   const N=nn.map(q=>q/area),e=(E+2*vs*F+vs*vs*G)/(J*J)-1,f=(F+vs*G)*vz/J,h=G*vz*vz-1;
   const l=dot(xx,N),m=dot(xy,N),n=dot(yy,N),tr=(G*l+E*n-2*F*m)/(area*area),D=(l*n-m*m)/(area*area),sig=Math.sqrt(Math.max(0,tr*tr-4*D));
   return {z,N,gram:[(e+h-Math.hypot(e-h,2*f))/2,(e+h+Math.hypot(e-h,2*f))/2],focal:[R*(tr-sig)/2,R*(tr+sig)/2]};
  });
 }
 function row(surf,r){
  if(r.type===0)return .79*surf[r.i].gram[r.j];if(r.type===1)return surf[r.i].focal[r.j];
  const a=surf[r.i],b=surf[r.j],d=minus(b.z,a.z),d2=dot(d,d);return d2>1.e-21?2*R*dot(d,a.N)/d2:0;
 }
 function exposed(surf){
  const banks=[[],[],[]],limit=14;const push=(type,i,j,val)=>{const w=Math.abs(val),set=banks[type];if(set.length===limit&&w<=set[limit-1].w)return;
   let p=set.findIndex(r=>r.w<w);if(p<0)p=set.length;set.splice(p,0,{type,i,j,w,sign:Math.sign(val)||1});if(set.length>limit)set.pop();};
  for(let i=0;i<surf.length;i++){for(let j=0;j<2;j++){push(0,i,j,.79*surf[i].gram[j]);push(1,i,j,surf[i].focal[j]);}
   for(let j=0;j<i;j++){const a=surf[i],b=surf[j],x=b.z[0]-a.z[0],y=b.z[1]-a.z[1],z=b.z[2]-a.z[2],d=x*x+y*y+z*z;if(d<1.e-21)continue;
    const k=2*R/d;push(2,i,j,k*(a.N[0]*x+a.N[1]*y+a.N[2]*z));push(2,j,i,-k*(b.N[0]*x+b.N[1]*y+b.N[2]*z));}}
  const floor=[0,.975,.975],peak=banks.map((a,i)=>a[0].w-floor[i]);
  const merit=Math.max(...peak)+.07*Math.sqrt(banks.flat().reduce((a,r)=>a+Math.max(0,r.w-floor[r.type])**2,0)/(3*limit));return {bands:banks.flat(),peak,merit};
 }
 function solve(A,b){for(let i=0;i<6;i++){let p=i;for(let j=i+1;j<6;j++)if(Math.abs(A[j][i])>Math.abs(A[p][i]))p=j;
   [A[i],A[p]]=[A[p],A[i]];[b[i],b[p]]=[b[p],b[i]];const x=A[i][i];if(Math.abs(x)<1.e-14)throw Error('singular pose model');
   for(let j=i;j<6;j++)A[i][j]/=x;b[i]/=x;for(let k=0;k<6;k++)if(k!==i){const u=A[k][i];for(let j=i;j<6;j++)A[k][j]-=u*A[i][j];b[k]-=u*b[i];}}
  return b;}
 const result=[];
 for(const t of times){const grids=[sample(t,0),sample(t,1)];let pose=zero(),hist=[];const assess=p=>grids.map(g=>exposed(surface(g,p)));let obs=assess(pose);
  if(t>0)for(let it=0;it<rounds;it++){const old=Math.max(...obs.map(a=>a.merit)),ata=Array.from({length:6},(_,j)=>Array.from({length:6},(_,k)=>j===k?.04:0)),rhs=zero();
   for(let k=0;k<2;k++){const ee=2.e-5,rows=obs[k].bands,probes=Array.from({length:6},(_,j)=>[-1,1].map(sign=>{const q=pose.slice();q[j]+=sign*ee;return surface(grids[k],q);}));
    for(const r of rows){const floor=r.type===0?0:.975,loss=r.w-floor-.73*old;if(loss<=0)continue;
     const grad=probes.map(([l,h])=>r.sign*(row(h,r)-row(l,r))/(2*ee));const weight=r.w-floor>.96*old?5:1;
     for(let i=0;i<6;i++){rhs[i]-=weight*loss*grad[i];for(let j=0;j<6;j++)ata[i][j]+=weight*grad[i]*grad[j];}}}
   const dir=solve(ata,rhs),trust=Math.min(1,.06/Math.max(1.e-10,...dir.map(Math.abs)));let accepted=false;
   for(const step of [1,.5,.25,.125,.0625,.03125]){const q=pose.map((s,i)=>s+trust*step*dir[i]),next=assess(q),m=Math.max(...next.map(x=>x.merit));
    if(m<old-2.e-7){pose=q;obs=next;hist.push(m);accepted=true;break;}}if(!accepted)break;
  }
  result.push({t,pose,history:hist,peaks:obs.map(x=>x.peak)});
 }
 return result;
}
module.exports={huPoseMatrix,huRigidBlendCut,huApplyRigidPose,evaluateHuRelativePose,huFitRelativePoses};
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
 const times=[0,.125,.25,.375,.5,.625,.75,.875,1];
 const pose=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3],'utf8')).clock:huFitRelativePoses(base,bal,open,build,seed,initial,J.bernsteinJets,parentWorld,W.huRegisteredGaugeAt,times,parent.retained,10);
 if(pose.length!==9||pose[0].pose.some(x=>x!==0))throw Error('missing unchanged genuine first section');
 const film=(a,b,c,d,e,t)=>evaluateHuRelativePose(a,b,c,d,e,pose,t,parentWorld);
 function audit(world){
   const metric=G.independentlyPriceChangedHuMetric(base,bal,open,build,seed,reg,initial,J.bernsteinJets,world,17,145,15);
   const g=J.checkHuRampFilm(base,bal,open,build,seed,17,145,15,true,world);
   return {metric,geometry:{focal:g.focal,ordinary:g.ordinary,orderedPairs:g.orderedPairs}};
 }
 const result={clock:pose,parent:audit(parentWorld),changed:audit(film)};
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify(result));
}
