'use strict';
const J=require('./joint_ray_world'),{prepare}=require('./fixed_band_weld'),{convert}=require('./metric_data'),{radial}=require('./smooth_radial_fields'),F=require('./axis_fixed_fit'),{material}=require('./material');
const liftOptions={center:.348,spacing:.053,epsilon:.0065,amount:.00235};
function solve(old,g,front=null,{cut=.3855996561134132,nj=9,nr=18,finish=1.25,steps=1800,qfront=1024,iterate=16}={},onReturn=null){
 const model=require('./island_bridge').pulses(g,liftOptions),Q=old.Q,shape=material({alpha:1.28,upper:3,low:1.28/(.88**2*3.4),width:.32,sigma:.16,eps:.008}),bands=[[0,3,.52],[4,7,.35],[8,15,.22],[16,31,.10],[32,Q/2,.075]];
 const d0={...old,ff:0,rad:0,nb:0,J:0,gs:old.gs.map(row=>({...row,rs:[],pts:row.pts.map(pt=>({...pt,basis:[]}))}))},W=prepare(require,d0,[],model,shape,{R:nr,J:nj,Qfront:qfront,steps,bands,completeRest:true,knownFront:front,cutAt:cut+1e-8,end:finish}),d=convert(W.data,model);
 for(const row of d.gs)row.rs=radial(J.radial,row.s,d.release,finish,nr);
 const opts={prepared:d,iter:iterate,radialBandwidth:8,ax0:{...model.at(d.release),s:d.release},axw:.023,kw:.00055,cw:1.0,targetC:3.4,damp:2.6e-6,dampFloor:1e-9,peakPenalty:1,peakScale:.040,evaluate:F.frozenMetric};
 const fit=J.runFit(opts);let peak=[0],num=0,sum=0;J.evalWorld(d,fit.x,false,{checkK(t,k,rows){for(let i=0;i<rows.length;i++){const e=Math.abs(rows[i].kk-k);num++;sum+=e*e;if(e>peak[0])peak=[e,t,i*2*Math.PI/Q,rows[i].kk,k];}}});
 if(onReturn)onReturn(d,fit,model);const f=W.front;return{cut:d.release,waistGap:shape.gap,Q,nr,nj,steps,qfront,iterate:fit.history.length-1,hard:[f.C,f.allG,f.minN],gap:W.gap,initial:fit.history[0],final:fit.history.at(-1),maxK:peak,rmsK:Math.sqrt(sum/num)};}
module.exports={solve,liftOptions};