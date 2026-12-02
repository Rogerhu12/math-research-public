"""Two fixed-input refinements of the localized physical shoulder response.

The second adjoint uses the five compact supports selected on the first mesh.
The linear correction reported below is a tangent vector on a numerical
kernel. No changed material is integrated by this entry.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from r938_local_cubic_fifth_adjoint_on_a_frozen_inverse_shoulder import analyze_saved


def compare(coarse, fine):
    sites = coarse['selected_fractions']
    order = [fine['selected_fractions'].index(v) for v in sites]
    radii = np.asarray(coarse['compact_bump_halfwidths'])
    if not np.array_equal(radii, np.asarray(fine['compact_bump_halfwidths'])[order]):
        raise ValueError('the compact bump supports differ between refinements')
    x = np.asarray(coarse['compact_bump_weak_matrix'])
    y = np.asarray(fine['compact_bump_weak_matrix'])[:, order]
    scale = np.linalg.norm(y, axis=1)
    if not np.isfinite(scale).all() or np.min(scale) <= 0.:
        return dict(status='zero or nonfinite row scale')
    a, b = x / scale[:, None], y / scale[:, None]
    error = np.linalg.norm(b-a, 2)
    first = np.linalg.svd(b[:3], full_matrices=True)
    kernel = first[2][3:].T
    lower = b[3:] @ kernel
    singular = np.linalg.svd(b, compute_uv=False)
    reduced = np.linalg.svd(lower, compute_uv=False)
    out = dict(status='fixed support comparison', selected_fractions=sites,
               fixed_bump_halfwidths=radii.tolist(), common_fine_row_scales=scale.tolist(),
               reordered_fine_matrix=y.tolist(), spectral_change=float(error),
               singular_coarse=np.linalg.svd(a, compute_uv=False).tolist(),
               singular_fine=singular.tolist(), transfer_singular=first[1].tolist(),
               projected_trace_singular=reduced.tolist(), comparison_is_interval_proof=False)
    for key, row in (('coarse', coarse), ('fine', fine)):
        sampled_scale = np.asarray(row['row_norms'])
        quadrature = row['normalized_bump_quadrature_change']
        out[key+'_12_vs_24_common_spectral_change_upper_estimate'] = float(
            np.sqrt(5.) * quadrature * np.linalg.norm(sampled_scale/scale))
    if min(singular[-1], first[1][-1], reduced[-1]) <= 0.:
        return out
    rhs = -np.asarray(fine['audit']['archived_I3_I5']) / scale[3:]
    try:
        amp = kernel @ np.linalg.solve(lower, rhs)
    except np.linalg.LinAlgError:
        out['tangent_step_status'] = 'projected linear solve singular'
        return out
    if not np.isfinite(amp).all():
        return out
    out['linearized_joint_step'] = dict(
        coefficient=amp.tolist(), unscaled_response=(y @ amp).tolist(),
        goal_I3_I5=fine['audit']['archived_I3_I5'],
        bump_log_amplitude_sup_bound=float(np.max(abs(amp)*35/(32*radii))),
        bump_log_derivative_sup_bound=float(np.max(abs(amp)*35*96/(32*25*np.sqrt(5)*radii**2))),
        bump_log_second_derivative_sup_bound=float(np.max(abs(amp)*35*6/(32*radii**3))),
        changed_material_integrations=0)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--summary', required=True)
    parser.add_argument('--state-dir', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_bytes())
    row = config['artifacts']['signed']
    frozen = config['saved_states']['signed']
    prior = Path(args.summary)
    state = Path(args.state_dir) / frozen['name']
    for path, digest in ((prior, row['summary_sha256']), (state, frozen['sha256'])):
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('changed input '+str(path))
    data = json.loads(prior.read_bytes())
    branch, = [rec for rec in data['branches'] if rec['name'] == config['branch_name']]
    if branch['status'] != 'complete' or branch['checkpoint'] != frozen:
        raise ValueError('the selected completed signed material differs')
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter_ns()
    out = dict(status='entered', branch=branch['name'], source_input=row,
               state=frozen, controls=branch['fixed_controls'], parameters=branch['parameters'],
               actual_lower={k:branch['final_independent'][k] for k in
                             ('I3','H2','H4','H6','H8','H10','Dsample','curvsample',
                              'kappa_D_over_10','old_oval_marked_lower_if_reached')},
               actual_I5=branch['actual_fixed_upper']['I5'], measurements=[],
               new_material_trajectories=0, proves_actual_rank=False, proves_finite_flex=False)
    def save():
        out['elapsed_ns'] = time.perf_counter_ns()-start
        temp = target.with_suffix('.tmp')
        temp.write_text(json.dumps(out, allow_nan=False)+'\n')
        temp.replace(target)
    save()
    try:
        fractions = None
        for rtol in config['rtols']:
            result = analyze_saved(prior, state, row['summary_sha256'],
                                   config['branch_name'], rtol=rtol, fractions=fractions)
            out['measurements'].append(result)
            save()
            if result['status'] != 'floating localized response':
                out['status'] = result['status']
                save()
                return
            if fractions is None:
                fractions = result['selected_fractions']
        out['comparison'] = compare(*out['measurements'])
        out['status'] = out['comparison']['status']
        save()
    except Exception as exc:
        out['status'] = 'partial'
        out['stop'] = f'{type(exc).__name__}: {exc}'
        save()
        raise


if __name__ == '__main__':
    main()
