'use strict';

const fs=require('node:fs'),crypto=require('node:crypto');
const native=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
const physical=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const digest=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
const parent='d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2';
function run(dir,mapFile,out,mode,previousFile,startFile) {
 const read=f=>JSON.parse(fs.readFileSync(f));
 const map=read(mapFile),cfg={c:map.coefficients,Q:map.chart_length};
 if(map.parent!==parent||digest(cfg.c)!==map.controls)throw Error('different material chart');
 const field=native.readField(dir,parent);
 const pre=previousFile?read(previousFile):null,start=startFile?read(startFile):null;
 if([pre,start].filter(Boolean).some(p=>p.parent!==parent||p.material!==map.controls||digest(p.coefficients)!==p.controls))
   throw Error('different physical parent');
 if (!['base','normal','normal-fine'].includes(mode)) throw Error('unknown fit');
 if ((mode==='base')!==!pre || (mode==='normal-fine')!==!!start || (start&&start.previous!==pre.controls))
   throw Error('wrong number of preceding fields');
 const R=pre?24:30,M=pre?9:12;
 const grids=mode==='base'?[[38,66,.297,5,.10,0],[57,88,.573,5,.09,0]]:
   mode==='normal'?[[37,65,.447,3,.08,14]]:[[51,83,.603,5,.075,18]];
 const record={parent,material:map.controls,previous:pre?.controls??null,radial_spans:R,angular_order:M,
   starting:start?.controls??null,training:[],source:crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex')};
 let c=start?.coefficients??null;
 for(const [n,nu,offset,steps,ell,passes] of grids){
   const a=physical.run(field,cfg,n,nu,offset,R,M,steps,c,true,true,pre,ell,null,passes);
   c=a.c;record.controls=digest(c);record.training.push({grid:[n,nu,offset],ell,passes,history:a.hist});
   fs.writeFileSync(out,JSON.stringify({...record,coefficients:c})+'\n');
   console.log(JSON.stringify({grid:[n,nu,offset],parent,material:map.controls,controls:record.controls,
      accepted:a.hist.length-1,first:a.hist[0].G,last:a.hist.at(-1).G,K:a.hist.at(-1).K}));
 }
 return record;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};

