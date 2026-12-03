import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import assert from 'node:assert/strict';

export function receive(runText, pairText, incText, decText, previousText) {
  const hash = (s) => createHash('sha256').update(s).digest('hex');
  const run = JSON.parse(runText), pair = JSON.parse(pairText);
  const prev = JSON.parse(previousText);
  assert.equal(run.run_id, '47057163366');
  assert.equal(run.source_sha, '117174afec5679f54206d11ace3be1eae2eb7f20');
  assert.equal(hash(runText), 'ac75587d88b256e07c975a4ced34012ff3207cc588c6e5c4ba9808720e686a3f');
  assert.equal(hash(pairText), run.outputs['angular_pair_summary.json'].sha256);
  assert.equal(hash(previousText), run.outputs['previous_failure_small.json'].sha256);
  assert.equal(pair.driver_sha256, run.script_sha256);
  assert.equal(pair.strict_physical_driver_sha256,'98f2df37f7b7a23773708953c47c0be5d3e3b09c3a278818b0f5173a35821c73');
  const states = {};
  for (const [direction, text] of [['increasing',incText],['decreasing',decText]]) {
    const s=JSON.parse(text), src=s.angular_parent, rule=s.rules.g5t512, axis=s.targeted_angular_readback;
    const diff=s.source_final_same_field.axis_changes['g5t256-g5t512'];
    const signed=run.outputs[direction+'/summary.json'], ep=run.outputs[direction+'/'+rule.endpoint];
    assert.equal(hash(text),signed.sha256);
    assert.equal(signed.sha256,pair.states[direction].summary_sha256);
    assert.equal(s.detailed_result_sha256,run.outputs[direction+'/result.json'].sha256);
    assert.equal(pair.states[direction].exit_code,0);
    assert.equal(src.W_raw_sha256,src.prior_W_raw_sha256);
    assert.equal(s.stage,'complete');
    assert.equal(ep.npy_raw_payload_sha256['x.npy'], rule.final.x_sha256);
    const sorted=Object.entries(diff.values).map(([key,r])=>[key,r.relative_to_fine])
      .filter(([,v])=>v!==null).sort((a,b)=>b[1]-a[1]);
    states[direction] = {summary_sha256:signed.sha256,detailed_sha256:s.detailed_result_sha256,
      endpoint:direction+'/'+rule.endpoint,endpoint_sha256:ep.sha256,x_sha256:rule.final.x_sha256,
      same_prior_x:rule.final.x_sha256===src.prior_x_sha256,W_raw_sha256:src.W_raw_sha256,
      equilibrium_attempts:s.physical_equilibrium_attempts,stationary_and_proper:rule.stationary_and_proper,
      fine:rule.final,source_256_to_512:diff,
      worst_nonzero_denominator_item:sorted[0],reader_48x256_to_48x512:axis,
      prior_full_spectrum_at_G5t256:src.prior_G5t256_spectrum};
  }
  return {schema:'q151-held-F15-30deg-G5t512-two-returned-v1',run:run.run_id,
    job:144083382005,source_sha:run.source_sha,official_sha256:hash(runText),
    pair_sha256:hash(pairText),plan_sha256:pair.plan_sha256,artifact_id:15696870862,
    zip_sha256:'11f65a37bde6927838df845a2617d05d4a878b66bf3d81c10cfb2de2285e966e',zip_bytes:72720,
    recovery_sha256:pair.driver_sha256,strict_physical_sha256:pair.strict_physical_driver_sha256,
    prior_attempt_log_receipt:prev,states,
    scope:'Same two existing fixed-gap free-bottom h=0.6 mm states at 30 degrees on the K12/M8/F15 627-coordinate space. Both replay at G5t512. The K16 displacement audit uses these signed endpoints.'};
}

if (process.argv[1] && import.meta.url===new URL('file://'+path.resolve(process.argv[1])).href) {
  const base=process.argv[2], out=process.argv[3];
  const files=['run.json','output/angular_pair_summary.json','output/increasing/summary.json',
    'output/decreasing/summary.json','output/previous_failure_small.json'];
  if (!base || !out) throw Error('Pass the signed run directory and output JSON file');
  const result=receive(...files.map(f=>fs.readFileSync(path.join(base,f),'utf8')));
  fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
}
