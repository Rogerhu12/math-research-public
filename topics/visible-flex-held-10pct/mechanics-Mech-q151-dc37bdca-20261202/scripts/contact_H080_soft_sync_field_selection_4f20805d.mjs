/** Regenerate the six original held control registrations from the four published #49 text members. */
import {readFileSync,writeFileSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {createHash} from 'node:crypto';
const sourceDirectory="results/runs/47136847566/extension-1-contact-H080-compliant-free-270-source-and-actual-K24-pair/output/held_h080cs/contact-h080-compliant-sync-L2";
const identities={
  "compact": [
    "contact_held_complete_curve_small.csv",
    "5a9246ba74b492157d6b2ecfaf905f5e3c0bb69ba4e1575499f9d26b0c0cf18b"
  ],
  "summary": [
    "contact_held_complete_small.json",
    "6e7a6eef5103348a69f15e92114554c56b0d0dcaa3dee2a490287f46204c0dc5"
  ],
  "physical": [
    "held_physical_loaded.csv",
    "851c9a4dd0fc89652752a1d425301a3d572fd3f6fa93a006ef1055939559f01b"
  ],
  "measured": [
    "held_physical_readback.json",
    "0b9115fac3e1cd9591edd37c8e146793bb91c9ff1894953863bd11da8a3a66bf"
  ]
};
function check(value,message) { if (!value) throw Error(message); }

// The compact curves quote list-valued diagnostics. Each CSV record occupies one physical line.
function csvRows(source) {
  const lines = source.trimEnd().split(/\r?\n/);
  function columns(line) {
    const result = [];
    let cell = '', quoted = false;
    for (let i = 0; i < line.length; i++) {
      const c = line[i];
      if (c === '"') {
        if (quoted && line[i + 1] === '"') { cell += '"'; i++; }
        else quoted = !quoted;
      } else if (c === ',' && !quoted) { result.push(cell); cell = ''; }
      else cell += c;
    }
    check(!quoted, 'Incomplete CSV record');
    result.push(cell);
    return result;
  }
  const head = columns(lines.shift());
  return lines.map(line => {
    const values = columns(line);
    check(values.length === head.length, 'Incorrect CSV field count');
    return Object.fromEntries(head.map((name,i) => [name,values[i]]));
  });
}
function choose(source, shaText, shaPair) {
  for (const [key,[name,hash]] of Object.entries(identities))
    check(shaText(source[key]) === hash, 'Changed official member ' + name);
  const report=JSON.parse(source.measured), summary=JSON.parse(source.summary);
  const loaded=csvRows(source.compact).filter(row => row.group === 'loaded');
  const physical=csvRows(source.physical);
  check(loaded.length === 145 && physical.length === 145 && report.counts.loaded.count === 145, 'Incomplete native cycle');
  check(report.table_sha256['held_physical_loaded.csv'] === identities.physical[1] &&
        summary.compact_csv_sha256 === identities.compact[1], 'Wrong source curve pair');
  for (let i=0;i<145;i++) {
    const a=loaded[i], b=physical[i];
    check(+a.index === i && +b.index === i && a.group === b.group && a.direction === b.control &&
          +a.theta_deg === +b.theta_deg && a.x_sha256 === b.x_sha256, 'Different indexed native states at ' + i);
  }
  const reg={...report.received,zip_bytes:1349631};
  check(reg.artifact_id === 15734418475 && reg.zip_sha256 === '140c4179e40cb5fe302c5d13d83c0ef188565464f8fed9cc03d0196da730ce0c', 'Different producer archive');
  const released=summary.releases.find(r=>r.direction === 'polar' && r.ritz_resolution === 'negative_at_reported_resolution');
  check(released && released.from_index === 9,'Missing original polar-release parent');
  const notes=new Map(), targets=summary.loaded_extrema;
  function tag(index,meaning) {
    if (!notes.has(index)) notes.set(index,[]);
    notes.get(index).push(meaning);
  }
  tag(released.from_index,'held parent of negative native polar release');
  tag(targets.plus_force_N.max[0],'maximum positive-finger opening reaction');
  tag(targets.minus_force_N.max[0],'maximum negative-finger opening reaction');
  tag(targets.total_potential_J.max[0],'maximum total potential');
  tag(targets.amplitude_ratio.min[0],'minimum equatorial two-component amplitude');
  tag(targets.bending_J.max[0],'maximum bending energy');
  for (const key of ['drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm'])
    tag(targets[key].max_abs[0],'maximum absolute ' + key);
  tag(summary.independent_fine_loaded_extrema.independent_fine_surface_abs.max[0],'maximum fine two-face absolute principal strain');
  const indices=[...notes.keys()].sort((a,b)=>a-b);
  check(JSON.stringify(indices) === '[9,18,54,86,94,126]', 'Different measured native extrema');
  const selected=indices.map(i=>{
    const a=loaded[i], b=physical[i];
    const d=[Number(a.plus_travel_mm),Number(a.minus_travel_mm)];
    const item={index:i,theta_deg:+a.theta_deg,direction:a.direction,x_sha256:a.x_sha256,
      d_sha256:shaPair(d),finger_travel_mm:d,gap:'compliant',end:'sync',
      control_rows:'six upper mean pose components and lower mean yaw',first_targeted_read:true,
      native_observables:{opening_reaction_N:[+a.plus_force_N,+a.minus_force_N],upper_torque_Nm:+a.upper_drive_torque_Nm,
        lower_torque_Nm:+a.lower_drive_torque_Nm,total_torque_Nm:+a.drive_torque_Nm,membrane_J:+a.membrane_J,
        bending_J:+a.bending_J,total_potential_J:+a.total_potential_J,fixed_cosine_over_C0:+a.C_over_C0,
        two_component_amplitude_ratio:+a.amplitude_ratio,fine_middle_abs:+b.fine_middle_abs,
        fine_exterior_abs:+b.fine_exterior_abs,fine_interior_abs:+b.fine_interior_abs,
        fine_surface_min:+b.fine_surface_min,fine_surface_max:+b.fine_surface_max},selection_reasons:notes.get(i)};
    return {...item,control_sha256:shaText(JSON.stringify(item))};
  });
  check(shaPair([0,0]) === '374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb','Wrong float64 travel encoding');
  const inherited=report.archived_inputs;
  check(inherited['states.npz'] === summary.source_sha256.states && inherited['cycle.json'] === summary.source_sha256.cycle,'Different signed native arrays');
  return {schema:'q151-original-h080-soft-sync-six-held-controls-v1',archive_readback_sha256:identities.measured[1],
    source_directory:sourceDirectory,member_digests:identities,
    scope:'The original binary archive reader measured all 145 native fields. This selection joins its two signed public tables. The solver rechecks every selected x and both travels against the original archive. A native extremum locates a candidate only.',
    cases:{'h080-compliant-sync':{native_source:reg,actual_loaded_fields_read:loaded.length,actual_npz_sha256:inherited['states.npz'],
      actual_cycle_sha256:inherited['cycle.json'],first_targeted_read_indices:indices,selected,
      native_polar_release:{from_index:released.from_index,release_index:released.index,x_sha256:released.x_sha256,classification:released.ritz_resolution,
        scope:'The six registered fields are held states. The released field and its measured negative direction are distinct.'}}}};
}

const [task,output]=process.argv.slice(2);
if (!task || !output) throw Error('Usage: node contact_H080_soft_sync_field_selection_4f20805d.mjs TASK_DIRECTORY OUTPUT_JSON');
const inputs=Object.fromEntries(Object.entries(identities).map(([k,[name]])=>[k,readFileSync(join(resolve(task),sourceDirectory,name),'utf8')]));
const hash=bytes=>createHash('sha256').update(bytes).digest('hex');
const pair=values=>{const data=Buffer.alloc(16);values.forEach((v,i)=>data.writeDoubleLE(v,i*8));return hash(data);};
writeFileSync(output,JSON.stringify(choose(inputs,hash,pair),null,2)+'\n');
