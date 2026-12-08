'use strict';
const {model}=require('./positive_disk_cold'),{solve}=require('./positive_polar_dirichlet'),{world}=require('./squared_radius_cap_world');
const F=require('../mirror_full_collar/fixed_refine'),W=require('./two_mode_meridian_word'),G=require('./alpha_metric');
const {material}=require('./material'),{develop}=require('./hard_prefix');
// collect receives cap t from near the pole down to the hard rim. U is forward
// (waist to pole) unit tangent. A=dU/d(proper), Vcols=X_q/r,
// Bcols=U_q/r, Ccols=X_qq/r². The pole is a separate regular limit.
function run(opts={},collect=null){
 const {M=320,J=18,Q=128,worldQ=128,hardQ=1024,hardSteps=920}=opts,d=model();
 const word=W.parameters(F.x,{...F.base,alpha:[1.28,...F.base.alpha.slice(1)]});
 word.circleLow=1.28/(.88**2*3.4);word.switchLeaf=[.185,.32,.48,.52,.645];
 const g=G.create(word),sh=material({alpha:1.28,upper:3,low:1.28/(.88**2*3.4),width:.32,sigma:.16,eps:.008,...opts.shape});
 if(hardQ%worldQ)throw Error('hardQ must be divisible by worldQ');
 const cut=g.summary().zeroK.tau+.00004,pre=develop(sh,g,cut,hardQ,hardSteps,J,true),V=pre.field.V;
 const w=Array.from({length:hardQ},(_,j)=>{const i=12*j;return .5*(V[i]**2+V[i+1]**2+V[i+2]**2);});
 const edge=Array.from({length:worldQ},(_,j)=>{const i=12*j*hardQ/worldQ;return {X:Array.from(V.slice(i,i+3)),U:Array.from(V.slice(i+3,i+6)),T:Array.from(V.slice(i+6,i+9)),N:Array.from(V.slice(i+9,i+12)).map(x=>-x)};});
 const a=solve(d.metric,d.cut,d.tip,w,M,J,Q,[.22,.52,.78,1]);
 const xyz=world(d.metric,d.cut,d.tip,w,a.field,{Q:worldQ,sub:2,trueRim:edge,collect});delete xyz.edge;
 return {M,J,Q,worldQ,hardQ,hardSteps,cut:d.cut,tip:d.tip,marker:sh.A-sh.B,window:sh.W,hardGram:pre.G,portion:a.portion,cap:xyz,scalar:a.hist.at(-1)};
}
module.exports={run};
if(require.main===module)console.log(JSON.stringify(run(process.argv[2]?JSON.parse(process.argv[2]):{})));
