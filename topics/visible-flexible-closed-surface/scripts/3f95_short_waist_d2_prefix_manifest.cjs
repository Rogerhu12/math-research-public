'use strict';

const fs=require('node:fs');
const path=require('node:path');
const crypto=require('node:crypto');
const prefix=require('./3f95_root_material_margin_d2_prefix.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');

const sourceNames=[
 '3f95_short_waist_d2_periodic_cauchy_positions.cjs',
 '3f95_r262_d2_planar_band_field.cjs',
 '3f95_r262_d2_planar_band_observe.cjs',
 '3f95_root_material_margin_d2_band.cjs',
 '3f95_root_material_margin_d2_prefix.cjs',
 '3f95_short_waist_nonplanar_inversion_cauchy.cjs',
 '3f95_short_waist_d2_full_complement.cjs',
 '3f95_short_waist_d2_closed_position_steps.cjs',
 '3f95_short_waist_d2_prefix_position_exchange.cjs',
 '3f95_short_waist_d2_fixed_prefix_positions.cjs'
];
const digest=b=>crypto.createHash('sha256').update(b).digest('hex');
const valid=x=>typeof x==='string'&&/^[a-f0-9]{64}$/.test(x);
function sources() {
 return Object.fromEntries(sourceNames.map(name=>[name,digest(fs.readFileSync(path.join(__dirname,name)))]));
}
function firstConfig(){
 return {fixed_metric:'R395-original-angular-mean-with-exact-static-marks',
   source_angles:96,original_intervals:224,retained_intervals:216,angular_cut:40,
   amplitudes:[.29073,.20,-.01435,.00008],physical_phase:[0,Math.PI/2],
   physical_motion:'Rz(h) applied after material u-h, then four vertical material markers',
   inner_release:1,first_decay:.7,second_decay:.48,mode:4,radial:12,columns:91,
   training:[96,34,20,.191,.137],regularizer:[24,12,20,.28,.27],
   independent:[128,77,20,.319,.41],observation_phases:[0,.523,Math.PI/2],requested_steps:10};
}
function actualInputs(body,coeff) {
 if(!Buffer.isBuffer(coeff)||coeff.length!==91*8)throw Error('91 finite physical control values required');
 for(let i=0;i<91;i++)if(!Number.isFinite(coeff.readDoubleLE(8*i)))throw Error('nonfinite physical coefficient');
 if(body.panels!==216||body.rows.length!==217||body.knots.length!==217||body.end!==body.knots.at(-1))throw Error('different retained band');
 return {prefix_sha256:observer.coefficientDigest(body),coefficient_sha256:digest(coeff)};
}
function record(body,expected,raw,report){
 const ids=actualInputs(body,raw);
 if(!valid(expected)||ids.prefix_sha256!==expected||report.coefficientSHA!==ids.coefficient_sha256)throw Error('new physical input identity');
 if(report.columns!==91||report.accepted!==report.training.length-1||report.accepted<0||report.accepted>10)throw Error('invalid solve receipt');
 return {version:1,kind:'D2-216-first-position-independently-bound',...ids,
  baseline_reference_prefix:prefix.registered,coefficient_count:91,source_sha256:sources(),
  configuration:firstConfig(),accepted:report.accepted,
  original_cut:body.end,history_sha256:digest(JSON.stringify(report.training)),
  observations_sha256:digest(JSON.stringify(report.observations))};
}
function verify(body,raw,m,expected){
 const ids=actualInputs(body,raw);
 if(m.version!==1||m.kind!=='D2-216-first-position-independently-bound'||m.coefficient_count!==91||
   m.prefix_sha256!==ids.prefix_sha256||m.coefficient_sha256!==ids.coefficient_sha256||
   m.original_cut!==body.end||m.baseline_reference_prefix!==prefix.registered||
   !Number.isSafeInteger(m.accepted)||m.accepted<0||m.accepted>10||
   !valid(m.history_sha256)||!valid(m.observations_sha256)||
   JSON.stringify(m.configuration)!==JSON.stringify(firstConfig()))throw Error('retained surface manifest mismatch');
 if(expected!==undefined&&expected!==m.prefix_sha256)throw Error('requested prefix differs from actual manifest');
 const real=sources();
 if(Object.keys(m.source_sha256||{}).length!==sourceNames.length||sourceNames.some(k=>m.source_sha256[k]!==real[k]))
   throw Error('physical producer source mismatch');
 return ids;
}
module.exports={digest,actualInputs,firstConfig,record,verify};
