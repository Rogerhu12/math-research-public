'use strict';
// A field on the full closed meridian. The previous six parents terminate at the
// existing cut. The new position varies on both sides of that interior circle.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const solver=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const refit=require('./3f95_short_waist_d2_six_increment_material_refit.cjs');
const digest=v=>crypto.createHash('sha256').update(v).digest('hex');
function complete(dir){
 const {data,marked}=refit.input(dir);
 const root=path.join(dir,'band'),raw=fs.readFileSync(path.join(root,'pva.f64le'));
 const meta=JSON.parse(fs.readFileSync(path.join(root,'identity.json'))),knots=meta.knots;
 if(digest(raw)!==data.tags[1]||knots.length!==217||knots[0]!==1||knots.at(-1)!==.5564285714285715||raw.length!==217*9*41*8)throw Error('invalid retained band');
 for(let i=0;i<217;i++)if(knots[i]!==1+(.54-1)*i/224)throw Error('unknown band knot');
 let at=0;
 const rows=knots.map(()=>[0,1,2].map(()=>[0,1,2].map(()=>Array.from({length:41},()=>{const x=raw.readDoubleLE(at);at+=8;return x;}))));
 data.field.body={knots,rows,end:knots.at(-1),panels:216};
 return {data,marked:{...marked,Q:marked.length},parents:data.physical.map(p=>({coefficients:p.c,radial_spans:p.R,angular_order:p.M,inner_equator_free:!!p.inner_equator_free}))};
}
module.exports={complete};
if(require.main===module){
 const [action,dir,out]=process.argv.slice(2),{data,marked,parents}=complete(dir),R=28,M=9,rad=JSON.parse(fs.readFileSync(path.join(dir,'physical-56-cubic-sites.json'))).knots;
 const opt={openBand:true,nativeKnots:true,radial:rad,curvatureLimit:2.602,curvatureGoal:2.595,curvatureWeight:1.3};
 const header={native:data.tags[0],band:data.tags[1],parents:data.tags.slice(3),material:digest(Buffer.from(Float64Array.from(marked.c).buffer)),R,M,inner:true,full_outer:true};
 if(action==='solve'){
  let c=null;const hist=[];for(const [nr,nu,off]of [[30,77,.29],[43,101,.64],[59,119,.18]]){
   const result=solver.run(data.field,marked,nr,nu,off,R,M,3,c,true,true,parents,.105,null,0,0,true,true,opt);
   c=result.c;hist.push({grid:[nr,nu,off],accepted:result.hist.length-1,iterations:result.hist});const controls=digest(Buffer.from(Float64Array.from(c).buffer));
   fs.writeFileSync(out+'.tmp',JSON.stringify({...header,coefficients:c,controls,hist})+'\n');fs.renameSync(out+'.tmp',out);
   console.log(JSON.stringify({grid:[nr,nu,off],accepted:result.hist.length-1,initial:result.hist[0],final:result.hist.at(-1),controls}));
  }
 }else if(action==='observe'){
  const input=JSON.parse(fs.readFileSync(out));for(const key of Object.keys(header))if(JSON.stringify(input[key])!==JSON.stringify(header[key]))throw Error('different complete physical field');
  if(digest(Buffer.from(Float64Array.from(input.coefficients).buffer))!==input.controls)throw Error('coefficient mismatch');
  for(const [nr,nu,off]of [[71,149,.37],[109,181,.73],[151,223,.53]]){
   let summary=null;
   for(let start=0;start<nu;start+=12){
    const z=solver.run(data.field,marked,nr,nu,off,R,M,0,input.coefficients,true,true,parents,.105,[start,Math.min(start+12,nu)],0,0,false,true,opt).hist[0];
    if(!summary)summary=z;else{
     for(const [key,where] of [['G','at'],['K','kAt'],['D','dAt']])if(z[key]>summary[key]){summary[key]=z[key];summary[where]=z[where];}
     summary.flat=Math.max(summary.flat,z.flat);summary.bandPeak=Math.max(summary.bandPeak,z.bandPeak);
     summary.gcomp=summary.gcomp.map((v,i)=>Math.max(v,z.gcomp[i]));
    }
   }
   console.log(JSON.stringify({controls:input.controls,nr,nu,off,...summary}));
  }
 }else throw Error('usage: solve|observe INPUT FIELD.json');
}
