'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');

function reducedArms(hashRows) {
  const P = prelim(4096,768), all = P.cmp.flat();
  if (all.length !== 1666 || P.limbs.some((x,i)=>specs[i][2] <= .23)) throw Error('True arm cover or tip separation changed');
  const b = Math.max(...all.map(x=>x.r[1]));
  const maxDz = mul(point(2),point(b));
  const capAngle = mul(pi,unit(7,144));
  if (trig(capAngle)[0][0] <= div(maxDz,dec(3.4))[1]) throw Error('Uncovered chord elevation');
  let width = 0, rho = 0, site;
  for (let j=0;j<192;j++) {
    const direction=pol(mul(mul(pi,point(2)),unit(j,192)));
    for(let k=0;k<=7;k++){
      const [s,c]=trig(mul(pi,unit(k,144))), bounds=support(all,sv(direction,c),s);
      const upper=sub(point(bounds[1]),point(bounds[0]))[1];
      if(!k) rho=Math.max(rho,bounds[1]);
      if(upper>width){width=upper;site=[j,k];}
    }
  }
  const cA = trig(div(pi,point(192)))[1];
  const cover = sub(plus(cA,trig(div(pi,point(288)))[1]),one)[0];
  const Darm = Math.max(dec(3.4)[1],div(point(width),point(cover))[1]);
  const rhoArm = div(point(rho),cA)[1];
  if (rhoArm >= dec(2.197)[0]) throw Error('The original mixed bound cannot be tightened');
  const mixed = root(plus(sub(sq(dec(3.590)),sq(dec(2.197))),sq(point(rhoArm))))[1];
  const D = Math.max(Darm,mul(point(2),dec(1.737))[1],mixed);
  let separation=Infinity;
  for(let j=0;j<32;j++){
    const eta=mul(etaMax,cell(j,32)),rows=P.limbs.map((q,i)=>spatial(q.rows,frame2(P.cur,i,eta,P.f)));
    const a=support(rows[0],[one,zero],zero),b=support(rows[1],[one,zero],zero);
    separation=Math.min(separation,sub(point(a[0]),point(b[1]))[0]);
  }
  const x=pointInFrame(P.fr0[0],P.limbs[0].witness(19,-1));
  const y=pointInFrame(P.fr0[1],P.limbs[1].witness(72,-1));
  const exp=mag(sminus(x,y))[0];
  const moving=pointInFrame(P.fr0[0],P.limbs[0].witness(59,-1));
  const carried=holdXY(moving,P.fr0[1],P.fr1[1]),wr=mag(carried)[0];
  let heldArm=-Infinity,heldDir;
  for(let j=32;j<=52;j++){
    const e=pol(mul(pi,unit(j,72))),mx=Math.max(...P.cmp.map(z=>support(z,e,zero)[1]));
    const low=div(sub(dot(carried,e),point(mx)),mag(e))[0];
    if(low>heldArm){heldArm=low;heldDir=j;}
  }
  const hold=Math.min(heldArm,sub(point(wr),dec(1.737))[0]);
  const H=mul(plus(plus(plus(plus(dec(.115),dec(.24)),dec(.43)),dec(specs[1][2])),dec(.115)),trig(half(dec(1.45)))[1])[0];
  const r=dec(.105);
  const relHold=div(point(hold),point(D))[0], relE=div(sub(point(exp),point(D)),mul(point(2),point(D)))[0];
  const relH=div(point(H),point(D))[0], relReach=div(r,point(D))[0], kp=mul(r,dec(9.52))[1];
  return {tail_lengths:specs.map(x=>x[2]),arm_box_SHA256:hashRows(all),arm_section_boxes:all.length,
    azimuths:192,elevations:8,max_abs_z_upper:b,large_chord_sine_upper:div(maxDz,dec(3.4))[1],top_sine_lower:trig(capAngle)[0][0],
    nearest_direction_cos_lower:cover,maximum_width_upper:width,direction_indices:site,
    arm_diameter_upper:Darm,arm_rho_upper:rhoArm,nonarm_mix_using_old_envelope_upper:mixed,
    whole_initial_diameter_upper:D,full_phase_arm_separation_lower:separation,holding_diameter_lower:H,
    expanded_witness_distance_lower:exp,held_witness_radius_lower:wr,held_minus_all_arms_lower:heldArm,
    held_direction_pi_over_72:heldDir,held_minus_all_points_lower:hold,relative_held_lower:relHold,
    relative_quotient_lower:relE,relative_holding_patch_lower:relH,relative_reach_conditional_lower:relReach,
    curvature_times_reach_upper:kp};
}

const original = fs.readFileSync(path.join(__dirname,'2ecf-r327-material-curvature-two-arms.cjs'),'utf8');
const sha = text => crypto.createHash('sha256').update(text).digest('hex');
if (sha(original)!=='25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd') {
  throw Error('The original material and frame generator differs');
}
const entry = "if(typeof require==='function' && require.main===module){";
const oldArms = 'const specs=[[1.45,true,1.15],[1.45,true,1.05]];';
const newArms = 'const specs=[[1.45,true,.86],[1.45,true,.76]];';
if (original.split(entry).length!==2 || original.split(oldArms).length!==2) throw Error('Unexpected original source');
const body = original.split(entry)[0].replace(oldArms,newArms);
const execute = new Function('hashRows',body+'\nreturn ('+reducedArms.toString()+')(hashRows);');
const certificate = execute(rows=>sha(JSON.stringify(rows)));
const c=certificate;
if (!(c.full_phase_arm_separation_lower > .23 && c.holding_diameter_lower>1.2425 &&
      c.arm_rho_upper<2.016648 && c.arm_diameter_upper<3.490802 && c.whole_initial_diameter_upper<3.490802 &&
      c.held_minus_all_points_lower>.77335 && c.relative_held_lower>.22154 && c.relative_quotient_lower>.05038 &&
      c.relative_holding_patch_lower>.35593 && c.relative_reach_conditional_lower>.030079 &&
      c.curvature_times_reach_upper<1)) throw Error('A full new geometry or strong response budget failed');
const baseline = {
  "collar": "acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd",
  "port": "648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65",
  "frozen": "fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7",
  "seed": "34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859",
  "core": "aee81199e32c4442791e49fbbb3d5e8c45e53207b92d700b00973a5d8bf61e7b",
  "physical": "97d2d135fcd4318f8d0cdaa267ccd8e274b5d06d258370eaee653b74947eb6ad",
  "chart": "f8343af37d7f06d93abc1cd79de263a1a2ba47d225f155ae220bb6f9d6974c23"
};
const proof97d='738ffd5eccb8000ec29cabc012cf4f67093818cd8841696a779f12ce832fc27d';

function fileSHA(p) {
  const h=crypto.createHash('sha256'), fd=fs.openSync(p,'r'), buf=Buffer.alloc(1<<20);
  try { for(;;){const n=fs.readSync(fd,buf,0,buf.length,null);if(!n)break;h.update(buf.subarray(0,n));} }
  finally { fs.closeSync(fd); }
  return h.digest('hex');
}

function bind() {
  const index = process.argv.indexOf('--manifest');
  let fields = {...baseline}, ancestor=null, geometry=proof97d, shortReport=null, binding='R362 registered real parent in job 141560583290';
  if (index>=0) {
    const m=JSON.parse(fs.readFileSync(process.argv[index+1],'utf8'));
    fields={};
    for (const role of [...Object.keys(baseline), ...(m.files.background ? ['background'] : [])]) {
      fields[role]=fileSHA(m.files[role]);
      if(fields[role]!==m.sha256[role]) throw Error('Actual file mismatch: '+role);
    }
    if (m.exact_nest_parent) {
      ancestor=fileSHA(m.exact_nest_parent);
      if(ancestor!==m.exact_nest_parent_sha256) throw Error('Different exact refinement ancestor');
    }
    geometry=fileSHA(m.terminal_geometry_path);
    const report=JSON.parse(fs.readFileSync(m.terminal_geometry_path,'utf8'));
    if(geometry!==m.terminal_whole_geometry || report.remaining!==0 ||
       JSON.stringify(report.checkedAxis)!=='[0,1]' || report.overlapSHA!==fields.physical ||
       (report.frozenSpatialCorrectionSHA||null)!==(fields.background||null) ||
       JSON.stringify(report.actual_inputs.slice(0,3))!==JSON.stringify([fields.collar,fields.port,fields.seed])) {
      throw Error('Actual complete bridge geometry and member files differ');
    }
    const registeredCurrent='11bf99757c4fa8a7d6411d6e4d51e2605d65418576cce4d998c45cad9e2178da';
    const registeredFourth='9126b160b7447fd5faf2d3ef86f1daa8bcaf2c2dbbe2595c35aaec5a5930b9bb';
    const newSource='3c0eea0822969f044b47e84da770b3b7314af1098f33d2e6ad7abf62ad0fbf2c';
    const newArmProof=Object.hasOwn(report,'reduced_arm_proof_source');
    if(newArmProof){
      const g=report.short_arm_exact_gates;
      if(report.reduced_arm_proof_source!==newSource || fileSHA(path.join(__dirname,'3f95_strong_reduced_arm_geometry.py'))!==newSource ||
         report.reduced_arm_model!==sha(body) || report.registered_chart!==fields.chart ||
         !g || g.absolute_reach!==.105 || g.absolute_principal_curvature!==9.52 || g.support!==.115 ||
         g.maximum_nonarm_norm!==1.737 || g.maximum_mixed_using_horizontal_radius_2_197!==3.590 ||
         g.minimum_outer_height!==.348 || g.compact_complete_diameter!==3.490802) throw Error('Different shortened-arm physical gates');
      shortReport=report;
    }
    if (fileSHA(path.join(__dirname,'3f95_strong_99958_current_geometry.py'))!==registeredCurrent ||
        report.geometry_consumer!==registeredCurrent || report.reach_budget!==(newArmProof ? .105 : .113) || report.diameter_budget!==(newArmProof ? 3.490802 : 3.759) ||
        report.collarSHA!==fields.collar || report.portSHA!==fields.port || report.seedSHA!==fields.seed ||
        report.localSHA!==fields.core || report.actual_inputs[3]!=='d8930728430b9e3bef602662c28fb5cec1fef3e61edae5fccffde1f453971e19' ||
        (report.exact_nest_ancestor||null)!==ancestor || m.physical_sha!==fields.physical ||
        m.chart_sha!==fields.chart || m.frozen!==fields.frozen) {
      throw Error('The registered full consumer, actual core/nesting, canonical marking or size gates differ');
    }
    if(fields.background && (report.fullPhysicalGroupSHA!==fields.physical ||
        report.fourthGroupConsumerSHA!==registeredFourth || fileSHA(path.join(__dirname,'3f95_strong_99958_full_group.py'))!==registeredFourth)) {
      throw Error('Different frozen fourth-group physical consumer');
    }
    if(fields.collar!==baseline.collar || fields.port!==baseline.port || fields.frozen!==baseline.frozen || fields.chart!==baseline.chart) {
      throw Error('This theorem uses the registered acd211/M15/fda33 problem with the positive f834 chart');
    }
    // The earlier interval summary stores no kappa option. Its actual production
    // fixes 8.84 in source. Bind its accepted field and proof to that call site.
    if (geometry===proof97d) {
      if (Object.keys(fields).length!==7 || ancestor!==null ||
          Object.keys(baseline).some(k=>fields[k]!==baseline[k])) throw Error('97d receipt bound to another actual field');
    } else if(!newArmProof) {
      const ix=process.argv.indexOf('--original-run-log');
      if(ix<0) throw Error('A different old receipt needs its original accepted production control log');
      const producer='c0a95ad6ea047c631994ae3978a13f0068307e3fd3646a0976e43f5ba5474cfc';
      if(fileSHA(path.join(__dirname,'3f95_strong_99958_sobolev_continuation.py'))!==producer) throw Error('Changed actual eight-point-eight-four production');
      let accepted=false,proof=false;
      for(const line of fs.readFileSync(process.argv[ix+1],'utf8').split(/\r?\n/)){
        const off=line.indexOf('{'); if(off<0)continue;
        let row; try{row=JSON.parse(line.slice(off));}catch{continue;}
        if(row.stage==='Sobolev-true-accepted-field' && row.position===fields.physical && row.geometry===geometry &&
           row.frozen===fields.frozen && row.chart===fields.chart && row.source===producer &&
           (row.frozen_spatial_group||null)===(fields.background||null) && (row.exact_nest_parent||null)===ancestor) accepted=true;
        if(row.stage==='Sobolev-real-entire-geometry' && row.field===fields.physical && row.receipt===geometry && row.whole===true)proof=true;
      }
      if(!accepted || !proof) throw Error('No matching recorded physical step and its whole proof at the registered curvature bound');
    }
    binding='verified actual files, the registered positive chart, physical source gates and its complete geometry receipt';
  }
  const metric={schema:'R327-short-straight-sections-complete-fixed-g-v1',central_and_arms:sha(body),
    arms_terminal_arclengths:['0.86','0.76'],
    nonarm_definition:'R327 central belt; R334 quartic sleeve f=1+10s^4; R362 arithmetic 181-ring reference and both endpoint germs; R329 filled disk target a^2[(1+w^2)dR^2+R^2du^2] outside the flat R<=Rc disk, a=0.5',
    collar:fields.collar,corrected_disk_port:fields.port,frozen_reference:fields.frozen,phase:['1.035','0']};
  const image={schema:'R327-short-straight-sections-actual-closed-family-v1',complete_metric:sha(JSON.stringify(metric)),
    seed:fields.seed,core:fields.core,physical:fields.physical,chart:fields.chart,background:fields.background||null,exact_nest_parent:ancestor};
  if(shortReport && (shortReport.complete_fixed_metric!==image.complete_metric || shortReport.complete_family!==sha(JSON.stringify(image)))) throw Error("Different complete marked family in the new geometry receipt");
  return {binding,geometry_receipt:geometry,complete_metric:metric,complete_metric_SHA256:image.complete_metric,
    complete_family:image,complete_family_SHA256:sha(JSON.stringify(image))};
}

console.log(JSON.stringify({...bind(),original_source_sha256:sha(original),arm_model_sha256:sha(body),
  nonarm_hypotheses:{norm_upper:1.737,mixed_using_R327_rho:3.590,full_phase_outer_min_abs_z:.348},
  new_nonarm_curvature_budget:9.52,new_absolute_reach_budget:.105,...certificate}));
