'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const native=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
const solver=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
function digest(c){const buffer=Buffer.alloc(c.length*8);c.forEach((x,i)=>buffer.writeDoubleLE(x,i*8));return crypto.createHash('sha256').update(buffer).digest('hex');}
function continuePosition(dir,thirdFile,outputFile){
 const read=p=>JSON.parse(fs.readFileSync(p,'utf8')),records=['chart','first','last'].map(n=>read(path.join(dir,n+'.json')));
 const third=read(thirdFile),[map,first,second]=records;records.push(third);
 const tags=['30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77',
 '2f5019365443595fcc94b39d54247860528f9279568994a66b450bd720de6990',
 'e296e81fe300396f76d26549b77dd9f70bf29fa3a6d76daafd8299c5d5de42f5',
 '3361cc2803266afa41fe3a96fdf242a455cb44fabf9f1c914fa823fa5c309013'];
 const nativeTag='221df1fa71782a592bcbf515396bbebc73beb8f502bac02b467d4b604b99df91';
 if(records.some((p,i)=>p.controls!==tags[i]||p.parent!==nativeTag||digest(p.coefficients)!==tags[i])||
   !records.slice(1).every(x=>x.material===map.controls)||second.previous!==first.controls||third.previous!==second.controls||
   [[first,14,7],[second,22,10],[third,44,14]].some(([p,r,m])=>p.radial_spans!==r||p.angular_order!==m)||
   map.chart_length!==2.282881076306275)throw Error('wrong full-meridian Cartesian parent');
 const field=native.readField(path.join(dir,'native'),nativeTag),chart={c:map.coefficients,Q:map.chart_length};
 const report={parent:nativeTag,material:tags[0],previous:tags[3],ancestry:tags.slice(1),radial_spans:44,angular_order:14,
   training:[],independent:[],kernel:crypto.createHash('sha256').update(fs.readFileSync(require.resolve('./3f95_short_waist_d2_marked_meridian_physical_step.cjs'))).digest('hex')};
 let c=null;const save=()=>fs.writeFileSync(outputFile,JSON.stringify({...report,coefficients:c})+'\n');
 for(const [nr,nu,offset,steps,ell] of [[57,96,.381,7,.11],[85,145,.527,6,.07],[109,174,.389,4,.05]]){
   const next=solver.run(field,chart,nr,nu,offset,44,14,steps,c,true,true,[first,second,third],ell);c=next.c;
   report.controls=digest(c);const record={grid:[nr,nu,offset],length:ell,accepted:next.hist.length-1,history:next.hist};
   report.training.push(record);save();console.log(JSON.stringify(record));
 }
 for(const [nr,nu,offset] of [[127,203,.193],[157,249,.737]]){
   const value=a=>solver.run(field,chart,nr,nu,offset,44,14,0,a,true,true,[first,second,third],.05).hist[0];
   const record={grid:[nr,nu,offset],parent:value(null),child:value(c)};report.independent.push(record);save();console.log(JSON.stringify(record));
 }
 console.log(JSON.stringify({field:report.controls,accepted:report.training.map(r=>r.accepted)}));
}
if(require.main===module)continuePosition(...process.argv.slice(2));
