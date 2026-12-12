'use strict';
// Price the full three-entry metric and both ordered feet before a nodal field is accepted.
function fitHuTrueFrame(base, t, evaluate, patchWorld, gauge, sites, params={}) {
 const ell=.270259,K=18,bankSize=14,where=[],partials=[]; const zero=Array(K).fill(0),t0=evaluate(t),t1=patchWorld(t);
 const add=(s,v)=>{if(v>=0&&v<base.period&&Math.abs(s)<=.4000001)where.push([s,v]);};
 const vs=Array.from({length:145},(_,j)=>base.period*(j+.30972)/145);
 for(const q of [0,.15,.3,.46,.5,.7,.85,.985,1])vs.push(base.straight+base.bend*q,base.period-base.bend*q);
 for(const v of vs)for(let j=0;j<15;j++)add(.4*(2*j/14-1),v);
 for(const [s,v] of sites)for(const [a,b] of [[0,0],[-.034,0],[.034,0],[0,-.009],[0,.009],[.022,.016],[-.022,-.016]])add(Math.max(-.4,Math.min(.4,s+a)),v+b);
 const centers=params.centers,rad=[.21,.081],N=(u,v)=>{const a=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],r=Math.hypot(...a);return a.map(x=>x/r);};
 const normals=centers.map(([s,v])=>{const x=t0.at(v).at(s);return N(x[1],x[2]);}),buf=new Map();
 for(const [s,v] of where){
  if(!buf.has(v))buf.set(v,[t0.at(v),t1.at(v)]);
  const [f0,f1]=buf.get(v),z=f0.at(s),y=f1.at(s),cols=[],id=[],sh=v<=base.straight+base.bend+base.straight/2?0:3;
  for(let d=0;d<3;d++){const p=new Float64Array(18);for(let i=0;i<6;i++)p[3*i+d]=y[i][d]-z[i][d];if(p.some(x=>x!==0)){id.push(sh+d);cols.push(p);}}
  for(let j=0;j<centers.length;j++){const [s0,v0]=centers[j],u0=v0<=base.straight+base.bend+base.straight/2?v0-base.straight:base.period-v0,rv=Math.min(rad[1],.82*u0,.82*(.985*base.bend-u0));if(rv<=0)continue;const x=(s-s0)/rad[0],y=(v-v0)/rv,h=1-x*x-y*y;if(h<=0)continue;
   const B=params.jets([0,1,2].map(i=>({s:s0,v:v0,rs:rad[0],rv,i:2-i,j:i})),s,v);
   for(let k=0;k<3;k++){const p=new Float64Array(18);for(let i=0;i<6;i++)for(let j1=0;j1<3;j1++)p[i*3+j1]=B[k*6+i]*normals[j][j1];cols.push(p);id.push(6+3*j+k);}}
  partials.push({z:Float64Array.from(z.flat()),cols,id,g:gauge(s,v,t)});
 }
 const out=fitHuSampledWorldCoefficients(t,where,partials,K,params);return {...out,normals};
}
function fitHuSampledWorldCoefficients(t,where,partials,K,params={}){
 const ell=.270259,bankSize=14,zero=Array(K).fill(0);
 const n=where.length;function evaluateAt(i,coeff){const {z,cols,id,g}=partials[i],a=z.slice();for(let k=0;k<id.length;k++){const h=coeff[id[k]];if(!h)continue;const v=cols[k];for(let j=0;j<18;j++)a[j]+=h*v[j];}
  const x=a[4]*a[8]-a[5]*a[7],y=a[5]*a[6]-a[3]*a[8],z1=a[3]*a[7]-a[4]*a[6],D=x*x+y*y+z1*z1,r=1/Math.sqrt(D),nx=x*r,ny=y*r,nz=z1*r;
  const E=a[3]*a[3]+a[4]*a[4]+a[5]*a[5],F=a[3]*a[6]+a[4]*a[7]+a[5]*a[8],G=a[6]*a[6]+a[7]*a[7]+a[8]*a[8];
  const e=(E+2*g.vs*F+g.vs*g.vs*G)/(g.J*g.J)-1,b=(F+g.vs*G)*g.vz/g.J,h=G*g.vz*g.vz-1,dis=Math.hypot(e-h,2*b);
  const l=nx*a[9]+ny*a[10]+nz*a[11],m=nx*a[12]+ny*a[13]+nz*a[14],nn=nx*a[15]+ny*a[16]+nz*a[17],tr=(G*l+E*nn-2*F*m)/D,di=Math.sqrt(Math.max(0,tr*tr-4*(l*nn-m*m)/D));
  return [a[0],a[1],a[2],nx,ny,nz,.5*(e+h-dis),.5*(e+h+dis),.5*ell*(tr-di),.5*ell*(tr+di)];}
 const d=new Float64Array(10*n),floor=[0,1,1],mult=[.60,1,1];
 function price(c){
  const banks=[[],[],[]],max=[0,0,0];function hit(k,i,j,val){
    const a=banks[k],w=Math.abs(val);if(w>max[k])max[k]=w;
    if(a.length===bankSize&&w<=a[bankSize-1][2])return;
    let h=a.length;while(h&&a[h-1][2]<w)h--;a.splice(h,0,[i,j,w,Math.sign(val)||1]);if(a.length>bankSize)a.pop();}
  for(let i=0;i<n;i++){const p=evaluateAt(i,c);d.set(p,10*i);hit(0,i,0,p[6]);hit(0,i,1,p[7]);hit(1,i,0,p[8]);hit(1,i,1,p[9]);}
  for(let i=0;i<n;i++){const a=i*10,x=d[a],y=d[a+1],z=d[a+2],nx=d[a+3],ny=d[a+4],nz=d[a+5];
   for(let j=0;j<i;j++){const b=10*j,dx=d[b]-x,dy=d[b+1]-y,dz=d[b+2]-z,D=dx*dx+dy*dy+dz*dz;if(D<1.e-21)continue;
    const scale=2*ell/D,o=scale*(nx*dx+ny*dy+nz*dz),p=-scale*(d[b+3]*dx+d[b+4]*dy+d[b+5]*dz);
    if(banks[2].length<bankSize||Math.abs(o)>banks[2][bankSize-1][2])hit(2,i,j,o);
    if(banks[2].length<bankSize||Math.abs(p)>banks[2][bankSize-1][2])hit(2,j,i,p);}}
  const z=max.map((p,i)=>mult[i]*p-floor[i]);const value=Math.max(...z)+.12*z.reduce((s,x)=>s+Math.max(x,0),0);
  return {max,value,banks};
 }
 function signedRow(k,i,j,c){const a=evaluateAt(i,c);if(k<2)return a[6+2*k+j];const b=evaluateAt(j,c);const u=b[0]-a[0],v=b[1]-a[1],w=b[2]-a[2],D=u*u+v*v+w*w;return D<1.e-21?0:2*ell*(a[3]*u+a[4]*v+a[5]*w)/D;}
 function solve(A,r){for(let i=0;i<K;i++){let p=i;for(let j=i+1;j<K;j++)if(Math.abs(A[j][i])>Math.abs(A[p][i]))p=j;[A[p],A[i]]=[A[i],A[p]];[r[p],r[i]]=[r[i],r[p]];const x=A[i][i];if(Math.abs(x)<1.e-13)throw Error('singular frame normal matrix');for(let j=i;j<K;j++)A[i][j]/=x;r[i]/=x;for(let j=0;j<K;j++)if(j!==i){const v=A[j][i];for(let k=i;k<K;k++)A[j][k]-=v*A[i][k];r[j]-=v*r[i];}}return r;}
 let c=zero.slice(),v=price(c),init=v.max.slice(),log=[];const steps=params.steps??5;
 if(t>0)for(let z=0;z<steps;z++){const rhs=zero.slice(),A=Array.from({length:K},(_,i)=>Array.from({length:K},(_,j)=>i===j?(params.ridge??(i<6?.0006:.035)):0));
  for(let k=0;k<3;k++)for(const [i,j,w,sign] of v.banks[k]){const grad=[],ee=1.e-5;
    for(let p=0;p<K;p++){const a=c.slice(),b=c.slice();a[p]+=ee;b[p]-=ee;grad[p]=mult[k]*sign*(signedRow(k,i,j,a)-signedRow(k,i,j,b))/(2*ee);}
    const target=k===0?.974*mult[k]*v.max[k]:.94*(v.max[k]-1)+1,loss=Math.max(0,mult[k]*w-target);
    for(let h=0;h<K;h++){rhs[h]-=loss*grad[h];for(let j2=0;j2<K;j2++)A[h][j2]+=grad[h]*grad[j2];}}
  const dir=solve(A,rhs),scale=Math.min(1,...dir.map((n,k)=>(params.cap??(k<6?.8:.24))/(1.e-20+Math.abs(n))));let next=null;
  for(const step of [1,.5,.25,.125,.0625]){const p=c.map((v,i)=>v+scale*step*dir[i]),o=price(p);
   if(o.value<v.value-1.e-7 && o.max.every((x,i)=>x<=init[i]+1.e-7)){next={p,o};break;}}
  if(!next)break;c=next.p;v=next.o;log.push(v.max.slice());
 }
 return {t,c,init,last:v.max,log,sites:n};
}
function evaluateHuPhysicalKnotCorrections(base,t,parent,full,clock,design,centers,jetFactory){
 const hi=clock.findIndex(e=>e.t>=t),lo=Math.max(0,hi-1);if(hi<0)throw Error('time outside the saved motion');
 const A=clock[lo],B=clock[hi],u=B.t===A.t?0:(t-A.t)/(B.t-A.t),blend=(x,y)=>(1-u)*x+u*y;
 const amp=A.c.slice(0,6).map((x,i)=>blend(x,B.c[i]));
 const coeff=[],shapes=[];
 for(let j=0;j<centers.length;j++){const [s0,v0]=centers[j],d=v0<=base.straight+base.bend+base.straight/2?v0-base.straight:base.period-v0,rv=Math.min(.081,.82*d,.82*(.985*base.bend-d));if(rv<=0)throw Error('correction support outside the real ramp');
  for(let i=0;i<3;i++){shapes.push({s:s0,v:v0,rs:.21,rv,i:2-i,j:i});
   coeff.push([0,1,2].map(a=>blend(A.c[6+3*j+i]*A.normals[j][a],B.c[6+3*j+i]*B.normals[j][a])));}}
 return {at(v){const f=parent.at(v),q=full.at(v),side=v<=base.straight+base.bend+base.straight/2?0:3;return {...f,at(s){const z=f.at(s),y=q.at(s),b=jetFactory(shapes,s,v);
  for(let i=0;i<6;i++)for(let a=0;a<3;a++){z[i][a]+=amp[side+a]*(y[i][a]-z[i][a]);if(b)for(let j=0;j<coeff.length;j++)z[i][a]+=b[6*j+i]*coeff[j][a];}return z;}};}};
}
module.exports={fitHuTrueFrame,evaluateHuPhysicalKnotCorrections,fitHuSampledWorldCoefficients};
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

 const P=require('./r940_fit_the_actual_Hu_contact_locations_with_compact_quadratic_spatial_fields_in_both_ramps.js'),partial=require('../computations/20261212-hu-actual-two-shoulder-quadratic-jet-controls.json');
 const patches=P.huMeasuredPatches(base,pose.changed,{metric:parent.metric,geometry:parent.geometry});
 const sites=[[-0.34285714285714286,0.7889161565849985],[-0.4,0.8435632074030364],[-0.4,0.861778891009049],[-0.2857142857142857,0.807131840191011],[0.05714285714285712,2.5922688335802513],[0.05714285714285712,2.574053149974239]],centers=[[0.05714285714285712,2.5922688335802513],[-0.4,0.8435632074030364],[-0.2857142857142857,0.807131840191011],[0.2857142857142857,1.9000728565517702]];
 const previous=t=>P.evaluateHuMeasuredPatches(create(t),patches,partial,t),gauge=(s,v,t)=>W.huRegisteredGaugeAt(base,seed.registration,seed.options,s,v,t,initial,J.bernsteinJets);
 const table=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3],'utf8')).table:Array.from({length:17},(_,k)=>fitHuTrueFrame(base,k/16,create,previous,gauge,sites,{centers,jets:P.huPatchJets,steps:5}));
 if(table.length!==17||table.some((x,i)=>x.t!==i/16||x.c.length!==18)||table[0].c.some(x=>x!==0))throw Error('different physical time mesh or initial field');
 const film=(a,b,c,d,e,t)=>evaluateHuPhysicalKnotCorrections(base,t,create(t),previous(t),table,partial,centers,P.huPatchJets);
 function price(world){const metric=G.independentlyPriceChangedHuMetric(base,bal,open,build,seed,reg,initial,J.bernsteinJets,world,33,173,19);const g=J.checkHuRampFilm(base,bal,open,build,seed,33,173,19,true,world);return {metric,geometry:{focal:g.focal,ordinary:g.ordinary,orderedPairs:g.orderedPairs}};}
 const result={sites,centers,table,parent:price(physical),changed:price(film)};
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify({parent:result.parent,changed:result.changed}));
}
