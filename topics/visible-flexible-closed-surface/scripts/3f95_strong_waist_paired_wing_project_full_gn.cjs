'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs');
const R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs');
const W=require('./3f95_strong_waist_paired_wing_full_gn_observer.cjs');
const Q=require('./3f95_strong_waist_paired_wing_geometry_exchange.cjs');
const N=require('./3f95_strong_waist_paired_wing_nonlocal.cjs');
const GN=require('./3f95_root_paired_full_normal.cjs');
function witnessed(field,time){
 const g=W.makeGrids(field,time,[[1,23,2,.3319,.671]])[0],t=1,find=k=>{
 const u=2*Math.PI*(k+.671)/23;
 const j=g.pos.findIndex(p=>p[0]===3&&Math.abs(p[1]-.3319)<1e-15&&Math.abs(p[2]-u)<1e-15);
 if(j<0)throw Error('missing physical reach pair');return j;};
 const j=find(5),k=find(22);
 const value=()=>N.evaluate(N.surface(g.y[t][j]),N.surface(g.y[t][k])).mu;
 return {g,value,a:Q.normalRow(g,{j,k,t})};
}
function projector(grid,config){
 const {nr,mu,smooth}=config,n=(2*nr+1)*(2*mu+1),length=3*n*grid.time[0].length;
 const weights=Float64Array.from({length},(_,i)=>{
  const basis=Math.floor(i/3)%n,r=Math.ceil(Math.floor(basis/(2*mu+1))/2),a=Math.ceil((basis%(2*mu+1))/2);
  return 1/(1+smooth*(r*r+.35*a*a)**2);});
 const rows=[];
 for(const raw of GN.markRows(grid,P)){
  const a=Float64Array.from(raw),v=Float64Array.from(a,(x,i)=>weights[i]*x);
  for(let p=0;p<2;p++)for(const q of rows){const h=GN.dot(a,q.v);
   for(let i=0;i<length;i++){a[i]-=h*q.a[i];v[i]-=h*q.v[i];}}
  const norm=Math.sqrt(GN.dot(a,v));if(!(norm>1e-8))throw Error('dependent material mark');
  rows.push({a:a.map(x=>x/norm),v:v.map(x=>x/norm)});
 }
 return function(a){
  const v=Float64Array.from(a,(x,i)=>weights[i]*x);
  for(const q of rows){const h=GN.dot(a,q.v);for(let i=0;i<length;i++)v[i]-=h*q.v[i];}
  return v;
 };
}
function walls(grids,cuts,wp,opt){
 const g=grids[0],project=projector(g,{nr:4,mu:7,smooth:opt.smooth});
 const rows=[],append=(raw,b)=>{const v=project(raw),n=GN.dot(raw,v);
 if(n>1e-14)rows.push({a:raw,v,b,inv:1/n,l:0});};
 for(const [kind,step,margin] of [['metric',opt.dp,.13],['curvature',opt.dk,.65]]){
  const k=kind==='curvature',list=grids.flatMap((g,i)=>(k?cuts[i].cur:cuts[i].met).map(q=>[g,q])).sort((a,b)=>b[1].val-a[1].val);
  const peak=list[0][1].val;for(const [gg,q] of list)if(q.val>=peak-margin)append(P.row(gg,q,k),peak-step-q.val);
 }
 const physical=Q.geometryContacts(grids,{rolling:[24,.035],product:[20,.015],gauss:[12,.04]});
 for(const q of physical.rows)append(q.a,q.b);
 append(wp.a,-.05);
 return rows;
}
function price(rows,direction,scale){
 const z=Float64Array.from(direction,x=>scale*x);
 for(const q of rows)q.l=0;
 let maximum=Infinity,pass=0;
 for(;pass<220;pass++){maximum=0;
  for(let k=0;k<rows.length;k++){
   const q=rows[pass%2?rows.length-1-k:k],gap=GN.dot(q.a,z)-q.b,change=Math.max(-q.l,gap*q.inv);
   maximum=Math.max(maximum,gap);if(Math.abs(change)<=2e-15)continue;
   q.l+=change;for(let i=0;i<z.length;i++)z[i]-=change*q.v[i];
  }if(maximum<1.5e-5)break;
 }
 return {z,pass,maximum};
}
function run(field,direction,time){
 const grids=W.makeGrids(field,time,R.grids.slice(0,2)),cuts=grids.map(g=>P.scan(g,true)),base=W.extras(grids).summary;
 const wp=witnessed(field,time),w0=wp.value(),options={smooth:.11,dp:.036,dk:.09};
 const rows=walls(grids,cuts,wp,options),history=[];
 for(const scale of [1,.5,.2,.08,.035,0]){
  const d=price(rows,direction,scale),act=grids.map(g=>P.actions(g,d.z)),wa=P.actions(wp.g,d.z);
  for(const alpha of [1,.7,.45,.25,.125,.06,.02]){
   for(let i=0;i<grids.length;i++)P.move(grids[i],act[i],alpha);P.move(wp.g,wa,alpha);
   const fs=grids.map(g=>P.brief(P.scan(g,false))),peak=Math.max(...fs.map(s=>s.peak)),curvature=Math.max(...fs.map(s=>s.K)),pair=wp.value();
   let image=null;
   if(peak<base.metric-1e-6&&curvature<base.curvature-1e-5&&pair<w0-1e-5&&
       fs.every((s,i)=>s.minArea>.004&&Q.diameterTest(grids[i],s)))image=W.extras(grids).summary;
   history.push({scale,alpha,peak,curvature,pair,shape:image});
   if(image&&['product','normal','gauss'].every(k=>image[k]<base[k]+.0005)){
    const c=Float64Array.from(field.c,(x,i)=>x+alpha*d.z[i]),independent=P.brief(P.scan(W.makeGrids({...field,c},time,[R.grids[2]])[0],false));
    return {c,fit:fs,independent,history,base,original_pair:w0,active:rows.length,projection:{sweeps:d.pass,violation:d.maximum}};
   }
   for(let i=0;i<grids.length;i++)P.move(grids[i],act[i],-alpha);P.move(wp.g,wa,-alpha);
  }
 }
 return {c:null,history,base,original_pair:w0,active:rows.length};
}
module.exports={run,witnessed,walls,price};