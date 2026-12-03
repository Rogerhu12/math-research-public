"""Rebuild a signed two-finger radial comparison, its independent source checks and same-field four-pad rules."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
HAND = ('drive_torque_Nm', 'finger_N_0', 'finger_N_1', 'plus_travel_mm', 'minus_travel_mm', 'finger_J',
        'membrane_J', 'bending_J', 'shell_J', 'total_potential_J', 'C_over_C0', 'amplitude_ratio')
FACE = ('middle_max_abs_strain', 'exterior_max_abs_strain', 'interior_max_abs_strain',
        'surface_most_compressive_strain', 'surface_most_tensile_strain')


def require(test, message):
    if not test:
        raise ValueError(message)


def signed_json(path, expected):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == expected, 'Different signed bytes for ' + str(path))
    return json.loads(data)


def comparisons(table, quantities):
    result = {}
    for name in quantities:
        record = table[name]
        a, b = record['coarse'], record['fine']
        require(math.isfinite(a) and math.isfinite(b), 'Nonfinite ' + name)
        absolute = abs(a-b)
        ratio = absolute/abs(b) if b else None
        observed = record['relative_to_fine']
        require(ratio is None and observed is None or ratio is not None and observed is not None
                and math.isclose(observed, ratio, rel_tol=2.e-13, abs_tol=1.e-15), 'Different denominator ' + name)
        result[name] = dict(coarse=a, fine=b, absolute=absolute, relative_to_fine=ratio,
                            within_two_percent=ratio<=.02 if ratio is not None else None)
    return result


def receive(base, descriptor):
    src=descriptor['registration']
    root=base / 'results' / 'runs' / str(src['run']) / ('extension-1-'+src['case'])
    run=signed_json(root/'run.json',src['run_sha256'])
    require((run['run_id'],run['case'],run['source_sha'],run['script_sha256'],run['solver_step'])==
            (str(src['run']),src['case'],src['producer'],src['script_sha256'],'success'),'Producer mismatch')
    artifact=descriptor['official_artifact']
    require(artifact['workflow_run']['id']==src['run'] and artifact['workflow_run']['head_sha']==src['producer']
            and artifact['name']==f"q151-extension-{src['run']}-1-{src['case']}",'Wrong artifact')
    args=run['job']['args']
    plan=signed_json(base/args[args.index('--plan')+1].removeprefix('{task}/'),args[args.index('--plan-sha256')+1])
    def member(name):
        return signed_json(root/'output'/name,run['outputs'][name]['sha256'])
    s=member('ritz_summary.json'); pad=member('moving_pad/same_field.json')
    spectrum=member('current_soft_spectrum.json')['spectrum']; moment=member('shoulder_moment_actual.json')
    require(s['stage']=='complete' and s['parent']==plan['anchor'] and s['producer_sha256']==src['script_sha256']
            and s['plan_sha256']==args[args.index('--plan-sha256')+1] and
            s['detailed_sha256']==run['outputs']['ritz_result.json']['sha256'],'Incomplete physical summary')
    for key,member_name in [('spectrum_sha256','current_soft_spectrum.json'),
                            ('shoulder_moment_actual_sha256','shoulder_moment_actual.json')]:
        require(s[key]==run['outputs'][member_name]['sha256'],member_name)
    require(s['moving_pad_same_field']['completed'] and s['moving_pad_same_field']['summary_sha256']==
            run['outputs']['moving_pad/same_field.json']['sha256'],'Unfinished same-field comparison')
    inc=s['inclusion']; n=s['old_full_allowed']; m=s['fine_full_allowed']; nx=inc['fine_coordinates']
    require((s['old_K'],s['target_K'],s['fixed_M'],n,m,nx)==(12,16,8,623,827,831)
            and (inc['old_allowed'],inc['fine_allowed'],inc['added'],inc['old_columns_retained_exact'])==(n-2,m-2,204,True)
            and s['retained_full_gradient_indices']==dict(old_shell_half_open=[0,n-2],old_plus_and_minus_fingers=[m-2,m-1]),
            'Wrong shell nesting or spring indexing')
    f=s['final']; idx=run['outputs'][s['endpoint']]
    x,d=f['x_sha256'],f['d_sha256']
    require(idx['npy_raw_payload_sha256']['x.npy']==x and idx['npy_raw_payload_sha256']['d.npy']==d
            and x==pad['x_sha256']==moment['x_sha256'] and d==pad['d_sha256']
            and pad['W_sha256']==moment['W_sha256']==inc['fine_W_sha256']
            and pad['actual_travels_mm']==f['finger_travel_mm'] and pad['stiffness_N_per_mm']==1.
            and s['finger_stiffness_N_per_mm']==1. and pad['complete_dimension']==m,'Different equilibrium')
    def array(owner,name,dimension,prefix=''):
        v=owner[name]; meta=run['outputs'][prefix+v['path']]
        require(meta['sha256']==v['npz_sha256'] and meta['npy_raw_payload_sha256']['values.npy']==v['raw_sha256']
                and v['shape']==[dimension],'Unmatched signed field '+name)
        return v['raw_sha256']
    term=s['terminal_arrays']['files']
    require(array(term,'shell_gradient',nx)==pad['original_shell_gradient_sha256']
            and array(term,'projected_total',m)==pad['signed_projected_total_sha256']
            and array(term,'spring_gradient',2)==d,'Material or spring gradient differs')
    for name,dim in [('contact_gradient',nx),('contact_travel_gradient',2)]:
        array(term,name,dim)
    fine=pad['rules']['fine']
    for name,dim,signature in [('contact_gradient',nx,fine['raw_contact_gradient_sha256']),
                         ('contact_travel_gradient',2,fine['raw_contact_travel_gradient_sha256']),
                         ('projected_total',m,fine['projected_total_sha256'])]:
        require(array(pad['fine_arrays'],name,dim,'moving_pad/')==signature,'Fine-pad field mismatch')
    eigen=spectrum['sorted_eigenvalues']
    require(len(eigen)==m and all(math.isfinite(v) for v in eigen) and eigen==sorted(eigen)
            and s['spectrum_head']=={k:spectrum[k] for k in s['spectrum_head']}
            and math.isclose(eigen[0],spectrum['active_side_lowest'],abs_tol=1.e-12)
            and spectrum['proper_pose'] and s['spectrum_head']['dimension']==m,'Spectrum identity')
    require(abs(f['finger_J']-.5*sum(v*v for v in f['finger_travel_mm'])/1000)<2.e-12 and
            abs(f['total_potential_J']-sum(f[k] for k in ('membrane_J','bending_J','contact_J','finger_J')))<2.e-12,
            'Energy units or partition mismatch')
    require(pad['new_equilibrium_solves']==pad['new_shell_material_traversals']==0,'Expected fixed-field readback')
    ev=moment['events'][-1]
    axes={name:dict(projected_inf=row['projected_inf'],stationary=row['stationary'],
                    comparisons=comparisons(row['physics'],HAND+FACE)) for name,row in s['source_axes'].items()}
    peak_axes={name:comparisons(row['items'],('membrane_J','bending_J','shell_J')+FACE)
               for name,row in s['face_sampling'].items()}
    source={**src,'archive_id':artifact['id'],'archive_bytes':artifact['size_in_bytes'],'archive_sha256':artifact['digest'][7:],
            'model_plan_sha256':s['plan_sha256'],'official_output_sha256':{key:run['outputs'][key]['sha256'] for key in
            ('ritz_summary.json','ritz_result.json','current_soft_spectrum.json','moving_pad/same_field.json','shoulder_moment_actual.json')}}
    return dict(schema='q151-thin-two-finger-measured-K12-to-K16-and-four-pad-rules-v1',source=source,
          parent=s['parent'],endpoint=s['endpoint'],endpoint_sha256=idx['sha256'],nesting=inc,
          finger_gradient_indices=s['retained_full_gradient_indices'],final=f,
          radial_hand_and_shape=comparisons(s['quantities_adjacent'],HAND),radial_surfaces=comparisons(s['face_adjacent'],FACE),
          independent_source=axes,independent_peak_sampling=peak_axes,current_spectrum=s['spectrum_head'],
          source_stationary=f['projected_inf']<=2.e-5 and f['proper_pose'] and f['constraint_residual']<1.e-7,
          current_is_resolved_positive=spectrum['classification']=='resolved_positive' and eigen[0]>spectrum['tolerance'],
          pad_same_field={name:{k:v[k] for k in ('full_projected_inf','shell_part_inf','plus_minus_force_balance_N',
              'stationary_at_this_field','quantities')} for name,v in pad['rules'].items()},
          pad_axis_differences=pad['adjacent'],twice_penalty_same_field=pad['twice_penalty_same_field'],
          normal_offset_reference=s['current_hand']['definition_of_inward'],hand=s['current_hand'],
          source_shell_tangent={k:ev.get(k) for k in ('status','physical_dimension','allowed_dimension',
              'first_actual_full_matrix','max_actual_basis_error','max_original_tile_HVP_relative','whole_HVP_relative','elapsed_s')},
          timings_seconds=s['timing_s'],scope='Each K comparison uses its own stationary shell and both free spring travels. The four pad rules use only the signed K16 shell and travels. The pressure integral, center force, spring displacement, and normal offset from the fitted family retain separate definitions.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--descriptor',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--base',type=Path,default=BASE)
    args=parser.parse_args()
    result=receive(args.base,json.loads(args.descriptor.read_bytes()))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
