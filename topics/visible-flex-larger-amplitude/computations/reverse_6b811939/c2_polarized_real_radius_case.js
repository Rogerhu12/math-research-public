'use strict';
const V=require('./c2_polarized_continuation'),A=require('./c2_polarized_signed_axis'),F=require('./c2_polarized_cubic_fit'),P=require('./c2_polarized_poles'),R=require('./c2_polarized_radius'),GW=require('./c2_polarized_radius_world'),H=require('./c2_polarized_radius_closed');
function run(emit=console.log){
 const w=V.word,D=A.scan(V.frozen(w,w.b,240).w,w.b,72,true,8).D;
 for(const [n,j,u] of [[24,3,0],[24,3,Math.SQRT1_2],[36,4,0]]){
 const z=F.fit(w,n,j,60,26,u,9),a=F.audit(w,n,j,120,50,u,z.x,D);emit({type:'direct',n,j,u,steps:z.history.length,columns:z.x.length,train:z.final.max,a,poles:P.pole(w,n,j,u,z.x,D,true)});}
 for(const [n,J,u] of [[24,4,.95],[24,4,.5],[24,4,0],[40,6,0]]){
 const z=R.fit(w,n,J,60,28,u,10,.012),a=R.audit(w,n,J,120,56,u,z.x),ray=GW.run(w,n,J,120,64,u,z.x,D),weight=H.solve(w,n,J,u,z.x,60,30,32,6),closed=H.world(w,n,J,u,z.x,32,6,weight,120,60,D);
 emit({type:'squared_radius',n,J,u,steps:z.history.length,columns:z.x.length,scalar:a,rays:ray,closed});}
}
module.exports={run};if(require.main===module)run(x=>console.log(JSON.stringify(x)));