/** Rebuild four small official hand receipts from the signed public text outputs. */
import { strict as assert } from 'node:assert';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const read = file => readFileSync(file, 'utf8');
const json = file => JSON.parse(read(file));
const hash = text => createHash('sha256').update(text).digest('hex');
const write = (file, obj) => writeFileSync(file, JSON.stringify(obj, null, 2) + '\n');
const [output] = process.argv.slice(2);
if (!output) throw Error('Usage: node scripts/contact_rebuild_measured_hand_receipts_4f20805d.mjs OUTPUT_DIRECTORY');
const destination = resolve(output);
mkdirSync(destination, { recursive:true });
const registration = json(join(root, 'parameters', 'contact_measured_hand_receipt_inputs_4f20805d.json'));
const tmp = mkdtempSync(join(tmpdir(), 'q151-receipts-'));
const names = Object.keys(registration.outputs);
function runReader(script, args) {
    execFileSync(process.execPath, [join(root, 'scripts', script), ...args], { cwd:root, stdio:'inherit' });
}
function inputs(q) {
    const manifest = join(root, q.folder, 'run.json');
    const r = json(manifest);
    assert.equal(hash(read(manifest)), q.run_receipt_sha256);
    assert.deepEqual([r.run_id, r.case, r.source_sha, r.script_sha256, r.solver_step],
        [String(q.registration.run), q.registration.case, q.registration.source, q.registration.worker_sha256, 'success']);
    assert.equal(q.artifact.workflow_run.id, +r.run_id);
    assert.equal(q.artifact.workflow_run.head_sha, r.source_sha);
    const art = join(tmp, q.artifact.id+'.json');
    const reg = join(tmp, q.artifact.id+'-registration.json');
    write(art,q.artifact); write(reg,q.registration);
    return { r, manifest, folder:join(root,q.folder,'output'), art, reg };
}
function lineage(q, source, small) {
    const { r, folder } = source;
    function checked(name) {
        const text = read(join(folder,name));
        assert.equal(hash(text),r.outputs[name].sha256);
        assert.equal(Buffer.byteLength(text),r.outputs[name].bytes);
        return text;
    }
    const resume = JSON.parse(checked('contact_resume.json'));
    const replay = JSON.parse(checked('contact_resume_parent_replay.json'));
    const wrap = JSON.parse(checked('contact_run.json'));
    const compact = JSON.parse(checked('contact_held_complete_small.json'));
    const producer = read(join(root,q.producer_plan));
    assert.equal(hash(producer),resume.identity.manifest_sha256);
    assert.equal(JSON.parse(producer).parents[resume.identity.case].artifact_id,resume.identity.artifact_id);
    assert.equal(resume.parent_replay_sha256,hash(checked('contact_resume_parent_replay.json')));
    const table = checked('contact_held_complete_curve_small.csv').trimEnd().split(/\r?\n/);
    const header = table.shift().split(',');
    // This published compact table has no quoted cells. The general envelope reader also checks all field identities.
    const rows = table.map(row => {
        assert.ok(!row.includes('"'));
        const fields=row.split(',');
        assert.equal(fields.length,header.length);
        return Object.fromEntries(header.map((key,i)=>[key,fields[i]]));
    });
    const loaded=rows.filter(v=>v.group==='loaded'), rel=rows.filter(v=>v.group==='release');
    const t=resume.final;
    assert.deepEqual([t.original_rows_unchanged,t.original_release_rows_unchanged,t.prefix_verified,t.verified_json_mirror,
        t.parent_last_index,t.saved_rows,t.saved_releases,wrap.stage,wrap.completed_readbacks,
        t.continued_parent_links.length,t.release_parent_links.length,replay.new_optimization_performed],
        [88,0,true,true,87,145,10,'done',155,57,10,false]);
    assert.equal(loaded.length,145); assert.equal(rel.length,10);
    assert.equal(replay.index,87); assert.ok(replay.grad_inf_scaled<=2e-5);
    assert.equal(replay.x_sha256,loaded[87].x_sha256);
    for (const [k,e] of t.continued_parent_links.entries()) {
        const i=k+88;
        assert.deepEqual([e.index,e.source_index,e.source_x_sha256,e.x_sha256,e.source_d_sha256,e.d_sha256,e.stationary],
            [i,i-1,loaded[i-1].x_sha256,loaded[i].x_sha256,replay.d_sha256,replay.d_sha256,true]);
    }
    for (const [k,e] of t.release_parent_links.entries()) {
        const v=rel[k];
        assert.deepEqual([e.index,e.source_index,e.hand,e.source_x_sha256,e.x_sha256,e.source_d_sha256,e.d_sha256],
            [k,+v.from_index,v.direction,loaded[e.source_index].x_sha256,v.x_sha256,replay.d_sha256,replay.d_sha256]);
    }
    const end=loaded[144];
    return {schema:'q151-original-H080-fixed-sync-signed-88-to-145-lineage-v1',origin:resume.identity,completed:small.source,
        source_resume_sha256:hash(checked('contact_resume.json')),fresh_angle_replay_member_sha256:hash(checked('contact_resume_parent_replay.json')),
        source_last_index:87,source_last_x:replay.x_sha256,source_last_d:replay.d_sha256,source_last_replay_stationarity:replay.grad_inf_scaled,
        new_solve_in_parent_replay:false,original_rows_unchanged:88,verified_new_edges:57,first_new_index:t.first_resumed_index,
        first_new_angle_deg:t.first_resumed_theta_deg,final_x_sha256:end.x_sha256,first_control_zero_x:loaded[0].x_sha256,
        final_native_observables:Object.fromEntries(['theta_deg','C_over_C0','amplitude_ratio','drive_torque_Nm',
            'total_potential_J','plus_force_N','minus_force_N'].map(k=>[k,+end[k]])),
        release_selection:{first45:9,first90:18,first360:72,max_potential:compact.loaded_extrema.total_potential_J.max[0],
            minimum_full_amplitude:compact.loaded_extrema.amplitude_ratio.min[0]},
        verified_release_pairs:t.release_parent_links.map(e=>[e.source_index,e.hand]),saved_releases:10,complete:true,
        source_note:registration.lineage_scope};
}
try {
    const {h040_source:soft,h080_K24:rich,h080_original:native}=registration.cases;
    const a=inputs(soft),b=inputs(rich),c=inputs(native);
    const descriptor=join(tmp,'thin-source.json');
    write(descriptor,{...soft.descriptor,artifact:a.art,registration:soft.registration});
    const out=names.map(n=>join(tmp,n));
    runReader('contact_thin_source_physical_reception_4f20805d.mjs',[descriptor,out[0]]);
    const spectrumText=read(join(b.folder,'current_soft_spectrum.json'));
    const head=json(join(b.folder,'ritz_summary.json'));
    const spectrum=JSON.parse(spectrumText).spectrum, eig=spectrum.sorted_eigenvalues;
    assert.equal(hash(spectrumText),head.spectrum_sha256);
    assert.equal(eig.length,1235);assert.equal(eig[0],head.spectrum_head.active_side_lowest);
    assert.ok(eig.every((v,i)=>Number.isFinite(v)&&(!i||v>=eig[i-1])));
    assert.equal(hash(read(join(b.folder,'ritz_result.json'))),head.detailed_sha256);
    runReader('contact_H080_compliant_radial_neighbor_received_4f20805d.mjs',[b.manifest,join(b.folder,'ritz_summary.json'),
        join(b.folder,'same_shell_opposite_control.json'),join(root,rich.producer_plan),b.art,b.reg,out[1]]);
    runReader('contact_held_complete_returned_4f20805d.mjs',[c.manifest,c.folder,'',c.art,out[2]]);
    write(out[3],lineage(native,c,json(out[2])));
    for (const [i,name] of names.entries()) assert.equal(hash(read(out[i])),registration.outputs[name],name);
    for (const [i,name] of names.entries()) writeFileSync(join(destination,name),read(out[i]));
} finally {
    rmSync(tmp,{recursive:true,force:true});
}
