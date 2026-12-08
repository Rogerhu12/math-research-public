'use strict';
const Graph=require('./c3_physical_marked_moments'),Body=require('./c3_whole_calibrated_movie'),Mode=require('./c3_modulus_physical_modes'),Map2=require('./c3_full_material_rechart'),Chart=require('./c3_rechart_protected_metric'),F=require('./c3_marked_cartesian_collocation'),T=require('./c3_coherent_transport_movie'),LS=require('./c3_frozen_arc_refine');
const P=2*Math.PI/3,dot=(a,b)=>a.reduce((z,v,i)=>z+v*b[i],0);
function data(a,w,t,o){
 const ms=Graph.modes(a.b),points=[],O={...o,K:6,J:2,M:2,phases:[t],modes:ms,variation:Graph.variation,observe:z=>points.push({s:z.s,p:z.p,Y:z.H,cc:z.cc,g0:z.target})};
 const z=Array(ms.length).fill(0),m=Body.sample(a,w,[z,z],O);let st=[...new Set(points.map(p=>p.s))];
 return {a,st,Q:o.Q,ms,time:t,points,base:m,chart:Array(m.def.n).fill(0)};
}
function metric(m,x,material=null){
 const rows=[],gMetrics=[],points=m.points,L=m.a.b.L,phase=m.time,b=m.a.b;
 const H=Array.from({length:x.length},()=>new Float64Array(x.length)),rhs=new Float64Array(x.length);let mean=0,top=0,where;
 for(let i=0;i<points.length;i++){
  const pt=points[i],Y=pt.Y.map(z=>z.slice());for(const [k,d] of pt.cc)if(x[k])for(let j=0;j<6;j++)for(let l=0;l<3;l++)Y[j][l]+=x[k]*d[j][l];
  const dyn=T.form(Y),g=[L*L*dyn[0],L*P*dyn[1],P*P*dyn[2]],u=pt.s/L,v=pt.p/P;
  rows.push({time:phase,x:u,y:v,g});
  if(!material)continue;
  const ref=material[i],d=g.map((v,i)=>v-ref[i]),r=Map2.whiten(ref,d);r[1]*=Math.SQRT2;
  const mid=(r[0]+r[2])/2,disc=Math.hypot((r[0]-r[2])/2,r[1]/Math.SQRT2),peak=Math.abs(mid)+disc,wt=(.12+Math.max(0,peak-.04)**2*250)/points.length;
  if(peak>top){top=peak;where=[pt.s,pt.p];}mean+=dot(r,r)/points.length;
  const cols=pt.cc.map(([k,c])=>{const h=Map2.whiten(ref,[2*L*L*dot(Y[1],c[1]),L*P*(dot(Y[1],c[2])+dot(Y[2],c[1])),2*P*P*dot(Y[2],c[2])]);h[1]*=Math.SQRT2;return [k,h];});
  for(const [j,c] of cols){rhs[j]-=wt*dot(c,r);for(const [k,d] of cols)if(k<=j)H[j][k]+=wt*dot(c,d);}
 }
 return {rows,H,rhs,rms:Math.sqrt(mean),top,where};
}
function pull(m,v){
 const L=m.a.b.L,mark=m.a.b.mark/L;
 return m.points.map(z=>Map2.pull(m.a.body.geom,L,Map2.map(m.base.def,z.s/L,z.p/P,m.time,mark,v)).metric);
}
function chart(m,x,v,steps=4){
 const t=metric(m,x),obj={...m.base,rows:t.rows,o:{...m.base.o,phases:[m.time],goal:.07,peakWeight:4}},fit=Chart.fit(obj,steps,v);
 return {v:fit.x,g:fit.final.g,rms:fit.final.rms,det:fit.final.continuity.detLower};
}
module.exports={data,metric,pull,chart};