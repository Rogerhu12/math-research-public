"""Classify each newly relaxed native held state with its own calibrated analytic Hessian."""
import time
import numpy as np


def next_loaded_state(ex, x0, d0, theta):
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_loaded_tangent_4f20805d import original_loaded_spectrum
    p = ex.args
    original_setting = p.stability
    scheduled = original_setting == 'all' or (original_setting != 'none' and any(
        abs(np.rad2deg(theta)-float(a))<1.e-6 for a in original_setting.split(',')))
    if not scheduled:
        return ex.solve(x0,d0,theta)
    # This reproduces the original minimizer before the old finite-difference eigensolve.
    try:
        p.stability = 'none'
        candidate, x, d = ex.solve(x0,d0,theta)
    finally:
        p.stability = original_setting
    clock=time.monotonic()
    evidence = dict(trial_x_sha256=raw(x),trial_d_sha256=raw(d),scope='Current native shell, pad, spring and end operator only.')
    if candidate['stationary'] and candidate['proper_pose']:
        try:
            report=original_loaded_spectrum(ex,x,theta,d)
            weakest=report['weakest_original_full_gradient']
            lam=report['active_side_lowest'];half=weakest[-1]['centered_rayleigh']
            residual=report['lowest_unsymmetrized_eigen_residual']
            tolerance=max(report['tolerance'],2.e-4,5*abs(lam-half),5*residual)
            cal=report['original_contact_gradient_validation']
            eigen=np.asarray(report['sorted_eigenvalues'])
            evidence.update(dimension=report['dimension'],classification=report['classification'],
                            smallest=lam,tolerance=tolerance,half_step_rayleigh=half,unsymmetric_residual=residual,
                            projected_inf=report['projected_inf'],eigenvalues_sha256=raw(eigen),
                            same_finite_sets=cal['all_probed_active_sets_unchanged'],
                            probed_HVPs_consistent=cal['all_probed_HVPs_consistent'],
                            material_validation=report['native_material_check'],seconds=time.monotonic()-clock)
            if (report['classification']=='resolved_positive' and lam>tolerance and
                    report['projected_inf']<=p.gtol and evidence['same_finite_sets'] and evidence['probed_HVPs_consistent']):
                candidate['stability_check']=dict(converged=True,least_ritz_curvature=lam,half_step_rayleigh=half,
                     eigen_residual=residual,negative_resolved=False,tolerance=tolerance,branch_restart_count=0,
                     neutral_or_unresolved=False,method='calibrated complete native analytic Hessian')
                candidate['stability_status']='no_resolved_negative'
                evidence['used_for_this_transition']=True
                candidate['analytic_native_spectrum']=evidence
                return candidate,x,d
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            evidence.update(calibration_error=type(exc).__name__,message=str(exc)[:600],seconds=time.monotonic()-clock)
    else:
        evidence['initial_native_stationary']=candidate['stationary']
        evidence['initial_proper_pose']=candidate['proper_pose']
    # Use the original starting state, signed-curvature perturbations and two-sided restart rule.
    row,x,d=ex.solve(x0,d0,theta)
    evidence.update(used_for_this_transition=False,original_restart_or_classification=row['stability_status'])
    row['analytic_native_spectrum']=evidence
    return row,x,d
