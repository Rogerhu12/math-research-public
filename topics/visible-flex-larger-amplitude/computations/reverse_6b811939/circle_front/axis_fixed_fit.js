'use strict';
const J=require('./joint_ray_world');
function pinAngularJets(data){const gs=data.gs.map(row=>({...row,pts:row.pts.map((pt,i)=>{const q=2*Math.PI*i/data.Q,s=Math.sin(2*q),c=Math.cos(2*q),f=s**4,fp=8*s**3*c,fpp=16*(3*s*s*c*c-s**4);
const basis=pt.basis.map(([v,b,h])=>[v.map(x=>f*x),b.map((x,j)=>f*x+fp*v[j]),h.map((x,j)=>f*x+2*fp*b[j]+fpp*v[j])]);return {...pt,basis};})}));return {...data,gs};}
function frozenMetric(data,x,needs,opt){const z=J.evalWorld(data,x,needs,opt);if(!needs)return z;const n=data.nb;for(let i=0;i<n;i++)if(i%data.ff>=data.ff-2){z.b[i]=0;for(let j=0;j<n;j++){z.H[i*n+j]=0;z.H[j*n+i]=0;}for(const pair of z.rankRows)pair[1][i]=0;}return z;}
function fit(data,model,options={}){const d=pinAngularJets(data),args={prepared:d,iter:16,radialBandwidth:8,ax0:{...model.at(d.release),s:d.release},axw:.014,kw:.00030,cw:1,targetC:3.4,damp:1.1e-6,dampFloor:8e-10,peakPenalty:.8,peakScale:.045,...options,evaluate:frozenMetric};return {fit:J.runFit(args),data:d};}
module.exports={pinAngularJets,frozenMetric,fit};
