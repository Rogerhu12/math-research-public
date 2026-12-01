'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const id=s=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(s).buffer)).digest('hex');
const F=require('./3f95_short_waist_d2_full_contact_certificate.cjs'),O=require('./3f95_short_waist_d2_open_outer_band_positions.cjs'),G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const C=require('./3f95_short_waist_d2_sixth_physical_group.cjs'),S=require('./3f95_short_waist_d2_separated_chart_marker.cjs');
function input(dir){
 const file=n=>path.join(dir,n),g=F.input(dir,file('open-outer-band-group.json'),file('open-outer-band-1962.json'),file('1962-to-contact-GN.json')).child,
  last=JSON.parse(fs.readFileSync(file('187b-to-7b60-open-ninth.json')));
 if(id(last.coefficients)!==last.controls||last.origin!==g.tags.at(-1)||last.controls!=='7b60020dd3cb66f93c9c81f8f55557f82fa4c9f1b7904a1b23ebcc98b40e6d8e'||last.R!==32||last.M!==9)throw Error('unknown ninth full-meridian group');
 const child={...g,physical:[...g.physical,{R:last.R,M:last.M,c:last.coefficients,inner_equator_free:true}],tags:[...g.tags,last.controls]};
 return {g,child,last};
}
module.exports={input,id};
if(require.main===module){const [mode,dir,out]=process.argv.slice(2),{g,child}=input(dir);
 if(mode==='gram')C.certify(child,child.chart,g.chart,g.physical,12285,.3805309734513274,.02775,out,null,S.allowance);
 else if(mode==='point'){const o=G.create(child.field,child.physical,child.chart,1024,8192,true,true),points=[[.4781808035714286,4163],[.4781808035714286,4109],[.5564285714285715,12288],[.5216517857142857,3600]].map(([t,k])=>G.pointWitness(o,k,t,true));fs.writeFileSync(out,JSON.stringify({fields:child.tags,chart:id(child.chart.c),points})+'\n');console.log(JSON.stringify(points));}
 else throw Error('usage: gram|point FIELD_DIRECTORY OUT');}

