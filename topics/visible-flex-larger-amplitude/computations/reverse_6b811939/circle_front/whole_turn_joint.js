'use strict';
const Shape=require('./three_gram_shape'),F=require('../mirror_full_collar/fixed_refine'),W=require('./two_mode_meridian_word'),G=require('./alpha_metric'),{material}=require('./material');
const {graft}=require('./true_turn_metric'),{make}=require('./circle_polar_tail'),{prepare}=require('./hard_cartesian_weld'),{convert}=require('./metric_data'),J=require('./joint_world');
function run(iter=18){
 const {word,prior,settings:p}=Shape.design(3),d=Shape.init(p.alpha,p.J,p.rad,p.S,p.Q,null,prior),f=Shape.freezeMetric(d,word.x);
 const w=W.parameters(F.x,{...F.base,alpha:[1.28,...F.base.alpha.slice(1)]});w.circleLow=1.28/(.88**2*3.4);w.switchLeaf=[.185,.32,.48,.52,.645];
 const g=G.create(w),m=make(graft(g,f,.28,.17,.462,.82,1600),g,1.35,1.88),z=prepare(require,d,word.x,m,material({alpha:1.28}),{R:21,J:9,Qfront:1024,steps:1040,bands:[[0,3,.3],[4,7,.29],[8,15,.18],[16,31,.09],[32,64,.06]]});
 const data=convert(z.data,m),options={prepared:data,iter,targetC:3.38,cw:1.1,damp:2.5e-6,dampFloor:2e-9,axw:.02,ax0:{...m.at(data.release),s:data.release},kw:.000035,scale:.035,peakPenalty:.65,peakScale:.05};
 const fit=J.runFit(options);let maxTargetK=0,maxGauss=0,worst;J.evalWorld(data,fit.x,false,{kw:options.kw,checkK(s,kg,row){maxTargetK=Math.max(maxTargetK,Math.abs(kg));for(const x of row){const v=Math.abs(x.kk-kg);if(v>maxGauss){maxGauss=v;worst=[s,kg,x.kk];}}}});
 return {front:z.front,joinGaps:z.gap,release:data.release,iterations:fit.history.length-1,initial:fit.history[0],final:fit.history.at(-1),maxTargetK,maxGauss,worst};
}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run()));