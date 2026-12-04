import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { pathToFileURL } from 'node:url';

function check(value, message) {
  if (!value) throw new Error(message);
}

export function receive(plan, read, hash) {
  function packet(p) {
    const bytes = read(p.directory+'/run.json');
    const run = JSON.parse(bytes);
    check(hash(bytes)===p.manifest_sha256 && Number(run.run_id)===p.run_id &&
      run.source_sha===p.producer && p.directory.endsWith('extension-1-'+run.case),'Changed producer');
    function member(name) {
      const raw=read(p.directory+'/output/'+name);
      check(hash(raw)===run.outputs[name].sha256,'Changed physical member '+name);
      return JSON.parse(raw);
    }
    return {run,member};
  }
  const p=plan.seven_source_peaks;
  const peaks=packet(p);
  const small=peaks.member(p.summary_member), result=peaks.member(p.result_member);
  const labels=['H150_h040-a0-i03','H150_h040-a0-i04','H150_h040-a0-i05','H150_h040-a0-i06',
    'H150_h080-a0-i04','H150_h080-a0-i05','H150_h080-a0-i06'];
  check(small.result_sha256===peaks.run.outputs[p.result_member].sha256 && result.complete &&
    small.field_count===7 && result.physical_blocks===1110 && result.new_equilibria===0 &&
    result.new_Hessians===0 && result.new_energies===0 &&
    result.old_full_domain_samples_reused===256 && result.new_azimuths===256 &&
    Object.keys(result.points).sort().join()===labels.join(), 'Incomplete 512-azimuth readback');
  const points={};
  for (const name of labels) {
    const z=result.points[name];
    check(z.actual_128_256_relative>.02 && z.source_traces.length===4,'Incorrect prior source gate or trace set');
    for (const k of ['source_G5_sampled_peak','G5_plus_exact_traces']) {
      const v=z[k];
      check(Math.abs(v.fine-v.coarse)===v.absolute_difference &&
        (v.absolute_difference<=.02*Math.abs(v.fine))===v.passes_2pct,'Inconsistent peak comparison');
    }
    points[name]={x_sha256:z.field.x_sha256,prior_128_to_256_relative:z.actual_128_256_relative,
      G5_nodes:z.source_G5_sampled_peak,G5_nodes_and_four_traces:z.G5_plus_exact_traces};
  }
  check(small.passed_sampling_2pct===Object.values(points).filter(k=>k.G5_nodes_and_four_traces.passes_2pct).length,
    'Incorrect count of qualified peaks');
  const prior=plan.D150_actual_terminal_state;
  const d=packet(prior);
  const stop=d.member('incomplete.json'), stage=d.member('D150_zero_physical_source.json');
  const fig=d.member('D150_five_curve_plot_stage.json');
  check(stop.status==='time_budget' && stage.entry_sha256===d.run.script_sha256 &&
    fig.status==='complete' && fig.joined_zero_endpoints_in_figure===0 && fig.positive_controls===120 &&
    fig.png_sha256===d.run.outputs[fig.figure].sha256 && fig.png_bytes===d.run.outputs[fig.figure].bytes &&
    !Object.hasOwn(d.run.outputs,'five_zero_connections.json') && !Object.keys(d.run.outputs).some(x=>x.startsWith('G5/')),
    'Different zero-end checkpoint or plot');
  const states={};
  for (const degree of [0,30,45,60,90]) {
    const filename='points/a'+degree+'/progress.json', z=d.member(filename), f=z.field;
    check(d.run.outputs[f.member].sha256===f.npz_sha256 &&
      d.run.outputs[f.member].npy_raw_payload_sha256['x.npy']===f.x_sha256 &&
      z.history.at(-1).iteration===f.iteration, 'Invalid field archive or iteration');
    states[degree]={member:filename,sha256:d.run.outputs[filename].sha256,status:z.status,
      field:f, last_actual_step:z.history.at(-1),G3_qualified:z.G3_valid===true};
  }
  check([0,30,45,60].every(t=>states[t].status==='G3_assessed' && states[t].G3_qualified) &&
    states[90].status==='correcting' && states[90].field.iteration===13,'Wrong unfinished physical state');
  return {seven_measured_midplane_peaks:{...p,full_domain_new_odd_blocks:1110,points,
    passed_with_traces:small.passed_sampling_2pct,new_equilibria:0,new_Hessians:0,new_energies:0},
    D150_zero_connections:{...prior,states,independent_stop:stop,completed_two_rule_connections:0,
    signed_unconnected_120_point_figure:fig,physical_solver_sha256:stage.solver_sha256}};
}

if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  const [base,planFile,out]=process.argv.slice(2);
  const plan=JSON.parse(fs.readFileSync(planFile,'utf8'));
  const hash=v=>crypto.createHash('sha256').update(v).digest('hex');
  const result=receive(plan,f=>fs.readFileSync(path.join(base,f),'utf8'),hash);
  fs.mkdirSync(path.dirname(out),{recursive:true});
  fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
}
