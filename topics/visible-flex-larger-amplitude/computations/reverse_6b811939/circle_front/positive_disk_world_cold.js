'use strict';
const {model}=require('./positive_disk_cold'),{solve}=require('./positive_polar_dirichlet'),{world}=require('./squared_radius_cap_world');
const F=require('../mirror_full_collar/fixed_refine'),W=require('./two_mode_meridian_word'),G=require('./alpha_metric');
const {material}=require('./material'),{develop}=require('./hard_prefix');
function run({M=320,J=12,Q=96,worldQ=128,hardQ=512,hardSteps=512}={}){
 const d=model(),word=W.parameters(F.x,{...F.base,alpha:[1.28,...F.base.alpha.slice(1)]});
 word.circleLow=1.28/(.88**2*3.4);word.switchLeaf=[.185,.32,.48,.52,.645];
 const g=G.create(word),sh=material({alpha:1.28}),cut=g.summary().zeroK.tau+.00004;
 if(hardQ%worldQ)throw Error('choose hardQ divisible by worldQ');
 const pre=develop(sh,g,cut,hardQ,hardSteps,J,true),V=pre.field.V;
 const edge=Array.from({length:worldQ},(_,j)=>{
   const i=12*(hardQ/worldQ)*j;
   return {X:Array.from(V.slice(i,i+3)),U:Array.from(V.slice(i+3,i+6)),T:Array.from(V.slice(i+6,i+9)),N:Array.from(V.slice(i+9,i+12)).map(y=>-y)};
 });
 const a=solve(d.metric,d.cut,d.tip,d.wb,M,J,Q,[.22,.52,.78,1]);
 const z=world(d.metric,d.cut,d.tip,d.wb,a.field,{Q:worldQ,sub:2,trueRim:edge});delete z.edge;
 return {M,J,Q,worldQ,hardQ,hardSteps,actualFraction:a.portion,hardGram:pre.G,fourMark:sh.A-sh.B,cap:z,scalar:a.hist.at(-1)};
}
module.exports={run};
if(require.main===module)console.log(JSON.stringify(run(process.argv[2]?JSON.parse(process.argv[2]):{})));
