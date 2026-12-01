'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const current=require('./3f95_short_waist_d2_complete_free_equator_tube.cjs');
const phy=require('./3f95_short_waist_d2_sixth_physical_group.cjs');
const refine=require('./3f95_short_waist_d2_physical_material_refinement.cjs');
const chart=require('./3f95_short_waist_d2_whole_meridian_mark.cjs');
const solver=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
const sharp=require('./3f95_short_waist_d2_separated_chart_marker.cjs');
const sha=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
const expected='235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e';
function fit(dir,out){
 const data=current.input(dir,'93c5'),parents=data.physical.map(p=>({radial_spans:p.R,angular_order:p.M,coefficients:p.c,inner_equator_free:!!p.inner_equator_free}));
 let {R,M,c,length:L}=data.chart;const hist=[];
 const stages=[[26,12,33,83,.39,4],[26,12,49,97,.61,4],[52,24,61,115,.18,4],[52,24,67,127,.53,4]];
 for(const stage of stages){
   const [r,a,nx,nu,ang,steps]=stage;
   if(R<r){c=refine.refine(c,R,M);R=r;M=a;}
   const z=solver.fit(data.field,nx,nu,ang,R,M,steps,c,parents,L);
   c=z.c;const global=chart.mark(R,M,c,L);
   hist.push({stage,initial:z.hist[0].peak,final:z.hist.at(-1).peak,accepted:z.hist.length-1});
   const report={material_parent:data.tags[2],physical:data.tags.slice(3),R,M,L,coefficients:c,controls:sha(c),hist,global:[global.numerators,global.denominator]};
   fs.writeFileSync(out+'.tmp',JSON.stringify(report)+'\n');fs.renameSync(out+'.tmp',out);console.log(JSON.stringify({controls:report.controls,...hist.at(-1)}));
 }
}
function input(dir){
 const data=current.input(dir,'93c5'),old=data.chart,d=JSON.parse(fs.readFileSync(path.join(dir,'2352-material.json')));
 if(d.material_parent!==data.tags[2]||d.controls!==expected||sha(d.coefficients)!==expected||
   d.L!==old.length||d.R!==52||d.M!==24||d.coefficients.length!==2401||d.physical.join()!==data.tags.slice(3).join())throw Error('unknown chart or physical parent');
 const g=chart.mark(d.R,d.M,d.coefficients,d.L);
 if(JSON.stringify([g.numerators,g.denominator])!==JSON.stringify(d.global))throw Error('different inverse certificate');
 return {data,old,marked:{R:d.R,M:d.M,c:d.coefficients,length:d.L}};
}
module.exports={fit,input};
if(require.main===module){
 const [action,dir,out]=process.argv.slice(2);
 if(!out)throw Error('usage: fit|gram|point FIELD_DIRECTORY OUTPUT');
 if(action==='fit')fit(dir,out);
 else if(action==='point'){
   const {data,marked}=input(dir),gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
   const mesh=gram.create(data.field,data.physical,marked,128,8192,true,true);
   const witness=gram.pointWitness(mesh,12080,.5170851370851371,true);
   if(!(witness.lower>.08254469523163))throw Error('unpaid child point');
   fs.writeFileSync(out,JSON.stringify({position:data.tags,material:expected,witness})+'\n');
   console.log(JSON.stringify(witness));
 }else if(action==='gram'){
   const {data,old,marked}=input(dir);
   phy.certify(data,marked,old,data.physical,11985,.26669061707523245,.08328,out,.08332485118323028,sharp.allowance);
 }else throw Error('unknown action');
}
