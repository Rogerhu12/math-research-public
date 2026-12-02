"""Compare adjacent contact traces on both sweeps and at independently sampled extrema."""
import argparse
import json
from pathlib import Path

import numpy as np


def phase_key(row):
    return row['direction'],round(row['theta_deg'],7)


def sweep_values(values, rows, direction):
    indices = [i for i,r in enumerate(rows) if r['direction']==direction]
    if direction=='decreasing' and indices and indices[0]>0:
        indices.insert(0,indices[0]-1)
    return values[indices]


def full_cycle(rows):
    angles = np.asarray([r['theta_deg'] for r in rows])
    if len(angles)<3 or not np.allclose(angles[[0,-1]],0.,rtol=0.,atol=1e-7):
        return False
    peak = int(np.argmax(angles))
    return bool(0 < peak < len(angles)-1 and abs(angles[peak]-360.)<=1e-7 and
                np.all(np.diff(angles[:peak+1])>0) and np.all(np.diff(angles[peak:])<0) and
                all(r['direction']=='increasing' for r in rows[:peak+1]) and
                all(r['direction']=='decreasing' for r in rows[peak+1:]))


def release_coverage(run):
    rows = run['states']
    expected = {int(np.argmax([r['total_potential_J'] for r in rows])),
                int(np.argmin([r['projected_amplitude_ratio'] for r in rows]))}
    for theta in (45.,90.,360.):
        idx = next((i for i,r in enumerate(rows) if abs(r['theta_deg']-theta)<1.e-7),None)
        if idx is not None:
            expected.add(idx)
    expected = {(i,hand) for i in expected for hand in ('waist','polar')}
    present = {(r['from_index'],r['release']) for r in run['releases']}
    missing = sorted(expected-present)
    complete = not missing and len(present)==len(run['releases'])
    return dict(completed_all_requested=complete,requested=len(expected),observed=len(present),
                missing=[dict(from_index=i,hand=hand) for i,hand in missing])


def quiet_floor(name):
    if name.endswith('_J'):
        return 1.e-6
    if name.endswith('_Nm'):
        return 1.e-5
    if name.endswith('_N') or name.endswith('_mm') or name.endswith('_mm2'):
        return 1.e-3
    if name.endswith('_ratio'):
        return 1.e-4
    return 2.e-5  # dimensionless surface strain


def numeric_series(rows):
    measures = {k:[r[k] for r in rows] for k in (
        'membrane_J','bending_J','total_potential_J','drive_torque_Nm','surface_abs',
        'exterior_min','exterior_max','interior_min','interior_max',
        'projected_amplitude_ratio','radius_R2_ratio','fitted_family_rms_mm')}
    for i,label in enumerate(('plus','minus')):
        for name in ('outward_center_force_N','center_travel_mm','active_area_mm2','peak_overlap_mm'):
            measures[label+'_'+name] = [r['fingers'][i][name] for r in rows]
        # The contact-local indicator is zero when no pressure footprint exists.
        measures[label+'_inward_from_fitted_family_mm'] = [
            f['inward_from_fitted_family_mm'] if f['active_nodes'] else 0.
            for r in rows for f in (r['fingers'][i],)]
    if all('upper_drive_torque_Nm' in r and 'lower_drive_torque_Nm' in r for r in rows):
        for key in ('upper_drive_torque_Nm','lower_drive_torque_Nm'):
            measures[key] = [r[key] for r in rows]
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
    for name in av.keys() & bv.keys():
        v = av[name]
        f = bv[name]
        scale = max(abs(f).max(),abs(v).max())
        mismatch = abs(v-f[idx])
        k = int(np.argmax(mismatch))
        floor = quiet_floor(name)
        both = np.maximum(abs(v),abs(f[idx]))
        quiet = both <= floor
        # Quiet signals are judged against their absolute floor; the rest
        # must agree locally, including small nonzero loads on either sweep.
        ratio = mismatch / np.where(quiet, floor, .02*both)
        j = int(np.argmax(ratio))
        extrema = []
        extrema_pass = True
        for direction in set(r['direction'] for r in a):
            x, y = sweep_values(v,a,direction),sweep_values(f,b,direction)
            for xx, yy in ((x.max(),y.max()),(x.min(),y.min())):
                err = abs(xx-yy)
                e_scale = max(abs(xx),abs(yy))
                extrema.append(err)
                extrema_pass &= err <= (floor if e_scale<=floor else .02*e_scale)
        norm = max(scale,floor)
        pd,ed = float(mismatch[k]/norm),float(max(extrema)/norm)
        data[name] = dict(common_phase_rel=pd,sweep_extrema_rel=ed,max_fraction=max(pd,ed),
                          normalization=float(norm),signal_peak=float(scale),worst_direction=a[k]['direction'],
                          worst_theta_deg=a[k]['theta_deg'],absolute_quiet_floor=floor,
                          max_quiet_difference=float(mismatch[quiet].max(initial=0.)),
                          max_local_nonquiet_fraction=float((mismatch[~quiet]/both[~quiet]).max(initial=0.)),
                          max_local_gate_ratio=float(ratio[j]),worst_local_direction=a[j]['direction'],
                          worst_local_theta_deg=a[j]['theta_deg'],extrema_pass=bool(extrema_pass),
                          pass_state_and_extrema=bool(ratio[j]<=1. and extrema_pass))
    def health(run):
        s = run['states']
        checks = [r['stability_check'] for r in s if r.get('stability_check') is not None]
        return dict(full_cycle=full_cycle(s),state_count=len(s),
                    checked_stability_states=len(checks),
                    failed_stability_checks=sum(not c.get('converged') for c in checks),
                    known_negative_states=sum(bool(c.get('negative_resolved')) for c in checks),
                    all_states_stationary=all(r['stationary'] for r in s),
                    max_grad_inf_scaled=max(r['grad_inf_scaled'] for r in s),
                    max_overlap_mm=max(f['peak_overlap_mm'] for r in s for f in r['fingers']),
                    min_area_ratio=min(r['min_area_ratio'] for r in s),
                    end_potential_J=s[-1]['total_potential_J'],
                    end_fitted_family_rms_mm=s[-1]['fitted_family_rms_mm'],
                    external_work=run.get('external_work'),
                    release_coverage=release_coverage(run),
                    releases=[dict(hand=r['release'],from_theta_deg=r['theta_deg'],
                                   stationary=r['stationary'],residual_J=r['total_potential_J'],
                                   stability_status=r.get('stability_status','unchecked'),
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
    required = sorted(data)
    worst = max(required,key=lambda k:data[k]['max_fraction'])
    agreed = all(data[k]['pass_state_and_extrema'] and (data[k]['normalization']<=data[k]['absolute_quiet_floor']
                 or data[k]['max_fraction']<=.02) for k in required)
    passed = agreed and all(h['all_states_stationary'] and h['min_area_ratio']>0 and
                            not h['known_negative_states'] and not h['failed_stability_checks'] for h in (aa,bb))
    complete = aa['full_cycle'] and bb['full_cycle']
    return dict(changed=delta,coarse=aa,fine=bb,metrics=data,required_metrics=required,
                worst_required_metric=worst,max_required_fraction=data[worst]['max_fraction'],
                both_cover_full_cycle=complete,accepted_loaded_comparison=bool(passed),
                accepted_full_loaded_cycle=bool(passed and complete),
                failed_observables=[k for k in required if not data[k]['pass_state_and_extrema'] or
                    (data[k]['normalization']>data[k]['absolute_quiet_floor'] and data[k]['max_fraction']>.02)])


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
