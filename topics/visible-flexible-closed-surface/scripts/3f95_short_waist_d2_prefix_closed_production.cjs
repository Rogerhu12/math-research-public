'use strict';

const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const D = require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
const F = require('./3f95_short_waist_d2_closed_position_steps.cjs');
const O = require('./3f95_short_waist_d2_prefix_position_exchange.cjs');
const GN = require('./3f95_short_waist_d2_prefix_broad_position_prices.cjs');
const finite = require('./3f95_short_waist_d2_prefix_finite.cjs');
const observer = require('./3f95_r262_d2_planar_band_observe.cjs');
const prefix = require('./3f95_root_material_margin_d2_prefix.cjs');
const digest = x => crypto.createHash('sha256').update(x).digest('hex');

function literalBand(directory) {
  const h=JSON.parse(fs.readFileSync(path.join(directory,'identity.json'),'utf8'));
  const raw=fs.readFileSync(path.join(directory,'pva.f64le'));
  if (h.sha256!==prefix.registered || digest(raw)!==h.sha256 ||
      h.parent_coefficient_sha256!=='0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e' ||
      raw.length!==640584 || h.panels!==216 || h.n!==80 || h.source_angular_samples!==96 ||
      h.target!=='R395-original-angular-mean-and-original-inner-marks' ||
      h.knots.length!==217 || h.knots[0]!==1 || h.knots.at(-1)!==.5564285714285715) {
    throw Error('the actual 216-piece material band does not match the registered field');
  }
  let i=0;
  const rows=h.knots.map(()=>Array.from({length:3},()=>Array.from({length:3},
        ()=>Array.from({length:41},()=>raw.readDoubleLE(8*i++)))));
  const body={c:h.amplitudes,n:96,panels:216,angularCutoff:40,end:h.knots.at(-1),knots:h.knots,rows};
  if(observer.coefficientDigest(body)!==prefix.registered)throw Error('coefficient order changed');
  return body;
}

function coefficients(values) {
  const b=Buffer.alloc(8*values.length);
  values.forEach((v,i)=>{if(!Number.isFinite(v))throw Error('nonfinite position control');b.writeDoubleLE(v,8*i);});
  return b;
}

function run(bandDirectory,output) {
  fs.mkdirSync(output,{recursive:true});
  const body=literalBand(bandDirectory);
  const sources=Object.fromEntries([__filename,...Object.keys(require.cache).filter(p=>p.includes('3f95_'))]
    .map(p=>[path.basename(p),digest(fs.readFileSync(p))]));
  const stages=[];
  let parent=prefix.registered;
  for(const second of [false,true]) {
    const result=D.solve(body,second,second?stages[0].controls:null);
    const raw=coefficients(result.coefficients);
    const record={parent,field:digest(raw),accepted:result.report.accepted,
      observations:result.report.observations,columns:result.report.columns};
    if(record.field!==result.report.coefficientSHA)throw Error('first position archive mismatch');
    console.log(JSON.stringify({stage:'physical-position-fit',...record}));
    stages.push({controls:result.coefficients,record}); parent=record.field;
  }
  const mesh=(n,v,r,a)=>D.mesh(body,n,v,16,r,a,6,17);
  const start=stages[1].controls;
  const result=GN.guarded(mesh(96,25,.231,.113),mesh(96,30,.653,.667),
                          mesh(24,10,.091,.27),start,6,F,O);
  const hold=mesh(128,83,.318,.392);
  const before=F.score(hold,start,.31),after=F.score(hold,result.c,.31);
  const raw=coefficients(result.c),sha=digest(raw);
  const last={parent,field:sha,accepted:result.history.length-1,training:result.history,
              independent_before:before,independent_after:after};
  console.log(JSON.stringify({stage:'combined-physical-position-fit',...last}));
  fs.writeFileSync(path.join(output,'controls.f64le'),raw);
  const header=finite.write(finite.build(body,result.c,6,17),output,sha,prefix.registered,6,17);
  const record={schema:'R395-216-complete-position-replay-v1',original_band:prefix.registered,
    source_hashes:sources,stages:stages.map(s=>s.record).concat([last]),controls:sha,
    finite_field:header.sha256,phase:[0,Math.PI/2],mode:6,radial:17,curved:64,flat:48};
  fs.writeFileSync(path.join(output,'replay.json'),JSON.stringify(record)+'\n');
  return {body,stages,last:result.c,record};
}

if(require.main===module)run(...process.argv.slice(2));
module.exports={literalBand,run};
