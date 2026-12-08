'use strict';
const area=require('./gauss_area_potential'),disk=require('./gauss_area_dirichlet'),audit=require('./gauss_area_check'),cost=require('./gauss_area_design'),slow=require('./gauss_slow_waist'),spindle=require('./spindle_polar');
function run(mode,J,R,Qhard,Rhard,nr,nq){
 const isKnown=mode==='spindle'||mode==='roundish',mu=mode==='spindle'?27/40:.9,t=mode==='spindle'?23/20:.8;
 const opts={width:.002,logs:isKnown?[]:[-.6],scales:isKnown?[.2,.45,.7,.85,1]:[.4,.7,1]};
 let g,pre,s0=0,hard;if(isKnown){pre=spindle.rim(mu,t,Qhard);g={at:s=>({r:Math.sin(t-s),p:-Math.cos(t-s),K:1})};hard=pre.report;}
 else if(mode==='slow'){const h=slow.run(Qhard,Rhard,{upper:3,c:1.3,start:.40,width:.18,extra:.0035,metricN:3200});g=h.g;pre=h.pre;s0=h.summary.cut;hard=h.summary;}else throw Error('mode must be slow, spindle or roundish');
 const bd=area.boundary(pre,J,Math.max(1024,2*Qhard)),z=disk.run(bd,g,s0,J,R,3*J+4,opts),v=audit.check(z,bd,g,s0,pre,{...opts,rad:nr,angles:nq}),c=cost.budget(z,bd,g,s0,pre,{...opts,rad:nr,Qbud:Math.max(65,2*J+1)});
 return {mode,J,R,Qhard,Rhard,nr,nq,hard,returnedLow:z.lowGap,boundaryTrunc:[bd.zmean-bd.ub,bd.zTail,bd.qTail],last:z.hist.at(-1),audit:v,axisBudget:c};}
module.exports={run};if(require.main===module){const [m='slow',...n]=process.argv.slice(2);console.log(JSON.stringify(run(m,...[16,128,1024,1229,256,128].map((v,i)=>n[i]===undefined?v:Number(n[i])))));}