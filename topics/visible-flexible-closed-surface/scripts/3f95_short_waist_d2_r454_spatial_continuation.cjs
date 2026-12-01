'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const fit=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const native=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
function sha(c){const b=Buffer.alloc(8*c.length);c.forEach((x,i)=>b.writeDoubleLE(x,i*8));return crypto.createHash('sha256').update(b).digest('hex');}
function main(dir,out){const read=s=>JSON.parse(fs.readFileSync(path.join(dir,s+'.json'),'utf8'));
 const start='221df1fa71782a592bcbf515396bbebc73beb8f502bac02b467d4b604b99df91',field=native.readField(path.join(dir,'native'),start);
 const m=read('chart'),first=read('first'),second=read('last'),targetTags=['30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77','2f5019365443595fcc94b39d54247860528f9279568994a66b450bd720de6990','e296e81fe300396f76d26549b77dd9f70bf29fa3a6d76daafd8299c5d5de42f5'];
 if([m,first,second].some((x,i)=>x.parent!==start||x.controls!==targetTags[i]||sha(x.coefficients)!==targetTags[i])||second.previous!==first.controls||first.material!==m.controls||second.material!==m.controls)throw Error('wrong R454 controls');
 const chart={c:m.coefficients,Q:m.chart_length},ancestors=[first,second],R=44,M=14;
 const science=crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex'),kernel=crypto.createHash('sha256').update(fs.readFileSync(require.resolve('./3f95_short_waist_d2_marked_meridian_physical_step.cjs'))).digest('hex');
 const output={parent:start,material:m.controls,previous:second.controls,ancestry:targetTags.slice(1),radial_spans:R,angular_order:M,science,kernel,training:[],independent:[]};
 let c=null;
 for(const [n,a,h,steps] of [[53,91,.287,6],[83,133,.417,5]]){const old=c;const z=fit.run(field,chart,n,a,h,R,M,steps,old,true,true,ancestors);c=z.c;const entry={grid:[n,a,h],history:z.hist,accepted:z.hist.length-1};
  output.training.push(entry);output.controls=sha(c);fs.writeFileSync(out,JSON.stringify({...output,coefficients:c})+'\n');console.log(JSON.stringify(entry));}
 for(const [n,a,h] of [[117,192,.118],[141,227,.631]]){const sample=(x)=>fit.run(field,chart,n,a,h,R,M,0,x,true,true,ancestors).hist[0];let entry={grid:[n,a,h],child:sample(c),parent:sample(null)};output.independent.push(entry);console.log(JSON.stringify(entry));}
 fs.writeFileSync(out,JSON.stringify({...output,coefficients:c})+'\n');console.log(JSON.stringify({controls:output.controls,accepted:output.training.map(a=>a.accepted)}));}
if(require.main===module)main(process.argv[2],process.argv[3]);
