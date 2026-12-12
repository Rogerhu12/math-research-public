'use strict';
const {bernsteinJets,evaluateHuCartesianFilm,buildClosedHuScrewTransition}=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js');
function fitHuMaterialMeridian(base,balanced,openScrew,build,seed,settings){
 const {ns=7,nv=12,nx=11,ny=37,steps=20,trainTimes=[.17,.34,.51,.68,.85,1],checkTimes=[.12,.27,.43,.58,.73,.91,1]}=settings;
 const count=(ns+1)*(nv-5),width=seed.options.cut*base.bend,old=balanced.make(0,22);
 const n=2*count, dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
 const ring=v=>1-base.elbow*old.ring(v).x;
 const slope=(v,side)=>-side*base.elbow*old.ring(v).c;
 const basis=(s,u,side,t)=>{
  const a=bernsteinJets(ns,(side*s+.4)/.8,.8),b=bernsteinJets(nv,u/width,width);
  const weights=Array.from({length:3},()=>new Float64Array(n));
  for(let i=0;i<=ns;i++)for(let j=3;j<=nv-3;j++){
   const id=i*(nv-5)+j-3, val=[a[i][0]*b[j][0],side*a[i][1]*b[j][0],a[i][0]*b[j][1]];
   for(let k=0;k<3;k++){weights[k][id]=t*val[k];weights[k][count+id]=4*t*(1-t)*val[k];}
  }return weights;
 };
 function assemble(times,a,b,shift){
  const rows=[];
  for(const t of times){
   const film=evaluateHuCartesianFilm(base,balanced,openScrew,build,seed,t);
   for(let side of [-1,1]){
    const coords=[0,1,...Array.from({length:b},(_,j)=>(j+shift)/b),.15,.3,.7,.85];
    for(const y of coords){
     const u=width*y,v=side===1?base.straight+u:base.period-u,face=film.at(v);
     for(let i=-1;i<=a;i++){
      const s=i<0?-.4:i===a?.4:.8*(i+shift)/a-.4,jet=face.at(s),A=jet[1],B=jet[2];
      rows.push({s,u,side,t,A:dot(A,A),F:side*dot(A,B),G:dot(B,B),weights:basis(s,u,side,t)});
     }
    }
   }
  }return rows;
 }
 function chart(co){
  let positive=1;
  for(let k=0;k<=ns;k++)for(let j=0;j<nv;j++){
   const cn=(idx,time)=>idx<3||idx>nv-3?0:time===2?co[k*(nv-5)+idx-3]:.5*co[k*(nv-5)+idx-3]+2*co[count+k*(nv-5)+idx-3];
   for(const it of [1,2])positive=Math.min(positive,1+nv/width*(cn(j+1,it)-cn(j,it)));
  }return positive;
 }
 const sum=(a,b)=>{let r=0;for(let j=0;j<a.length;j++)r+=a[j]*b[j];return r;};
 function evaluate(p,co,collect=false){
  const [w,ws,wu]=p.weights,theta=p.u+sum(w,co),qs=sum(ws,co),qu=1+sum(wu,co);
  if(qu<=0||theta< -1e-10||theta>width+1e-10)throw Error('folded material meridian');
  const v=p.side===1?base.straight+theta:base.period-theta,J=ring(v),q=qs/qu;
  const E=(p.A-2*q*p.F+q*q*p.G)/(J*J),F=(p.F-q*p.G)/(J*qu),G=p.G/(qu*qu);
  const a=(E+G)/2-1,h=(E-G)/2,R=Math.hypot(h,F),error=Math.abs(a)+R;
  if(!collect)return error;
  const angle=.5*Math.atan2(F,h),sign=a>=0?1:-1,
    X=sign===1?Math.cos(angle):-Math.sin(angle),Y=sign===1?Math.sin(angle):Math.cos(angle);
  const r=X*E+Y*F,z=X*F+Y*G;
  const d0=-2*sign*X*r*slope(v,p.side)/J,ds=-2*sign*X*z/J,du=2*sign*z*(X*qs/J-Y)/qu;
  const grad=new Float64Array(n);for(let i=0;i<n;i++)grad[i]=d0*w[i]+ds*ws[i]+du*wu[i];
  return {error,grad};
 }
 const train=assemble(trainTimes,nx,ny,.316),valid=assemble(checkTimes,nx+2,ny+6,.693),co=new Float64Array(n);
 function rank(rows,x){const vals=rows.map((p,i)=>[evaluate(p,x),i]).sort((a,b)=>b[0]-a[0]);return vals;}
 const start=[rank(train,co)[0],rank(valid,co)[0]],history=[];let oldTrain=start[0][0],oldValid=start[1][0];const audit=[];
 for(let it=0;it<steps;it++){
  const active=rank(train,co).slice(0,100).map(([error,id])=>evaluate(train[id],co,true));
  if(it===0){
   const direction=Float64Array.from({length:n},(_,i)=>.01*Math.sin((i+3)*1.374));
   for(const [,id] of rank(train,co).slice(0,3)){
    const g=evaluate(train[id],co,true).grad,h=1e-5;
    const fd=(evaluate(train[id],direction.map(x=>x*h))-evaluate(train[id],direction.map(x=>-x*h)))/(2*h);
    audit.push(Math.abs(fd-sum(direction,g))/(1+Math.abs(fd)));
   }
  }
  const diagonal=new Float64Array(n).fill(.008);
  for(const row of active)for(let i=0;i<n;i++)diagonal[i]+=row.grad[i]**2/active.length;
  const step=new Float64Array(n);const level=oldTrain-Math.min(.014,.10*oldTrain);
  for(let pass=0;pass<20;pass++)for(const row of active){
   const v=row.error+sum(row.grad,step)-level;if(v<=0)continue;
   let den=.003;for(let i=0;i<n;i++)den+=row.grad[i]*row.grad[i]/diagonal[i];
   for(let i=0;i<n;i++)step[i]-=.85*v/den*row.grad[i]/diagonal[i];
  }
  let accepted=false;
  for(const gain of [1,.5,.25,.125,.0625,.03125,.015625]){
   const trial=co.map((x,i)=>x+gain*step[i]),positive=chart(trial);if(positive<.16)continue;
   const tr=rank(train,trial)[0][0],va=rank(valid,trial)[0][0];
   if(Math.max(tr,va)<Math.max(oldTrain,oldValid)-1e-7 && tr<=oldTrain+.003 && va<=oldValid+.001){
    co.set(trial);oldTrain=tr;oldValid=va;history.push({gain,tr,va,positive});accepted=true;break;
   }
  }
  if(!accepted)break;
 }
 return {ns,nv,coefficients:Array.from(co),initial:start.map(a=>a[0]),history,derivativeAudit:audit,
    globalPositiveBernsteinLower:chart(co),trainStations:train.length,validationStations:valid.length};
}

function priceHuMeridianRegistration(base,balanced,openScrew,build,seed,result,nt=13,ns=15,nv=145){
 const width=seed.options.cut*base.bend,old=balanced.make(0,22),{ns:sp,nv:tp,coefficients:co}=result,count=(sp+1)*(tp-5);
 let best=[0],initial=[0],guard=Infinity,vertices=0;
 const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),vs=Array.from({length:nv},(_,i)=>base.period*(i+.30972)/nv);
 for(const y of [0,.15,.3,.46,.5,.7,.85,seed.options.cut,1])vs.push(base.straight+base.bend*y,base.period-base.bend*y);
 for(let it=0;it<nt;it++){
  const t=it/(nt-1),film=evaluateHuCartesianFilm(base,balanced,openScrew,build,seed,t);
  for(const v of vs){
   const field=film.at(v),side=v<=base.straight+base.bend+base.straight/2?1:-1;
   const u=side===1?v-base.straight:base.period-v,has=u>0&&u<width;
   const B=has?bernsteinJets(tp,u/width,width):null;
   const row=Array.from({length:sp+1},(_,i)=>{
    const p=[0,0];if(has)for(let j=3;j<=tp-3;j++){const k=i*(tp-5)+j-3,q=t*co[k]+4*t*(1-t)*co[count+k];p[0]+=q*B[j][0];p[1]+=q*B[j][1];}return p;
   });
   for(let i=0;i<ns;i++){
    const s=.8*i/(ns-1)-.4,jet=field.at(s),E=dot(jet[1],jet[1]),F=side*dot(jet[1],jet[2]),G=dot(jet[2],jet[2]);
    let theta=u,qs=0,qu=1;
    if(has){const A=bernsteinJets(sp,(side*s+.4)/.8,.8);for(let j=0;j<=sp;j++){theta+=A[j][0]*row[j][0];qs+=side*A[j][1]*row[j][0];qu+=A[j][0]*row[j][1];}}
    const loc=has?(side===1?base.straight+theta:base.period-theta):v;
    const J=1-base.elbow*old.ring(loc).x,J0=field.J,q=qs/qu,X=(E-2*q*F+q*q*G)/(J*J)-1,Y=(F-q*G)/(J*qu),Z=G/(qu*qu)-1;
    const err=.5*(Math.abs(X+Z)+Math.hypot(X-Z,2*Y)),a=E/(J0*J0)-1,c=G-1,oldErr=.5*(Math.abs(a+c)+Math.hypot(a-c,2*F/J0));
    if(err>best[0])best=[err,t,s,v,loc];if(oldErr>initial[0])initial=[oldErr,t,s,v];
    guard=Math.min(guard,qu);vertices++;
   }
  }
 }
 return {before:initial,after:best,sampledDerivative:guard,vertices};
}

function certifyMeridianJacobian(result){
 const scale=1n<<1075n, bits=new DataView(new ArrayBuffer(8));
 function exact(x){
  if(!Number.isFinite(x))throw Error('nonfinite control');
  bits.setFloat64(0,x,false);const r=bits.getBigUint64(0,false),e=Number((r>>52n)&2047n),m=r&((1n<<52n)-1n);
  const z=(e?m+(1n<<52n):m)<<BigInt(e?e:1);
  return r>>63n?-z:z;
 }
 const {ns,nv,coefficients}=result,count=(ns+1)*(nv-5);
 if(coefficients.length!==2*count)throw Error('wrong control lattice');
 const data=coefficients.map(exact);let least=0n;
 for(let i=0;i<=ns;i++)for(let j=0;j<nv;j++)for(const phase of [1,2]){
  const c=k=>{
   if(k<3||k>nv-3)return 0n;
   const a=i*(nv-5)+k-3;
   return phase===2?data[a]:data[a]/2n+2n*data[count+a];
  };
  const delta=c(j+1)-c(j);if(delta<least)least=delta;
 }
 // With this seed W=.985*.28*pi/.70 > 6/5, also for the stored binary64 construction.
 const den=6n*scale,num=den+5n*BigInt(nv)*least,unit=1000000000000n;
 const floor=(v,d)=>v>=0?v/d:-((-v+d-1n)/d);
 return {positive:num>0n,lowerNumerator:String(floor(num*unit,den)),lowerDenominator:String(unit)};
}
module.exports={fitHuMaterialMeridian,priceHuMeridianRegistration,certifyMeridianJacobian};
if(require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const bal=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const open=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js');
 const seed=require('../computations/20261212-hu-zero-yaw-physical-time-ramp-fields.json');
 const result=fitHuMaterialMeridian(base,bal,open,buildClosedHuScrewTransition,seed,{steps:20,nx:9,ny:27});
 const valid=priceHuMeridianRegistration(base,bal,open,buildClosedHuScrewTransition,seed,result);
 console.log(JSON.stringify({result,valid,entireMaterialChart:certifyMeridianJacobian(result)}));
}
