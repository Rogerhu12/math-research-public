'use strict';
const {huMovingSectionChart,makeHuExplicitTerminalChart,priceHuSectionAt,fitHuTransitionWorld,applyHuTransitionWorld}=require('./r940_attach_the_protected_Hu_terminal_shoulders_to_the_true_exterior_with_full_world_jet_controls.js');
const world=require('./r940_fit_both_transition_profiles_around_the_complete_exact_ruled_Hu_face.js');
const {huPoseMatrix}=require('./r940_move_the_far_Hu_shell_by_true_six_parameter_relative_poses_and_reprice_the_complete_shoulder.js');
const {fitHuTwoCoreWorld,buildHuSeparatedCoreFilm}=require('./r940_place_both_narrower_Hu_cores_and_build_the_complete_physical_shoulder_between_them.js');
// One open far shell can have its own screw even though a single screw on the full closed section cannot unfold the protected face.
function makeHuThinFreeScrew(base,balanced,pitch,omega,cutFraction=.92){
  const old=balanced.make(0,22),k=base.elbow,a=.28,B=base.bend,st=base.straight;
  const center=1-k*old.ring(st+B/2).x,dk=k*a,p2=pitch*pitch;
  const left=st+cutFraction*B,right=base.period-cutFraction*B,mid=st+B+st/2;
  if(!(omega>0))throw Error('the screw frequency must be positive');
  const origin=old.ring(mid),D0=Math.sqrt((1-k*origin.x)**2-p2),or=D0/omega+origin.x,c0=0;
  function jets(v){const t=old.ring(v),J=1-k*t.x,J1=-k*t.c,J2=k*t.s*t.curvature[0],D=Math.sqrt(J*J-p2);
   const r=D/omega,r1=J*J1/(omega*D),r2=J*J2/(omega*D)-p2*J1*J1/(omega*D**3);
   const h=1-p2/(J*J)-J1*J1/(omega*omega);if(!(h>0))throw Error('imaginary free screw meridian');
   const z1=-Math.sqrt(h),z2=(p2*J1/(J**3)-J1*J2/(omega*omega))/z1,v1=-pitch*z1/(omega*r*r),v2=-pitch/omega*(z2/(r*r)-2*z1*r1/(r*r*r));
   return {r,r1,r2,z1,z2,v1,v2,J};
  }
  const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
  function integral(l,u){
    const mid=(l+u)/2,half=(u-l)/2;let Z=0,V=0;
    for(let i=0;i<4;i++)for(const s of [-1,1]){const j=jets(mid+s*half*nodes[i]);Z+=weights[i]*j.z1;V+=weights[i]*j.v1;}return [Z*half,V*half];
  }
  // Integrate both continuous primitives with all initial spline joins as nodes.
  const breaks=[left,st+.15*B,st+.3*B,st+.7*B,st+.85*B,st+B,mid,2*st+B,2*st+1.15*B,2*st+1.3*B,2*st+1.7*B,2*st+1.85*B,right].filter(v=>v>=left&&v<=right).sort((a,b)=>a-b);
  const xs=[breaks[0]];
  for(let i=1;i<breaks.length;i++){
    const n=Math.ceil((breaks[i]-breaks[i-1])/(.045*B));
    for(let j=1;j<=n;j++)xs.push(breaks[i-1]+j*(breaks[i]-breaks[i-1])/n);
  }
  let values=[[0,0]];for(let i=1;i<xs.length;i++){const d=integral(xs[i-1],xs[i]);values.push(d.map((z,j)=>z+values.at(-1)[j]));}
  const im=xs.findIndex(v=>Math.abs(v-mid)<1e-11),shift=values[im];
  function at(v){
    if(v<left-1e-12||v>right+1e-12)throw Error('outside the exact open meridian');
    let l=0,u=xs.length-1;while(u-l>1){const m=(u+l)>>1;if(xs[m]<=v)l=m;else u=m;}
    const add=integral(xs[l],v),Z=values[l][0]+add[0]-shift[0],V=values[l][1]+add[1]-shift[1];
    const {r,r1,r2,z1,z2,v1,v2,J}=jets(v);
    return {J,at(s){
      const q=omega*s+V,si=Math.sin(q),co=Math.cos(q),A=r2-r*v1*v1,C=2*r1*v1+r*v2;
      return [[r*si,or-r*co,Z+pitch*s],[omega*r*co,omega*r*si,pitch],[r1*si+r*v1*co,-r1*co+r*v1*si,z1],
        [-omega*omega*r*si,omega*omega*r*co,0],[omega*(r1*co-r*v1*si),omega*(r1*si+r*v1*co),0],
        [A*si+C*co,-A*co+C*si,z2]];
    }};
  }
  return {at,jets,omega,c0,left,right,mid,initial:old};
}

function huFreePitchWorld(base,balanced,initial,seed,phase,matrix,film){
 const t=Math.min(1,phase/.8),pitch=.4*t,omega=base.elbow+(2.4-base.elbow)*t,shift=-.22*t-.11*Math.sin(Math.PI*t);
 const empty=Array(6).fill(0),move=[0,0,0,0,shift,0],old=[{t:0,pose:empty},{t:1,pose:empty}],now=[{clock:0,pose:empty},{clock:phase||1,pose:move},{clock:1,pose:move}];
 const donor={...seed,options:{...seed.options,pitch:.4,yaw:0,shift:0,shiftSine:0}};
 return film(base,balanced,(b,k,p)=>makeHuThinFreeScrew(b,k,p,omega,.92),initial,donor,old,now,matrix,phase,{cut:.97,nearCompression:.085,farCompression:.025});
}
function makeHuVerifiedRegions(base,balanced,open,initial,seed,relativePoses,poseMatrix,options={}){
 const R=.270259,nearWidth=.0589,fraction=options.cut??.46;
 const count=options.times??17,ns=options.longitudes??17,na=options.nearRadial??17,nb=options.farRadial??109;
 const ss=Array.from({length:ns},(_,i)=>-.4+.8*i/(ns-1));
 const records=[];
 const normal=(a,b)=>{const q=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],n=Math.hypot(...q);return q.map(x=>x/n);};
 for(const clock of (options.clocks??Array.from({length:count},(_,i)=>i/(count-1)))){
  const unused=0,t=Math.min(1,clock/.8),amp=Math.max(0,(clock-.8)/.2),sweep=huMovingSectionChart(base,initial,t);
  const near=t===1?makeHuExplicitTerminalChart(base,initial,{amplitude:amp,width:.06,steps:40}):sweep.chart;
  const shell=open(base,balanced,t*seed.options.pitch,Math.min(.46,fraction)),left=base.straight+fraction*base.bend,right=base.period-fraction*base.bend,hi=relativePoses.findIndex(q=>q.t>=t),A=relativePoses[Math.max(0,hi-1)],B=relativePoses[hi],u=B.t===A.t?0:(t-A.t)/(B.t-A.t);
  const pose=A.pose.map((x,i)=>x+u*(B.pose[i]-x)),M=poseMatrix(pose.slice(0,3));
  const yaw=t*seed.options.yaw,ca=Math.cos(yaw),sa=Math.sin(yaw),shift=t*seed.options.shift+(seed.options.shiftSine??0)*Math.sin(Math.PI*t);
  function transform(v,pos){const q=[ca*v[0]+sa*v[2],v[1]+(pos?shift:0),-sa*v[0]+ca*v[2]];return M.map((row,i)=>row[0]*q[0]+row[1]*q[1]+row[2]*q[2]+(pos?pose[3+i]:0));}
  const nearFeet=[],farFeet=[];
  for(const s of ss){
   for(const sign of [-1,1])for(let i=0;i<na;i++){
    const d=nearWidth*i/(na-1),q=near(s,d),rotate=(v,p)=>[v[0],-v[2],sign*(v[1]+(p?base.straight/2:0))];
    const x=rotate(q[0],true),n=normal(rotate(q[1],false),rotate(q[2],false));nearFeet.push([...x,...n,s,sign===1?base.straight+d:base.period-d,...rotate(q[2],false)]);
   }
   const c=sweep.curve(s);for(let i=1;i<na-1;i++){const v=base.straight*i/(na-1);nearFeet.push([c.x,c.y,v-base.straight/2,c.sn,-c.c,0,s,v,0,0,1]);}
  }
  for(let i=0;i<nb;i++){
   const v=left+(right-left)*i/(nb-1),S=shell.at(v);
   for(const s of ss){const jet=S.at(s),x=transform(jet[0],true),n=normal(transform(jet[1],false),transform(jet[2],false));farFeet.push([...x,...n,s,v,...transform(jet[2],false)]);}
  }
  records.push({clock,t,amplitude:amp,nearFeet,farFeet,shellEnds:[left,right],ns,na,nb});
 }
 return records;
}
function jointHuRadialPose(base,initial,record,rotation,r=.270259){
 const {nearFeet:N,farFeet:F,na,nb,ns}=record, l=base.straight,per=base.period,un=.0589,e=record.shellEnds[0]-l;
 const h=(e-un)/200,q=Array.from({length:200},(_,i)=>initial(l+un+(i+.5)*h)),rad=q.reduce((a,x)=>a+h*x.H,0);
 const lengths=Array.from({length:ns},(_,i)=>{const d=.8*i/(ns-1);return q.reduce((a,x)=>a+h*Math.hypot(x.H,x.J*d/(e-un)),0);});
 const near=[[],[]],far=[[],[]];for(let i=0;i<ns;i++){near[0].push(N[i*(3*na-2)+2*na-1]);near[1].push(N[i*(3*na-2)+na-1]);far[0].push(i);far[1].push((nb-1)*ns+i);}
 const clip=x=>Math.max(-1,Math.min(1,x));
 function cost(a,b,L){let A=Math.min(a,L/r),B=Math.min(b,L/r);if(a+b<=L/r)return r*((a-Math.sin(a))+(b-Math.sin(b)));
  let t=Math.max(0,Math.min(L,(L+r*(a-b))/2)),a1=Math.max(0,a-t/r),b1=Math.max(0,b-(L-t)/r);
  return r*((a-a1)-(Math.sin(a)-Math.sin(a1))+(b-b1)-(Math.sin(b)-Math.sin(b1)));}
 return function price(v,details=false){
 const M=rotation(v),fw=F.map(p=>{const a=p[0],b=p[1],c=p[2],n=p[3],m=p[4],l=p[5],d=p[8],e=p[9],f=p[10];
  return M.map((x,i)=>x[0]*a+x[1]*b+x[2]*c+v[3+i]).concat(M.map(x=>x[0]*n+x[1]*m+x[2]*l),M.map(x=>x[0]*d+x[1]*e+x[2]*f));});
 let hit=0,mesh=0,radial=0,route=0,free=0;
 const full=Array.from({length:89},(_,j)=>{const z=1-2*(j+.5)/89,w=Math.sqrt(1-z*z),b=j*Math.PI*(3-Math.sqrt(5));return [w*Math.cos(b),w*Math.sin(b),z];});for(const b of fw)for(const a of N){const x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],D2=x*x+y*y+z*z,v=2*r/D2;hit=Math.max(hit,v*Math.abs(x*a[3]+y*a[4]+z*a[5]),v*Math.abs(x*b[3]+y*b[4]+z*b[5]));}
 for(let k=0;k<2;k++)for(let j=0;j<ns;j++){const b=fw[far[k][j]],sgn=k?-1:1;
 for(let i=0;i<ns;i++){const a=near[k][i],x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],D=Math.hypot(x,y,z),L=lengths[Math.abs(i-j)],A=Math.asin(Math.min(1,Math.abs(x*a[3]+y*a[4]+z*a[5])/D)),B=Math.asin(Math.min(1,Math.abs(x*b[3]+y*b[4]+z*b[5])/D));
 route=Math.max(route,(D+cost(A,B,L))/L);if(i===j){const alpha=Math.acos(clip((x*a[8]+y*a[9]+z*a[10])/(D*Math.hypot(a[8],a[9],a[10])))),beta=Math.acos(clip(sgn*(x*b[6]+y*b[7]+z*b[8])/(D*Math.hypot(b[6],b[7],b[8]))));radial=Math.max(radial,(D+cost(alpha,beta,rad))/rad);
const an=Math.hypot(a[8],a[9],a[10]),bn=Math.hypot(b[6],b[7],b[8]);for(const dir of full){const [ux,uy,uz]=dir;
 const P=Math.acos(clip((ux*a[8]+uy*a[9]+uz*a[10])/an)),Q=Math.acos(clip(sgn*(ux*b[6]+uy*b[7]+uz*b[8])/bn));
 free=Math.max(free,(ux*x+uy*y+uz*z+cost(P,Q,rad))/rad);}}}}
 return details?[hit,route,radial,free]:Math.max(hit,route,radial,free);}
}
function actual(phase){
 const {base,bal,initial,seed,J}=world.loadHuTransitionWorld();
 const clock=Math.min(phase/.8,1),frequency=base.elbow+(2.4-base.elbow)*clock,shift=-.22*clock-.11*Math.sin(Math.PI*clock);
 const field=huFreePitchWorld(base,bal,initial,seed,phase,huPoseMatrix,buildHuSeparatedCoreFilm);
 const gauge=(s,v)=>{const p=initial(v);return {J:p.J,vs:0,vz:1/p.H,w:v,ws:0,wv:1,wss:0,wsv:0,wvv:0};};
 function radialAndFeet(ns=15,na=7,nb=35){
  const zero=[0,0,0,0,0,0],empty=[{t:0,pose:zero},{t:1,pose:zero}];
  const neutral={...seed,options:{...seed.options,pitch:.4,yaw:0,shift:0,shiftSine:0}};
  const snapshot=makeHuVerifiedRegions(base,bal,(b,k,p)=>makeHuThinFreeScrew(b,k,p,frequency),initial,neutral,empty,huPoseMatrix,
    {clocks:[phase],cut:.97,longitudes:ns,nearRadial:na,farRadial:nb})[0];
  return jointHuRadialPose(base,initial,snapshot,huPoseMatrix)([0,0,0,0,shift,0],true);
 }
 return {field,gauge,base,seed,J,radialAndFeet};
}
module.exports={actual,makeHuThinFreeScrew,huFreePitchWorld,jointHuRadialPose};
if(require.main===module){
 const t=Number(process.argv[2]??1),a=actual(t),data=require('../computations/20261212-two-registered-Hu-arcs-on-a-free-frequency-screw-and-one-physical-annulus.json');
 if(process.argv.includes('--feet'))console.log(JSON.stringify(a.radialAndFeet()));
 else{
  let f=a.field;
  const weight=rows=>{const j=rows.findIndex(r=>r[0]>=t),l=rows[Math.max(j-1,0)],h=rows[j],u=l===h?0:(t-l[0])/(h[0]-l[0]);return l[1]+u*(h[1]-l[1]);};
  for(const [i,l] of (data.terminalLayers||[]).entries()){const w=weight(i===0?data.firstLayerTimeWeights:[[0,0],[.45,0],[1,1]]);if(w)f=applyHuTransitionWorld(a.base,f,a.gauge,a.J.bernsteinJets,l.options,l.result.c.map(x=>w*x));}
  if(data.middleLayer){const l=data.middleLayer,w=weight(data.middleLayerTimeWeights);if(w)f=applyHuTransitionWorld(a.base,f,a.gauge,a.J.bernsteinJets,l.options,l.result.c.map(x=>w*x));}
  if(data.lateLayer){const l=data.lateLayer,w=weight(data.lateLayerTimeWeights);if(w)f=applyHuTransitionWorld(a.base,f,a.gauge,a.J.bernsteinJets,l.options,l.result.c.map(x=>w*x));}
  console.log(JSON.stringify(priceHuSectionAt(a.base,a.seed,f,a.gauge,t,171,19)));
 }
}
