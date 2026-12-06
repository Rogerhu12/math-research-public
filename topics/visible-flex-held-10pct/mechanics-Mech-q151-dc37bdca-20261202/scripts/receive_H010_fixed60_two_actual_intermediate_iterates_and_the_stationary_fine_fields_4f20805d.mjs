import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const planFile = 'parameters/H010_fixed60_two_actual_intermediate_iterates_and_the_stationary_fine_fields_4f20805d.json';

function check(ok, message) {
  if (!ok) throw new Error(message);
}
function hex(value) {
  return createHash('sha256').update(value).digest('hex');
}
function document(root, plan, entry) {
  let bytes;
  const ordinary = path.join(root, entry.path);
  if (fs.existsSync(ordinary)) {
    const resident = fs.readFileSync(ordinary);
    if (resident.length === entry.bytes && hex(resident) === entry.sha256) bytes = resident;
  }
  if (!bytes) bytes = execFileSync('git', ['-C', root, 'show', entry.source_commit + ':' + plan.repository_directory + '/' + entry.path], { maxBuffer: 100000 });
  check(bytes.length === entry.bytes && bytes.length < 100000 && hex(bytes) === entry.sha256, 'Unsigned source at ' + entry.path);
  return JSON.parse(bytes);
}
function compare(source, expected, key) {
  const rows = Object.fromEntries(expected.map(q => {
    const item = source[q];
    check(item && Number.isFinite(item.first) && Number.isFinite(item.second), 'Missing measured pair: ' + key + '/' + q);
    const difference = Math.abs(item.first - item.second);
    const relative = item.second === 0 ? null : difference / Math.abs(item.second);
    check(item.abs_difference === difference && item.relative_to_second === relative, 'Changed original absolute or relative difference: ' + q);
    if (relative !== null) check(item.passes_2pct === (relative <= 0.02), 'Different original acceptance for ' + q);
    return [q,{ first:item.first, second:item.second, absolute_difference:difference, relative_to_second:relative, within_two_percent:relative === null ? null : relative <= 0.02 }];
  }));
  const nonzero = Object.values(rows).filter(row => row.relative_to_second !== null);
  return { rows, passed:nonzero.filter(row => row.within_two_percent).length, tested_nonzero:nonzero.length };
}

function calculate(plan,read) {
  const manifest=read(plan.manifest);
  check(manifest.run_id===String(plan.run_id) && manifest.source_sha===plan.workflow_head && manifest.solver_step==='success','Different original field reader');
  const controls=plan.controls.map(target=>{
    const v=read(target.reading),fine=read(target.fine),mid=v.current,chosen=v.identity.controls[String(target.index)];
    const registration=manifest.outputs[target.reading.path.split('/').at(-1)];
    check(registration.bytes===target.reading.bytes && registration.sha256===target.reading.sha256,'Different signed reader output');
    check(v.degree===60 && v.h_mm===.1 && v.index===target.index && JSON.stringify(v.identity.dimensions)==='[2985,3009,3045]' && v.identity.fixed_C_S===3001,'Different test body or material spaces');
    check(v.original_x===chosen.legacy_x && v.target_C_mm===chosen.target.target_mm && v.fine_field.x_sha256===chosen.fine_x,'Changed original control');
    check(v.accepted_fine.ref===target.fine.source_commit && v.accepted_fine.path===target.fine.path && v.accepted_fine.sha256===target.fine.sha256 && v.accepted_fine.bytes===target.fine.bytes,'Different source of the fine field');
    check(!v.stationary && v.summary.stationary===false && v.summary.control===target.index && mid.iteration===80 && JSON.stringify(mid)===JSON.stringify(v.summary.current) && v.stage==='saved current intermediate field','Different saved intermediate iterate');
    check(v.source==='G3' && v.summary.current_source==='G3' && v.field_member.sha256===mid.sha256 && v.field_member.member.endsWith('/'+mid.member),'Different active intermediate field');
    const cursor=v.source_cursors.G3;
    check(cursor.available && cursor.done===328 && cursor.total===328 && cursor.gradient_sha256===mid.g_sha256 && cursor.member.member.endsWith('-'+mid.x_sha256+'.npz') && v.source_cursors.G5.available===false && v.source_cursors.G5.total===556,'Different intermediate source cursor');
    check(!('G3_to_G5' in v) && !('actual_3009_to_actual_3045' in v),'Unexpected accepted intermediate responses');
    check(fine.degree===60 && fine.h_mm===.1 && fine.target_C_mm===v.target_C_mm && fine.original_2985_parent.x_sha256===v.original_x && fine.source_stationarity && fine.full_3037_source_stationarity && fine.measured_fixed_directions===3037 && fine.physical_coefficients===3045,'Different fine control or constraints');
    check(fine.correction_iterations===target.fine_iteration && fine.actual_field.iteration===target.fine_iteration && JSON.stringify(fine.actual_field)===JSON.stringify(v.fine_field),'Different fine-field identity');
    const fineSources={};
    for(const [tag,count] of Object.entries({G3:328,G5:556})){
      const src=fine.measured_sources[tag],proof=src.current_force_provenance;
      check(src.qualified && src.stationarity_pass && src.projected_inf<=2e-5 && proof.coverage.blocks===count && proof.member.endsWith('-'+chosen.fine_x+'.npz'),'Incomplete fine source');
      const prior=v.original_sources[tag];
      check(prior.original_published_field===chosen.legacy_x && prior.embedded_3009_x===chosen.embedded_x && prior.retained_3009_gradient_sha256===chosen.gradient[tag],'Different initial material source');
      fineSources[tag]={projected_inf:src.projected_inf,projected_l2:src.projected_l2,blocks:count,member:proof.member,sha256:proof.sha256,gradient_sha256:proof.gradient_sha256};
    }
    const history=v.last_accepted.map(row=>({iteration:row.iteration,source:row.rule,accepted_step:row.step,energy_J:row.energy_J,real_Hessian_actions:row.real_actions.length,last_linear_residual_l2_ratio:row.real_actions.at(-1).remaining_linear_residual_l2_ratio}));
    check(history.at(-1).iteration===79 && history.at(-1).source==='G3','Different last measured line search');
    return {index:v.index,target_C_mm:v.target_C_mm,original_x:v.original_x,
      intermediate_3009:{stationary:false,allowed_directions:3001,field:mid,field_member:v.field_member,progress_member:v.progress_member,source_cursors:v.source_cursors,
        last_accepted_line_searches:history,source_comparison:null,comparison_to_3045:null},
      fine_3045:{stationary:true,allowed_directions:3037,field:fine.actual_field,sources:fineSources,
        six_principal_quantities:Object.fromEntries(plan.principal_quantities.map(q=>[q,fine.measured_sources.G5[q]])),
        G3_to_G5:compare(fine.between_two_integrations,plan.principal_quantities,'fine G3/G5'),
        G5_2985_to_3045:compare(fine.original_2985_to_3045.G5,plan.principal_quantities,'G5 2985/3045')},
      original_intermediate_archive:v.archive,original_intermediate_source:target.reading,original_fine_source:target.fine};
  });
  return {body:'H010',h_mm:0.1,degree:60,reader_manifest:plan.manifest,controls,new_equilibria:0,new_source_integrations:0};
}
export function receive(root) {
  const plan=JSON.parse(fs.readFileSync(path.join(root,planFile),'utf8'));
  return calculate(plan,entry=>document(root,plan,entry));
}
if (path.resolve(process.argv[1] || '') === fileURLToPath(import.meta.url)) {
  const root=path.resolve(process.argv[2] || '.');
  process.stdout.write(JSON.stringify(receive(root))+'\n');
}
