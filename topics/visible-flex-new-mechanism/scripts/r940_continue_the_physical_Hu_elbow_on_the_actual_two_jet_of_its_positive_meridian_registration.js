'use strict';
const {evaluateHuCartesianFilm}=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js');
function installHuMeridianTwoJet(base,balanced,movie,seed,registration,bernstein){
 const old=balanced.make(0,22),width=seed.options.cut*base.bend;
 const {ns,nv,coefficients}=registration,count=(ns+1)*(nv-5);
 function chain(input,vs,vz,vss,vsz,vzz){
  const [p,s,u,ss,su,uu]=input;
  return [p,s+vs*u,vz*u,ss+2*vs*su+vs*vs*uu+vss*u,
    vz*(su+vs*uu)+vsz*u, vz*vz*uu+vzz*u];
 }
 for(const sheet of movie.sheets)for(const p of sheet.pts){
  if(!p.b)continue;
  const side=p.side,u=side===1?p.v-base.straight:base.period-p.v;
  const bx=bernstein(ns,(side*p.s+.4)/.8,.8),by=bernstein(nv,u/width,width);
  let w=p.v,ws=0,wv=1,wss=0,wsv=0,wvv=0;
  for(let i=0;i<=ns;i++)for(let j=3;j<=nv-3;j++){
   const id=i*(nv-5)+j-3,coef=sheet.alpha[0]*coefficients[id]+sheet.alpha[1]*coefficients[count+id];
   const [a,as,ass]=bx[i],[b,bu,buu]=by[j];
   w+=side*coef*a*b;ws+=coef*as*b;wv+=coef*a*bu;
   wss+=side*coef*ass*b;wsv+=side*coef*as*bu;wvv+=side*coef*a*buu;
  }
  if(wv<=0)throw Error('orientation lost in the meridian chart');
  const vs=-ws/wv,vz=1/wv,vss=-(wss+2*wsv*vs+wvv*vs*vs)/wv,
        vsz=-(wsv+wvv*vs)/(wv*wv),vzz=-wvv/(wv*wv*wv);
  const component=[0,1,2].map(k=>chain(p.orig.map(x=>x[k]),vs,vz,vss,vsz,vzz));
  p.orig=Array.from({length:6},(_,i)=>component.map(x=>x[i]));
  const fresh=new Float64Array(p.b.length);
  for(let k=0;k<fresh.length;k+=6)fresh.set(chain(p.b.subarray(k,k+6),vs,vz,vss,vsz,vzz),k);
  p.b=fresh;p.J=1-base.elbow*old.ring(w).x;
 }
 return movie;
}

function auditHuMeridianWorldColumns(base,balanced,open,build,bernstein,prepare,seed,reg){
 const t=.65,n=(seed.nd+1)*(seed.md-5),width=seed.options.cut*base.bend,
  movie=installHuMeridianTwoJet(base,balanced,prepare(base,balanced,open,build,bernstein,seed,[t],3,7,.37),seed,reg,bernstein),
  shape=evaluateHuCartesianFilm(base,balanced,open,build,seed,t),rows=[],nr=(reg.ns+1)*(reg.nv-5);
 function pos(s,w,side){
  const right=side===1?base.straight+width:base.period,left=right-width;
  let l=left,h=right;
  for(let k=0;k<46;k++){const mid=(l+h)/2,u=side===1?mid-base.straight:base.period-mid;
   const A=bernstein(reg.ns,(side*s+.4)/.8,.8),B=bernstein(reg.nv,u/width,width);
   let wc=mid;for(let i=0;i<=reg.ns;i++)for(let j=3;j<=reg.nv-3;j++){
    const d=i*(reg.nv-5)+j-3,co=t*reg.coefficients[d]+4*t*(1-t)*reg.coefficients[nr+d];
    wc+=side*co*A[i][0]*B[j][0];}if(wc<w)l=mid;else h=mid;
  }return {v:(l+h)/2,x:shape.at((l+h)/2).at(s)[0]};
 }
 for(const side of [-1,1]){
  const p=movie.sheets[0].pts.find(p=>p.side===side&&p.b&&p.s>-.25&&p.s<.25&&Math.abs(p.v-(side===1?base.straight+.5*width:base.period-.5*width))<.17*width);
  const s=p.s,v=p.v;let a=side===1?base.straight:base.period-width,b=a+width;
  for(let k=0;k<42;k++){const m=(a+b)/2;if(pos(s,m,side).v<v)a=m;else b=m;}
  const w=(a+b)/2,h=2.e-5,jet=p.orig.map(x=>x.slice());
  for(let o=0;o<3;o++)for(let i=0;i<n;i++){const id=o*n+i,co=(o===1?1:side)*(t*seed.x[id]+4*t*(1-t)*(seed.mid[id]+side*(seed.sideMid?.[id]??0)));
   for(let j=0;j<6;j++)jet[j][o]+=co*p.b[6*i+j];}
  const direction=[.53,-.68],position=(d)=>pos(s+d*direction[0],w+d*direction[1],side).x;
  const l=position(-h),r=position(h),z=position(0);
  let first=0,second=0;for(let o=0;o<3;o++){
   const p1=direction[0]*jet[1][o]+direction[1]*jet[2][o],p2=direction[0]**2*jet[3][o]+2*direction[0]*direction[1]*jet[4][o]+direction[1]**2*jet[5][o];
   first=Math.max(first,Math.abs((r[o]-l[o])/(2*h)-p1)/(1+Math.abs(p1)));second=Math.max(second,Math.abs((r[o]-2*z[o]+l[o])/(h*h)-p2)/(1+Math.abs(p2)));
  }rows.push([side,first,second]);
 }return rows;
}
module.exports={installHuMeridianTwoJet,auditHuMeridianWorldColumns};
if(require.main===module){
 const fs=require('fs');
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const bal=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const open=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js');
 const kernel=require('./r940_correct_both_principal_curvatures_and_the_complete_metric_in_the_moving_Cartesian_Hu_ramps.js');
 const J=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js');
 const S=require('./r940_correct_two_full_time_dependent_world_fields_against_every_metric_principal_rate_and_both_ordered_Hu_ramp_feet.js');
 const M=require('./r940_fit_a_strictly_positive_full_Hu_meridian_registration_to_the_changed_zero_yaw_world.js');
 const seed=process.argv[2]?JSON.parse(fs.readFileSync(process.argv[2],'utf8')):require('../computations/20261212-hu-zero-yaw-physical-time-ramp-fields.json');
 const reg=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3],'utf8')):require('../computations/20261212-hu-zero-yaw-positive-meridian-registration.json');
 if(!M.certifyMeridianJacobian(reg).positive)throw Error('the proposed material map has no positive coefficient bound');
 const audit=auditHuMeridianWorldColumns(base,bal,open,J.buildClosedHuScrewTransition,J.bernsteinJets,S.prepareHuTimeSlabs,seed,reg);
 if(audit.some(([,first,second])=>first>1e-6||second>2e-4))throw Error('the true inverse-chart Cartesian jets fail their finite-difference test');
 const cfg={trainTimes:[.18,.4,.57,.76,1],checkTimes:[.29,.50,.69,.88,1],nx:7,ny:38,gScale:.72,floor:.974,top:16,audit:true};
 const assemble=(times,nx,ny,phase)=>installHuMeridianTwoJet(base,bal,S.prepareHuTimeSlabs(base,bal,open,J.buildClosedHuScrewTransition,J.bernsteinJets,seed,times,nx,ny,phase),seed,reg,J.bernsteinJets);
 const tr=assemble(cfg.trainTimes,cfg.nx,cfg.ny,.374),check=assemble(cfg.checkTimes,cfg.nx+2,cfg.ny+4,.698);
 const out=S.advanceHuPhysicalMovie(kernel(base,bal,null,{diagonalFloor:.02}),tr,check,seed,16,cfg,seed.mid);
 Object.assign(out,{nd:seed.nd,md:seed.md,options:seed.options,inverseChartAudit:audit,registration:reg});
 if(process.argv[4])fs.writeFileSync(process.argv[4],JSON.stringify(out));
 console.log(JSON.stringify({accepted:out.history.length,check:out.check,fieldDerivative:out.audit}));
}
