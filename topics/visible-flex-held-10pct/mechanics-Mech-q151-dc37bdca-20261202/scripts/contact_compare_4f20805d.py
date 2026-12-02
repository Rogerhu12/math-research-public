"""Compare adjacent contact traces on both sweeps and at independently sampled extrema."""
import argparse
import json
from pathlib import Path

import numpy as np


def phase_key(row):
    return row['direction'],round(row['theta_deg'],7)


def numeric_series(rows):
    measures = {k:[r[k] for r in rows] for k in (
        'membrane_J','bending_J','total_potential_J','drive_torque_Nm','surface_abs',
        'exterior_min','exterior_max','interior_min','interior_max',
        'projected_amplitude_ratio','radius_R2_ratio','fitted_family_rms_mm')}
    for i,label in enumerate(('plus','minus')):
        for name in ('outward_center_force_N','center_travel_mm'):
            measures[label+'_'+name] = [r['fingers'][i][name] for r in rows]
    return {k:np.array(v,float) for k,v in measures.items()}


def comparison(coarse, fine):
    a,b = coarse['states'],fine['states']
    ak,bk = [phase_key(r) for r in a],[phase_key(r) for r in b]
    if len(set(ak))!=len(ak) or len(set(bk))!=len(bk):
        raise ValueError('duplicate phase in the same sweep')
    by_key = {k:i for i,k in enumerate(bk)}
    if any(k not in by_key for k in ak):
        raise ValueError('fine angular grid must include every coarse point on its own sweep')
    if not ak or ak[0]!=bk[0] or ak[-1]!=bk[-1]:
        raise ValueError('trace endpoints differ')
    idx = np.array([by_key[k] for k in ak])
    av,bv = numeric_series(a),numeric_series(b)
    data = {}
    for name,v in av.items():
        f = bv[name]
        scale = max(abs(f).max(),abs(v).max())
        # The absolute floor is only roundoff at zero; do not use a load- or
        # stiffness-dependent floor that would hide a weak physical signal.
        if scale < 1.e-11:
            data[name] = dict(zero_at_both_levels=True,max_abs=float(scale),
                              max_fraction=0.)
            continue
        mismatch = abs(v-f[idx])
        k = int(np.argmax(mismatch))
        extrema = []
        for direction in set(r['direction'] for r in a):
            x = v[np.array([r['direction']==direction for r in a])]
            y = f[np.array([r['direction']==direction for r in b])]
            extrema += [abs(x.max()-y.max()),abs(x.min()-y.min())]
        pd,ed = float(mismatch[k]/scale),float(max(extrema)/scale)
        data[name] = dict(common_phase_rel=pd,sweep_extrema_rel=ed,max_fraction=max(pd,ed),
                          normalization=float(scale),worst_direction=a[k]['direction'],
                          worst_theta_deg=a[k]['theta_deg'])
    def health(run):
        s = run['states']
        return dict(all_states_stationary=all(r['stationary'] for r in s),
                    max_grad_inf_scaled=max(r['grad_inf_scaled'] for r in s),
                    max_overlap_mm=max(f['peak_overlap_mm'] for r in s for f in r['fingers']),
                    min_area_ratio=min(r['min_area_ratio'] for r in s),
                    end_potential_J=s[-1]['total_potential_J'],
                    end_fitted_family_rms_mm=s[-1]['fitted_family_rms_mm'],
                    releases=[dict(hand=r['release'],from_theta_deg=r['theta_deg'],
                                   stationary=r['stationary'],residual_J=r['total_potential_J'],
                                   fitted_family_rms_mm=r['fitted_family_rms_mm'],
                                   fitted_alpha_deg=r['fitted_alpha_mod180_deg'])
                              for r in run['releases']])
    aa,bb = health(coarse),health(fine)
    identical = ('h','gap','end','finger_stiffness','radius')
    if any(coarse['parameters'][k]!=fine['parameters'][k] for k in identical):
        raise ValueError('different physical boundary or material inputs')
    keys = ('nr','nt','K','M','contact_radial','contact_angular','step','angles','penalty')
    delta = {k:[coarse['parameters'][k],fine['parameters'][k]] for k in keys
             if coarse['parameters'][k]!=fine['parameters'][k]}
    if not delta:
        raise ValueError('same discretization, angle step and penalty')
    required = ('membrane_J','bending_J','total_potential_J','drive_torque_Nm','surface_abs',
                'exterior_min','exterior_max','interior_min','interior_max',
                'projected_amplitude_ratio','radius_R2_ratio','plus_outward_center_force_N',
                'minus_outward_center_force_N','plus_center_travel_mm','minus_center_travel_mm')
    worst = max(required,key=lambda k:data[k]['max_fraction'])
    return dict(changed=delta,coarse=aa,fine=bb,metrics=data,required_metrics=required,
                worst_required_metric=worst,max_required_fraction=data[worst]['max_fraction'],
                accepted_loaded_comparison=bool(data[worst]['max_fraction']<=.02 and
                    aa['all_states_stationary'] and bb['all_states_stationary'] and
                    aa['min_area_ratio']>0 and bb['min_area_ratio']>0))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('coarse',type=Path)
    p.add_argument('fine',type=Path)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    def load(path):
        path=path/'cycle.json' if path.is_dir() else path
        return json.loads(path.read_text())
    result=comparison(load(a.coarse),load(a.fine))
    output=json.dumps(result,indent=2,allow_nan=False)+'\n'
    if a.out:
        a.out.write_text(output)
    else:
        print(output,end='')


if __name__=='__main__':
    main()
