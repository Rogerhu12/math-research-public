'use strict';
const G=require('./weak_variable_cold_boundary'),W=require('./weak_variable_cold_world'),Fit=require('./local_cartesian_fit'),M=require('./whole_metric_step');
function run({first={},stages=3,iterations=17,checkN=241,checkQ=200}={}){
 const cfg={N:60,Q:80,nr:16,na:12,...first},z=G.build(cfg.input||{},cfg.hardQ||256,cfg.hardN||260),start=W.run(first);let x=start.x,g=z.g;const hist=[];
 for(let i=0;i<stages;i++){const grid={...cfg,N:94+8*i,Q:128+16*i},raw=W.mesh(z,g,grid),m=M.fit(M.pack(raw,x),g,{start:z.lo,finish:z.hi,modes:9,iters:7,kw:.00025,connection:.0005,peakwt:.7});g=m.model;
 const mesh=W.mesh(z,g,grid),f=Fit.fit(mesh,{initial:x,iter:iterations,kw:.00030,cw:.49,damp:.013,scale:.041,peakwt:.65,connection:.0011,targetC:6.10,minMark:.201,minSupport:.01});x=f.x;hist.push({mx:m.x,attempt:f.history.length-1,accept:f.accept,metricAccept:m.accepted,first:f.history[0],last:f.history.at(-1)});}
 return{initial:start.fine,hist,x,fine:W.audit(z,g,x,{...cfg,N:checkN,Q:checkQ})};}
module.exports={run};