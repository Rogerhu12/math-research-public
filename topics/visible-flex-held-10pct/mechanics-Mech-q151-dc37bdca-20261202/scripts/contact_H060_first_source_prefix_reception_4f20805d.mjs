import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';

export const sources = [
  {
    "path": "results/runs/47288469971/extension-1-contact-H020-fixed-out90-K24-M12-from-registered-G3-to-G5",
    "run_sha256": "5665202d9fa2113561430ba9bc9254cd7e3268edd697082b77d16bdf5afa2ac3",
    "artifact_id": 15837504516,
    "zip_bytes": 41484575,
    "zip_sha256": "93b023a60de5374801a62b9322841492293a3f23396674884d8a2d3043c6c417"
  },
  {
    "path": "results/runs/47288469971/extension-1-contact-H060-fixed-natural-path-after-positive-5deg-to35",
    "run_sha256": "3a6e2c107c8751a19a3d64d24859e5d0f033147158704dc635023418c23ba45f",
    "artifact_id": 15839311013,
    "zip_bytes": 563821,
    "zip_sha256": "ceadfeb24a62b467188034b33fd01ee136c8d3ae2d544b2ae68e72f23efc4088"
  }
];

export function receive(read, hash, reg = sources) {
  const fetch = (i, name) => {
    const run = runs[i];
    const file = read(reg[i].path + '/output/' + name);
    if (hash(file) !== run.outputs[name].sha256) throw Error('Different registered file ' + name);
    return JSON.parse(file);
  };
  const runs = reg.map(source => {
    const file = read(source.path + '/run.json');
    if (hash(file) !== source.run_sha256) throw Error('Different official producer');
    const run = JSON.parse(file);
    if (run.run_id !== '47288469971' || run.solver_step !== 'failure' ||
        run.source_sha !== 'b202f59832a9ed342999f79504f57e466426099b') throw Error('Different path source');
    return run;
  });
  const prefix = fetch(1, 'source_prefix_small.json');
  const history = fetch(1, 'source_path_progress.json');
  const h2 = fetch(0, 'progress.json');
  const m12 = fetch(0, 'ritz_summary.json');
  const obs = h2.observed;
  const unfinished = history.candidates['3/source_predecessor'];
  if (prefix.rows.length !== 3 || prefix.rows.some((row, i) => row.index !== i ||
      !row.positive_predecessor_chain || row.projected_inf > 2e-5) || unfinished.completed ||
      runs[1].outputs['path_objects/' + unfinished.state].npy_raw_payload_sha256['x.npy'] !== unfinished.x_sha256) throw Error('Different H060 chronological prefix');
  if (m12.fine_full_allowed !== 1809 || h2.rule !== 'g5t512' || !(obs.projected_inf > 2e-5) ||
      runs[0].outputs[h2.file].sha256 !== h2.state_sha256 || obs.x_sha256 !== h2.x_sha256 ||
      h2.model_contract.W_sha256 !== m12.target_frame_identity.W_sha256) throw Error('Different H020 M12 actual checkpoint');
  return {
    source: runs[0].source_sha, action_run: runs[0].run_id, official_archives: reg,
    h060_fixed_free: {
      chart: 'K24/M28 with the original F15 enrichment and 4113 allowed positions; fixed finger centers, upper average pose, free lower end',
      source_rule: 'g5t512', source_path_plan_sha256: prefix.run_plan_sha256,
      measured_rows: prefix.rows, unfinished_15deg_candidate: unfinished,
      saved_pointer_sha256: runs[1].outputs['source_path_progress.json'].sha256,
      interruption: fetch(1,'failure_small.json'), phase_enrichment_status: 'not tested in this archive'
    },
    h020_fixed_free_out90: {
      chart: 'K24/M12 with the original F15 enrichment, 1809 allowed positions, two zero finger travels',
      stationary: false, source_rule: h2.rule, saved_state: h2.file, saved_state_sha256: h2.state_sha256,
      physical_x_sha256: h2.x_sha256, travel_sha256: h2.d_sha256, saved_frame: m12.target_frame_identity,
      projected_inf: obs.projected_inf, projected_l2: obs.projected_l2, stage: m12.stage,
      prior_stationary_parent: m12.parent.artifact_id, native_M12_to_G5_prior_partial: m12.continuation.restart_artifact_id,
      interruption: fetch(0,'failure_small.json'), sampled_state_role: 'The recorded G5 iterate was short of stationarity. This archive supplies no adjacent-space equilibrium comparison.'
    },
    units: {theta_deg:'degree',finger_N:'N, each finger opening-axis reaction',torque_Nm:'N m, upper driven polar patch with the lower end free',
      total_potential_J:'J',membrane_J:'J',bending_J:'J'},
    scope: 'This compact reception checks official small source files and their registered member identities. Binary numerical payloads are checked by the production loader on the signed ZIP.'
  };
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const root = process.argv[2] || path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
  const data = receive(key => fs.readFileSync(path.join(root,key)), blob => createHash('sha256').update(blob).digest('hex'));
  process.stdout.write(JSON.stringify(data,null,2) + '\n');
}
