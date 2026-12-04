"""Actual deformed sectional tangents at a corrected zero-amplitude event."""
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import amplitude_canonical_first5_complete_phase_tangent_4f20805d as original
import amplitude_actual_deformed_section_4f20805d as section
import amplitude_saved_section_coordinates_4f20805d as recovery

radial, require = original.radial, original.require
save = original.scalar_atomic_json


def radial_slope(model, solver, row, x, g):
    off, J, _, _, _, _, D, norm = solver.control(row['degree'], False)
    lift = D[:, 0]
    cs = off + J @ x
    response = J @ lift
    require(norm > 0 and abs(response[0] - norm) <= 1e-9 * max(1., norm)
            and abs(response[1]) < 1e-8 and np.max(abs(model.gauge @ lift)) < 1e-8
            and np.max(abs(cs)) < 1e-8, 'Radial direction or boundary control changed')
    p = D.T @ g
    return dict(normalized_radial_derivative=float(p[0]), mm_per_natural_unit=float(norm),
                radial_force_N=float(p[0]/norm), fixed_CS_component_l2=float(np.linalg.norm(p[1:])),
                phase_projected_KKT_inf=float(max(0., -p[0], np.max(abs(p[1:])))),
                positive_radial_is_feasible=True)


def inspect(a, folder, model, solver, x, observed, expected_g, rule, node, free_c):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / 'tangent.json'
    if path.exists():
        prior = json.loads(path.read_bytes())
        require(prior['identity'] == node, 'Different boundary tangent')
        if prior.get('complete'):
            return prior
    off, J, _, _, _, _, D, norm = solver.control(45., not free_c)
    cs = off + J @ x
    require(np.max(abs(cs)) < 1e-8 and np.max(abs(model.gauge @ x)) < 1e-8 and
            D.shape == (3009, 3002 if free_c else 3001), 'Different boundary section')
    control = J[1:2] if free_c else J
    probes = section.saved_probes(folder, node, model, D, control, x)
    q = radial.SplitQuadrature(model, rule, False)
    q.fold_output, q.fold_external, q.fold_coverage = folder, {}, {}
    q.fold_skipped_indices, q.fold_cost_log, q.fold_source_contract = [], [], node
    result = dict(identity=node, x_sha256=radial.digest(x), complete=False,
                  section='fixed_S_free_C_linear_span' if free_c else 'fixed_CS_face',
                  control_C_S_mm=cs.tolist(), rule=rule.meta, dimension=D.shape[1])
    save(path, result)
    def guard():
        if time.monotonic() >= a.deadline:
            raise TimeoutError('Saved the actual boundary-tangent prefix')
    try:
        H, g, audit = section.complete_assembly(q, x, probes, D, guard)
        replay = np.linalg.norm(g-expected_g)/max(1., np.linalg.norm(expected_g))
        require(replay <= 2e-8 and all(abs(audit[k]-observed[k]) <= 1e-8*abs(observed[k])+1e-12
                for k in ('total_J','membrane_J','bending_J','quadrature_mid_abs',
                          'quadrature_exterior_abs','quadrature_interior_abs')),
                'Boundary tangent changed the signed field source')
        guard()
        R = D.T @ model._reference @ D
        R = (R+R.T)/2
        metric_error = np.linalg.norm(R-np.eye(len(R)), np.inf)
        require(metric_error < 1., 'Unresolved natural metric on the physical section')
        recovery.begin(folder)
        lam, physical, _, _, cached = section.spectrum_once(
            folder, node, model, solver, x, D, R, H, control, result['section'], audit)
        specific = original.bind(section.lowest_specific, physical_coefficients=recovery.coefficients)(
            q, x, model, D, R, H, lam, physical, 1.-metric_error, guard)
        if specific.get('needed'):
            specific['column_labels'] = ['analytic_HVP', 'centered_FD_1e-4','centered_FD_5e-5']
        resolved = (specific['lowest_eigenpair_relative_residual'] <= section.SIGN_GATE
                    and specific['margin_resolved'])
        classification = ('positive' if resolved and lam[0] > section.SIGN_GATE else
                          'negative' if resolved and lam[0] < -section.SIGN_GATE else 'unresolved')
        result.update(source_gate_replay=float(replay), assembly=audit, spectrum=cached,
                      lowest_specific=specific, lambda_min=float(lam[0]), lambda_max=float(lam[-1]),
                      natural_whitening_error=float(metric_error), inertia_class=classification,
                      negative_count=int(np.sum(lam < -section.SIGN_GATE)),
                      unresolved_count=int(np.sum(abs(lam) <= section.SIGN_GATE)))
        if free_c and classification == 'positive':
            # C-increasing physical lift in mm. Relax every fixed-C,S tangent.
            v, T = D[:, 0]/norm, D[:, 1:]
            require(abs(J[0] @ v-1.) < 1e-8 and np.max(abs(J @ T)) < 1e-8,
                    'Wrong harmonic tangent in radial Schur complement')
            K = T.T @ H @ T
            coupling = T.T @ (H @ v)
            coeff = cho_solve(cho_factor((K+K.T)/2, lower=True), coupling)
            relaxed = v-T @ coeff
            residual = np.linalg.norm(T.T @ (H @ relaxed))
            raw = float(v @ g)
            corrected = float(relaxed @ g)
            error = float(np.linalg.norm(coeff)*np.linalg.norm(T.T @ g))
            stiffness = float(relaxed @ H @ relaxed)
            require(stiffness > 0 and abs(J[0] @ relaxed-1.) < 1e-8 and
                    abs(J[1] @ relaxed) < 1e-8 and np.max(abs(model.gauge @ relaxed)) < 1e-8 and
                    residual <= 2e-7 * max(1.,np.linalg.norm(coupling)), 'Unresolved radial Schur action')
            result['released_C'] = dict(unrelaxed_force_N=raw, relaxed_force_N=corrected,
                fixed_face_residual_force_allowance_N=error, relaxed_stiffness_N_per_mm=stiffness,
                section_solve_residual=residual, face_projection_l2=float(np.linalg.norm(T.T @ g)),
                estimated_minimum_positive_C_mm=max(0.,-corrected/stiffness),
                local_quadratic_energy_change_J=-max(0.,-corrected)**2/(2000*stiffness),
                linearized_force_and_quadratic_estimates=True)
        if classification == 'negative':
            result['lowest_physical_mode_C_response_mm']=float(J[0] @ physical)
            result['finite_boundary_descent_demonstrated']=False
        result.update(complete=True, source_blocks=q.fold_coverage)
        save(path,result)
        return result
    finally:
        section.save_block_manifest(folder)
