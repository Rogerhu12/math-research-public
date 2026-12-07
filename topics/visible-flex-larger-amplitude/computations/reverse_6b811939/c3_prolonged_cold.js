'use strict';
const cold=require('./c3_active_cold'),K=require('./c3_intrinsic'),geo=require('./c3_genuine_audit');
const {prolong}=cold;
const fifth={N:260,Q:32,stride:6,rad:45,modes:4,steps:6,arc:true,Cmax:2.62,Rmax:2.03,label:.746,cw:4,rw:.3,sw:.12,speedFloor:.72,speedCost:2.5,center:1.73,knots:true,peak:10,cpeak:.23,Dtarget:3.58,dweight:.65,support:.365,gcap:.02,gpeak:.35};
function design(stage=5,previous){
 let x=prolong(previous||cold.run(4).x,21,3,4),steps=[];
 for(const lambda of [.035,.012,.005]){const v=K.optimize({...fifth,start:x,lambda});steps.push(v.stats.length);x=v.x;}
 if(stage>=6){const v=K.optimize({...fifth,start:x,N:180,stride:6,lambda:.03,gaussWeight:.028,steps:4});steps.push(v.stats.length);x=v.x;}
 return {x,steps};
}
function run(stage=5,previous){const {x,steps}=design(stage,previous);return {steps,...geo.evaluate(x,{N:640,Q:128,stride:5,rad:45,modes:4})};}
module.exports={design,run};if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||5))));
