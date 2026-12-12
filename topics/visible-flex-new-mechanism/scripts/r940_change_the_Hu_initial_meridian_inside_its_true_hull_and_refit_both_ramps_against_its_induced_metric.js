'use strict';
function modifyHuInitialSection(base,old,widthFraction,amplitude,mixing){
 if(!(widthFraction>0&&widthFraction<1&&amplitude>=0&&amplitude<=.32&&mixing>=0&&mixing<=1))throw Error('invalid shoulder');
 const W=widthFraction*base.bend,k=base.elbow,cache=new Map();
 function curve(v){
  if(cache.has(v))return cache.get(v);
  const at=y=>{const p=old.ring(y);return [p.x,p.z,p.c,p.s,-p.s*p.curvature[0],p.c*p.curvature[0]];};
  const L=base.straight,D=base.period,v0=v<L+base.bend+L/2?v-L:D-v,side=v<L+base.bend+L/2?1:-1,P=at(v);
  if(v0>0&&v0<W&&amplitude>0&&mixing>0){const a=Math.PI*v0/W;
   const h=amplitude*W*Math.sin(a)**2,hs=side*amplitude*Math.PI*Math.sin(2*a),hss=2*amplitude*Math.PI**2*Math.cos(2*a)/W;
   const y=P.map(z=>(1-mixing)*z);
   for(const sign of [-1,1]){const b=at(v+sign*h),d=1+sign*hs,dd=sign*hss;
    for(let j=0;j<2;j++){y[j]+=.5*mixing*b[j];y[2+j]+=.5*mixing*b[2+j]*d;y[4+j]+=.5*mixing*(b[4+j]*d*d+b[2+j]*dd);}}
   P.splice(0,P.length,...y);
  }
  const [x,z,x1,z1,x2,z2]=P,H=Math.hypot(x1,z1),H1=(x1*x2+z1*z2)/H;
  if(H<1.e-8)throw Error('degenerate initial meridian');
  const J=1-k*x,jp=-k*x1/H,jpp=-k*(x2*H-x1*H1)/H**3,curvature=(x1*z2-z1*x2)/H**3;
  const out={x,z,x1,z1,x2,z2,H,H1,J,jp,jpp,curvature};cache.set(v,out);return out;
 }
 return curve;
}
function screenHuInitialGauge(base,balanced,law,nt=81,nv=220){
 const [widthFraction,amplitude,mixing]=law,curve=modifyHuInitialSection(base,balanced.make(0,22),widthFraction,amplitude,mixing),R=.270259;
 const end=.9*base.bend*.3,dv=end/nv,rows=Array.from({length:nv+1},(_,i)=>curve(base.straight+dv*i)),k=base.elbow;
 let worst=[0],origF=0,leastH=1,firstChange=null;
 for(let j=0;j<rows.length;j++){const h=rows[j];leastH=Math.min(leastH,h.H);origF=Math.max(origF,R*Math.abs(h.curvature),R*k*Math.abs(h.z1/h.H)/h.J);if(j>1&&h.jpp<0&&firstChange===null)firstChange=j*dv;}
 for(let j=1;j<nt;j++){const n0=k*j/nt;let travel=0,pre=0;
  for(let i=1;i<rows.length;i++){const {jp,jpp,J,H}=rows[i],d=n0*n0-jp*jp;if(d<=0||jpp<0)break;
   const speed=H*Math.sqrt(jpp/J)/Math.sqrt(d);travel+=dv*(pre+speed)/2;pre=speed;if(travel>.4)break;
   const ratio=R*jpp/Math.sqrt(d);if(ratio>worst[0])worst=[ratio,n0/k,i*dv/base.bend/.3,travel];
  }
 }
 return {law,worst,origF,leastH,firstSignChangeFraction:firstChange===null?null:firstChange/base.bend/.3};
}
function buildHuClosedShoulderAverage(parent,initial,law){
 const [fraction,amplitude,mixture]=law;
 return function changedHuWorld(base,balanced,open,time,options){
  const F=parent(base,balanced,open,time,options),L=base.straight,W=base.bend*fraction;
  return {...F,at(v){
   const center=F.at(v),side=v<=L+base.bend+L/2?1:-1,dist=side===1?v-L:base.period-v,g=initial(v);
   if(!(dist>0&&dist<W))return {...center,J:g.J,H:g.H,H1:g.H1};
   const phase=Math.PI*dist/W,h=amplitude*W*Math.sin(phase)**2,dh=side*amplitude*Math.PI*Math.sin(2*phase),ddh=2*amplitude*Math.PI**2*Math.cos(2*phase)/W;
   const left=F.at(v-h),right=F.at(v+h);
   return {J:g.J,H:g.H,H1:g.H1,at(s){
    const out=center.at(s).map(row=>row.map(x=>(1-mixture)*x));
    for(const [sign,row] of [[-1,left],[1,right]]){
     const b=row.at(s),d=1+sign*dh,dd=sign*ddh,w=.5*mixture;
     for(let i=0;i<3;i++){out[0][i]+=w*b[0][i];out[1][i]+=w*b[1][i];out[2][i]+=w*d*b[2][i];out[3][i]+=w*b[3][i];out[4][i]+=w*d*b[4][i];out[5][i]+=w*(d*d*b[5][i]+dd*b[2][i]);}
    }
    return out;
   }};
  }};
 };
}
function normalizeHuInitialMeridian(base,movie,seed,map,bernstein,initial){
 const W=seed.options.cut*base.bend,n=(map.ns+1)*(map.nv-5);
 function change(row,H,H1){const [p,a,b,c,d,e]=row;return [p,a,b/H,c,d/H,e/(H*H)-b*H1/(H*H*H)];}
 for(const sheet of movie.sheets)for(const p of sheet.pts){
  let w=p.v;
  if(p.b){const side=p.side,y=side===1?p.v-base.straight:base.period-p.v;
   const a=bernstein(map.ns,(side*p.s+.4)/.8,.8),b=bernstein(map.nv,y/W,W);
   for(let i=0;i<=map.ns;i++)for(let j=3;j<=map.nv-3;j++){
    const id=i*(map.nv-5)+j-3,q=sheet.alpha[0]*map.coefficients[id]+sheet.alpha[1]*map.coefficients[n+id];w+=side*q*a[i][0]*b[j][0];}
  }
  const g=initial(w);p.J=g.J;
  const a=[0,1,2].map(k=>change(p.orig.map(row=>row[k]),g.H,g.H1));p.orig=p.orig.map((_,j)=>a.map(z=>z[j]));
  if(p.b)for(let k=0;k<p.b.length;k+=6)p.b.set(change(p.b.subarray(k,k+6),g.H,g.H1),k);
 }
 return movie;
}
function independentlyPriceChangedHuMetric(base,balanced,open,build,seed,registration,initial,bernstein,evaluate,nt=13,nv=145,ns=15){
 const W=seed.options.cut*base.bend,co=registration.coefficients,sp=registration.ns,tp=registration.nv,count=(sp+1)*(tp-5);
 const dot=(a,b)=>a.reduce((sum,z,i)=>sum+z*b[i],0),vs=Array.from({length:nv},(_,i)=>base.period*(i+.30972)/nv);
 for(const u of [0,.15,.3,.46,.5,.7,.85,seed.options.cut,1])vs.push(base.straight+base.bend*u,base.period-base.bend*u);
 let err=[0],plain=[0],initialError=0;
 for(let ti=0;ti<nt;ti++){const t=ti/(nt-1),F=evaluate(base,balanced,open,build,seed,t);
  for(const v of vs){const pos=F.at(v),side=v<=base.straight+base.bend+base.straight/2?1:-1,u=side===1?v-base.straight:base.period-v;
   const has=u>0&&u<W,B=has?bernstein(tp,u/W,W):null;
   for(let j=0;j<ns;j++){
    const s=-.4+.8*j/(ns-1),z=pos.at(s);let w=v,ws=0,wv=1;
    if(has){const A=bernstein(sp,(side*s+.4)/.8,.8);for(let i=0;i<=sp;i++)for(let k=3;k<=tp-3;k++){
     const id=i*(tp-5)+k-3,q=t*co[id]+4*t*(1-t)*co[count+id];
     w+=side*q*A[i][0]*B[k][0];ws+=q*A[i][1]*B[k][0];wv+=q*A[i][0]*B[k][1];}}
    const E=dot(z[1],z[1]),Fuv=dot(z[1],z[2]),G=dot(z[2],z[2]);
    const price=(y,p,q)=>{const g=initial(y),r=p/q,e=(E-2*r*Fuv+r*r*G)/(g.J*g.J)-1,f=(Fuv-r*G)/(g.J*g.H*q),h=G/(g.H*g.H*q*q)-1;
     return .5*(Math.abs(e+h)+Math.hypot(e-h,2*f));};
    const a=price(v,0,1),b=price(w,ws,wv);if(a>plain[0])plain=[a,t,s,v];if(b>err[0])err=[b,t,s,v,w];if(t===0)initialError=Math.max(initialError,b);
   }
  }
 }
 return {registered:err,originalMaterial:plain,initialError,nt,nv:vs.length,ns};
}
module.exports={modifyHuInitialSection,screenHuInitialGauge,buildHuClosedShoulderAverage,normalizeHuInitialMeridian,independentlyPriceChangedHuMetric};
if(require.main===module){
 const fs=require('fs'),base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const bal=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const open=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js');
 const K=require('./r940_correct_both_principal_curvatures_and_the_complete_metric_in_the_moving_Cartesian_Hu_ramps.js');
 const J=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js'),S=require('./r940_correct_two_full_time_dependent_world_fields_against_every_metric_principal_rate_and_both_ordered_Hu_ramp_feet.js');
 const C=require('./r940_continue_the_physical_Hu_elbow_on_the_actual_two_jet_of_its_positive_meridian_registration.js'),M=require('./r940_fit_a_strictly_positive_full_Hu_meridian_registration_to_the_changed_zero_yaw_world.js'),B=require('./r940_open_the_actual_Hu_near_cylinder_with_a_nonconstant_longitudinal_curvature_and_refit_the_full_ramps.js');
 const seed=require('../computations/20261212-hu-moving-near-curvature-front-and-independent-ramp-updates.json'),reg=seed.registration;
 const law=process.argv[3].split(',').map(Number),rounds=Number(process.argv[4]||16);
 const initial=modifyHuInitialSection(base,bal.make(0,22),...law),parent=B.makeHuLongitudinalNearBuild(seed.near),build=buildHuClosedShoulderAverage(parent,initial,law);
 const cfg={trainTimes:[.15,.33,.5,.66,.84,1],checkTimes:[.24,.4,.57,.73,.92,1],nx:7,ny:40,gScale:.72,floor:.974,top:16,audit:true};
 if(!M.certifyMeridianJacobian(reg).positive)throw Error('nonpositive global meridian map');
 const mesh=(times,nx,ny,phase)=>{const raw=S.prepareHuTimeSlabs(base,bal,open,build,J.bernsteinJets,seed,times,nx,ny,phase);return normalizeHuInitialMeridian(base,C.installHuMeridianTwoJet(base,bal,raw,seed,reg,J.bernsteinJets),seed,reg,J.bernsteinJets,initial);};
 const tr=mesh(cfg.trainTimes,cfg.nx,cfg.ny,.374),check=mesh(cfg.checkTimes,cfg.nx+2,cfg.ny+4,.698);
 const out=S.advanceHuPhysicalMovie(K(base,bal,null,{diagonalFloor:.02}),tr,check,seed,rounds,cfg,seed.mid);
 Object.assign(out,{nd:seed.nd,md:seed.md,options:seed.options,near:seed.near,registration:reg,initialShoulder:law});
 out.metric=independentlyPriceChangedHuMetric(base,bal,open,build,out,reg,initial,J.bernsteinJets,J.evaluateHuCartesianFilm);
 const g=J.checkHuRampFilm(base,bal,open,build,out,13,145,15);out.geometry={focal:g.focal,ordinary:g.ordinary,orderedPairs:g.orderedPairs};
 if(out.metric.initialError>1e-8)throw Error('the physical initial field does not match its stated induced metric');
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(out));
 console.log(JSON.stringify({accepted:out.history.length,metric:out.metric,geometry:out.geometry}));
}
