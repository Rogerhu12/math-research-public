'use strict';
const W=require('./3f95_strong_waist_paired_wing_full_gn_observer.cjs');
const T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs');
function mixed(p,v,u){
 return p[0]*(v[1]*u[2]-v[2]*u[1])+p[1]*(v[2]*u[0]-v[0]*u[2])+p[2]*(v[0]*u[1]-v[1]*u[0]);
}
function scan(field,nr=20,nu=83,temporal=null){
 if(nu<82||nr<1)throw Error('physical angular quadrature too small');
 const g=W.makeGrids(field,temporal||T.spectral(8),[[nr,nu,2,.5,.217]])[0];
 const sum=[Array(6).fill(0),Array(6).fill(0)],count=Array(6).fill(0);
 for(let j=0;j<g.pos.length;j++){
  const [chart,r,u]=g.pos[j];
  if(Math.abs(r*nr-.5-Math.round(r*nr-.5))>1e-10||
     Math.abs(u*nu/(2*Math.PI)-.217-Math.round(u*nu/(2*Math.PI)-.217))>1e-10)continue;
  count[chart]++;
  for(let t=0;t<2;t++){
   const a=g.y[t][j];sum[t][chart]+=mixed(a.subarray(0,3),a.subarray(3,6),a.subarray(6,9))*2*Math.PI/(3*nu*nr);
  }
 }
 if(count.some(n=>n!==nr*nu))throw Error('unequal radial/angular counts '+count);
 const totals=sum.map(a=>a.reduce((z,x)=>z+x,0));
 return {nr,nu,space_points:6*nr*nu,volumes:totals,absolute_difference:Math.abs(Math.abs(totals[1])-Math.abs(totals[0])),
  per_chart:sum,angular_degree_at_most:81,radial_method:'composite midpoint',rigorous_enclosure:false};
}
module.exports={scan,mixed};