'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const base=require('./3f95_short_waist_d2_canonical_meridian_gram.cjs');
const bent=require('./3f95_short_waist_d2_bending_position_gram.cjs');
const solver=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const sha=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
function solve(dir,mode,out) {
 if(mode!=='bending'&&mode!=='exchange')throw Error('choose bending or exchange');
 const price=mode==='exchange',data=(price?bent:base).input(dir),[parent,,material,...ancestors]=data.tags;
 const previous=data.physical.map(v=>({radial_spans:v.R,angular_order:v.M,coefficients:v.c}));
 const [R,M]=price?[36,13]:[30,11];
 const grids=price?[[43,74,.263,.07,20,.065],[53,91,.707,.065,24,.06]]:
    [[39,67,.613,.075,24,.06],[55,92,.197,.075,30,.045]];
 const record={parent,material,ancestors,previous:ancestors.at(-1),radial_spans:R,angular_order:M,history:[]};
 let c=null;
 for(const [nr,nu,offset,ell,passes,strength] of grids){
   const result=solver.run(data.field,{c:data.chart.c,Q:data.chart.length},nr,nu,offset,R,M,4,c,true,true,
     previous,ell,null,passes,strength,price);
   c=result.c;record.controls=sha(c);record.history.push({grid:[nr,nu,offset],ell,passes,strength,history:result.hist});
   fs.writeFileSync(out+'.tmp',JSON.stringify({...record,coefficients:c})+'\n');fs.renameSync(out+'.tmp',out);
   console.log(JSON.stringify({mode,controls:record.controls,accepted:result.hist.length-1,
     oldG:result.hist[0].G,newG:result.hist.at(-1).G,newK:result.hist.at(-1).K}));
 }
}
if(require.main===module)solve(...process.argv.slice(2));
module.exports={solve};
