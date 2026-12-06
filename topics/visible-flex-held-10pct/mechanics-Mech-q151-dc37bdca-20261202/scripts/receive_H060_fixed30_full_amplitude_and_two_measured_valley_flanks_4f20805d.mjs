import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const require = (ok, message) => { if (!ok) throw new Error(message); };
const primary = ['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
const metrics = [...primary,'C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','maximum_surface_abs'];
const ruleBlocks = {G3:328,G5:556};
const same = (a,b) => JSON.stringify(a) === JSON.stringify(b);

function comparison(first, second, original) {
  const delta=Math.abs(first-second), relative=second===0 ? null : delta/Math.abs(second);
  require(Number.isFinite(first) && Number.isFinite(second) &&
    original.first===first && original.second===second && original.abs_difference===delta &&
    original.relative_to_second===relative && original.zero_denominator===(second===0) &&
    original.passes_2pct===(relative===null ? delta===0 : relative<=.02),'Different measured comparison');
  return original;
}


function cursorHash(count) {
  const raw=Buffer.alloc(8);
  raw.writeBigInt64LE(BigInt(count));
  return sha(raw);
}

function numericField(manifest, field) {
  const member=manifest.outputs[field.member];
  require(member.sha256===field.npz_sha256 && member.npy_raw_payload_sha256['x.npy']===field.x_sha256,
          'Different archived field or coefficient vector');
}

export function receive(plan, docs) {
  const {summary, identity, prior, manifest, pending}=docs;
  const inp=identity.inputs;
  require(manifest.source_sha===plan.archive.source_commit && Number(manifest.run_id)===plan.archive.run_id &&
    manifest.solver_step==='success' && plan.archive.archive_name.endsWith(manifest.case) &&
    inp.h_mm===.6 && inp.degree===30 && inp.physical===3009 && inp.fixed_directions===3001 &&
    inp.source_rules[0].order===3 && inp.source_rules[1].order===5 && prior.source_contract===summary.contract &&
    identity.contract===summary.contract && Object.keys(inp.original_fields).length===23 &&
    summary.input_count===25 && same(summary.new_controls,[11,13,0]) && same(summary.pending,[11]) &&
    same(Object.keys(summary.results),['0','13']) && summary.original_parent_chain_preserved,
    'Different registered H.6 fixed-amplitude response');
  const counts={primary:{source:0,space:0,total:0},all:{source:0,space:0,total:0}};
  const controls={};
  for (const [i,document] of [[0,docs.full],[13,docs.low]]) {
    const b=docs['base'+i], f=document.field, row=summary.results[i];
    require(b.contract===identity.contract && !b.stationary && same(document.parent,b.parent) &&
      same(inp.original_fields[i],[b.parent.field.x_sha256,b.parent.sha256]) &&
      document.controls.target_mm===b.fixed_target_mm && document.degree===30 && row.C===b.fixed_target_mm &&
      document.source_stationarity_pass && document.source_G3_status==='G3_assessed' &&
      !document.same_original_x && row.x===f.x_sha256 && row.iterations===document.G3_correction_iterations &&
      row.iterations===f.iteration && row.sha256===plan.sources[i===0?'full':'low'].sha256 &&
      document.G3_correction_used_saved_initial_old_and_canonical_forces,'Different control or parent at '+i);
    numericField(manifest,f);
    for (const [tag,blocks] of Object.entries(ruleBlocks)) {
      const s=document.source[tag], a=s.archive, n=manifest.outputs[a.file];
      require(b.source[tag].archive.joined_gradient_sha256===prior.completed_sources[tag].complete_joined_gradient_sha256[i] &&
        a.field_sha256===f.x_sha256 && s.constraint_pose_pass && s.all_three_stationarity_pass &&
        Math.max(s.projected_inf,s.legacy_L2_retained_projected_inf,s.canonical_fixed_projected_inf)<=s.stationarity_gate &&
        a.blocks===blocks && a.sha256===n.sha256 && n.npy_raw_payload_sha256['done.npy']===cursorHash(blocks) &&
        n.npy_raw_payload_sha256['gradient.npy']===a.joined_gradient_sha256 &&
        n.npy_raw_payload_sha256['canonical.npy']===a.canonical_gradient_sha256,'Different deformed source '+i+' '+tag);
    }
    const source={}, space={};
    for (const key of metrics) {
      const sg=document.source_rules_observables[key], mg=document.old_to_new_at_G5[key];
      source[key]=comparison(document.source.G3[key],document.source.G5[key],sg);
      space[key]=comparison(mg.first,document.source.G5[key],mg);
      for (const which of primary.includes(key)?['primary','all']:['all']) {
        counts[which].source+=Number(sg.passes_2pct);
        counts[which].space+=Number(mg.passes_2pct);
        counts[which].total++;
      }
    }
    controls[i]={C_mm:row.C,contract:document.contract,parent:document.parent,field:f,
      G3_iterations:row.iterations,source:document.source,G3_to_G5:source,space_2985_to_3009_G5:space};
  }
  const i11=docs.base11, prefix='fields/i11/source/';
  const part=Object.entries(manifest.outputs).filter(([p,v])=>p.startsWith(prefix) &&
    p.endsWith('/physical.npz') && v.npy_raw_payload_sha256['done.npy']===cursorHash(536));
  require(part.length===1 && same(i11.parent,pending.original) && i11.contract===identity.contract &&
    same(inp.original_fields[11],[i11.parent.field.x_sha256,i11.parent.sha256]) &&
    pending.status==='G3_assessed' && pending.G3_valid && pending.G3.stationarity_pass &&
    pending.history.at(-1).iteration===pending.field.iteration && pending.history.at(-1).full_inf===pending.G3.projected_inf &&
    pending.continued_numeric_budgets.some(v=>v.iteration===80 &&
      v.x_sha256===prior.targeted_peak_and_valley_controls[11].last_correction.field.x_sha256) &&
    !('fields/i11/result.json' in manifest.outputs) && summary.stopped[11].endsWith('block 536'),
    'Different partial G5 integration for i11');
  numericField(manifest,pending.field);
  const [file,npz]=part[0], m=summary.existing_joint_midpoint.row, l=controls[13], pair=summary.stationary_positive_adjacent_samples;
  const dU=l.source.G5.total_J-m.responses.total_J.joint_G5;
  const secant=1000*dU/(l.C_mm-m.C_mm);
  require(pair.length===1 && same(pair[0].i_from_full,[12,13]) &&
    same(pair[0].G5_endpoint_force_N,[m.responses.C_reaction_N.joint_G5,l.source.G5.C_reaction_N]) &&
    pair[0].G5_energy_change_J===dU && pair[0].G5_energy_secant_N===secant,'Different measured valley interval');
  return {shell:'H060',h_mm:inp.h_mm,degree:inp.degree,material_spaces:prior.material_spaces,
    fixed_directions:inp.fixed_directions,natural_reference:inp.joined_reference,
    selected:summary.new_controls,accepted:[0,13],counts,primary_metrics:primary,controls,
    pending_i11:{fixed_C_mm:i11.fixed_target_mm,contract:pending.contract,parent:pending.original,field:pending.field,
      G3:pending.G3,G5:{file,archive_member_sha256:npz.sha256,bytes:npz.bytes,saved_blocks:536,
        total_blocks:556,remaining_blocks:20,npy_raw_payload_sha256:npz.npy_raw_payload_sha256}},
    existing_midpoint:summary.existing_joint_midpoint,measured_positive_interval:pair[0],zero_endpoint:summary.original_zero,
    continuation_between_distinct_C:summary.corrected_path_continuation_between_distinct_C_established,
    archive:plan.archive};
}

function main() {
  const [planPath,destination]=process.argv.slice(2);
  const base=process.cwd(), plan=JSON.parse(fs.readFileSync(planPath,'utf8')), docs={};
  for(const [key,item] of Object.entries(plan.sources)) {
    let raw;
    if(fs.existsSync(path.join(base,item.path))) raw=fs.readFileSync(path.join(base,item.path));
    else raw=execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
    require(raw.length===item.bytes && sha(raw)===item.sha256,'Different original document '+key);
    docs[key]=JSON.parse(raw);
  }
  fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url) main();
