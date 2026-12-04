"""Register a completed first five-degree extended-chart result for a conditional engineering continuation."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

B=Path(__file__).resolve().parents[1]
def digest(p):return sha256(p.read_bytes()).hexdigest()

def registration(receipt,artifact_doc):
    r=json.loads(receipt.read_bytes());aspec=json.loads(artifact_doc.read_bytes())
    name='contact-H060-fixed-natural-5-and-10-plus-independent30-direct-phase'
    if r['case']!=name or r['run_id']!='47332887695' or r['source_sha']!='41efc92933b47cf12bf45d03b5dd6f4d1c659aa6':
        raise ValueError('Different registered source of the real first material-phase correction')
    byname=[v for v in aspec.get('artifacts',[aspec]) if v.get('name')==name or v.get('name')=='q151-'+name or
            (v.get('name','').endswith(name) and v.get('workflow_run',{}).get('id')==int(r['run_id']))]
    if len(byname)!=1:raise ValueError('Expected exactly one source artifact of the registered calculation')
    a=byname[0];run=a.get('workflow_run') or {}
    if (run.get('id')!=int(r['run_id']) or run.get('head_sha')!=r['source_sha'] or a['expired']
            or not a['digest'].startswith('sha256:') or len(a['digest'])!=71):
        raise ValueError('Artifact is not registered under this run and source')
    out=receipt.parent/'output';term=out/'field'/'terminal.json';summary=out/'phase_work_summary.json'
    t=json.loads(term.read_bytes());s=json.loads(summary.read_bytes())
    for file,key in ((term,'field/terminal.json'),(summary,'phase_work_summary.json')):
        if digest(file)!=r['outputs'][key]['sha256']:raise ValueError('Different published '+key)
    if (s['stage']!='complete' or t['stage']!='complete' or s['selected']!='chronological_001' or
            s['terminal_sha256']!=digest(term) or t['full_allowed']!=4125 or t['final']['projected_inf']>2.e-5 or
            r['outputs']['field/'+t['endpoint']]['sha256']!=t['endpoint_sha256']):
        raise ValueError('The actual first five-degree result is incomplete or nonstationary')
    files=['contact_H060_fixed_from_A_phase_prefix_4f20805d.py','contact_H060_fixed_chronological_phase_chart_4f20805d.py',
           'contact_H060_fixed_chronological_phase_equilibrium_4f20805d.py','contact_H060_fixed_chronological_phase_parent_4f20805d.py',
           'contact_H060_phase_event_history_4f20805d.py','contact_H060_phase_path_first_node_4f20805d.py',
           'contact_H060_phase_path_gradient_4f20805d.py','contact_H060_phase_path_current_tangent_4f20805d.py',
           'contact_H060_phase_path_transitions_4f20805d.py','contact_H060_phase_path_readback_4f20805d.py','contact_source_fixed_tile_cache_4f20805d.py',
           'amplitude_fixed_sample_disk_cache_4f20805d.py','contact_held_source_event_continuation_4f20805d.py',
           'contact_loaded_tangent_4f20805d.py','contact_source_predict_correct_4f20805d.py','contact_source_material_tangent_reuse_4f20805d.py',
           'contact_source_path_history_4f20805d.py','contact_source_path_material_fields_4f20805d.py',
           'contact_source_cycle_closure_4f20805d.py','contact_source_releases_measured_4f20805d.py',
           'contact_source_release_measured_control_4f20805d.py','contact_source_path_measured_reads_4f20805d.py',
           'contact_parent_stream_rule_4f20805d.py','contact_phase_shoulder_moments_4f20805d.py','contact_source_face_axes_4f20805d.py']
    methods={f:digest(B/'scripts'/f) for f in files}
    phase='parameters/contact_H060_fixed_free_actual_prefix_to10_and_independent30_direct_phases_4f20805d.json'
    if (digest(B/phase)!=s['plan'] or methods[files[0]]!=r['script_sha256'] or methods[files[0]]!=s['producer']
            or methods['contact_held_source_event_continuation_4f20805d.py']!='f27992ce87a62ccca5d6ce10d877414f0ec427cd8ce5279f183954881a0a3b2a'):
        raise ValueError('Different numerical producer, first phase plan or event selector')
    q=dict(run=r['run_id'],case=name,source_sha=r['source_sha'],receipt_path=str(receipt.resolve().relative_to(B)),
           receipt_sha256=digest(receipt),artifact_id=a['id'],zip_sha256=a['digest'].split(':')[1],zip_bytes=a['size_in_bytes'],
           producer_solver_step=r['solver_step'],endpoint_sha256=t['endpoint_sha256'],summary_sha256=digest(summary),
           phase_frame_sha256=r['outputs']['phase_frame.json']['sha256'])
    events={1:['first nonzero regulated angle'],6:['independent thirty-degree equilibrium and known original angle-step discrepancy'],
       30:['original 150-degree branch discrepancy'],42:['original 210-degree branch discrepancy'],66:['original 330-degree branch discrepancy'],
       72:['turnaround at 360 degrees'],78:['original return at 330 degrees'],102:['original return at 210 degrees'],
       114:['original return at 150 degrees'],138:['original return at 30 degrees'],144:['returned zero control and release parent']}
    return dict(schema='q151-actual-H060-expanded-phase-loaded-history-v1',first_node=q,first_phase_plan=dict(path=phase,sha256=s['plan']),
                implementations=methods,events=events,angular_step_degrees=5,source_stationarity=2.e-5,adjacent_relative_to_fine=.02,
                stabilization='Real spectra at registered events, actual contact onset/loss and required alternate starts. Ordinary stationary states retain unassessed stability.',
                parent_selection='The existing first five-degree multilevel state retains its own spectrum. A previously unresolved or negative first candidate invokes the separate actual native starting state.',
                second_cycle='First cycle ends at source index 144. A second period is requested only to resolve a remaining field or branch for this fixture.',
                release='Both waist removal and polar-hand removal from selected real states including a distinct end field.',
                family='Original F15 directions and twelve direct material phases; radial, angular, material phase and control-step comparisons remain separate.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for s in ('receipt','artifact-metadata','out'):p.add_argument('--'+s,type=Path,required=True)
    a=p.parse_args();a.out.write_text(json.dumps(registration(a.receipt,a.artifact_metadata),indent=2)+'\n',encoding='utf-8')
