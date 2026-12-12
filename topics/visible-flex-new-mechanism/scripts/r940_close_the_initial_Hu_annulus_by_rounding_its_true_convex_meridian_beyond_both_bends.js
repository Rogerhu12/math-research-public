'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const parent=require('./r940_certify_two_exact_Hu_collars_on_the_clipped_initial_surface_and_roll_the_far_one_as_a_spatial_developable.js');
function certifyHuClosedInitialCaps(g,profile,old){
 const {I,Q,one,pi,k,sub,add,mul,div,sq,root,scale}=g,r=Q(270259,1e6),radius=Q(2704,10000),ramp=Q(2,10000),tail=Q(8,1000),half=Q(2,5),m=profile(g,4000,4,10,97,true);
 const upperK=Math.max(old.mixed.actualMixedUpper,old.mixed.remainingOriginalCurvatureUpper,old.near.worstNearTransitionCurvature,old.far.farTransitionCurvature);
 const reachOldMeridian=div(one,I(upperK)),roundingLoss=add(radius,ramp);
 const innerHorizontalRadius=div(one,k),maxTurn=mul(k,add(half,tail));
 const endStart=mul(k,half),xx=sq(endStart),cosUpper=add(sub(one,div(xx,I(2))),div(sq(xx),I(24)));
 const horizontalDistance=div(sub(m.J[m.J.length-1],one),k);
 const xHalf=add(add(innerHorizontalRadius,tail),add(horizontalDistance,mul(roundingLoss,cosUpper)));
 const yWidth=add(add(innerHorizontalRadius,tail),add(horizontalDistance,roundingLoss));
 const zWidth=add(m.B,Q(64,1000)),diameter=root(add(add(sq(scale(xHalf,2)),sq(yWidth)),sq(zWidth)));
 if(!(upperK>0&&roundingLoss[1]<reachOldMeridian[0]&&r[1]<radius[0]&&maxTurn[1]<div(pi,I(2))[0]&&cosUpper[1]<.29&&diameter[1]<scale(r,10)[0]))throw Error('closed initial cap geometry failed');
 return {workingRadiusLower:r[0],centerlineHalfTurnUpper:maxTurn[1],meridianCurvatureUpper:upperK,meridianRadiusLower:reachOldMeridian[0],maximumInwardRoundingDistance:roundingLoss[1],normalTubeMinimumJacobianFactor:sub(one,mul(k,r))[0],horizontalHalfWidth:xHalf[1],horizontalOtherWidth:yWidth[1],verticalWidth:zWidth[1],ownDiameterUpper:diameter[1],diameterRelativeReachLower:div(r,diameter)[0]};
}
function proveClosedInitial(){return certifyHuClosedInitialCaps(geometry(100,0,true),profile,parent.certify());}
module.exports={certifyHuClosedInitialCaps,proveClosedInitial};
if(require.main===module)console.log(JSON.stringify(proveClosedInitial()));