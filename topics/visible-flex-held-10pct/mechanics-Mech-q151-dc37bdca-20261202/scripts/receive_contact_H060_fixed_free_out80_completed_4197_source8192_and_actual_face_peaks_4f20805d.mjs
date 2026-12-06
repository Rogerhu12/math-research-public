import { createHash } from 'node:crypto';
import { existsSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const require=(value,message)=>{if(!value)throw Error(message);};
const digest=body=>createHash('sha256').update(body).digest('hex');
const encode=doc=>JSON.stringify(doc)+'\n';

function checked(ref,read) {
    const body=Buffer.from(read(ref));
    require(body.length===ref.bytes && digest(body)===ref.sha256,'Different original '+ref.path);
    return JSON.parse(body.toString('utf8'));
}

function readOriginal(ref) {
    if(existsSync(ref.path)) {
        const local=readFileSync(ref.path);
        if(local.length===ref.bytes && digest(local)===ref.sha256)return local;
    }
    return execFileSync('git',['show',ref.publication+':./'+ref.path],{maxBuffer:100000});
}



const normalized=v=>Array.isArray(v)?v.map(normalized):v&&typeof v==='object'?Object.fromEntries(Object.keys(v).sort().map(k=>[k,normalized(v[k])])):v;
const same=(left,right)=>JSON.stringify(normalized(left))===JSON.stringify(normalized(right));
const hex=/^[0-9a-f]{64}$/;
const absEnvelope=(values,key)=>Math.max(Math.abs(values[key+'_min']),Math.abs(values[key+'_max']));

export function receive(p,read=readOriginal) {
    const src=Object.fromEntries(Object.entries(p.inputs).map(([role,ref])=>[role,checked(ref,read)]));
    const {registration,source,files,previous,job,published_members}=src;
    const physical=registration.source80;
    require(p.archive.source_commit===p.reader_source && job.name===p.case &&
        p.archive.archive_name==='q151-extension-'+p.archive.run_id+'-1-'+job.name &&
        job.args.includes(p.inputs.registration.sha256), 'Different original source reader');
    for (const [role,path] of Object.entries({source:'original_stop_and_source_cursor.json',files:'original_member_signatures.json'})) {
        const r=p.inputs[role];
        require(same(published_members.archive,p.archive) && same(published_members.members['H060_fixed80/'+path],[r.bytes,r.sha256]) && r.path.endsWith('/contact/H060_fixed80/'+path) && hex.test(r.sha256) && r.bytes>0,'Different archive extraction '+path);
    }
    require(same(files.archive,physical.archive) && same(source.archive,physical.archive) &&
        same(source.original_resume,physical.original_resume) && source.new_equilibria===0 &&
        source.new_source_integrations===0,'Different original physical registration');
    const refs=files.members;
    const ok=(name,ref)=>ref && refs[name] && refs[name].bytes===ref.bytes && refs[name].sha256===ref.sha256 && hex.test(ref.sha256);
    for (const [name,stop] of Object.entries(source.observed_stops)) {
        require(ok(name,stop.reference) && stop.observed,'Different original stop '+name);
    }
    require(source.available_terminal && ok('field/terminal.json',source.archive_terminal) &&
        source.endpoint===previous.endpoint && source.x===previous.physical_x &&
        source.d===previous.travel && source.operator===previous.physical_owner &&
        source.original_state.sha256===source.endpoint && same(source.accepted,previous.final) &&
        same(source.received_axes.g3t4096,previous.source_G3_4096),'Different retained 4197-coordinate field');
    const cursor=source.current_cursor, before=source.received_cursor;
    if (cursor) {
        const id=cursor.identity;
        require(ok('field/independent/g5t8192/current_source_partial.npz',cursor.member) &&
            id.endpoint===source.endpoint && id.x===source.x && id.travel===source.d && id.operator===source.operator &&
            id.A===previous.physical_frame.A && id.W===previous.physical_frame.W && id.h_mm===.6 &&
            id.size===4203 && id.origin.index===16 && Math.abs(id.angle_rad-80*Math.PI/180)<1e-11 &&
            id.execution===physical.scalar_execution && cursor.payload.length===3 && cursor.payload.every(v=>hex.test(v)) &&
            Number.isInteger(cursor.next_tile) && cursor.next_tile>0 && cursor.next_tile<=id.tiles &&
            cursor.remaining===id.tiles-cursor.next_tile,'Different independent source accumulator');
        if (before) require(before.endpoint===source.endpoint && before.schedule===id.schedule &&
            same(before.source,id.source) && before.tiles===id.tiles && before.next_tile<=cursor.next_tile,
            'Different received independent source cursor');
    }
    const face=source.face;
    const peaks={};
    if (face) {
        require(ok('field/actual_strain_peaks_at_the_4197_field.json',face.member) &&
            Array.isArray(face.grid) && face.grid.length===2,'Different measured face readback');
        for (const label of ['middle','exterior','interior']) {
            const lo=face.extrema[label+'_min'],hi=face.extrema[label+'_max'];
            const chosen=Math.abs(lo.strain)>=Math.abs(hi.strain)?lo:hi;
            const actual=face.envelope[label+'_max_abs_strain'];
            require(Number.isFinite(actual) && actual===Math.abs(chosen.strain),'Different face extremum '+label);
            const retained=absEnvelope(source.accepted.quadrature_strain_extrema,label);
            peaks[label]={source_4096:retained,measured_face:actual,
                absolute_difference:Math.abs(actual-retained),measured_location:chosen};
        }
    }
    const axis=source.received_axes.g5t8192;
    require(axis && cursor.next_tile===cursor.identity.tiles && axis.shell_gradient.raw_sha256===cursor.payload[1] &&
        axis.shell_gradient.shape[0]===cursor.identity.size && refs['field/independent/g5t8192/'+axis.shell_gradient.path].sha256===axis.shell_gradient.npz_sha256,
        'Different completed angular source or full material gradient');
    if(axis) require(axis.actual.source_rule==='g5t8192' && axis.actual.x_sha256===source.x &&
        axis.actual.d_sha256===source.d && axis.actual.operator_identity===source.operator &&
        typeof axis.stationary==='boolean' && (!axis.stationary || axis.actual.projected_inf<=2.e-5 && axis.actual.proper_pose && axis.actual.constraint_residual<1.e-7),'Different 8192 rule at the retained field');
    return {fixture:previous.fixture,physical_field:{endpoint:source.endpoint,x:source.x,d:source.d,operator:source.operator,
        frame:previous.physical_frame},original_physics:source.archive,verified_reader:p.archive,
        original_registration:source.original_resume,measured_archive_stage:source.stage,observed_stops:source.observed_stops,
        retained_4096_field:source.accepted,retained_G3_4096:source.received_axes.g3t4096,
        previous_4185_to_4197_same_4096:previous.common_source_4185_to_4197,
        received_8192_cursor:before||null,current_8192_cursor:cursor||null,complete_8192_rule:axis||null,
        independent_face:face||null,measured_peak_locations:peaks,terminal_face_grids:source.terminal_face,
        retained_spectrum_evidence:source.retained_spectrum_fields,archive_member_catalog:p.inputs.files,
        new_history_nodes:0,new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
