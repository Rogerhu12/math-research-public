'use strict';
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {fixed}=require('./r940_join_the_positive_elbow_to_a_relocated_pole_by_a_normal_ribbon_on_a_half_ellipse.js');
const firstReturn=require('./r940_certify_the_original_north_pole_its_meridian_and_the_relocated_pole_on_the_connected_return_ribbon.js');

const profile={
 ...firstReturn.spec,
 lowerAngles:firstReturn.spec.angles,
 angles:[290,284,284,284,284,284,284,286,291,301,306,307,307,308,308,309,309,307,305,304,302,300,298,296,294,292,290,290,290,290,290,290,290,290,290,290,290,290,290,290,290,290,290,290,290,290,293,296,299,302,304,307,310,313,316,319,322,325,327,330,333,336,336,336,336,336,336,336,336,336,336,336,336],
 lastStationDegree:155
};

function areaAndCurvature(){
 const {g}=certifiedBase().base,{I,Q,pi,zero,add,sub,mul,div,root,trig}=g;
 const rad=div(pi,I(180)),length=mul(Q(5,2),rad),a=mul(Q(1,2),root(Q(1784,100)));
 let area=zero,curvature=zero,minAperture=360;
 function meanCosine(p,q){
  if(p===q)return trig(mul(I(p),rad),true);
  return div(sub(trig(mul(I(q),rad),false),trig(mul(I(p),rad),false)),mul(I(q-p),rad));
 }
 for(let j=0;j<62;j++){
  const [lo0,lo1]=profile.lowerAngles.slice(j,j+2),[hi0,hi1]=profile.angles.slice(j,j+2);
  const aperture=mul(Q(hi0+hi1-lo0-lo1,2),rad);
  const cosines=sub(meanCosine(lo0,lo1),meanCosine(hi0,hi1));
  area=add(area,mul(length,add(mul(a,aperture),cosines)));
  curvature=add(curvature,mul(length,cosines));
  minAperture=Math.min(minAperture,hi0-lo0,hi1-lo1);
 }
 return {area,curvature,minAperture};
}
function run(first=0,last=16){return firstReturn.run(first,last,profile);}
if(require.main===module){
 const stationary=fixed(profile),integrals=areaAndCurvature(),moving=run();
 console.log(JSON.stringify({stationary,integrals,moving},null,2));
 if(stationary.rigid.check.some(x=>x.pending)||stationary.rigid.initial.pending||
    stationary.rigid.inwardSelf.pending||stationary.rigid.probe<=.5||
    stationary.initial.some(x=>x.check.pending)||moving.some(x=>x.unresolved)||
    integrals.area[0]<=1.1305||integrals.curvature[1]>=-.82515)throw Error('two return arcs');
}
module.exports={profile,run,areaAndCurvature};
