'use strict';
const H=require('./multiray_soft_cold'),P=require('./soft_axis_single_g'),W=require('./pulse_whole_fit'),J=require('./joint_ray_world'),V=require('./local_cartesian_fit'),A=require('./local_cartesian_audit'),G=require('./whole_metric_step'),L=require('./pulse_ports_cold');
function run(mode='local',collect=null){let receipt;
 if(mode==='local')H.run({M:256,northQ:128,stages:2},(old,y)=>{const z=P.setup(old,y.x);W.solve(z.d,z.model,null,{},(d,f,g)=>{const world=V.asWorld(d,f.x,J),cfg={nr:32,na:15,finish:1.56,step:1,Q:128,split:1},fit=V.fit(V.sample(world,g,cfg),{iter:13,connection:.0028,kw:.00052,targetC:3.53,damp:.032});receipt={mode,accepted:fit.accept,initial:fit.history[0],final:fit.history.at(-1),dense:A.audit(world,g,fit.x,{...cfg,split:3,Q:256})};if(collect)collect(world,fit.x,g,cfg);});});
 else if(mode==='long')L.run('long',(d,f,g)=>{const world=V.asWorld(d,f.x,J),cfg={nr:30,na:15,finish:1.65,step:1,Q:128,split:1},opts={start:.4806285415770337,finish:1.64,modes:12,iters:9,connection:.0031,kw:.0008,peakwt:.8},mesh=V.sample(world,g,cfg);
 const metric=G.fit(G.pack(mesh,new Float64Array(mesh.n)),g,opts),fit=V.fit(V.sample(world,metric.model,cfg),{iter:15,connection:.0031,kw:.0008,targetC:3.53,damp:.024,peakwt:.8});
 receipt={mode,metricAccepted:metric.accepted,accepted:fit.accept,initial:fit.history[0],final:fit.history.at(-1),dense:A.audit(world,metric.model,fit.x,{...cfg,split:3,Q:256})};if(collect)collect(world,fit.x,metric.model,cfg);});
 else throw Error('choose local or long');return receipt;
}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(process.argv[2])));
