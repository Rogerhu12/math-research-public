import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan,data) {
  function check(test,where) {
    if (!test) throw Error('Inconsistent original source '+where);
  }
  const m = data.manifest;
  const args = m.job.args;
  check(Number(m.run_id) === plan.run_id && m.solver_step === 'success' &&
        m.script_sha256 === plan.reader_sha256 && args[args.indexOf('--plan-sha')+1] === plan.sources.reader_plan.sha256 &&
        args[args.indexOf('--plan')+1] === plan.sources.reader_plan.path,'reader');
  for (const [key,source] of Object.entries(plan.sources)) {
    if (key === 'manifest' || key === 'reader_plan') continue;
    const info = m.outputs[key];
    check(info && info.bytes === source.bytes && info.sha256 === source.sha256,key);
  }
  const replay = data['actual_45_material_row_replay.json'];
  check(Object.values(replay.predicates).every(Boolean) && replay.equal.original_coordinate_indices &&
        replay.numeric.model_size === 3009,'45 degree material frame');
  const header = 'iteration,source,gradient_l2_before,gradient_l2_after,alpha,energy_after_J,slope_Nmm,search,real_HVP_count,source_blocks,last_linear_residual_ratio,status,two_l2_reconstructions_absolute_difference';
  let totalSteps = 0, totalHVPs = 0, totalIncreases = 0;
  const controls = [];
  for (const degree of [45,60]) {
    const group = data[degree+'/four_saved_residuals_and_accepted_searches.json'];
    const archive = plan.archives.find(a=>a.id === group.archive.archive_id);
    check(archive && archive.name === group.archive.archive_name && archive.head === group.archive.source_commit &&
          archive.sha256 === group.archive.archive_sha256 && archive.bytes === group.archive.archive_bytes &&
          archive.run_id === group.archive.run_id && group.h_mm === 0.1 && group.degree === degree &&
          group.new_material_integrations === 0 && group.new_nonlinear_iterations === 0,degree);
    const indices = degree === 45 ? [0,3,4,5] : [0,2,3,4];
    check(Object.keys(group.controls).join(',') === indices.join(','),'original control list');
    for (const i of indices) {
      const prefix = degree+'/i'+String(i).padStart(2,'0')+'/';
      const s = data[prefix+'original_residual_and_search.json'];
      const q = s.actual_projection;
      const csv = prefix+'accepted_search.csv';
      check(JSON.stringify(s) === JSON.stringify(group.controls[i]) && s.control === i &&
            s.source === 'G3' && s.history_sha256 === plan.sources[csv].sha256 &&
            s.source_archive_sha256 === archive.sha256,'field and search '+prefix);
      check(s.original_G5_stationarity_measured === false && s.original_tolerance === 2e-5 &&
            q.projected_inf === q.retained_3001_inf && q.new_36_inf <= s.original_tolerance &&
            q.projected_l2 >= q.projected_inf && q.projected_inf > s.original_tolerance,'final force '+prefix);
      const lines = data[csv].trimEnd().split(/\r?\n/);
      check(lines.shift() === header,'CSV header');
      let previous = null, increases = 0, ratiosAboveOne = 0, hvps = 0;
      const ratios = [];
      for (const [j,line] of lines.entries()) {
        const c = line.split(',');
        const before = Number(c[2]), after = Number(c[3]), energy = Number(c[5]), ratio = Number(c[10]);
        check(c.length === 13 && Number(c[0]) === j && c[1] === 'G3' && Number(c[4]) === 1 &&
              c[7] === 'current_G3' && Number(c[8]) === 3 && Number(c[9]) === 984 &&
              Number(c[6]) < 0 && [before,after,energy,ratio].every(Number.isFinite),'step');
        if (previous) check(before === previous.after && energy <= previous.energy,'accepted order');
        if (after > before) increases++;
        if (ratio >= 1) ratiosAboveOne++;
        hvps += Number(c[8]);
        ratios.push(ratio);
        previous = {after,energy};
      }
      check(lines.length === s.accepted_search_counts.current_G3 && hvps === s.measured_HVPs &&
            previous.energy === s.energy_J && previous.after === q.projected_l2,'stop state');
      controls.push({degree,control:i,source:'G3',original_field:s.original_field,contract:s.contract,
        archive_id:archive.id,original_progress:s.original_progress,physical_field:s.physical_field,
        x_sha256:s.x_sha256,g_sha256:s.g_sha256,actual_projection:q,current_energy_J:s.energy_J,
        original_accepted_energy_change_J:s.accepted_energy_change_J,accepted_steps:lines.length,
        alpha:1,HVPs:hvps,steps_with_larger_projected_l2:increases,
        steps_with_linear_ratio_at_least_one:ratiosAboveOne,linear_residual_ratio:{
          min:Math.min(...ratios),max:Math.max(...ratios),last:ratios.at(-1)},
        original_tolerance:s.original_tolerance,G3_stationary:false,G5_stationarity_measured:false,
        accepted_search_history:plan.sources[csv]});
      totalSteps += lines.length;
      totalHVPs += hvps;
      totalIncreases += increases;
    }
  }
  check(totalSteps === 579 && totalHVPs === 1737,'accepted history count');
  return {h_mm:0.1,space:{physical:3045,fixed_directions:3037,retained:3001,added:36},
    original_reader:{run_id:plan.run_id,job_id:plan.job_id,source_commit:m.source_sha,
      manifest:plan.sources.manifest,plan:plan.sources.reader_plan,archives:plan.archives},
    original_material_row_replay_45:{source:plan.sources['actual_45_material_row_replay.json'],
      equal:replay.equal,numeric:replay.numeric,predicates:replay.predicates},measured_controls:controls.length,
    accepted_steps:totalSteps,HVPs:totalHVPs,steps_with_larger_projected_l2:totalIncreases,
    controls_passing_G3:0,controls_with_final_G5:0,new_equilibria:0,new_material_integrations:0,
    new_nonlinear_iterations:0,controls};
}

const base = process.argv[2] || '.';
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/H010_fixed45_and_60_eight_measured_saved_forces_and_accepted_search_steps_4f20805d.json'),'utf8'));
const data = Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => {
  const bytes = fs.readFileSync(path.join(base,source.path));
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256)
    throw Error('Changed original source '+source.path);
  return [key,source.path.endsWith('.csv') ? bytes.toString('utf8') : JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(plan,data),null,2)+'\n');
