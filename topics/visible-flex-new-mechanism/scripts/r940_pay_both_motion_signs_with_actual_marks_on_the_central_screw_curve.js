'use strict';
const {input,certifyCurrentMetric,enclosureOfNewPhase,testNewClouds}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const weights=[{"sign":1,"entries":[[22,3714381],[96,1541724],[198,1591446],[200,1283754],[264,1860051]]},{"sign":-1,"entries":[[20,384195],[78,2115709],[164,2312550],[202,2789516],[280,2332552],[282,56926]]}];
function verifyCentralMarks(){
 const b=certifyCurrentMetric(input,1024,128);if(!b.defined)throw Error('frequency');
 const ids=weights.flatMap(x=>x.entries.map(q=>q[0]));
 const phases=[input.h0,input.h1].map(h=>enclosureOfNewPhase(b,b.g.Q(h,1000),{N:147456,F:144,latitudes:1024,width:b.g.zero,R:b.g.Q(87,100),normalSign:-1,indices:ids,checkHull:false}));
 const bounds=testNewClouds(b,phases[0].points,phases[1].points,weights);
 if(bounds.some(x=>x.certifiedFloor<=2.61))throw Error('marked discrepancy');
 return {weights,bounds};
}
if(require.main===module)console.log(JSON.stringify(verifyCentralMarks(),null,2));
module.exports={verifyCentralMarks};
