'use strict';
const fs=require('node:fs'),path=require('node:path');
const F=require('./3f95_short_waist_d2_ninth_closed_positions.cjs');
const O=require('./3f95_short_waist_d2_open_outer_band_positions.cjs');
const P=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const M=require('./3f95_short_waist_d2_physical_phase_marks.cjs');
const S=require('./3f95_short_waist_d2_complete_metric_contact_steps.cjs');
function inputs(dir){
 const {child}=F.input(dir),{data,marked,parents}=O.complete(dir);
 for(const v of child.physical.slice(parents.length))parents.push({radial_spans:v.R,angular_order:v.M,
  coefficients:v.c,inner_equator_free:true,complete_meridian:true});
 return {field:data.field,cfg:marked,parents,rad:JSON.parse(fs.readFileSync(path.join(dir,'physical-56-cubic-sites.json'))).knots,tags:child.tags};
}
function allKnots(src,radial,original,midpoints=false){
 const out=M.radial(radial);if(original){
  const v=src.body.knots,r=new Set(out[5]);for(let i=0;i<v.length;i++){
   r.add(v[i]);if(midpoints&&i)r.add((v[i]+v[i-1])*.5);
  }out[5]=[...r];
 }return out;
}
function allAngles(n,off,h,axes){
 const a=M.angles(n,off,h);
 return axes?[...new Set([...a,0,Math.PI/2,Math.PI,3*Math.PI/2])].sort((a,b)=>a-b):a;
}
function nodalParents(ps,earlier,h){return [...ps,...earlier.map(g=>({radial_spans:g.R,angular_order:g.M,
 coefficients:M.blend(g.controls,h),inner_equator_free:true,complete_meridian:true}))];}
function inspect(d,g,h,earlier=[],n=111,nx=58,offset=.391,midpoints=true){
 const c=M.blend(g.controls,h),ps=nodalParents(d.parents,earlier,h),rr=allKnots(d.field,d.rad,true,midpoints);
 const angles=allAngles(n,offset,h,true),report={parent:null,child:null};
 function merge(target,z){if(!target)return {...z};
  for(const [key,where]of [['G','at'],['K','kAt'],['D','dAt']])if(z[key]>target[key]){target[key]=z[key];target[where]=z[where];}
  target.flat=Math.max(target.flat,z.flat);target.bandPeak=Math.max(target.bandPeak,z.bandPeak);target.gcomp=target.gcomp.map((v,i)=>Math.max(v,z.gcomp[i]));return target;
 }
 for(let i=0;i<angles.length;i+=12){
  const extra={openBand:true,nativeKnots:true,radial:rr,angles,phase:h,fullMetric:o=>{
   report.parent=merge(report.parent,o.observe(null,0));report.child=merge(report.child,o.observe(o.delta(c),1));return null;}};
  P.run(d.field,d.cfg,nx,angles.length,0,g.R,g.M,0,null,true,true,ps,.075,[i,Math.min(i+12,angles.length)],0,0,true,true,extra);
 }
 return {h,n,nx,offset,...report};
}
function node(d,j,count,R,K,mode='full',earlier=[],more=null){
 const repeat=mode==='original',h=j*Math.PI/(2*(count-1)),angles=allAngles(repeat?63:85,repeat?.18:.317,h,!repeat);
 const rr=allKnots(d.field,d.rad,!repeat,false);if(more)for(const [key,values]of Object.entries(more))rr[key]=[...new Set([...(rr[key]??[]),...values])];
 const c=Array((R-1)*(3*K+2)).fill(0),ps=nodalParents(d.parents,earlier,h);let row;
 const fun=o=>{
  const ls=S.fullMetric(o,.985,repeat?.009:.0075,8,repeat?55:'direct');
  if(!repeat&&!(ls.res<1e-9))throw Error('normal system residual '+ls.res);
  const caps=repeat?{K:2.645,D:3.724,B:-.004}:{K:2.635,D:3.708,B:-.0045};
  const q=S.restoreContactStep(o,ls.x.map(x=>x*(repeat?.23:.195)),{targets:{G:o.old.G-Math.min(.0024,.15*o.old.G),...caps},
   maximumK:repeat?2.649:2.666,maximumD:3.739,maximumFlat:-.0004});
  if(q.best)c.splice(0,c.length,...q.best.step);
  row={j,h,old:o.observe(null,0),accepted:q.best?{...q.best.y,scale:q.best.al,reprice:q.best.rep}:null,
   residual:ls.res,sites:ls.sites,unknowns:o.ncoef,sparse:ls.sparse_entries,half_bandwidth:ls.half_bandwidth,proposals:q.records};
  return null;};
 P.run(d.field,d.cfg,repeat?34:42,angles.length,0,R,K,1,c,true,true,ps,.075,null,0,0,true,true,
   {openBand:true,nativeKnots:true,radial:rr,angles,phase:h,fullMetric:fun});
 return {coeff:c,row};
}
function validate(g){if(!g||!Number.isInteger(g.R)||!Number.isInteger(g.M)||g.ids.length!==g.controls.length||g.phases.length!==g.controls.length||
  g.phases.some((h,j)=>Math.abs(h-j*Math.PI/(2*(g.phases.length-1)))>2e-15)||g.controls.length<2||g.controls.some(c=>c.length!==(g.R-1)*(3*g.M+2))||
  F.id(g.controls.flat())!==g.sha||g.ids.some((id,j)=>F.id(g.controls[j])!==id))throw Error('invalid phase-dependent field');}
function chain(d,records){let parent=d.tags.at(-1);for(const g of records){validate(g);if(g.origin!==parent||(g.previousStatic&&g.previousStatic!==d.tags.at(-1)))throw Error('different physical predecessor');parent=g.sha;}return parent;}
module.exports={inputs,allKnots,allAngles,inspect,node,validate,chain};
if(require.main===module){
 const [action,dir,out,...args]=process.argv.slice(2),d=inputs(dir),read=f=>JSON.parse(fs.readFileSync(f)),write=(name,g)=>{fs.writeFileSync(name+'.tmp',JSON.stringify(g)+'\n');fs.renameSync(name+'.tmp',name);};
 if(action==='observe'){const [gfile,...anc]=args,g=read(gfile),parents=anc.map(read);chain(d,[...parents,g]);const results=[];
  for(const k of [0,.102,.251,.489,.708,.887,1]){const a=inspect(d,g,k*Math.PI/2,parents);results.push(a);write(out,{fields:d.tags,sha:g.sha,results});console.log(JSON.stringify(a));}
 }else if(action==='original'||action==='full'){
  const count=Number(args[0]),R=Number(args[1]),K=Number(args[2]),anc=args.slice(3).map(read);chain(d,anc);
  if(!Number.isInteger(count)||count<2||!(R>=8&&K>=1))throw Error('invalid dimensions');
  const g={native:d.tags[0],band:d.tags[1],spatial:d.tags,origin:anc.at(-1)?.sha??d.tags.at(-1),previousStatic:d.tags.at(-1),R,M:K,phases:[],ids:[],controls:[],history:[],sha:null};
  for(let j=0;j<count;j++){const z=node(d,j,count,R,K,action,anc);g.phases.push(z.row.h);g.controls.push(z.coeff);g.history.push(z.row);g.ids.push(F.id(z.coeff));g.sha=F.id(g.controls.flat());write(out,g);console.log(JSON.stringify({sha:g.sha,...z.row}));}
 }else throw Error('usage: original|full DIR OUT COUNT R M [time-parents...] or observe DIR OUT FIELD [time-parents...]');
}