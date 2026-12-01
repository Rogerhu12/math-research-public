'use strict';
const path=require('node:path'),fs=require('node:fs');
const F=require('./3f95_short_waist_d2_full_contact_certificate.cjs'),O=require('./3f95_short_waist_d2_open_outer_band_positions.cjs');
const P=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs'),S=require('./3f95_short_waist_d2_complete_metric_contact_steps.cjs');
const {id}=require('./3f95_short_waist_d2_ninth_closed_positions.cjs');
function solve(dir,out){
 const file=n=>path.join(dir,n),old=F.input(dir,file('open-outer-band-group.json'),file('open-outer-band-1962.json'),file('1962-to-contact-GN.json')).child;
 const {data,marked,parents}=O.complete(dir);for(const v of old.physical.slice(parents.length))parents.push({radial_spans:v.R,angular_order:v.M,coefficients:v.c,complete_meridian:true,inner_equator_free:true});
 const radial=JSON.parse(fs.readFileSync(file('physical-56-cubic-sites.json'))).knots,R=32,M=9,hist=[];let c=Array((R-1)*(3*M+2)).fill(0);
 for(const [nr,nu,off]of [[41,89,.213],[53,109,.529],[69,131,.287]])for(let it=0;it<3;it++){
  let accepted=null;const step=o=>{const gn=S.fullMetric(o,.985,.007,8,65),
   a=S.restoreContactStep(o,gn.x.map(x=>x*.3),{targets:{G:o.old.G-Math.min(.002,.12*o.old.G),K:2.639,D:3.734,B:-.004},maximumK:2.649,maximumD:3.739,maximumFlat:-.0004});
   if(a.best){accepted={...a.best.y,al:a.best.al,rep:a.best.rep};c=c.map((v,k)=>v+a.best.step[k]);}
   hist.push({nr,nu,off,it,G:o.old.G,K:o.old.K,cg:gn.res,records:a.records,accepted});return null;};
  P.run(data.field,marked,nr,nu,off,R,M,1,c,true,true,parents,.085,null,0,0,true,true,{openBand:true,nativeKnots:true,radial,fullMetric:step});
  const z={native:old.tags[0],origin:old.tags.at(-1),material:id(old.chart.c),previousFull:old.tags.at(-2),R,M,controls:id(c),coefficients:c,hist};
  fs.writeFileSync(out+'.tmp',JSON.stringify(z)+'\n');fs.renameSync(out+'.tmp',out);console.log(JSON.stringify({nr,nu,it,controls:z.controls,accepted}));if(!accepted)break;
 }
}
module.exports={solve};
if(require.main===module){const [dir,out]=process.argv.slice(2);if(!out)throw Error('usage: FIELD_DIRECTORY OUTPUT.json');solve(dir,out);}
