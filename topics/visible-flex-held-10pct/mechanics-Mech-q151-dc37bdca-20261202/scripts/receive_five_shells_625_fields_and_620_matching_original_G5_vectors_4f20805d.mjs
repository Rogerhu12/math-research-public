import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

function build(plan, docs) {
  const before=docs[plan.prior], read=docs[plan.readback], request=docs[plan.registration], manifest=docs[plan.manifest];
  const old=before.numerical_arrays, sourceArchive=before.stored_numerical_archive;
  for (const binding of [request.prior_numerical_archive,read.original_numerical_archive]) {
    if (binding.id!==sourceArchive.artifact_id || binding.bytes!==sourceArchive.bytes || binding.sha256!==sourceArchive.sha256) {
      throw Error('Different archive containing the original retained fields');
    }
  }
  if (old.coefficients!==625 || old.original_ZIP_fields!==620 || old.analytic_natural_A!==5 || old.same_x_G5!==610 || old.same_x_G3!==25 ||
      before.original_archives_read!==23 || before.original_G5_not_located_at_this_read.length!==10 ||
      read.original_G5_before!==610 || read.additional_same_x_G5!==10 || read.original_G5_total!==620 || read.original_G3_total!==25 ||
      read.original_coefficient_controls!==625 || read.analytic_natural_A!==5 || read.fields.length!==10 ||
      read.new_source_integrations!==0 || read.new_equilibria!==0 || read.numerical_member!=='ten_original_terminal_G5_gradients.npz' ||
      manifest.solver_step!=='success' || Number(manifest.run_id)!==plan.terminal_archive.run_id || manifest.case!==plan.terminal_archive.case) {
    throw Error('Different terminal preservation run or inventory');
  }
  const saved=manifest.outputs[read.numerical_member];
  if (saved.bytes!==read.numerical_bytes || saved.sha256!==read.numerical_sha256) throw Error('Different registered supplemental member');
  const shards=new Map(before.original_source_shards.map(v=>[v.source_archive_id,v]));
  const expected=new Map(request.archives.flatMap(archive=>archive.fields.map(field=>[archive.body+'/'+field.degree,{archive,field}])));
  const counts=JSON.parse(JSON.stringify(before.by_body_and_degree)), finishes=[];
  if (expected.size!==10) throw Error('Different number of requested terminal points');
  for (const [row,v] of read.fields.entries()) {
    const key=v.body+'/'+v.degree, target=expected.get(key);
    if (!target) throw Error('Unexpected recovered field '+key);
    expected.delete(key);
    const {archive,field}=target, shard=shards.get(archive.archive_id);
    if (v.control_index!==24 || v.original_archive_id!==archive.archive_id || v.source_identity!==archive.source_identity ||
        v.x_sha256!==field.x_sha256 || v.connection_sha256!==field.connection_sha256 || v.source.member!==field.block_member ||
        v.source.blocks!==556 || v.source.member_sha256!==field.block_sha256 || v.source.gradient_sha256!==field.gradient_sha256 ||
        v.retained_shard!==shard.member || v.retained_shard_sha256!==shard.sha256 || !Number.isInteger(v.retained_shard_row) ||
        v.retained_shard_row<0 || v.retained_shard_row>=shard.numerical_fields ||
        ![v.measured_i23_parent_sha256,v.common_zero_x_sha256].every(s=>/^[0-9a-f]{64}$/.test(s)) ||
        ![v.projected_inf,v.membrane_J,v.bending_J].every(Number.isFinite)) throw Error('Different original source at '+key);
    counts[v.body][v.degree].same_x_G5++;
    finishes.push({body:v.body,degree:v.degree,i:24,supplemental_row:row,original_archive_id:archive.archive_id,
      x_sha256:v.x_sha256,i23_parent_sha256:v.measured_i23_parent_sha256,retained_shard:shard.member,retained_shard_row:v.retained_shard_row,
      G5_source_member:v.source.member,G5_vector_sha256:v.source.gradient_sha256,projected_inf:v.projected_inf,membrane_J:v.membrane_J,bending_J:v.bending_J});
  }
  if (expected.size || !Object.values(counts).every(body=>Object.values(body).every(c=>c.same_x_G5===c.original_ZIP_fields&&c.same_x_G3===1))) {
    throw Error('Unclosed original source field');
  }
  return {schema:plan.schema,source_commit:plan.source_commit,prior:plan.prior,original_terminal_readback:plan.readback,original_terminal_registration:plan.registration,
    original_coefficient_and_gradient_archive:before.stored_numerical_archive,supplemental_terminal_archive:plan.terminal_archive,
    supplemental_member:{name:read.numerical_member,bytes:saved.bytes,sha256:saved.sha256},original_archives_read:23,controls_per_curve:25,
    original_source_gradient_dimension:2985,numerical_arrays:{coefficients:625,analytic_natural_A:5,original_ZIP_fields:620,same_x_G3:25,same_x_G5:620},
    by_body_and_degree:counts,terminal_fields:finishes,additional_equilibria:0,additional_source_integrations:0,scope:plan.scope};
}

const [root,parameters,output]=process.argv.slice(2), plan=JSON.parse(readFileSync(parameters,'utf8')), docs={};
for (const [path,want] of Object.entries(plan.inputs)) {
  const raw=readFileSync(resolve(root,path));
  if (raw.length!==want.bytes || createHash('sha256').update(raw).digest('hex')!==want.sha256) throw Error('Different source '+path);
  docs[path]=JSON.parse(raw.toString('utf8'));
}
writeFileSync(output,JSON.stringify(build(plan,docs),null,2)+'\n');
