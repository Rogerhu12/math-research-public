'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const old=require('./3f95_short_waist_d2_r450_geometry_replay.cjs');
const graph=require('./3f95_short_waist_d2_finite_cooriented_positions.cjs');
const input=require('./3f95_short_waist_d2_prefix_closed_production.cjs');
const R=require('./3f95_short_waist_d2_project_material_positions.cjs');
const C=require('./3f95_short_waist_d2_finite_material_chart.cjs'),P=require('./3f95_short_waist_d2_material_chart_rayleigh.cjs');
const F=require('./3f95_short_waist_d2_prefix_finite.cjs');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const tag='fb1bba80dd27c668bad96d59d4ce2bdbd656a9efa2e314c1fc9578a660cc2c20',bare='6ddece17fbc54c3f680b30fcf1cd06e01da144667d551a18f8d105e4faf819c0',delta='7b6d82451ef12a256e0f5ef385d7f4aba3d10f320fe162e86b719c1b29c783f5';
function run(band,source,out){
 const doc=fs.readFileSync(path.join(source,'graph.json'));if(sha(doc)!==old.tag)throw Error('different R450 parent');
 const field=graph.read(source,input.literalBand(band),old.bare,old.delta),c={};
 for(const j of [3,5]){
   const fit=C.fit(field,j,6);c[j]=P.solve(field,j,fit.c,5).c;
 }
 const packed=Buffer.alloc(181*8);c[3].concat(c[5],1).forEach((v,i)=>packed.writeDoubleLE(v,8*i));
 if(sha(packed)!==delta)throw Error('different finite material seed');
 const result=R.projected(field,c,1,192),head=F.write(result,out,delta,old.bandTag,7,17);
 if(head.sha256!==bare)throw Error('different terminal Cartesian table');
 const parent=JSON.parse(doc),m={...parent,parent:old.tag,underlying_table:head.sha256,position_increment:delta,
   material_source:sha(fs.readFileSync(require.resolve('./3f95_short_waist_d2_project_material_positions.cjs'))),angular_projection:192};
 const bytes=JSON.stringify(m)+'\n';if(sha(bytes)!==tag)throw Error('different terminal graph');
 fs.writeFileSync(path.join(out,'graph.json'),bytes);fs.writeFileSync(path.join(out,'delta.f64le'),packed);
 console.log(JSON.stringify({stage:'reproduced-third-proved-cooriented-position',tag,bare,delta}));
}
if(require.main===module)run(...process.argv.slice(2));module.exports={tag,bare,delta,run};
