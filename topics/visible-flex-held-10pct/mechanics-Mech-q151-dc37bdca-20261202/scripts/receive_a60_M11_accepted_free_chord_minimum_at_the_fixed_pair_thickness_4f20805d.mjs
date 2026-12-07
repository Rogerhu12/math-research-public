import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';

const published = 'f330ccf8573280cf56b8124907a415e935a3875f';
const producer = '4f10b2a19efdf7b305a74f2693211977883e549d';
const fixedSource = '3ddc1cb43af683c6ab23eb624eebe3d89153f733';
const folder = 'results/runs/47717105722/extension-1-a60-M11-actual-finite-free-chord-minimum-from-its-measured-eight-row-field/';
const keys = ['C_mm', 'energy_J', 'membrane_J', 'bending_J', 'measured_slope_N_per_mm', 'relaxed_amplitude_force_N'];
const requireMatch = (value, name) => { if (!value) throw Error(name); };
const equal = (a,b) => JSON.stringify(a) === JSON.stringify(b);
const pick = (row, names) => Object.fromEntries(names.map(k => { requireMatch(k in row,k); return [k,row[k]]; }));
const maxAbs = x => Math.max(...x.map(Math.abs));

function receive(read) {
    const manifestPath = folder + 'run.json';
    const manifestSha = 'a445a5c6b55ab9947f011c870f52ed5615678979881db62534290b94e119ba5b';
    const m = JSON.parse(read(published,manifestPath,manifestSha,47954));
    const job = m.job;
    requireMatch(m.run_id === '47717105722' && m.solver_step === 'success' && m.source_sha === producer,'physical run');
    const script = 'scripts/'+job.script, plan = job.args[job.args.indexOf('--request') + 1];
    const planSha = job.args[job.args.indexOf('--request-sha') + 1];
    read(producer,script,m.script_sha256);
    const req = JSON.parse(read(producer,plan,planSha));
    const fixed = JSON.parse(read(fixedSource,...req.measured_chord));
    const docs = {};
    function get(name) {
        const file = m.outputs[name];
        docs[name] = pick(file,['bytes','sha256']);
        return JSON.parse(read(published,folder+'output/'+name,file.sha256,file.bytes));
    }
    const main = get('finite_M11_free_chord_local_branch.json');
    requireMatch(main.role === 'minimum' && req.role === main.role && fixed.role === main.role &&
        equal(main.original_source,req.measured_chord) && main.accepted_two_source,'minimum sources');
    const byRule = {};
    for (const [tag,blocks] of [['G3',328],['G5',556]]) {
        const group = main.by_rule[tag], old = fixed.sources[tag], parent = old.state;
        const history = get(group.history.member), a = group.accepted;
        const seq = history.iterations;
        requireMatch(old.role === main.role && old.order === Number(tag[1]) && old.original_source.completed_blocks === blocks &&
            old.original_source.index_sha256 === parent.index && group.original_direction === fixed.direction.M11 &&
            group.history.measured_iterations === seq.length && group.history.sha256 === docs[group.history.member].sha256 &&
            equal(history.accepted,a) && seq[0].field_base === parent.x && seq[0].C_mm === parent.C &&
            seq[0].normalized_chord === 0 && seq.length > 1,'original fixed field '+tag);
        const chain = seq.map((step,i) => {
            const member = 'release_'+String(i).padStart(2,'0'), point = 'points/free_'+tag+'/';
            const src = step.source, saved = m.outputs[step.state.member];
            requireMatch(step.state.member === point+'fields/'+member+'.npz' && saved.sha256 === step.state.sha256 &&
                saved.npy_raw_payload_sha256['affine_base.npy'] === step.field_base && step.h_mm === parent.h &&
                src.completed_blocks === blocks && m.outputs[point+'states/blocks/'+member+'/index.json'].sha256 === src.index_sha256,
                'finite state or source '+tag+'/'+member);
            return [step.state.sha256,src.index_sha256,src.completed_blocks];
        });
        const last = seq.at(-1), both = main.accepted_two_source.by_rule[tag];
        requireMatch(Object.keys(last).every(k => equal(last[k],a[k])) &&
            Object.keys(both).every(k => equal(both[k],a[k])) && group.stage === 'finite free-chord local root','terminal field '+tag);
        const oldValues = {C_mm:parent.C,...pick(parent.observed,['energy_J','membrane_J','bending_J']),
            measured_slope_N_per_mm:parent.k,relaxed_amplitude_force_N:parent.reaction};
        const values = pick(a,keys);
        const signedChange = Object.fromEntries(keys.map(k => [k,values[k] - oldValues[k]]));
        const sectionLimit = Math.max(2e-11,1.1*old.original_section.fixed_section_force_inf);
        const chordLimit = 0.02*Math.max(Math.abs(seq[0].normalized_chord_force_N),1e-14);
        const tangentLimit = 0.02*Math.max(Math.abs(a.measured_slope_N_per_mm),Math.abs(parent.k));
        const deltaC = a.next_h_C_correction_mm[1];
        const positionLimit = Math.max(a.original_radial_resolution_mm,
            Math.min(.02*Math.abs(parent.C),Math.abs(.02*Math.abs(parent.C)-Math.abs(a.C_mm-parent.C))));
        requireMatch(a.h_mm === parent.h && a.physical_rows.errors.length === 8 && maxAbs(a.physical_rows.errors)<=1e-8 &&
            a.physical_rows.registration_min_eigen_mm2>0 && a.fixed_section_stationary && a.radial_tangent_resolved &&
            a.expected_branch_slope && a.measured_slope_N_per_mm>0 && a.measured_normalized_k_N_per_mm>0 &&
            a.original_fixed_direction_force_inf<=sectionLimit && Math.abs(a.normalized_chord_force_N)<=chordLimit &&
            Math.abs(a.remaining_tangent_correction_N_per_mm)<=tangentLimit && Math.abs(deltaC)<=positionLimit &&
            a.next_h_C_correction_mm[0] === 0 && group.signed_energy_change_J === signedChange.energy_J,'acceptance '+tag);
        byRule[tag] = {fixed_state:pick(parent,['member','sha','x','index']),fixed_M11:oldValues,
            finite_steps:chain,accepted_state:a.state,finite_source:a.source,h_mm:a.h_mm,released_M11:values,
            released_minus_fixed_M11:signedChange,eight_physical_row_errors:a.physical_rows.errors,
            physical_C_S_mm:a.physical_rows.C_S_mm,eight_row_error_inf:maxAbs(a.physical_rows.errors),
            registration_min_eigen_mm2:a.physical_rows.registration_min_eigen_mm2,
            fixed_direction_force_inf_N:a.original_fixed_direction_force_inf,fixed_direction_force_limit_N:sectionLimit,
            normalized_chord_force_N:a.normalized_chord_force_N,normalized_chord_force_limit_N:chordLimit,
            normalized_chord_stiffness_N_per_mm:a.measured_normalized_k_N_per_mm,
            tangent_remainder_N_per_mm:a.remaining_tangent_correction_N_per_mm,tangent_limit_N_per_mm:tangentLimit,
            radial_correction_mm:deltaC,original_radial_resolution_mm:a.original_radial_resolution_mm,radial_position_limit_mm:positionLimit,
            fixed_section_correction_J:a.fixed_section_correction_J,radial_local_energy_scale_J:a.radial_local_energy_scale_J,
            local_energy_scale_sum_J:a.fixed_section_correction_J+a.radial_local_energy_scale_J};
    }
    requireMatch(byRule.G3.h_mm === byRule.G5.h_mm,'source thickness');
    return {angle_deg:60,material_space:'M11',role:'minimum',h_mm:byRule.G5.h_mm,
        status:'Measured released minimum. The released saddle and saddle-minus-well energies are pending.',
        saddle:null,signed_barrier_J:null,physical_run:{run_id:Number(m.run_id),job_id:146295903334,case:m.case,
            source_commit:producer,script,script_sha256:m.script_sha256,plan,plan_sha256:planSha},
        primary_documents:{commit:published,folder,manifest_sha256:manifestSha,output:docs},
        direct_chord:{archive:req.direct_archive,document_commit:fixedSource,document:req.measured_chord},
        fixed_pair_archive:fixed.source_archive,fixed_chord_coefficient:fixed.affine_coefficient,
        eight_physical_row_order:['translation_x','translation_y','translation_z','rotation_x','rotation_y','rotation_z','C_target','S_target'],
        finite_steps_columns:['field_npz_sha256','source_index_sha256','completed_blocks'],
        finite_steps_order:'release_00 through the accepted field in the measured iteration history of its own source',
        by_rule:byRule};
}

const topic = fileURLToPath(new URL('../',import.meta.url));
function read(ref,path,hash,size) {
    const raw = execFileSync('git',['-C',topic,'show',ref+':./'+path]);
    requireMatch(createHash('sha256').update(raw).digest('hex') === hash && (size === undefined || size === raw.length),path);
    return raw.toString('utf8');
}
process.stdout.write(JSON.stringify(receive(read))+'\n');
