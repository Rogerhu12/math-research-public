'use strict';
const {fixedChartBody}=require('./fixed_chart_signed_body.cjs');
const physical=require('./signed_gram_body.cjs');
const n=128,K=2,g=[0,.2,.4,.6,.8],e=.003;
const y=g.map(l=>[e*l,.3*e*l*l,-1,.6*e*l,-.2*e*l*l]),fy=g.map(l=>[e,.6*e*l,0,.6*e,-.4*e*l]);
const dense=g.slice(0,-1).map((x,i)=>[[.0005*(-1)**i,.0002,0,-.0004,0],[.0001,0,0,.0003,-.00015]]);
const eq={core_frequencies:[2],core_coefficients_hex:[.08]},pr={at:()=>[1,0,0]};
function chartBasis(l,angles){
 const x=Math.max(0,Math.min(1,l/.8)),w=1-x*x*x*(10-15*x+6*x*x),wp=-30*x*x*(1-x)**2/.8;
 return angles.map(u=>{
  let t=u;for(let j=0;j<12;j++)t-=(t-.12*w*Math.sin(2*t)-u)/(1-.24*w*Math.cos(2*t));
  return [[Math.sin(2*t),Math.sin(4*t)],[1,Math.cos(2*t),Math.cos(4*t)],1-.24*w*Math.cos(2*t),-.12*wp*Math.sin(2*t)];
 });
}
let states;
const reader=fixedChartBody(eq,{hex:x=>x,rays:n,maxStep:.001,onFinish:z=>states=Array.from(z.state)});
const a=reader({K,g,y,fy,pr,sub:100,dense});
const u=Array.from({length:n},(_,i)=>2*Math.PI*i/n);
const b=physical.signedBody({K,g,y,fy,pr,sub:100,dense,u,rho:Array(n).fill(1),chartBasis});
const report={reference_angle_gram:a.fullGram,physical_angle_gram:b.fullGram,reference_steps:a.steps,Gram_difference:Math.abs(a.fullGram-b.fullGram)};
if(report.Gram_difference>1e-12)throw Error('Independent coordinate developments disagree.');
if(require.main===module)process.stdout.write(JSON.stringify(report,null,2)+'\n');
module.exports=report;
