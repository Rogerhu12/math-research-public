'use strict';
function convert(data,model,{free=true}={}){
const ff=data.ff+(free?2:0),zero=[[0,0,0],[0,0,0],[0,0,0]];
const gs=data.gs.map(w=>{const v=model.at(w.s),f=w.r/v.r,rp=v.h*v.p,logAp=v.dhLog??(model.at(w.s+.000003).h-model.at(w.s-.000003).h)/(.000006*v.h),radialMetric={A:v.h,rp,K:v.K,logAp};
return {...w,r:v.r,radialMetric,pts:w.pts.map(p=>({...p,base:p.base.map((b,j)=>b.map(x=>x*([2,4].includes(j)?f:j===5?f*f:1))),basis:free?[...p.basis,zero,zero]:p.basis}))};});
return {...data,ff,nb:data.rad*ff,gs};}
module.exports={convert};