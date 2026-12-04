"""Verify the measured two-space radial comparison at the 0.1-mm, 5-degree equilibrium."""
import argparse
import hashlib
import json
from pathlib import Path


def signed(path, digest):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=digest:
        raise ValueError('Changed signed document '+str(path))
    return json.loads(raw)


def receive(folder, p):
    mf=signed(folder/'run.json',p['manifest_sha256'])
    if not (str(mf['run_id'])==str(p['run']) and mf['solver_step']=='success' and mf['source_sha']==p['producer']
            and mf['script_sha256']==p['script_sha256'] and mf['case']==p['case']):
        raise ValueError('Wrong source producer')
    docs={}
    for name, digest in p['documents'].items():
        if mf['outputs'][name]['sha256']!=digest:
            raise ValueError('Different declared archive member '+name)
        docs[name]=signed(folder/'output'/name,digest)
    d=docs['W2_result.json']
    metric=d['measured_G3_natural']
    field=d['actual_field']
    state=mf['outputs'][field['member']]
    if not (d['complete'] and d['contract']==docs['W2_identity.json']['contract']
            and d['actual_parent']['field']['x_sha256']==p['original_field_sha256']
            and field['x_sha256']==state['npy_raw_payload_sha256']['x.npy'] and field['npz_sha256']==state['sha256']
            and d['source_stationary_all_rules'] and d['h_mm']==.1 and d['control']=={'degree':5.0,'target_mm':None}
            and metric['old_dimension']==2937 and metric['new_columns']==231 and d['representation']['new_dimension']==3168
            and metric['source_blocks']==654 and metric['natural_reference_only'] and d['W2_whitening']['discarded_directions']==0
            and not d['W2_whitening']['physical_eigenvalues_clipped'] and not d['deformed_stability_evaluated']):
        raise ValueError('Wrong equilibrium, dimension or scope')
    comparisons={}
    for tag, group in d['comparisons'].items():
        values=group['observables']
        ok=all(v['passes_fine_2pct'] for v in values.values())
        if ok!=group['all_primary_2pct']:
            raise ValueError('Inconsistent physical-quantity comparison')
        comparisons[tag]=dict(all_required_2pct=bool(ok),fine_denominator_relative={k:v['relative_to_abs_fine'] for k,v in values.items()})
    ok=all(v['all_required_2pct'] for v in comparisons.values())
    if ok!=d['all_required_adjacent_quantities_2pct']:
        raise ValueError('Inconsistent final qualification')
    keys=('membrane_J','bending_J','total_J','C_mm','C_over_C0','torque_Nm','S_constraint_reaction_N',
          'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs')
    return dict(parameters=p,source_contract=d['contract'],control=d['control'],h_mm=.1,M=d['M'],F_degrees=d['F_degrees'],
        native_material_rings=d['native_material_rings'],natural_reference_dimension=3168,
        parent_field=d['actual_parent']['field'],corrected_field=field,added_dimensions=231,
        embedded_G3_projected_inf=d['embedded_G3']['projected_inf'],
        corrected_residuals={k:dict(complete=d[k]['projected_inf'],retained_W1=d[k]['retained_W1_projected_inf'])
                             for k in ('G3','G5','G5_512')},
        G5_512_including_equator_and_control_ring={k:d['corrected_W2_with_traces'][k] for k in keys},
        W1_G5_512_including_equator_and_control_ring={k:d['original_W1_with_traces'][k] for k in keys},
        comparisons=comparisons,meridional_W1_to_W2_and_existing_source_axes_qualified=ok,
        deformed_stability_evaluated=False)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base',type=Path)
    parser.add_argument('plan',type=Path)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    plan=json.loads(args.plan.read_bytes())
    result=receive(args.base/plan['folder'],plan)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
