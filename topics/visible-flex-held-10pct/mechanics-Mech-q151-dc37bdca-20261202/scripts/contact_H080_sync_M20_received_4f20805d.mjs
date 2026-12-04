/** Rebuild the compact H080 return-310 M20 evidence from the registered official JSON files. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(q,r,s,p,evidence) {
    const identical = (a,b) => JSON.stringify(a) === JSON.stringify(b);
    const requireFact = (condition,message) => { if (!condition) throw new Error(message); };
    const spec=evidence.spectrum, f=s.final, m=p.model_contract, e=q.endpoint;
    requireFact(r.run_id===q.source.run && r.case===q.source.case && r.source_sha===q.source.source_sha
        && r.solver_step==='success' && r.script_sha256===q.source.producer_sha256
        && r.job.script===q.source.producer_script && s.producer_sha256===r.script_sha256
        && r.job.args[r.job.args.indexOf('--plan')+1]==='{task}/'+q.source.producer_plan
        && s.plan_sha256===q.source.producer_plan_sha256,'Different producer or signed run');
    requireFact(s.stage==='complete' && s.schema==='q151-fixed-synchronous-azimuthal-Ritz-actual-source-v1'
        && identical([s.old_M,s.target_M,s.fixed_K,s.old_full_allowed,s.fine_full_allowed],[16,20,24,2384,2960])
        && identical(s.face_comparison_grid,[96,512]) && identical(p.origin,s.parent) && p.origin.index===82
        && p.origin.theta_deg===310 && p.origin.direction==='decreasing'
        && identical([m.K,m.M,m.h_mm,m.end,m.gap,m.contact_radial,m.contact_angular,m.penalty],[24,20,.8,'sync','fixed',96,3072,256])
        && p.rule==='g5t512' && f.source_rule===p.rule && identical(f,p.observed) && f.proper_pose
        && f.projected_inf<=2e-5 && identical(f.finger_travel_mm,[0,0]),'Different fixture or unverified endpoint');
    requireFact(p.file===e.progress_member && s.endpoint===e.member && p.state_sha256===e.sha256
        && r.outputs[e.member].sha256===e.sha256 && identical(r.outputs[e.progress_member],r.outputs[e.member])
        && [f.x_sha256,p.x_sha256,s.terminal_arrays.x_sha256,r.outputs[e.member].npy_raw_payload_sha256['x.npy']].every(v=>v===e.x)
        && [f.d_sha256,p.d_sha256,s.terminal_arrays.d_sha256,r.outputs[e.member].npy_raw_payload_sha256['d.npy']].every(v=>v===e.d)
        && s.spectrum_sha256===q.source.outputs['current_fixed_spectrum.json'].sha256
        && s.detailed_sha256===r.outputs['ritz_result.json'].sha256,'Different completed state or pointer');
    requireFact(Object.entries(s.spectrum_head).every(([k,v])=>v===spec[k]) && spec.dimension===2960
        && spec.sorted_eigenvalues.length===2960 && spec.sorted_eigenvalues.every((v,i,a)=>Number.isFinite(v) && (!i || a[i-1]<=v))
        && spec.sorted_eigenvalues[0]===spec.active_side_lowest && Math.abs(spec.projected_inf-f.projected_inf)<2e-8,'Different complete spectrum');
    const peaks={};
    for(const [role,name] of [['M16','parent_material_locations'],['M20','current_material_locations']]){
        const v=s[name], result={};
        for(const [key,loc] of Object.entries(v.signed_principal_extrema)){
            result[key]=Object.fromEntries(['strain','chart','side','q','u_rad','current_midsurface_chord_to_pressure_peak_mm'].map(k=>[k,loc[k]]));
        }
        peaks[role]={x_sha256:v.x_sha256,controlling:v.controlling,peaks:result};
    }
    return {source:q.source,endpoint:e,matched_grid:s.face_comparison_grid,final:f,spectrum:s.spectrum_head,
        independent_source:Object.fromEntries(Object.entries(s.source_axes).map(([k,v])=>[k,{projected_inf:v.projected_inf,stationary:v.stationary}])),
        fingers:s.current_hand.fingers.map(v=>({opening_axis_reaction_N:v.outward_center_force_N,
            integrated_scalar_pressure_N:v.pressure_normal_force_N,active_area_mm2:v.active_area_mm2})),
        physical_comparison:s.quantities_adjacent,common_grid_surface:s.face_adjacent,peak_grid_checks:s.face_sampling,
        signed_locations:peaks,detailed_member_registration:r.outputs['ritz_result.json'],
        scope:'Signed finite F15 field and its M16/M20 comparison. The two all-surface signed extremes change more than 2%. The archive records distinct progress and completed names for the same endpoint. This receipt reads the four official small JSON files and records the NPZ member identities from the producer manifest.'};
}

const base=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const [planName,out]=process.argv.slice(2);
if(!planName || !out) throw new Error('Usage: node script.mjs registration.json output.json');
const q=JSON.parse(readFileSync(planName));
function read(path,h,size){
    const b=readFileSync(path);
    if((size!==undefined && b.length!==size) || createHash('sha256').update(b).digest('hex')!==h) throw new Error('Different signed file '+path);
    return b;
}
const r=read(resolve(base,q.source.receipt_path),q.source.receipt_sha256);
const git=createHash('sha1').update('blob '+r.length+'\0').update(r).digest('hex');
if(git!==q.source.receipt_blob)throw new Error('Different receipt blob');
read(resolve(base,q.source.producer_plan),q.source.producer_plan_sha256);
const run=JSON.parse(r);const files={};
for(const [name,ref] of Object.entries(q.source.outputs)){
    if(run.outputs[name].sha256!==ref.sha256 || run.outputs[name].bytes!==ref.bytes)throw new Error('Different signed output '+name);
    files[name]=JSON.parse(read(resolve(base,dirname(q.source.receipt_path),'output',name),ref.sha256,ref.bytes));
}
const summary=receive(q,run,files['ritz_summary.json'],files['progress.json'],files['current_fixed_spectrum.json']);
writeFileSync(out,JSON.stringify(summary,null,2)+'\n');
