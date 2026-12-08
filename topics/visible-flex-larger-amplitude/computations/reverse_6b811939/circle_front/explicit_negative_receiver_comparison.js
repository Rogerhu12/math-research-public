'use strict';
// R1430: all original three quadratures on the same fixed north/south inputs.
const P=require('./explicit_flexible_cap'),N=require('./explicit_negative_flexible_cap');
function integral(a0,a1,n,south=false){
 const radius=south?4/25:13/30,mu=south?7/5:1,z=south?.66:.37;
 let charge=0,norm0=[0,0,0],norm1=[0,0,0],trace=0;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  const r=(i+.5)*radius/n,q=(j+.5)*Math.PI/(2*n),x=r*Math.cos(q),y=r*Math.sin(q);
  const f=south?N.point(a0*a0,x,y,mu*mu):P.point(a0,x,y);
  const g=south?N.point(a1*a1,x,y,mu*mu):P.point(a1,x,y);
  const d=f.shape.map((v,i)=>v.map((t,j)=>g.shape[i][j]-t)),det=d[0][0]*d[1][1]-d[0][1]*d[1][0];
  const k=1+(south?1:-1)*r*r,w=4*k*k/(mu*mu)*r*(2*Math.PI/n)*(radius/n);
  const sig=p=>p.F.reduce((s,v,h)=>s+v*p.N[h],0)+z*p.N[2];
  charge+=w*det*(sig(f)+sig(g));trace+=w*(d[0][0]+d[1][1]);
  // The horizontal components cancel by exact quadrant reflection; z does not.
  norm0[2]+=w*det*f.N[2]*(south?-1:1);norm1[2]+=w*det*g.N[2]*(south?-1:1);
 }
 return {charge,normalMoment0:norm0,normalMoment1:norm1,trace};
}
function run(){
 const scans=[100/289,1,289/100].map(a=>N.scan(a,4/25,64,128,49/25));
 const cases=[];for(const n of [32,64,128])for(const [a0,a1] of [[10/17,17/10],[1,1.02]]){
  const north=integral(a0,a1,n),south=integral(a0,a1,n,true);
  cases.push({n,a0,a1,north,south,scalarRatio:south.charge/(-north.charge)});
 }return {scans,cases,allInputsFixed:true,outerMetricConstructed:false};
}
module.exports={integral,run};if(require.main===module)console.log(JSON.stringify(run()));
