import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';

const [base = '.'] = process.argv.slice(2);
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/held_60_degree_loads_from_the_256_measured_controls_4f20805d.json'),'utf8'));
function read(spec) {
  const body = fs.readFileSync(path.join(base,spec.path));
  if (body.length !== spec.bytes || createHash('sha256').update(body).digest('hex') !== spec.sha256)
    throw Error('Changed source '+spec.path);
  return JSON.parse(body);
}
function build(plan, inventory, documents) {
  const key = c => [c.thickness_mm,c.waist,c.lower_pole].join('/');
  const rows = new Map();
  for (const [i,spec] of plan.sources.entries()) {
    const input = documents[i];
    let records = input.cases || [input];
    for (const c of records) {
      let id = key(c);
      if (spec.fixture === 'H060-compliant-free' && c.case === 'contact-H060-soft-free-635-actual40-chronological-first-return') id = '0.6/compliant/free_yaw';
      if (spec.fixture === 'H060-fixed-free' && input.fixture === 'fixed-free' && c.h_mm === .6) id = '0.6/fixed/free_yaw';
      if (spec.fixture === 'H080-compliant-sync' && input.physical_model.fixture === 'H080-compliant-sync') id = '0.8/compliant/synchronous';
      const row = (c.accepted || c.nodes).find(v=>v.index===plan.index);
      if (!row) continue;
      const v = row.observed || {finger_N:row.open_N,upper_drive_torque_Nm:row.upper_Nm,
        lower_drive_torque_Nm:row.lower_Nm,drive_torque_Nm:row.drive_Nm};
      const step = row.source_step_sha256 || input.producer.registered_outputs['source_step_012.json'].sha256;
      const x = row.x || row.x_sha256, d = row.d || row.d_sha256;
      const g5 = row.material_gradient || row.G5_gradient_sha256 || row.stored.shell_gradient_raw;
      const loads = [...v.finger_N,v.upper_drive_torque_Nm,v.lower_drive_torque_Nm,v.drive_torque_Nm];
      if (rows.has(id) || Math.abs(row.theta_deg-plan.angle_deg)>1e-8 ||
          ![row.endpoint,row.source_predecessor].every(s=>/^path_objects\/[a-f0-9]{64}\.npz$/.test(s)) ||
          ![x,d,g5,step].every(s=>/^[a-f0-9]{64}$/.test(s)) || loads.length!==5 ||
          !loads.every(Number.isFinite) || Math.abs(loads[2]+loads[3]-loads[4])>1e-12)
        throw Error('Different accepted source or torques at '+id);
      rows.set(id,[...loads,row.endpoint,row.source_predecessor,x,d,g5,step,spec.path,spec.sha256]);
    }
  }
  if (inventory.accepted_case_control_pairs!==256 || inventory.cases.length!==16 || rows.size!==13)
    throw Error('Different source coverage');
  const out = [['thickness_mm','waist','lower_pole','last_measured_outgoing_deg','measured_at_60_deg',
    'plus_open_N','minus_open_N','upper_Nm','lower_Nm','total_Nm','endpoint','source_predecessor',
    'x_sha256','d_sha256','G5_gradient_sha256','source_step_sha256','source_path','source_sha256']];
  for (const c of inventory.cases) {
    const v=rows.get(key(c));
    if ((c.accepted_controls>plan.index)!==Boolean(v)) throw Error('Different extent '+key(c));
    out.push([c.thickness_mm,c.waist,c.lower_pole,c.through_outgoing_deg,Boolean(v),...(v||Array(13).fill(''))]);
  }
  return out.map(v=>v.join(',')).join('\n')+'\n';
}
process.stdout.write(build(plan, read(plan.inventory), plan.sources.map(read)));
