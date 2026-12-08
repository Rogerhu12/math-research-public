'use strict';
const J=require('./joint_ray_world'),R=require('./smooth_radial_fields'),{prepare}=require('./fixed_band_weld'),{convert}=require('./metric_data'),{material}=require('./material'),T=require('./connection_rows'),F=require('./axis_fixed_fit');
function solve(world,x,model,front,{iterate=14,nj=11,nr=19,finish=1.47,connection=.0028,cut=.4806285415770337,qfront=2048}={},collect=null){
 const sh=material({alpha:1.28,upper:3,low:1.28/(.88**2*3.4),width:.32,sigma:.16,eps:.008}),Q=world.Q,gs=[];J.evalWorld(world,x,false,{observe(s,r,p){const row=world.gs[gs.length];gs.push({...row,rs:[],pts:p.map(pt=>({base:pt.a,basis:[],w:pt.w}))});}});
 const at=gs.filter(row=>row.s<=cut+1e-9).at(-1),v=front.field.V;let dz=0;for(let i=0;i<=Q/4;i++)dz+=at.pts[i].w*(v[12*i*(qfront/Q)+2]-at.pts[i].base[0][2])*4/Q;
 for(const row of gs)for(const p of row.pts)p.base[0][2]+=dz;const d0={...world,gs,ff:0,rad:0,J:0,nb:0,base:{...world.base,world:{...world.base.world,wz:world.base.world.wz+dz}}},bands=[[0,3,.56],[4,7,.42],[8,15,.27],[16,31,.16],[32,Q/2,.09]];
 const W=prepare(require,d0,[],model,sh,{R:nr,J:nj,knownFront:front,Qfront:qfront,cutAt:cut+1e-8,bands,completeRest:true,end:finish}),d=convert(W.data,model);for(const row of d.gs)row.rs=R.radial(J.radial,row.s,d.release,finish,nr);
 const opts={prepared:d,iter:iterate,radialBandwidth:8,axw:.02,ax0:{...model.at(cut),s:cut},kw:.00065,cw:1,targetC:3.42,connection,damp:2.2e-6,dampFloor:1e-9,peakPenalty:1,peakScale:.043,evaluate:connection?T.evaluator():F.frozenMetric};
 const f=J.runFit(opts);let worst=[0],ss=0,n=0;J.evalWorld(d,f.x,false,{checkK(t,k,row){for(let i=0;i<row.length;i++){const e=Math.abs(row[i].kk-k);ss+=e*e;n++;if(e>worst[0])worst=[e,t,2*Math.PI*i/Q,row[i].kk,k];}}});if(collect)collect(d,f);
 return {cut,dz,nj,nr,Q,iterate:f.history.length-1,connection,initial:f.history[0],final:f.history.at(-1),join:W.gap,worst,rmsK:Math.sqrt(ss/n)};}
module.exports={solve};
