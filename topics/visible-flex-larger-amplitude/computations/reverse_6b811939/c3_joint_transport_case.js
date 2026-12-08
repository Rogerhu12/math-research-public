'use strict';
const Initial=require('./c3_joint_mother_direction'),Mother=require('./c3_long_mother_direction'),Coherent=require('./c3_coherent_hermite_world'),World=require('./c3_coherent_world_case'),Repair=require('./c3_coherent_static_repair'),Cap=require('./c3_ring_cap_support'),Joint=require('./c3_coherent_transport_movie'),Screen=require('./c3_phase_transport_projection'),Audit=require('./c3_transport_geometry');
function initial(get,read,emit=()=>{}){
 const b=Initial.seed(get,read),z=Coherent.make(Mother.geom(b,Array(12).fill(0),true),b.st,{Q:128,keep:64,capSteps:800});
 const settings={Q:128,per:2,diamRows:120,arc:128},prior=World.cloud(b,z,settings),fix=Repair.design(b,z,prior,{},v=>emit({repair:v})),body=fix.world,actual=World.cloud(b,body,settings);
 const capSupport=Cap.make(read,290,128)(0);emit({prior,actual,capSupport,seam:World.seam(body,48)});
 if(!(actual.CD<10&&actual.potentialBareEndSeven>.2&&Math.min(actual.shoulderSupport,...capSupport)>.1*actual.D0))throw Error('corrected initial sample did not pass the geometry gates');
 return {b,body,actual,capSupport};
}
function runFrom(a,emit=()=>{}){
 const {b,body,actual,capSupport}=a,G=body.geom,projection=Screen.select(b,G,{N:23,Q:18,nt:12}),D=actual.D0;emit({projection});
 const opts={N:36,Q:18,K:7,J:2,M:2,lambda:projection.best.lambda,cw:8,cdGoal:9.78,D,phases:Array.from({length:7},(_,k)=>k/6)};
 const m=Joint.prepare(b,G,opts),z=Joint.fit(m,12,undefined,k=>emit({joint:k})),train={vars:m.n,initial:z.initial,final:z.final,steps:z.history};
 emit({train});const audit=Audit.audit(b,G,opts,z.x,{N:101,Q:54,uts:16,diamRows:120,capSupport},v=>emit({slice:v}));
 return {projection,opts,train,audit,metSample: audit.maxG<1e-6&&audit.maxCD0<10&&audit.endMaterial>.2&&audit.minSupport>.1*audit.D0};}
module.exports={initial,runFrom};if(require.main===module){const fs=require('fs'),p=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(p.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(p.join(__dirname,n+'.js'),'utf8'),emit=r=>console.log(JSON.stringify(r));console.log(JSON.stringify(runFrom(initial(get,read,emit),emit)));}
