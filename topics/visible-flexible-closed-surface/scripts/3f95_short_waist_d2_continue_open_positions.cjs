'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const Open=require('./3f95_short_waist_d2_open_outer_band_certificate.cjs');
const Charts=require('./3f95_short_waist_d2_open_outer_band_positions.cjs');
const XYZ=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const hash=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
function solve(dir,initial,out){
 Open.input(dir,initial);
 const {data,marked,parents}=Charts.complete(dir),before=JSON.parse(fs.readFileSync(initial)),radial=JSON.parse(fs.readFileSync(path.join(dir,'physical-56-cubic-sites.json'))).knots;
 let c=before.coefficients.slice();const hist=[];
 for(const [nr,nu,off] of [[44,113,.32],[51,129,.54],[62,139,.125]]){
  for(let it=0;it<3;it++){
   const z=XYZ.run(data.field,marked,nr,nu,off,28,9,1,c,true,true,parents,.105,null,0,0,true,true,{openBand:true,nativeKnots:true,radial,curvatureLimit:2.602,curvatureGoal:2.595,curvatureWeight:1.3});
   if(z.hist.length===1)break;
   const h=z.hist.at(-1),rec={nr,nu,off,it,parent:hash(c),field:hash(z.c),peak:h.G,K:h.K,D:h.D,band:h.bandPeak,prior:z.hist[0].G};
   hist.push(rec);c=z.c;
   fs.writeFileSync(out+'.tmp',JSON.stringify({...before,origin:before.controls,controls:hash(c),coefficients:c,hist})+'\n');fs.renameSync(out+'.tmp',out);
   console.log(JSON.stringify(rec));
  }
 }
}
const Certified=require('./3f95_short_waist_d2_sixth_physical_group.cjs');
const Gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const Ref=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const Sharp=require('./3f95_short_waist_d2_separated_chart_marker.cjs');
const Size=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const Marks=require('./3f95_short_waist_d2_curved_marker_chords.cjs');
const childHash='196262a58025aae63874672fb92ab19eca7b9931342de49b5e42c44adc7339eb';
function pair(dir,initial,childFile){
 const a=Open.input(dir,initial),p=JSON.parse(fs.readFileSync(initial)),q=JSON.parse(fs.readFileSync(childFile));
 if(q.origin!==p.controls||q.controls!==childHash||hash(q.coefficients)!==childHash||q.R!==28||q.M!==9||q.coefficients.length!==783||!q.inner||!q.full_outer||q.native!==p.native||q.band!==p.band||q.material!==p.material||q.parents.join()!==p.parents.join())throw Error('incorrect child or physical predecessor');
 let previous=p.controls;
 for(const step of q.hist){if(step.parent!==previous)throw Error('broken physical step lineage');previous=step.field;}
 if(q.hist.length!==9||previous!==childHash)throw Error('missing nine-step record');
 return {a,b:{...a,tags:[...a.tags.slice(0,-1),childHash],physical:[...a.prior,{R:q.R,M:q.M,c:q.coefficients,inner_equator_free:true}]}};
}
function measure(mode,dir,initial,child,out,levels=15){
 const {a,b}=pair(dir,initial,child);
 if(mode==='tube')Open.geomData(b,out,levels);
 else if(mode==='gram'){
  const parent=Gram.create(a.field,a.physical,a.chart,128,8192,true,true);
  const w=Gram.pointWitness(parent,4374,.5165562913907285,true);
  if(!(w.lower>.07701725256))throw Error('parent point did not separate');
  Certified.certify(b,b.chart,a.chart,a.physical,4374,.5165562913907285,.074,out,null,Sharp.allowance);
 }else if(mode==='size'){
  const d=Size.correlatedDiameter(b.field,b.physical,Ref,512,2048),material=Size.material([b.ring.rows[0]]),marks=Marks.marker(b.field,b.physical,2048);
  fs.writeFileSync(out,JSON.stringify({fields:b.tags,d,material,marks})+'\n');
 }else throw Error('unknown physical continuation operation');
}
module.exports={solve,pair,measure};
if(require.main===module){
 const [mode,dir,initial,child,out,levels]=process.argv.slice(2);
 if(mode==='solve'&&child)solve(dir,initial,child);
 else if(['gram','size','tube'].includes(mode)&&out)measure(mode,dir,initial,child,out,Number(levels??15));
 else throw Error('usage: solve DIR 54a7.json NEW.json | gram|size DIR 54a7.json NEW.json RECEIPT.json');
}
