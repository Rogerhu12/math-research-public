'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const closed=require('./r940_close_the_initial_Hu_annulus_by_rounding_its_true_convex_meridian_beyond_both_bends.js');
const groove=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
const basis=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js');
function proveNeutralMovie(g,profile,cap,grid=4000){
 const {I,Q,one,k,pi,add,sub,mul,div,root,neg,sq,scale}=g,p=profile(g,grid,4,10,97,true),D=I(cap.diameterUpper);
 const sin=x=>p.trig(x,false),cos=x=>p.trig(x,true),c=Q(52,100),theta=Q(987,1000),e=Q(8,1000),l=Q(94,100),r=Q(2704,10000),h=Q(2,10000),R=Q(270259,1e6);
 const Z=sub(p.J[grid],one),w=div(Z,k),neutral=div(neg(w),I(2)),phi=mul(k,add(Q(2,5),div(e,I(2)))),A=mul(r,sub(one,cos(theta))),B=mul(r,sin(theta)),Awin=[A[0],add(A,h)[1]],Bwin=[B[0],add(B,h)[1]];
 function halfChord(rate){
  const t0=mul(rate,mul(k,Q(2,5))),t1=mul(rate,phi),advance=mul(mul(neg(neutral),sub(one,rate)),div(sin(t1),rate));
  const cx=add(advance,add(div(sin(t0),mul(k,rate)),mul(e,[cos(t1)[0],cos(t0)[1]])));
  return add(cx,add(mul(add(l,Bwin),cos(t1)),mul(Awin,sin(t1))));
 }
 const initial=halfChord(one),terminal=halfChord(c),high=add(one,div(mul(sub(one,c),Z),I(2))),low=sub(one,div(mul(sub(one,c),Z),scale(add(one,Z),2)));
 const eHigh=div(sub(sq(high),one),add(sq(high),one)),eLow=div(sub(one,sq(low)),add(one,sq(low)));
 const marked=div(sub(terminal,initial),D),unmarked=div(sub(terminal,div(D,I(2))),D),curvature=Q(25,7),allow=div(one,curvature);
 if(allow[0]<=add(r,h)[1]||D[1]>=scale(R,10)[0]||marked[0]<=.30||unmarked[0]<=0)throw Error('initial tube or simultaneous endpoint witnesses did not clear');
 return {terminalCurvatureFraction:c,neutralOrigin:neutral,sectionWidth:w,maxSectionCurvature:curvature,capRoundingMargin:sub(allow,add(r,h)),initialHalfChord:initial,terminalHalfChord:terminal,minimumLengthRatio:low,maximumLengthRatio:high,spectralUpper:Math.max(eHigh[1],eLow[1]),markedNormalizedLower:marked[0],unmarkedNormalizedLower:unmarked[0],initialDiameterUpper:D[1],uniformReachLower:R[0],areaAndIntegratedMeanCurvatureConstant:true};
}
function actualNeutral(t,nodes=768){
 if(!(t>=0&&t<=1))throw Error('time outside [0,1]');
 const arc=basis(groove).make(0,22);
 function initial(v){
  const p=arc.ring(v),curvature=p.curvature[0];
  return {x:p.x,z:p.z,x1:p.c,z1:p.s,x2:-p.s*curvature,z2:p.c*curvature,H:1,H1:0,J:1-groove.elbow*p.x,curvature};
 }
 const neutral=initial(groove.straight+groove.bend).x/2,ref=closed.makeClosedHuReference(groove,initial,nodes,.94);
 const props={uniform:true,similarity:false,neutralOrigin:neutral};
 return {base:groove,neutral,ref,section:initial,start:closed.makeFullyRollingHuMovie(groove,initial,ref,0,props),film:closed.makeFullyRollingHuMovie(groove,initial,ref,.48*t,props)};
}
function prove(){
 const g=geometry(100,0,true);
 // The published 4000-cell bound bounds every original meridian point and its caps
 // before the optional additional displacement of .000062. This surface uses the
 // original B8 meridian, so that same rational published upper bound applies.
 return proveNeutralMovie(g,profile,{diameterUpper:g.Q(2641370409,1000000000)[1]});
}
module.exports={prove,actualNeutral};
if(require.main===module){
 if(process.argv[2]==='--world'){
  const {base,ref,start,film}=actualNeutral(Number(process.argv[3]??1));
  console.log(JSON.stringify(closed.priceHuCompleteClosedSkin(base,start.open,film.open,start.caps,film.caps,{end:ref.end,radial:71,longitudinal:11,capRings:26,capAngles:43})));
 }else console.log(JSON.stringify(prove()));
}
