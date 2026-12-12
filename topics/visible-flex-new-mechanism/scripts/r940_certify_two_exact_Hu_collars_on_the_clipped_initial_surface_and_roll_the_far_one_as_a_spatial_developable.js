'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const {certifyHuAngularBackAndNear}=require('./r940_change_the_full_planar_centerline_of_the_thin_Hu_back_and_certify_every_ordered_foot_to_the_near_cap.js');
const parent=require('./r940_fit_both_transition_profiles_around_the_complete_exact_ruled_Hu_face.js');
const {huPoseMatrix}=require('./r940_move_the_far_Hu_shell_by_true_six_parameter_relative_poses_and_reprice_the_complete_shoulder.js');
const {buildHuSeparatedCoreFilm}=require('./r940_place_both_narrower_Hu_cores_and_build_the_complete_physical_shoulder_between_them.js');
const {priceHuSectionAt,applyHuTransitionWorld}=require('./r940_attach_the_protected_Hu_terminal_shoulders_to_the_true_exterior_with_full_world_jet_controls.js');

function makeHuDoublePlateauInitial(base,old){

 const k=base.elbow,r0=1/k,l1=.000001,l2=.0001,dn=(l1+l2)/2,nearLo=r0+l1,nearHi=r0+l2;
 const farLo=r0-old(base.straight+.94*base.bend).x,farHi=r0-old(base.straight+.97*base.bend).x,farWidth=farHi-farLo;
 if(!(nearHi<farLo&&farWidth>0))throw Error('the two flat shelves overlap');
 const bin=(n,m)=>{let a=1;for(let i=1;i<=m;i++)a=a*(n+1-i)/i;return a;};
 function born(w){let slope=0,primitive=0;for(let h=8;h<=15;h++)slope+=bin(15,h)*w**h*(1-w)**(15-h);
  for(let h=9;h<=16;h++)primitive+=(h-8)*bin(16,h)*w**h*(1-w)**(16-h)/16;
  return [primitive,slope,51480*(w*(1-w))**7];}
 const cache=new Map();
 return function(v){if(cache.has(v))return cache.get(v);
  const p=old(v),r=r0-p.x;let rad,der,dd;
  if(r<=nearLo){rad=r0;der=0;dd=0;}
  else if(r<nearHi){const width=l2-l1,w=(r-nearLo)/width;const [primitive,slope,second]=born(w);rad=r0+width*primitive;der=slope;dd=second/width;}
  else if(r<=farLo){rad=r-dn;der=1;dd=0;}
  else if(r<farHi){const w=(r-farLo)/farWidth;rad=farLo-dn+farWidth*(w-w**3+.5*w**4);der=(1-w)**2*(1+2*w);dd=6*w*(w-1)/farWidth;}
  else{rad=.5*(farLo+farHi)-dn;der=0;dd=0;}
  const x=1/k-rad,x1=der*p.x1,x2=der*p.x2-dd*p.x1*p.x1,z1=p.z1,z2=p.z2,H=Math.hypot(x1,z1),H1=(x1*x2+z1*z2)/H,J=k*rad;
  if(!(H>0))throw Error('the clipped meridian ceased to be regular');
  const q={...p,x,x1,x2,H,H1,J,jp:-k*x1/H,jpp:-k*(x2*H-x1*H1)/H**3,curvature:(x1*z2-z1*x2)/H**3};cache.set(v,q);return q;
 };
}

function makeHuObliqueDevelopedBack(base,initial,t,parameters){
 const k=base.elbow,B=base.bend,st=base.straight,P=base.period,mid=st+B+st/2,flat=initial(mid),j=flat.J;
 const coeff=parameters.angles,dy=t*parameters.shift+(parameters.transient??0)*Math.sin(Math.PI*t),cache=new Map(),extent=.4;
 function angle(s){const x=s/extent;
  const A=(1-t)*k+t*coeff[0],B=t*coeff[1],C=t*coeff[2];
  return [s*(A+x*x*(B+C*x*x)),A+x*x*(3*B+5*C*x*x),x*(6*B+20*C*x*x)/extent];}
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function curve(s){
  if(cache.has(s))return cache.get(s);
  let x=0,y=flat.x+dy;for(let g=0;g<8;g++){const h=s/16,m=s*(g+.5)/8;for(let n=0;n<4;n++)for(let sign of [-1,1]){const a=angle(m+sign*h*nodes[n])[0];x+=h*j*weights[n]*Math.cos(a);y+=h*j*weights[n]*Math.sin(a);}}
  const [a,b,bb]=angle(s),q={x,y,T:[Math.cos(a),Math.sin(a),0],N:[-Math.sin(a),Math.cos(a),0],b,bb};cache.set(s,q);return q;
 }

 const heightFactor=Math.max(1-2*t,0),alpha=Math.max(2*t-1,0)*(parameters.obliqueAngle??0),co=Math.cos(alpha),si=Math.sin(alpha);
 return {at(v){
  const p=initial(v),H=heightFactor*(p.x-flat.x),Hv=heightFactor*p.x1,Hvv=heightFactor*p.x2;
  return {at(s){
   const q=co*s+(p.z-flat.z)*si/j,z=flat.z+(p.z-flat.z)*co-j*s*si,cc=curve(q),{x,y,T,N,b,bb}=cc,A=j-H*b,qs=co,qv=p.z1*si/j,qvv=p.z2*si/j;
   const combine=(a,d,z)=>[a*T[0]+d*N[0],a*T[1]+d*N[1],z];
   return [[x+H*N[0],y+H*N[1],z],combine(A*qs,0,-j*si),combine(A*qv,Hv,p.z1*co),
    combine(-H*bb*qs*qs,A*b*qs*qs,0),combine(-b*Hv*qs-H*bb*qs*qv,A*b*qs*qv,0),
    combine(A*qvv-2*b*Hv*qv-H*bb*qv*qv,A*b*qv*qv+Hvv,p.z2*co)];
  }};
 },curve};
}


function makeHuTorsionBack(base,initial,t,parameters){
 if(t<=.5)return makeHuObliqueDevelopedBack(base,initial,t,{...parameters,obliqueAngle:0});
 const mid=base.straight+base.bend+base.straight/2,flat=initial(mid),j=flat.J;
 const e=(2*t-1)*parameters.sphericalLift,angle=(2*t-1)*(parameters.obliqueAngle??0),ca=Math.cos(angle),sa=Math.sin(angle),cache=new Map();
 const centerY=flat.x+t*parameters.shift+(parameters.transient??0)*Math.sin(Math.PI*t);
 const [a,b,c]=parameters.angles,first=(1-t)*base.elbow+t*a,third=t*b,fifth=t*c,W=.4*j;
 function frame(x){
  const r=x/W,r2=r*r,theta=x/j*(first+r2*(third+fifth*r2)),q=(first+r2*(3*third+5*fifth*r2))/j;
  const sn=Math.sin(theta),cs=Math.cos(theta),psi=e*theta*theta,p=2*e*theta,pp=2*e,C=Math.cos(psi),S=Math.sin(psi);
  const D=C*C+p*p,spd=Math.sqrt(D),num=C*pp+S*C*C+2*p*p*S;
  const dD=2*p*(pp-S*C),dnum=p*(C*(C*C-2*S*S)+3*pp*S+2*p*p*C);
  const eta=num/(D*spd),etax=q*(dnum*D-1.5*num*dD)/(D*D*spd),T=[C*cs,C*sn,S],U=[-S*cs,-S*sn,C],E=[-sn,cs,0];
  const N=E.map((z,i)=>(C*z+p*U[i])/spd),B=U.map((z,i)=>(C*z-p*E[i])/spd);
  return {T,N,B,eta,etax,curvature:q*spd};
 }
 const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],ww=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function point(x){
  if(cache.has(x))return cache.get(x);
  const C=[0,centerY,flat.z];for(let g=0;g<5;g++)for(let i=0;i<4;i++)for(const sign of [-1,1]){
   const T=frame(x*((g+.5)/5+sign*nodes[i]/10)).T;
   for(let d=0;d<3;d++)C[d]+=x*ww[i]*T[d]/10;
  }cache.set(x,C);return C;
 }
 return {at(v){const old=initial(v),zz=old.z-flat.z;
  return {at(s){
   const x=j*s*ca+zz*sa,y=-j*s*sa+zz*ca;let foot=x;for(let m=0;m<6;m++){const f=frame(foot);foot-=(foot+y*f.eta-x)/(1+y*f.etax);}
   const {T,N,B,eta,etax,curvature}=frame(foot),C=point(foot),K=curvature/(1+y*etax);
   const xs=j*ca,ys=-j*sa,xv=old.z1*sa,yv=old.z1*ca,us=xs-eta*ys,uv=xv-eta*yv;
   const a=(p,q,r)=>T.map((z,i)=>p*z+q*B[i]+r*N[i]);
   return [C.map((z,i)=>z+y*(B[i]+eta*T[i])),a(xs,ys,0),a(xv,yv,0),a(0,0,K*us*us),a(0,0,K*us*uv),a(old.z2*sa,old.z2*ca,K*uv*uv)];
  }};
 }};
}


function certifyHuNearInitialClipping(g,N=1800){
 const {I,Q,one,zero,k,add,sub,mul,div,sq,root,data}=g,W=Q(18,100),dv=div(W,I(N)),r1=Q(1,1000000),r2=Q(1,10000),M=div(Q(51480,16384),sub(r2,r1));
 let delta=zero,worst=0,nearUpper=0,active=0;
 for(let i=0;i<N;i++){const l=mul(I(i),dv),u=mul(I(i+1),dv),jet=data([Math.max(0,l[0]),u[1]],u[1]<.007),slope=div(jet.Jv,k),next=add(delta,mul(dv,slope)),p=div(jet.jp,k),q=root(sub(one,sq(p)));
  if(l[0]<=Q(72,1000)[1])nearUpper=Math.max(nearUpper,next[1]);
  if(delta[0]<=r2[1]&&next[1]>=r1[0]){const cv=div(jet.jpp,mul(k,q)),out=div(add(cv,mul(M,sq(p))),mul(q,sq(q)));worst=Math.max(worst,out[1]);active++;}
  delta=next;if(delta[0]>r2[1]&&l[0]>.072)break;
 }
 if(!(delta[0]>r2[1]&&nearUpper<r1[0]&&worst<3.6))throw Error('the near radial clipping range or curvature was not certified '+[delta,nearUpper,worst]);
 return {worstNearTransitionCurvature:worst,unclippedDistanceAtNearEnd:nearUpper,activeCells:active,verifiedExit:delta[0],maximumExtraRadiusLoss:div(add(r1,r2),I(2))[1]};
}

function proveHuFarClipAndRadiusShift(g,profile){
 const {I,Q,k,one,add,sub,mul,div,scale,sq,root}=g,p=profile(g,4000,4,10,97,true),{W,B,lowAngle,trig}=p;
 const angle=lowAngle(Q(1,5)),angle19=lowAngle(Q(19,100)),gap=mul(mul(W,Q(1,100)),trig(angle19,false));
 const nearLoss=Q(101,2000000),radiusShift=add(nearLoss,mul(mul(Q(6,100),B),angle));
 const q=root(sub(one,sq(angle))),cv=div(mul(I(16384),sq(sq(sq(Q(1,5))))),Q(7,25));
 const clipK=div(add(cv,div(mul(Q(3,2),sq(angle)),gap)),mul(q,sq(q)));
 if(gap[0]<=0||clipK[1]>=3.6||radiusShift[1]>=.000062)throw Error('outer clipping estimates fail');
 return {farClipWidthLower:gap[0],farTransitionCurvature:clipK[1],nearLoss:nearLoss[1],farPlateauShiftUpper:radiusShift[1]};
}


function certifyHuFullInitialMeridian(g,N=12000){
 const {I,Q,one,zero,k,R,W,add,sub,mul,div,scale,sq,root,data}=g,stop=mul(Q(4,3),W),dv=div(stop,I(N));let top=0,lowest=1,first=0,minNormalized=1,failed=null;
 for(let i=0;i<N;i++){const l=mul(I(i),dv),u=mul(I(i+1),dv),vd=[Math.max(0,l[0]),u[1]],small=u[1]<.007,w=data(vd,small),p=div(w.jp,k),q=root(sub(one,sq(p))),cov=div(w.jpp,mul(k,q)),nor=w.signedCurvatureUnit??w.jpp;
  minNormalized=Math.min(minNormalized,nor[0]);if(nor[0]<0){if(failed===null)failed={i,small,jpp:w.jpp,nor};}top=Math.max(top,cov[1]);lowest=Math.min(lowest,q[0]);
 }
 if(failed||top>=div(one,R)[0])throw Error('the initial mixed meridian did not pass its signed rolling bound');
 return {actualMixedUpper:top,verticalSpeedLower:lowest,normalizedSignLower:minNormalized,failed,remainingOriginalCurvatureUpper:Q(25,7)[1],requiredReciprocal:div(one,R)[0]};
}

function certifyHuObliqueBack(g,profile,previous){
 const {I,Q,one,k,div,add,sub,mul,sq,root,scale}=g,N=4000,mer=profile(g,N,4,10,97,true),j=mer.J[N];
 const zMax=add(Q(32,1000),mul(Q(3,100),mer.B)),sExt=root(add(sq(Q(2,5)),sq(div(zMax,j))));
 const extra=mul(j,sub(sExt,Q(2,5))),old=previous.by,first=old.length-1;
 if(first%2)throw Error('time partition does not contain flattening instant');
 const baseEarly=Math.min(...old.slice(0,first/2)),baseLate=Math.min(...old.slice(first/2)),back=I(previous.maximumBackDisplacement);
 const lateDistance=sub(sub(I(baseLate),extra),back),sep=Math.min(lateDistance[0],baseEarly);
 const x=div(sExt,Q(2,5)),x2=sq(x),x4=sq(x2),slope=add(Q(1520,1000),add(mul(Q(3*2207,1000),x2),mul(Q(5*45,1000),x4)));
 const turn=mul(sExt,add(Q(1520,1000),add(mul(Q(2207,1000),x2),mul(Q(45,1000),x4))));
 const kmax=I(Math.max(k[1],slope[1])),radius=div(j,kmax),ang=I(Math.max(mul(k,sExt)[1],turn[1]));
 const angle=mer.lowAngle(Q(1,10)),zSpeed=root(sub(one,sq(angle))),cv=div(mul(I(16384),sq(sq(sq(Q(1,10))))),Q(7,25));
 const bentCurv=div(cv,mul(zSpeed,sq(zSpeed))),axialLoss=sq(angle);
 const rel=div(mul(add(k,kmax),back),I(mer.Jedge[0])),error=add(scale(rel,2),sq(rel)),R=Q(270259,1000000);
 if(!(ang[1]<div(g.pi,I(2))[0]&&sep>scale(R,2)[1]&&radius[0]>add(R,back)[1]&&bentCurv[1]<.001&&error[1]<1e-6&&axialLoss[1]<1e-6))throw Error('oblique roll window fails');
 return {wholeTimeSeparationLower:sep,firstHalfLower:baseEarly,secondHalfLower:lateDistance[0],freeRotationInterval:'arbitrary real terminal angle',maximumExpandedLongitude:sExt[1],extraHorizontalExtent:extra[1],maximumTurnAngle:ang[1],minimumPlanarRadius:radius[0],maximumFlattenedMeridianCurvature:bentCurv[1],transverseMetricLoss:axialLoss[1],relativeMetricError:Math.max(error[1],axialLoss[1])};
}


function certifyHuSpatialRulings(g,profile,prior,E=2){
 const {I,Q,k,one,zero,add,sub,mul,sq,div,root,scale}=g,N=4000,mer=profile(g,N,4,10,97,true),j=mer.J[N],e=Q(E,1000),half=Q(2,5),sExt=Q(401,1000),zMax=add(Q(32,1000),mul(Q(3,100),mer.B));
 const x=div(sExt,half),x2=sq(x),x4=sq(x2),a=Q(1520,1000),b=Q(2207,1000),d=Q(45,1000);
 const endTheta=mul(sExt,add(a,add(mul(b,x2),mul(d,x4)))),theta=I(Math.max(mul(k,sExt)[1],endTheta[1]));
 const kp=div(I(Math.max(k[1],add(a,add(mul(scale(b,3),x2),mul(scale(d,5),x4)))[1])),j),kpp=div(add(mul(scale(b,6),x),mul(scale(d,20),mul(x,x2))),mul(half,sq(j)));
 const psi=mul(e,sq(theta)),aa=mul(scale(e,2),theta),bb=scale(e,2),co=sub(one,div(sq(psi),I(2))),Dl=sq(co),Dhi=add(one,sq(aa)),speed=root(Dhi);
 const dd=add(bb,add(psi,mul(scale(sq(aa),2),psi))),eta=div(dd,mul(Dl,co)),dD=mul(scale(aa,2),add(bb,psi));
 const ddp=mul(aa,add(add(one,scale(sq(psi),2)),add(mul(scale(bb,3),psi),scale(sq(aa),2))));
 const etaX=mul(kp,div(add(mul(ddp,Dhi),mul(Q(3,2),mul(dd,dD))),mul(sq(Dl),co)));
 const dx=mul(zMax,eta),window=mul(sub(sExt,half),j),gap=sub(one,mul(zMax,etaX));
 if(dx[1]>=window[0]||gap[0]<=0)throw Error('the unique material ruling foot is not enclosed');
 const rot=mul(kp,dx),dt=add(psi,rot),db=add(psi,div(aa,co)),dn=add(rot,div(aa,co));
 const D1=root(add(sq(dt),sq(db))),slip=div(add(sq(psi),sq(aa)),add(one,co)),A=div(mul(kp,speed),gap);
 const Adiff=div(add(mul(kp,slip),add(mul(kpp,dx),mul(kp,mul(zMax,etaX)))),gap);
 const D2=add(Adiff,mul(A,add(dn,add(scale(eta,2),sq(eta)))));
 // For same-sign longitudes the tangent angles span at most theta, so the bisector is a chord co-Lipschitz direction.
 // For opposite signs, theta(s) <= thetaMax*s/sExt and concavity of sine gives an x gain at least 1-thetaMax^2/6.
 const c=I(Math.min(sub(one,div(sq(theta),I(8)))[0],sub(one,div(sq(theta),I(6)))[0])),r=Q(270259,1000000);
 const ratio=mul(r,div(add(kp,div(add(mul(dn,kp),D2),sq(c))),sq(sub(one,div(D1,c)))));
 const horizontalDelta=add(dx,add(mul(mul(sExt,j),div(sq(psi),I(2))),mul(zMax,add(db,eta))));
 const last=sub(sub(I(Math.min(...prior.by.slice((prior.by.length-1)/2))),horizontalDelta),I(prior.maximumBackDisplacement));
 const first=I(Math.min(...prior.by.slice(0,(prior.by.length-1)/2)));
 if(last[0]<=scale(r,2)[1]||first[0]<=scale(r,2)[1]||ratio[1]>=1||theta[1]>=div(g.pi,I(2))[0])throw Error('the spatial ruling tube or cross distance did not pass');
 return {lift:E/1000,parameterRange:sExt[1],angle:theta[1],curvatureBound:kp[1],rulingSlope:eta[1],rulingSlopeDerivative:etaX[1],inverseLower:gap[0],footShift:dx[1],
  normalDifference:dn[1],derivativeDifference:D1[1],secondDerivativeDifference:D2[1],planarBaseChordFactor:c[0],
  spatialRollingRatio:ratio[1],extraHorizontalShift:horizontalDelta[1],lateSeparation:last[0],wholeTimeSeparation:Math.min(first[0],last[0])};
}


function certifyOriginalTerminalTravel(g,profile,far,spatial){
 const {I,Q,one,k,pi,sub,add,mul,div,sq}=g,p=profile(g,4000,4,10,97,true),r=Q(270259,1000000);
 const oldRadius=div(sub(p.J[p.J.length-1],one),k);
 const projection=sub(add(oldRadius,Q(304,1000)),I(far.farPlateauShiftUpper+spatial.extraHorizontalShift+1.e-14));
 // Far normal differs from the planar normal by <.007854, hence by <.009 radians.
 const angleSum=sub(pi,Q(9,1000)),loss=mul(r,sub(angleSum,I(2))),length=sub(mul(Q(97,100),p.B),Q(72,1000));
 const ratio=sq(div(add(I(projection[0]),loss),length)),reach=div(sub(length,I(projection[0])),sub(angleSum,I(2)));
 if(projection[0]<=mul(pi,r)[1]||sub(ratio,one)[0]<=.049||div(sub(ratio,one),add(ratio,one))[0]<=.024)throw Error('terminal end-normal obstruction was lost');
 return {horizontalProjectionLower:projection[0],availableMaterialLengthUpper:length[1],curvatureTurningCostLower:loss[0],fixedInitialErrorLower:sub(ratio,one)[0],freeCommonErrorLower:div(sub(ratio,one),add(ratio,one))[0],exactReachUpper:reach[1]};
}
function certify(repositioned=false){
 const g=geometry(100,0,true),mixed=certifyHuFullInitialMeridian(g),near=certifyHuNearInitialClipping(g),far=proveHuFarClipAndRadiusShift(g,profile);
 function clippedProfile(g,N,...args){
  const full=profile(g,N,...args),J=full.J.slice(),loss=[g.Q(101,2000000)[0],far.farPlateauShiftUpper];
  J[N]=g.sub(J[N],g.mul(g.k,loss));return {...full,J,Jedge:J[N]};
 }
 const comparison=repositioned
  ?certifyHuAngularBackAndNear(g,clippedProfile,[1520,550,0,-160],200,160,{exactFlatNear:true,transientMagnitude:g.Q(13,100)})
  :certifyHuAngularBackAndNear(g,clippedProfile,[1520,2207,45,-304],150,120);
 const oblique=certifyHuObliqueBack(g,clippedProfile,comparison),rulings=certifyHuSpatialRulings(g,clippedProfile,comparison);
 return {mixed,near,far,comparison,oblique,rulings,exactJointMetricOnBothPatches:true,...(repositioned?{}:{terminalTravel:certifyOriginalTerminalTravel(g,profile,far,rulings)})};
}
const parameters={angles:[1.520,2.207,.045],shift:-.304,transient:-.26,sphericalLift:.002,obliqueAngle:0};
const correctedPlacement={angles:[1.520,.550,0],shift:-.160,transient:-.130,sphericalLift:.002,obliqueAngle:0};
function actual(t,pa=parameters){
 const {base,bal,initial,seed,J}=parent.loadHuTransitionWorld(),clipped=makeHuDoublePlateauInitial(base,initial);
 const u=Math.min(1,t/.8),empty=[0,0,0,0,0,0],old=[{t:0,pose:empty},{t:1,pose:empty}],fresh=[{clock:0,pose:empty},{clock:1,pose:empty}];
 const film=buildHuSeparatedCoreFilm(base,bal,(b,k,p)=>makeHuTorsionBack(b,clipped,u,pa),clipped,{...seed,options:{...seed.options,pitch:0,yaw:0,shift:0,shiftSine:0}},old,fresh,huPoseMatrix,t,{cut:.97,nearWidth:.072,nearCompression:.085,farCompression:.025,ruledNearAtTerminal:true});
 const gauge=(s,v)=>{const p=clipped(v);return {J:p.J,vs:0,vz:1/p.H,w:v,ws:0,wv:1,wss:0,wsv:0,wvv:0};};
 return {base,seed,clipped,J,film,gauge};
}
module.exports={certify,actual,parameters,correctedPlacement,makeHuDoublePlateauInitial,makeHuObliqueDevelopedBack,makeHuTorsionBack};
if(require.main===module){
 if(process.argv[2]==='--world'){
  const t=Number(process.argv[3]??1),data=process.argv[4]?JSON.parse(require('fs').readFileSync(process.argv[4],'utf8')):null,a=actual(t,data?.parameters??parameters);let f=a.film;
  if(process.argv[4]){
   for(const l of data.physicalLayers||[]){
    const rows=l.weights,j=rows.findIndex(v=>v[0]>=t),lo=rows[Math.max(0,j-1)],hi=rows[j],w=j===0?hi[1]:lo[1]+(t-lo[0])*(hi[1]-lo[1])/(hi[0]-lo[0]);
    if(w)f=applyHuTransitionWorld(a.base,f,a.gauge,a.J.bernsteinJets,l.options,l.controls.map(v=>w*v));
   }
  }
  console.log(JSON.stringify(priceHuSectionAt(a.base,a.seed,f,a.gauge,t,167,19)));
 }else console.log(JSON.stringify(certify(process.argv[2]==='--repositioned')));
}
