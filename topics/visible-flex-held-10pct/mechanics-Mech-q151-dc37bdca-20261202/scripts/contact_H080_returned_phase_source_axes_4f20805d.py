"""Rebuild the returned 0.8-mm phase and source-quadrature comparisons from the producer files."""
import argparse
from hashlib import sha256
import json
from pathlib import Path


def read(path, expected):
    data=path.read_bytes()
    assert sha256(data).hexdigest()==expected, str(path)
    return json.loads(data)


def members(base, record):
    directory=base/record['directory']
    run=read(directory/'run.json',record['run_sha256'])
    assert run['source_sha']==record['source_sha'] and run['run_id']==record['run']
    assert run['solver_step']=='success'
    return {name:read(directory/'output'/name,run['outputs'][name]['sha256']) for name in record['members']}


def relative(old, new):
    diff=abs(new-old)
    ratio=diff/abs(new) if new else None
    return dict(coarse=old,fine=new,absolute_difference=diff,relative_to_fine=ratio,
                within_two_percent=None if ratio is None else ratio<=.02)


def changes(rows):
    return {k:relative(v['coarse'],v['fine']) for k,v in rows.items()}


def moments(old, new):
    return {k:relative(old[k],new[k]) for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')}


def phase(data, old):
    report=data['phase_work_summary.json'];t=data['field/terminal.json'];sp=data['field/spectrum.json']['spectrum']
    assert report['stage']==t['stage']=='complete' and report['final']==t['final']
    assert t['final']['projected_inf']<=2e-5
    assert t['face']['grid']==old['face_comparison_grid']==[96,512]
    assert sp['dimension']==len(sp['sorted_eigenvalues'])==2972 and sp['classification']==report['spectrum_head']['classification']
    same=data['same_field.json']
    assert report['parent']==same['origin']==t['origin']
    assert report['parent']['x_sha256']==same['original']['x_sha256'] and same['augmented']['x_sha256']==t['initial']['x_sha256']
    independent={k:relative(old['face_adjacent'][k]['fine'],v) for k,v in t['face']['envelope'].items()}
    return dict(source_parent=report['parent'],old_field=same['original'],augmented_initial=t['initial'],enriched_field=t['final'],added_12_virtual_work_inf=report['added_work_inf'],
        same_grid_integrand_changes=changes(t['initial_to_final']),same_grid_peak_changes_96x512=independent,
        same_field_peak_sampling={k:t['face'][k] for k in ('radial','angular')},moment_changes=moments(same['original'],t['final']),
        independent_source=report['independent_source_residuals'],full_current_spectrum_head=report['spectrum_head'],
        force_on_each_actual_finger=t['finger_vectors'],pressure_and_patch=t['hand']['fingers'],peak_coordinates=t['face']['coordinates'],
        endpoint=t['endpoint'],endpoint_sha256=t['endpoint_sha256'],
        scope='Fixed separation and synchronous drive. K24 M20 at the decreasing 310-degree point. The old and enriched equilibria share the same pressure rule and 96 by 512 peak grid. The fixed-basis phase increment contains 12 real directions.')


def soft(data):
    s=data['angular_summary.json'];sp=data['spectrum2048.json']['spectrum'];f=s['final'];p=data['progress.json']
    assert s['stage']=='complete' and s['final']==p['observed'] and s['endpoint_sha256']==p['state_sha256']
    assert sp['dimension']==len(sp['sorted_eigenvalues'])==2999 and s['matched_face_grid']==[48,512]
    assert f['projected_inf']<=2e-5 and not s['independent']['g5t4096']['stationary']
    checks=sp['original_contact_gradient_validation']
    probes=[dict(direction=v['direction'],fixed=v['active_set_unchanged_at_both_steps'],halfstep=v['half_step_consistent'],
               tolerance=v['comparison_tolerance'],tests=[{k:t[k] for k in ('step','action_l2','centered_error_l2','floating_floor','plus','minus')} for t in v['tests']])
            for v in checks['probes']]
    return dict(old_field=s['old'],initial_new_rule=s['initial'],new_equilibrium=f,same_grid_integrand_changes=changes(s['adjacent_source_equilibria']),
        same_grid_peak_changes_48x512=s['face_adjacent'],same_field_peak_sampling=s['face_sampling'],
        moment_changes=moments(s['old'],f),independent_source={k:dict(stationary=v['stationary'],observed=v['observed'],gradient=v['shell_gradient']) for k,v in s['independent'].items()},
        original_spectrum=s['spectrum_head'],original_effective_classification=s['effective_classification'],spectrum_sha256=s['spectrum_sha256'],
        contact_calibration=dict(probes=probes,active_nodes=sp['contact_assembly']['active_material_nodes'],
                                 min_abs_gap_mm=sp['contact_assembly']['min_abs_overlap_among_screened_candidates_mm']),
        opening_and_pressure_in_each_finger=s['fingers'],full_resultant_vectors_available_in_this_run=False,
        endpoint=s['endpoint'],endpoint_sha256=s['endpoint_sha256'],peak_coordinates=s['peak_coordinates'],
        scope='Two independent 1 N/mm springs, bottom free, increasing 270 degrees. The 1024 and 2048 angular source rules share the 2999-coordinate space. The original 2048 spectrum retains its recorded activity calibration.')


def run(base,plan):
    p=json.loads(plan.read_bytes())
    data=members(base,p['fixed_sync_phase'])
    old=read(base/p['phase_parent_summary'],p['phase_parent_summary_sha256'])
    assert data['phase_work_summary.json']['parent']['summary_sha256']==p['phase_parent_summary_sha256']
    return dict(registrations=p,fixed_sync_310=phase(data,old),soft_free_270=soft(members(base,p['soft_free_source'])),
        units=dict(force='N',torque='N m',energy='J',travel='mm',principal_strain='dimensionless'),
        comparison='Each numerical ratio uses the absolute newer value. Exact zero gives only an absolute difference. Near-zero torque and signed harmonic components are reported with their absolute scale.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,required=True);parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True);a=parser.parse_args()
    result=run(a.base,a.plan);a.out.parent.mkdir(exist_ok=True,parents=True)
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
