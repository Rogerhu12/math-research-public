'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs'),W=require('./3f95_strong_waist_paired_wing_full_gn_observer.cjs');
const Q=require('./3f95_strong_waist_paired_wing_project_full_gn.cjs'),R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs');
const T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs');
function modes(){
 const out=Array.from({length:4},()=>new Float64Array(1620));
 const add=(i,h,r,u,ax,v)=>{out[i][3*(135*h+15*r+u)+ax]+=v;};
 for(const [r,f] of [[0,3/8],[1,-1/2],[3,1/8]])for(const [u,j] of [[1,0],[2,1]]){
  add(0,0,r,u,j,f);add(1,0,r,u,j,f/2);add(1,1,r,u,j,-f/2);}
 // A sin(theta)*(1-cos(theta)) meridional height and a shoulder-radius change.
 add(2,0,2,0,2,1);add(2,0,4,0,2,-.5);
 for(const [u,j] of [[1,0],[2,1]]){add(3,0,0,u,j,.5);add(3,0,3,u,j,-.5);}
 return out;
}
function study(field,time=T.spectral(8)){
 const grids=W.makeGrids(field,time,[[9,21,7,.327,.219]]),wp=Q.witnessed(field,time),
  g=grids[0],v=modes(),basis=v.map(d=>P.actions(g,d)),point=v.map(d=>P.actions(wp.g,d));
 const move=(v,sign)=>{for(let b=0;b<4;b++)if(v[b]){P.move(g,basis[b],sign*v[b]);P.move(wp.g,point[b],sign*v[b]);}};
 const base=P.brief(P.scan(g,false)),pair0=wp.value(),list=[];
 for(const rad of [0,.06,.12])for(const term of [0,.06,.12])for(const height of [-.06,0,.06])for(const sh of [-.06,0,.06]){
  if(rad===0&&term===0&&height===0&&sh===0)continue;
  const v=[rad,term,height,sh];move(v,1);const r=P.brief(P.scan(g,false));
  list.push({v,metric:r.peak,K:r.K,pair:wp.value(),material:r.material,area:r.minArea});
  move(v,-1);}
 return {base,pair0,list};
}
function child(field,values){const v=modes(),c=Float64Array.from(field.c);
 for(let i=0;i<4;i++)for(let j=0;j<c.length;j++)c[j]+=v[i][j]*values[i];return {...field,c};}
module.exports={modes,study,child};