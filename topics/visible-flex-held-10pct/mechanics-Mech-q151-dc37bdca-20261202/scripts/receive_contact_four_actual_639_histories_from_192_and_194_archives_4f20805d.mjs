import {createHash} from 'node:crypto';
import {readFileSync, writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {execFileSync} from 'node:child_process';

function receive(plan, documents) {
    function check(ok, reason) { if (!ok) throw Error(reason); }
    const sha = text => createHash('sha256').update(text).digest('hex');
    const hash = value => /^[0-9a-f]{64}$/.test(value);
    const cases = [];
    for (const item of plan.cases) {
        const [stdout, request, physical, shell] = documents[item.fixture];
        check(Buffer.byteLength(stdout) === item.source.bytes && sha(stdout) === item.source.sha256 &&
              sha(request) === item.request.sha256, 'Different numerical readback or original request');
        const data = JSON.parse(stdout), args = JSON.parse(request), reg = args.actual_archive ?? args;
        let thickness = reg.physical_model.h_mm;
        if (args.actual_archive) {
            const [geometry, material] = item.material;
            check(geometry.path === args.physical_registration && sha(physical) === geometry.sha256 &&
                  geometry.sha256 === args.physical_sha256, 'Different held-shell geometry registration');
            const g = JSON.parse(physical), m = JSON.parse(shell);
            check(material.path === g.shell_and_fixture && sha(shell) === material.sha256 &&
                  material.sha256 === g.shell_and_fixture_sha256 &&
                  m.allowed_shell === reg.allowed_shell && m.moving_fingers === reg.spring_coordinates &&
                  args.fixture === reg.physical_model.fixture, 'Different material or control for the held shell');
            thickness = m.h_mm;
        }
        check(Number.isFinite(item.h_mm) && thickness === item.h_mm, 'Different shell thickness');
        check(data.archive_id === reg.archive_id && data.archive_sha256 === reg.archive_sha256 &&
              data.run_id === reg.run_id && data.job_id === reg.job_id && data.source_commit === reg.source_commit &&
              data.case === reg.case && data.physical_owner === item.physical_owner &&
              data.nodes.length === reg.accepted_count && hash(data.pointer_sha256) &&
              data.extra_shell_integrations === 0 && reg.physical_model.source_rule === 'g5t512' &&
              reg.physical_model.fixture === item.control &&
              reg.physical_model.W === reg.allowed_frame_sha256 && reg.physical_model.A === reg.control_rows_sha256 &&
              reg.spring_coordinates === item.springs, 'Different measured fixture, archive or stationary chain');
        let previous = 'declared-natural-A-at-zero';
        for (const [index, node] of data.nodes.entries()) {
            const v = node.observed;
            check(node.index === index && Math.abs(node.theta_deg - 5*index) < 1e-8 &&
                  node.source_predecessor === previous && /^path_objects\/[0-9a-f]{64}\.npz$/.test(node.endpoint) &&
                  [node.x_sha256,node.d_sha256,node.G5_gradient_sha256,node.detail_sha256,node.source_step_sha256].every(hash) &&
                  Number.isFinite(v.projected_inf) && v.projected_inf <= 2e-5 &&
                  v.finger_N.length === 2 && v.finger_N.every(Number.isFinite) &&
                  v.finger_travel_mm.length === 2 && v.finger_travel_mm.every(Number.isFinite) &&
                  (item.springs === 2 || v.finger_travel_mm.every(d => d === 0)) &&
                  [v.upper_drive_torque_Nm,v.lower_drive_torque_Nm,v.drive_torque_Nm,v.total_potential_J,v.amplitude_ratio].every(Number.isFinite),
                  'Different chronological node, measured loads, or actual source');
            const old = reg.previous_nodes[index];
            if (old) check(old.detail === node.detail_sha256+'.json' && old.summary === node.source_step_sha256+'.json',
                           'Changed earlier accepted chronological node');
            previous = node.endpoint;
        }
        const last = data.nodes.at(-1);
        cases.push({fixture:item.fixture,h_mm:item.h_mm,source_path:item.source.path,
            measured_run:data.run_id,measured_archive:data.archive_id,measured_archive_sha256:data.archive_sha256,
            replay_run:item.replay_run,replay_job:item.replay_job,accepted_fields:data.nodes.length,
            last_index:last.index,last_theta_deg:last.theta_deg,last_x:last.x_sha256,
            last_open_N:last.observed.finger_N,last_drive_Nm:last.observed.drive_torque_Nm,
            last_upper_Nm:last.observed.upper_drive_torque_Nm,last_lower_Nm:last.observed.lower_drive_torque_Nm,
            last_amplitude_ratio:last.observed.amplitude_ratio,last_projected_inf:last.observed.projected_inf,
            last_stability:last.stability,independent_read_at_last:last.independent_read ?? null});
    }
    return {cases,new_source_integrals:0,new_accepted_fields:0,
        scope:'Each source file contains the complete original accepted prefix and the load of each node. Each replay checked the stored G5 material gradient and linked chronological predecessor in its own original archive.'};
}

const [root, registration, destination] = process.argv.slice(2);
if (!root || !registration || !destination) throw Error('Expected project, registration and result paths');
const plan = JSON.parse(readFileSync(registration));
function read(spec) {
    try { return readFileSync(join(root,spec.path)); }
    catch (error) {
        if (error.code !== 'ENOENT' || !spec.commit) throw error;
        return execFileSync('git',['show',spec.commit+':./'+spec.path],{cwd:root,maxBuffer:100000});
    }
}
const documents = Object.fromEntries(plan.cases.map(item=>[item.fixture,[read(item.source),read(item.request),...(item.material ?? []).map(read)]]));
writeFileSync(destination,JSON.stringify(receive(plan,documents),null,2)+'\n');
