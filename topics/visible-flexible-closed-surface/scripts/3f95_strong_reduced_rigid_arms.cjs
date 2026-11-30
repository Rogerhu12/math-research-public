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
  let fields = {...baseline}, ancestor=null, geometry=proof97d, binding='R362 registered real parent in job 141560583290';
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
    if(fields.collar!==baseline.collar || fields.port!==baseline.port || fields.frozen!==baseline.frozen) {
      throw Error('This narrow theorem binds exactly the registered acd211/M15/fda33 fixed nonarm input');
    }
    binding='verified live input archives and matching whole bridge receipt';
  }
  const metric={schema:'R327-short-straight-sections-complete-fixed-g-v1',central_and_arms:sha(body),
    arms_terminal_arclengths:['0.86','0.76'],
    nonarm_definition:'R362 R327 material coordinate; R339 quartic cuff, arithmetic 181-ring target with endpoint germ repair, flat R329 disks',
    collar:fields.collar,corrected_disk_port:fields.port,frozen_reference:fields.frozen,phase:['1.035','0']};
  const image={schema:'R327-short-straight-sections-actual-closed-family-v1',complete_metric:sha(JSON.stringify(metric)),
    seed:fields.seed,core:fields.core,physical:fields.physical,chart:fields.chart,background:fields.background||null,exact_nest_parent:ancestor};
  return {binding,geometry_receipt:geometry,complete_metric:metric,complete_metric_SHA256:image.complete_metric,
    complete_family:image,complete_family_SHA256:sha(JSON.stringify(image))};
}

console.log(JSON.stringify({...bind(),original_source_sha256:sha(original),arm_model_sha256:sha(body),
  nonarm_hypotheses:{norm_upper:1.737,mixed_using_R327_rho:3.590,full_phase_outer_min_abs_z:.348},
  new_nonarm_curvature_budget:9.52,new_absolute_reach_budget:.105,...certificate}));
