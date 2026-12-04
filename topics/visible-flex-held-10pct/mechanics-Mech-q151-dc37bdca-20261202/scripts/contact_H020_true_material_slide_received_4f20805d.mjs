import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';

function summarize(reg,run,s,curve) {
  const require = (ok,message) => { if (!ok) throw Error(message); };
  require(run.run_id===reg.run&&run.source_sha===reg.source_sha&&run.case===reg.case&&
          run.script_sha256===reg.producer_sha256&&run.solver_step==='success'&&
          s.stage==='complete one-dimensional trial seed'&&s.old_release.run===reg.original_run&&
          s.original_x_sha256===reg.original_x_sha256&&s.original_free_pose_sha256===reg.original_pose_sha256&&
          s.complete_phase_curve.sha256===run.outputs[reg.csv].sha256,
          'Different actual registered polar release or material scan');
  const lines=curve.trim().split(/\r?\n/);
  const columns=lines.shift().split(',');
  const rows=lines.map(line=>Object.fromEntries(line.split(',').map((v,i)=>[columns[i],Number(v)])));
  require(rows.length===512&&rows.every((r,i)=>r.signed_512_step===i-256&&Object.values(r).every(Number.isFinite)),'Incomplete material circle');
  const start=s.downhill_path[0],seed=s.candidate;
  let last=start.total_J;
  for(let j=1;j<=-seed.step;j++){
    const r=rows[256-j];
    require(r.total_J<last&&Math.abs(r.total_J-s.downhill_path[j].total_J)<1.e-13,'Descending path mismatch');
    last=r.total_J;
  }
  require(seed.step===s.step_half_check.one_node_minimum_step&&seed.step===s.step_half_check.two_node_minimum_step&&
          rows[256+seed.step-1].total_J>last&&rows[256+seed.step+1].total_J>last&&Math.abs(last-seed.total_J)<1.e-13,
          'No sampled local basin of the registered signed slide');
  const angle=r=>Math.atan2(r.s_mm,r.c_mm)*90/Math.PI;
  return {schema:'q151-received-H020-physical-material-slip-v1',source:reg,
    old_actual:{release:'polar',held_first_cycle_index:144,actuated_yaw_deg:0,
      energy_J:start.total_J,membrane_J:start.membrane_J,bending_J:start.bending_J,two_pad_J:start.contact_J,
      amplitude_ratio:start.amplitude_ratio,body_material_harmonic_angle_deg:angle(start)},
    downhill_trial:{...seed,body_material_harmonic_angle_deg:angle(seed),delta_J:seed.total_J-start.total_J,
      percent_decrease:100*(start.total_J-seed.total_J)/start.total_J,
      previous_step_J:rows[257+seed.step].total_J,following_step_J:rows[255+seed.step].total_J,
      fingers:s.candidate_fingers,proper_registration:s.seed},
    direct_four_quadratures:Object.fromEntries(Object.entries(s.direct_rules).map(([name,r])=>[name,r.chosen_minus_zero_J])),
    signed_seven_offset_energy_replay_max_J:s.signed_seven_offsets_max_energy_delta_J,
    angular_steps:s.step_half_check,curve:s.complete_phase_curve,
    equilibrium_corrections:0,
    scope:'The field follows the actual body-registered material curve with both ends free and both world sphere centers fixed. The reported minimum is the first resolved basin on the sampled negative phase sequence. The remaining shell and world-pose gradients were not set to zero by this scan.'};
}

const dir=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const plan=process.argv[2],out=process.argv[3];
if(!plan||!out)throw Error('Expected registration JSON path and output JSON path');
const r=JSON.parse(readFileSync(plan));
function file(path,sha){const b=readFileSync(resolve(dir,path));if(createHash('sha256').update(b).digest('hex')!==sha)throw Error('Different signed file '+path);return b.toString('utf8');}
const run=JSON.parse(file(r.directory+'/run.json',r.receipt_sha256));
const s=JSON.parse(file(r.directory+'/output/'+r.summary,run.outputs[r.summary].sha256));
const csv=file(r.directory+'/output/'+r.csv,run.outputs[r.csv].sha256);
writeFileSync(out,JSON.stringify(summarize(r,run,s,csv),null,2)+'\n');
