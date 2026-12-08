'use strict';
const J=require('./joint_ray_world'),R=require('./smooth_radial_fields'),T=require('./connection_rows');
function advance(old,x,{nj=12,nr=22,finish=1.55,iter=18,connection=.0035}={},collect=null){
 const rings=[];J.evalWorld(old,x,false,{observe(t,r,rows){rings.push(rows.map(z=>z.a));}});
 const ff=3*nj+4,zero=[[0,0,0],[0,0,0],[0,0,0]],Q=old.Q,basis=Array.from({length:Q/4+1},(_,i)=>[...J.angular(2*Math.PI*i/Q,nj),zero,zero]);
 const d={...old,ff,nb:nr*ff,J:nj,rad:nr,gs:old.gs.map((row,k)=>({...row,rs:R.radial(J.radial,row.s,old.release,finish,nr),pts:row.pts.map((pt,i)=>({...pt,base:rings[k][i],basis:basis[i]}))}))};
 const g0=d.gs[0].radialMetric,opts={prepared:d,iter,radialBandwidth:8,ax0:{s:d.release,r:d.gs[0].r,p:g0.rp/g0.A,K:g0.K},axw:.020,kw:.0007,connection,cw:.95,targetC:3.43,damp:1.4e-6,dampFloor:1e-9,peakPenalty:.9,peakScale:.04,evaluate:T.evaluator()};
 const f=J.runFit(opts);let worst=[0],sum=0,n=0;J.evalWorld(d,f.x,false,{checkK(t,k,rows){for(let i=0;i<rows.length;i++){const e=Math.abs(rows[i].kk-k);sum+=e*e;n++;if(e>worst[0])worst=[e,t,i*2*Math.PI/Q,rows[i].kk,k];}}});if(collect)collect(d,f);
 return {nj,nr,finish,connection,iter:f.history.length-1,initial:f.history[0],final:f.history.at(-1),worst,rmsK:Math.sqrt(sum/n)};}
module.exports={advance};
