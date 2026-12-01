'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs'),R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs');
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs'),T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs');
const Q=require('./3f95_strong_waist_paired_wing_geometry_exchange.cjs'),N=require('./3f95_strong_waist_paired_wing_nonlocal.cjs');
const G=require('./3f95_strong_waist_paired_wing_gauss.cjs'),GN=require('./3f95_root_paired_full_normal.cjs');
function makeGrids(field,t,spec){
 const cfg={end:.64,N:64,M:21,degree:27,cells:32,sub:7,b4:.015,arcWidth:.56,alpha:3.5,nr:4,mu:7,temporal:3,compact:true,generator:t.produce};
 const m=C.shooting();return spec.map(s=>{const g=P.data(m,cfg,...s);P.move(g,P.actions(g,field.c),1);return g;});
}
function extras(grids,scale=1){
 const rows=[],summary={metric:0,curvature:0,normal:0,product:0,gauss:0};
 for(const g of grids){const o=P.scan(g,true),b=G.stats(g,5),n=N.survey(g,5);
  for(const [kind,data,count,target,w] of [['metric',o.met,22,0,.0014],['curvature',o.cur,16,2.65,.00011],
     ['normal',n.records,12,2.65,.00018],['product',b.rows,9,0,.00050],['gauss',b.dif,8,0,.000018]]){
   const list=data.sort((a,b)=>b.val-a.val);const used=new Set();if(list.length)summary[kind]=Math.max(summary[kind],list[0].val);
   for(const it of list){const key=[it.k,it.t,it.j,it.i].join('/');
    if(used.has(key)||it.val<=target)continue;used.add(key);
    let a;if(kind==='metric'||kind==='curvature')a=P.row(g,it,kind==='curvature');
    else if(kind==='normal')a=Q.normalRow(g,it);else a=G.physicalRow(g,it,kind==='product'?'product':'mismatch');
    rows.push({a,residual:it.val-target,weight:w*scale,kind});if(used.size>=count)break;}
  }
 }return{rows,summary};
}
function differential(grids,op){
 const dir=op.project(Float64Array.from({length:op.unknowns},(_,i)=>Math.cos(.713*i+.129)+.37*Math.sin(.33*i+.1)));
 const ds=GN.norm(dir);for(let i=0;i<dir.length;i++)dir[i]/=ds;
 const jd=op.apply(dir),probe=Float64Array.from(jd,(_,i)=>Math.sin(.279*i+.21)+.37*Math.cos(.875*i));
 const jt=op.adjoint(probe),l=GN.dot(jd,probe),right=GN.dot(dir,jt),adjoint_error=Math.abs(l-right)/(1+Math.abs(l)+Math.abs(right));
 let mx=0;for(const g of grids)for(let t=1;t<g.time.length;t++)for(let j=0;j<g.b.length;j++){const r=GN.local(g.y[t][j],g.y[0][j]).residual;mx=Math.max(mx,Math.hypot(...r));}
 const h=3e-6,pointCount=op.metadata.metric_points,hot=op.metadata.hot;let offset=0,err=0,sq=0,max=0;
 for(const g of grids){const d=P.actions(g,dir);
 for(let t=1;t<g.time.length;t++)for(let j=0;j<g.b.length;j++){
  const a=g.y[t][j],b=g.y[0][j],v=d[t][j],u=d[0][j],orig=GN.local(a,b).residual;
  function at(step){const y=Float64Array.from(a,(z,i)=>z+step*v[i]),w=Float64Array.from(b,(z,i)=>z+step*u[i]);return GN.local(y,w).residual;}
  const p=at(h),m=at(-h),weight=Math.sqrt((1+hot*(Math.hypot(...orig)/mx)**4)/pointCount);
  for(let z=0;z<3;z++){const fd=weight*(p[z]-m[z])/(2*h),e=fd-jd[offset++];err+=e*e;sq+=fd*fd;max=Math.max(max,Math.abs(e));}
 }}
 const rel=Math.sqrt(err/sq);if(rel>2e-7||adjoint_error>2e-11)throw Error('complete original Gram differential fixture failed');
 return {metric_components:offset,all_weights_frozen:true,adjoint_left:l,adjoint_right:right,adjoint_error,
   component_relative_l2:rel,max_component_error:max,step:h};
}
function prepare(field,id,opts={}){
 const time=T.spectral(8),grids=makeGrids(field,time,R.grids.slice(0,2)),price=extras(grids,opts.weightScale??1);
 const op=GN.make(grids,P,{field:id,ridgeRelative:opts.ridge??.001,hot:4,rows:price.rows});
 return {grids,time,op,base:price.summary};
}
function accept(field,prepared,direction){
 const {grids,time,base}=prepared,acts=grids.map(g=>P.actions(g,direction)),history=[];
 let accepted=null;
 for(const alpha of [1,.7,.5,.35,.2,.12,.07,.04,.02,.01,.004,.001]){
  for(let i=0;i<grids.length;i++)P.move(grids[i],acts[i],alpha);
  const obs=grids.map(g=>P.brief(P.scan(g,false))),metric=Math.max(...obs.map(x=>x.peak)),K=Math.max(...obs.map(x=>x.K));
  let shape=null;const preliminary=metric<base.metric-5e-8&&K<base.curvature+1e-6&&
   obs.every((s,i)=>s.minArea>.004&&Q.diameterTest(grids[i],s));
  if(preliminary)shape=extras(grids).summary;
  history.push({alpha,metric,K,shape});
  if(preliminary&&['product','normal','gauss'].every(k=>shape[k]<=base[k]+.0005)){
   const c=Float64Array.from(field.c,(z,j)=>z+alpha*direction[j]);const q={...field,c};
   const independent=P.brief(P.scan(makeGrids(q,time,[R.grids[2]])[0],false));
   accepted={alpha,c,fit:obs,independent,shape};break;}
  for(let i=0;i<grids.length;i++)P.move(grids[i],acts[i],-alpha);
 }
 return {accepted,history};
}
module.exports={prepare,differential,accept,makeGrids,extras};
