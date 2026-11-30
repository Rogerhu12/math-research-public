'use strict';
// Prove point lower bounds on the real fitted 96-position that underlies
// a corrected torus. Its sampled observer selects radii only.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const K=require('./3f95_short_toroidal_arch_bounds.cjs');
const P=require('./3f95_short_toroidal_incoming_bounds.cjs');
const F=require('./3f95_short_toroidal_fitted_bounds.cjs');
const C=require('./3f95_short_toroidal_correlated_gram.cjs');
const [mp,fp,sp,out]=process.argv.slice(2);
if(!out)throw Error('Usage: original-donor-manifest fitted96-packet actual-torus-spectral-96.json output.json');
const read=p=>fs.readFileSync(p),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const mr=read(mp),fr=read(fp),sr=read(sp),man=JSON.parse(mr),fit=JSON.parse(fr),spec=JSON.parse(sr);
const bytes=read(path.join(path.dirname(mp),man.payload_file));
if(sha(mr)!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||
   sha(bytes)!=='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90'||
   man.payload_sha256!==sha(bytes)||fit.donor!==sha(bytes)||spec.donor!==fit.donor||
   fit.kind!=='pairs'||spec.kind!==fit.kind||fit.target!==spec.target||
   fit.reference_archive!==spec.target_packet||fit.fitted_archive!==spec.child||
   fit.fitted_coefficient!==spec.child_coefficient||spec.space.join(',')!=='96,39'||
   fit.phys.cut!==.7292||fit.phys.length!==1.4679531693636219||fit.phys.threshold!==12||
   fit.phys.rate!==.6||fit.phys.fraction!==.44||fit.phys.width!==.0001)
 throw Error('The observer and bounded original 96-position differ');
const idx=man.s.findIndex((v,j)=>v<=fit.phys.cut&&man.s[j+1]>fit.phys.cut);
if(idx<0)throw Error('Missing true donor span');
const raw=man.s.slice(idx,idx+2);
for(const i of [idx,idx+1])raw.push(Array.from({length:8649},(_,j)=>bytes.readDoubleLE(8*(8649*i+j))));
const nt=8192,nu=4096,ids=new Set();
for(const table of Object.values(spec.comparison)){
 if(!Array.isArray(table)||table.length!==3)throw Error('Actual matched comparisons required');
 const t=table[2].at[0];if(!(t>=0&&t<=1))throw Error('Invalid query suggestion');
 ids.add(Math.max(0,Math.min(nt-1,Math.floor(t*nt))));
}
const make=C.bindings(K,P,F,fit,raw,fit.actual);
const x=C.correlatedLevel(K,make,fit,nt,nu,ids,Infinity,1);
if(!(x.lower>0)||!x.lower_cell||!ids.has(x.lower_cell[0]))throw Error('No genuine interval lower witness');
const tw=require('./3f95_short_toroidal_two_time_witness.cjs');
// In addition to the real observer's radius choices, keep the exact R369
// contact radius, which is a valid probe for every annular fit of this family.
const anyMetric=tw.bounds(K,make(nt,2048),nt,2048,new Set([...ids,250,611]));
const receipt={two_times_same_material_vector:anyMetric,kind:fit.kind,target:fit.target,reference:fit.reference_archive,
 field:fit.fitted_archive,coefficient:fit.fitted_coefficient,fitted_packet:sha(fr),spectral_receipt:sha(sr),
 donor:sha(bytes),spectrum_grid:[nt,nu],sampled_radii:[...ids],certified_point:x.lower_cell,
 relative_spectral_error_strictly_above:K.ball(x.lower,x.lower)[0],
 source:sha(read(__filename)),kernels:['arch_bounds','incoming_bounds','fitted_bounds','correlated_gram','two_time_witness'].map(
  v=>sha(read(require.resolve('./3f95_short_toroidal_'+v+'.cjs'))))};
const json=JSON.stringify(receipt)+'\n';fs.writeFileSync(out,json,{flag:'wx'});
console.log(JSON.stringify({stage:'true_fitted_96_point_lower_for_composite_torus',...receipt,receipt:sha(json)}));
