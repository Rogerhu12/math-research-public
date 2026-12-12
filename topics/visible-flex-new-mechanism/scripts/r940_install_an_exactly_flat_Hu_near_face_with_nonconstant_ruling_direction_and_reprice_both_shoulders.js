'use strict';
// Rebuild the near face from its Euclidean material ruling and position frame, then join both physical ramps.
function huDevelopableInputs(base,clock,pose,field,waistBasis,bernstein){
 const v0=base.straight/2,dot=(a,b)=>a.reduce((v,c,j)=>v+c*b[j],0),cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],unit=u=>u.map(x=>x/Math.hypot(...u));
 const solve=(A,r)=>{for(let i=0;i<r.length;i++){let p=i;for(let j=i+1;j<r.length;j++)if(Math.abs(A[j][i])>Math.abs(A[p][i]))p=j;[A[p],A[i]]=[A[i],A[p]];[r[p],r[i]]=[r[i],r[p]];const z=A[i][i];for(let j=i;j<r.length;j++)A[i][j]/=z;r[i]/=z;for(let j=0;j<r.length;j++)if(j!==i){const z=A[j][i];for(let k=i;k<r.length;k++)A[j][k]-=z*A[i][k];r[j]-=z*r[i];}}return r;};
 const stiff=(t,s)=>base.elbow*(1-t)/(1+t*Math.expm1(6*s));
 function at(t){const F=pose(t).at(v0),p=F.at(0),E1=unit(p[1]),N=unit(cross(p[1],p[2])),E2=cross(N,E1);
  const A=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?.03:0)),D=Array(5).fill(0),B=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?.03:0)),M=D.slice(); 
  if(t>0&&t<1)for(let i=0;i<=36;i++){const s=-.4+.8*i/36,z=F.at(s),n=unit(cross(z[1],z[2])),u=unit(z[1]),mu=dot(z[2],u)/Math.hypot(...z[1]),v=z[2].map((v,k)=>v-mu*z[1][k]),curv=dot(z[3],n)/Math.hypot(...z[1]),mixed=(dot(z[4],n)-mu*dot(z[3],n))/Math.hypot(...v);
   const coeff=-stiff(t,s),x=Math.tanh(s/.4),q=[1,x,x*x,x**3,x**4];
   for(let j=0;j<5;j++){D[j]+=q[j]*coeff*(curv-coeff);M[j]+=q[j]*curv*mixed;for(let k=0;k<5;k++){A[j][k]+=coeff*coeff*q[j]*q[k];B[j][k]+=curv*curv*q[j]*q[k];}}}
  const n=solve(A,D),a=solve(B,M),nt=Math.max(1,n.reduce((s,v)=>s+Math.abs(v),0)/.7),at=Math.max(1,a.reduce((s,v)=>s+Math.abs(v),0)/.35,a.reduce((s,v,i)=>s+i*Math.abs(v),0)/.48);
  return {t,origin:p[0],E1,E2,N,n:n.map(v=>v/nt),a:a.map(v=>v/at)};
 }
 return clock.map(at);
}
function constructHuFlatFace(base,clock,t,old,field,waistBasis,bernstein,width,gain=1,raw=false){
 const h=clock.findIndex(p=>p.t>=t);if(h<0)throw Error('time outside regular face');const lo=Math.max(0,h-1),c0=clock[lo],c1=clock[h],q=c0.t===c1.t?0:(t-c0.t)/(c1.t-c0.t);
 const mix=(a,b)=>a.map((v,i)=>v*(1-q)+q*b[i]),A=mix(c0.a,c1.a).map(z=>z*gain),C=mix(c0.n,c1.n).map(z=>z*gain);
 const center=base.straight/2,F=old.at(center),origin=F.at(0),dot=(x,y)=>x.reduce((v,z,i)=>v+z*y[i],0),cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],unit=u=>u.map(x=>x/Math.hypot(...u));
 const e1=unit(origin[1]),N=unit(cross(origin[1],origin[2])),e2=cross(N,e1),input=[...origin[0],...e1,...e2,...N],anchors=new Map([[0,input]]),step=1/128,arcCache=new Map();
 function rates(s){const x=Math.tanh(s/.4),basis=[1,x,x*x,x**3,x**4],n=-base.elbow*(1-t)/(1+t*Math.expm1(6*s))*(1+dot(C,basis)),a=dot(A,basis),da=(1-x*x)/.4*(A[1]+2*A[2]*x+3*A[3]*x*x+4*A[4]*x**3);return [n,a,da];}
 function deriv(s,w){const [n,a]=rates(s),m=n*a;return [...w.slice(3,6),...w.slice(9,12).map(x=>n*x),...w.slice(9,12).map(x=>m*x),...w.slice(3,6).map((x,i)=>-n*x-m*w[i+6])];}
 function advance(s,x,dt){if(dt===0)return x;const k1=deriv(s,x),a=deriv(s+dt/2,x.map((v,i)=>v+.5*dt*k1[i])),b=deriv(s+dt/2,x.map((v,i)=>v+.5*dt*a[i])),d=deriv(s+dt,x.map((v,i)=>v+dt*b[i]));return x.map((v,i)=>v+dt/6*(k1[i]+2*a[i]+2*b[i]+d[i]));}
 function anchor(i){if(!anchors.has(i)){const j=i-Math.sign(i),y=anchor(j);anchors.set(i,advance(j*step,y,Math.sign(i)*step));}return anchors.get(i);}
 function ruled(s,z){let u=s;for(let j=0;j<9;j++){const [,a,ap]=rates(u),err=u-z*a-s,den=1-z*ap;if(den<.25)throw Error('singular ruling registration');u-=err/den;if(Math.abs(err)<2.e-15)break;}
  const k=Math.trunc(u/step),w=advance(k*step,anchor(k),u-k*step),[n,a,ap]=rates(u),f=n/(1-z*ap),T=w.slice(3,6),E=w.slice(6,9),B=w.slice(9,12);
  return [w.slice(0,3).map((x,i)=>x+z*(E[i]-a*T[i])),T,E,B.map(x=>f*x),B.map(x=>a*f*x),B.map(x=>a*a*f*x)];}
 function mid(s,v){const basis=waistBasis(base,s,v,field.nd,field.md,field.span,bernstein),p=Array.from({length:6},()=>[0,0,0]);if(!basis)return p;const n=field.mid.length/3;
  for(let a=0;a<3;a++)for(let i=0;i<n;i++){const c=4*t*(1-t)*field.mid[a*n+i];for(let j=0;j<6;j++)p[j][a]+=c*basis.mid[6*i+j];}return p;}
 function baseline(s){if(!arcCache.has(s)){const a=F.at(s),m=mid(s,center);arcCache.set(s,[0,1,3].map(i=>a[i].map((x,j)=>x-m[i][j])));}return arcCache.get(s);}
 return {at(v){const row=old.at(v),side=v<=base.straight+base.bend+center?1:-1,z=side===1?v-center:v-base.period-center,remaining=Math.abs(z)-center;if(remaining>=width)return raw?{at(){return null;}}:row;
  const x=Math.max(0,remaining/width),e=x*(1-x),h=1-x**3*(10-15*x+6*x*x),hv=-Math.sign(z)*30*e*e/width,hvv=-60*e*(1-2*x)/(width*width);
  return {...row,at(s){if(t===0||t===1)return raw?null:row.at(s);const y=raw?null:row.at(s),r=ruled(s,z),m=mid(s,v),[cp,ct,cpp]=baseline(s),ref=[cp.map((p,j)=>p+(j===2?z:0)),ct,[0,0,1],cpp,[0,0,0],[0,0,0]],d=r.map((u,i)=>u.map((x,j)=>x-ref[i][j]-m[i][j]));
   if(raw)return d;
   const out=y.map((a,i)=>a.map((x,j)=>x+h*d[i][j]));for(let j=0;j<3;j++){out[2][j]+=hv*d[0][j];out[4][j]+=hv*d[1][j];out[5][j]+=2*hv*d[2][j]+hvv*d[0][j];}return out;}};}};
}
module.exports={huDevelopableInputs,constructHuFlatFace};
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
 const cfg={width:.32,gain:1};
 const clock=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3],'utf8')).clock:huDevelopableInputs(base,Array.from({length:17},(_,i)=>i/16),create,parent,W.huWaistBasis,J.bernsteinJets);
 if(clock.length!==17||clock.some((x,i)=>x.t!==i/16||x.a.length!==5||x.n.length!==5))throw Error('wrong longitudinal control clock');
 const movie=(a,b,c,d,e,t)=>constructHuFlatFace(base,clock,t,create(t),parent,W.huWaistBasis,J.bernsteinJets,cfg.width,cfg.gain);
 const metric=G.independentlyPriceChangedHuMetric(base,bal,open,build,seed,reg,initial,J.bernsteinJets,movie,17,145,15);
 const g=J.checkHuRampFilm(base,bal,open,build,seed,17,145,15,true,movie),geometry={focal:g.focal,ordinary:g.ordinary,orderedPairs:g.orderedPairs};
 const result={clock,cfg,metric,geometry};if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify({metric,geometry}));
}
