'use strict';
const {initial}=require('./strong_squared_radius_cold'),{returnPorts}=require('./strong_positive_area_return');
const {make}=require('./squared_radius_gauss_band'),{freeze}=require('./frozen_squared_radius_metric');
const {solve}=require('./positive_polar_dirichlet');
const F=require('../mirror_full_collar/fixed_refine'),W=require('./two_mode_meridian_word'),G=require('./alpha_metric');
function model(){
  const word=W.parameters(F.x,{...F.base,alpha:[1.28,...F.base.alpha.slice(1)]});
  word.circleLow=1.28/(.88**2*3.4);word.switchLeaf=[.185,.32,.48,.52,.645];
  const g=G.create(word),{raw,baseline}=initial(),defs=[...Array.from({length:4},(_,i)=>['A',i,0]),...Array.from({length:4},(_,i)=>Array.from({length:5},(_,j)=>['w',i,j])).flat()];
  const {b}=returnPorts(raw,defs),trace=make(raw,defs,1)(b,{sub:4,trace:true}).trace,M=freeze(trace,defs,b),cap=g.summary().roundStart,radius=Math.sqrt(1/cap.K);
  const grid=Array.from({length:501},(_,i)=>g.at(g.T*i/500));
  function old(t){
    if(t>=cap.s){const a=(g.sPole-t)/radius;return {s:t,r:radius*Math.sin(a),p:-Math.cos(a),K:cap.K};}
    let x=0,y=500;while(y-x>1){const i=(x+y)>>1;if(grid[i].s<t)x=i;else y=i;}
    let a=grid[x].tau+(t-grid[x].s)/grid[x].r,v;
    for(let k=0;k<3;k++){v=g.at(a);a-=(v.s-t)/v.r;}return {...v,s:t};
  }
  const row=raw[0];
  return {metric:t=>M(old(t)),cut:row.s,tip:g.sPole,wb:row.xy.map(v=>v[0]),wt:row.xy.map(v=>v[1]),baseline};
}
function coefficients(values){
  const n=values.length;if(n%4)throw Error('use a full D2 angular grid divisible by 4');
  return Array.from({length:n/4+1},(_,k)=>values.reduce((s,v,j)=>s+v*Math.cos(4*k*Math.PI*j/n),0)/n*(k&&4*k!==n?2:1));
}
function run(opts={}){
  const d=model(),M=opts.M||320,J=opts.J||12,Q=opts.Q||128,targets=opts.targets||[.1,.3,.55,.8,1];
  const out=solve(d.metric,d.cut,d.tip,d.wb,M,J,Q,targets),c=coefficients(d.wt);
  const trueSlope=Array.from({length:Q},(_,j)=>c.reduce((s,x,k)=>s+x*Math.cos(4*k*Math.PI*j/Q),0));
  const diff=out.slopes.at(-1).map((v,j)=>v-trueSlope[j]);
  return {M,J,Q,cut:d.cut,tip:d.tip,z0:out.z0,portion:out.portion,history:out.hist,
    maxNeumann:Math.max(...diff.map(Math.abs)),neumannCoefficients:coefficients(diff).slice(0,12)};
}
module.exports={model,coefficients,run};
if(require.main===module)console.log(JSON.stringify(run(process.argv[2]?JSON.parse(process.argv[2]):{})));
