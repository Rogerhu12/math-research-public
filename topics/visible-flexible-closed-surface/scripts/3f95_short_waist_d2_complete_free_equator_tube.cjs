'use strict';
// Directed normal tube of the complete six-chart position with a free inner equator.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const rim=require('./3f95_short_waist_d2_inner_equator_continuation.cjs');
const sparse=require('./3f95_short_waist_d2_sparse_normal_rows.cjs');
const tiled=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
const reference=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const size=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const mark=require('./3f95_short_waist_d2_curved_marker_chords.cjs');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const fifth='e7c42f27594cbe0fc8d1beafb577294f9b66c03ff2e12ae2d9c9ad9a4ff97ce7';
function input(dir,tag){
 const {data,p}=rim.input(dir,'cubic-knots-rim.json',fifth);
 if(p.continued_from!=='06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78')throw Error('wrong replaced fifth group');
 data.tags.push(fifth);data.physical.push({R:28,M:11,c:p.coefficients,inner_equator_free:true});
 if(tag==='e7c42f')return data;
 const sixth='93c5bd81d6bdeef00d20fa51393ddeea207dc27853909b4b16d7bcd99f85766e';
 if(tag!=='93c5')throw Error('unknown physical position');
 const r=JSON.parse(fs.readFileSync(path.join(dir,'angular17-radial56.json')));
 if(r.parent!==data.tags[0]||r.material!==data.tags[2]||r.previous!==fifth||r.controls!==sixth||
   JSON.stringify(r.ancestors)!==JSON.stringify(data.tags.slice(3))||r.radial_spans!==56||r.angular_order!==17||
   r.inner_equator_free!==true||r.coefficients.length!==2915||sha(Buffer.from(Float64Array.from(r.coefficients).buffer))!==sixth)
     throw Error('unknown sixth physical group');
 data.tags.push(sixth);data.physical.push({R:56,M:17,c:r.coefficients,inner_equator_free:true});return data;
}
function certify(dir,name,out,max=15,budget=24){
 const data=input(dir,name);
 const panels=4096,rows=data.field.charts.flatMap((ch,j)=>ch.knots.slice(1).map((b,i)=>[j+3,i,ch.knots[i],b,[[0,64]]]));
 const sources=Object.fromEntries(Object.keys(require.cache).filter(f=>path.basename(f).startsWith('3f95_')).sort().map(f=>[path.basename(f),sha(fs.readFileSync(f))]));
 const key=sha(JSON.stringify([data.tags,panels,sources]));
 let state={key,fields:data.tags,sources,panels,mode:'tube',radius:.3833,alwaysDouble:true,rows,progress:null,history:[
   {level:-1,angles:64,paid_numerator:'0',paid_bounds:{k:Infinity,normal:Infinity,rad:Infinity,ray:Infinity}}
 ]};
 if(fs.existsSync(out)){const z=JSON.parse(fs.readFileSync(out));if(z.key!==key)throw Error('different normal-tube checkpoint');state=z;}
 if(!state.rows.length)return state;
 const active=state.rows.concat(state.progress?.next??[]);
 const o=sparse.setup(data.field,data.physical,panels,active,true);
 while(state.rows.length&&state.history.length<max){
   state=tiled.step(o,state,r=>console.log(JSON.stringify(r)),32,budget,sparse);
   fs.writeFileSync(out+'.tmp',JSON.stringify(state)+'\n');fs.renameSync(out+'.tmp',out);
 }
 return state;
}
module.exports={input,certify};
if(require.main===module){
 const [dir,name,action,out]=process.argv.slice(2);
 if(!out)throw Error('usage: FIELDS e7c42f|93c5 tube|size OUTPUT');
 if(action==='tube'){const z=certify(dir,name,out);if(z.rows.length)process.exitCode=1;}
 else if(action==='size'){
   const data=input(dir,name),bytes=fs.readFileSync(path.join(dir,'band','pva.f64le'));
   if(sha(bytes)!==data.tags[1]||bytes.length!==217*3*3*41*8)throw Error('unexpected equatorial position');
   const first=Array.from({length:3},(_,axis)=>Array.from({length:3},(_,derivative)=>
     Array.from({length:41},(_,k)=>bytes.readDoubleLE(8*((3*axis+derivative)*41+k)))));
   const report={fields:data.tags,diameter:size.correlatedDiameter(data.field,data.physical,reference,256,1024),
     material:size.material([first]),marks:mark.marker(data.field,data.physical,4096)};
   fs.writeFileSync(out,JSON.stringify(report)+'\n');
 }else throw Error('unknown action');
}
