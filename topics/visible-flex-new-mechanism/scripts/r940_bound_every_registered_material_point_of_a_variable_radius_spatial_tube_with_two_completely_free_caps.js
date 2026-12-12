'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const actual=require('./r940_transport_two_torsion_profiles_inside_constant_curvature_parts_of_the_closed_spatial_Hu_tube.js');

function unrestrictedCircularTubeEstimate(g){
 const {I,Q,one,add,sub,mul,div,sq,root,scale}=g,eps=Q(1,1e6),r=Q(276,1000),rho=Q(553,1000),R=Q(25,100),D=Q(25,10),Llo=I(4),L=Q(44,10),torsion=Q(235,100),a=root(div(sub(one,eps),add(one,eps))),b=div(one,a),u=div(r,rho),Jmax=add(one,u),m=mul(a,sub(one,u)),M=mul(b,Jmax),dr=mul(r,sub(b,a));
 const z=div(dr,mul(Llo,m)),mvtCos=root(sub(one,sq(z))),rp2=scale(mul(sq(M),add(sub(one,mvtCos),div(mul(M,dr),mul(m,R)))),2),v0=root(sub(sq(m),rp2));
 const V=add(mul(sub(b,one),Jmax),div(rp2,add(m,v0))),delta=sub(div(b,a),one),ph=mul(g.pi,delta),A=div(sub(M,v0),I(2)),d=add(V,mul(A,ph));
 const angularRateConst=div(mul(sub(sq(b),sq(a)),Jmax),scale(mul(r,sq(a)),2)),kdiff=add(div(d,mul(r,a)),div(sub(b,one),rho)),frame=add(mul(L,add(kdiff,angularRateConst)),mul(delta,torsion)),center=mul(L,add(d,frame)),tube=add(center,mul(r,add(sub(b,one),add(frame,ph))));
 const capPath=Q(432,1000),height=Q(2706,10000),pole=sub(root(sub(sq(add(mul(b,capPath),tube)),sq(r))),I(0));
 const capCenter=add(height,pole),leg=Q(367,1000),rimSide=add(tube,mul(add(one,b),leg)),poleSide=add(capCenter,mul(add(one,b),sub(capPath,leg)));
 if(v0[0]<=0||rimSide[1]>=.75||poleSide[1]>=.75)throw Error('unverified free-circle displacement');
 return {comparisonExposure:eps[1],commonOnePpmRadiusChange:dr[1],radiusSlopeSquared:rp2[1],positiveMeridionalLongitudinalComponent:v0[0],angularParameterFromItsOrigin:ph[1],relativeCenterSpeedAndScaledCurvatureVector:d[1],integratedFrameError:frame[1],centerPositionError:center[1],rollingTubeMaterialError:tube[1],tipDisplacementUpper:capCenter[1],capNearRimUpper:rimSide[1],capNearPoleUpper:poleSide[1]};
}
function prove(){const ref=actual.prove(),b=unrestrictedCircularTubeEstimate(geometry(100,0,true));if(ref.initial.diameterLowerAtTwoActualMaterialFeet<=2.54)throw Error('unbounded initial diameter');return {initialDiameterLower:ref.initial.diameterLowerAtTwoActualMaterialFeet,allMaterialPoints:b};}
module.exports={prove,unrestrictedCircularTubeEstimate};
if(require.main===module)console.log(JSON.stringify(prove(),null,2));
