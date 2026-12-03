"""Contact quadrature and penalty readback at one signed stationary constrained shell field."""
from time import monotonic

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw


def finger_quantities(stats,torque,energy):
    values={'contact_J':float(energy/1000),'drive_torque_Nm':float(torque/1000)}
    for n,finger in enumerate(stats['fingers']):
        for k in ('outward_center_force_N','pressure_normal_force_N','active_area_mm2','peak_overlap_mm',
                  'inward_from_fitted_family_mm'):
            if k in finger:
                values[('plus' if n==0 else 'minus')+'_'+k]=float(finger[k])
    return values


def difference(coarse,fine):
    result={}
    for name in sorted(set(coarse)|set(fine)):
        a,b=coarse.get(name),fine.get(name)
        delta=abs(a-b) if a is not None and b is not None else None
        r=delta/abs(b) if delta is not None and b!=0 else None
        result[name]={'coarse':a,'fine':b,'absolute_difference':delta,'relative_to_fine':r,
                      'within_two_percent':r is not None and r<=.02}
    return result


def read_rule(shell,iso,x,d,theta,p,nr,nt):
    from contact_waist_4f20805d import Contact
    start=monotonic()
    cp=Contact(shell,nr,nt,p.radius)
    energy,g,gd,moment,stats=cp.value(x,theta,d,p.penalty)
    fitted=iso.evaluate(x,theta,stats)
    fingers=[dict(s) for s in stats['fingers']]
    details=dict(radial_panels=nr,angular_nodes=nt,penalty_N_per_mm3=p.penalty,
                 quantities=finger_quantities(stats,moment,energy),fingers=fingers,
                 fit=fitted,rest_centers=cp.rest_centers.tolist(),
                 short_axis_initial_skin_width_mm=cp.short_axis_skin_width_mm,
                 reference_material_area_mm2=float(sum(np.sum(b.weights) for b in cp.bands)),
                 active_node_counts=[int(s['active_nodes']) for s in fingers],
                 material_band_weights=[raw(b.weights) for b in cp.bands],
                 raw_contact_gradient_sha256=raw(g),elapsed_s=monotonic()-start)
    return cp,g,gd,details


def compare_rules(shell,iso,x,d,theta,p,W,terminal,archived,coarse_shape=(48,1536),fine_shape=(96,3072)):
    """Return the new exact projected gradient and fine Contact for the subsequent conditional solve.

    Terminal fields must contain the saved physical shell, contact and final projected total gradients.
    A caller with only a scalar residual can provide an exact raw source gradient in a new evaluation first.
    """
    check(p.gap=='fixed' and p.end=='free' and np.array_equal(d,np.zeros(2)),
          'This continuation currently supports the fixed-gap/free-bottom branch')
    check(x.shape==(W.shape[0],) and terminal['shell_gradient'].shape==x.shape and
          terminal['contact_gradient'].shape==x.shape and terminal['projected_total'].shape==(W.shape[1],),
          'Wrong terminal shell or allowed-coordinate gradient')
    source=terminal['shell_gradient']
    stored_contact=terminal['contact_gradient']
    prior=W.T@(source+stored_contact)
    check(np.allclose(prior,terminal['projected_total'],rtol=2.e-7,atol=1.e-10) and
          np.isclose(np.max(abs(prior)),archived['projected_inf'],rtol=2.e-7,atol=1.e-10) and
          archived['proper_pose'] and archived['projected_inf']<=p.gtol,'Wrong signed parent residual or pose')
    coarse,cg,_,baseline=read_rule(shell,iso,x,d,theta,p,*coarse_shape)
    del coarse
    b=baseline['quantities']
    check(np.isclose(b['contact_J'],archived['contact_J'],rtol=2.e-7,atol=2.e-11) and
          np.isclose(b['drive_torque_Nm'],archived['drive_torque_Nm'],rtol=2.e-7,atol=1.e-10) and
          np.allclose([b['plus_outward_center_force_N'],b['minus_outward_center_force_N']],archived['finger_N'],rtol=2.e-7,atol=2.e-8),
          'Original signed contact force, energy or torque changed')
    replay=float(np.linalg.norm(cg-stored_contact))
    check(replay<=1.e-9+2.e-7*np.linalg.norm(stored_contact),'Coarse raw contact gradient differs from the archived signed array')
    fine,gf,_,finer=read_rule(shell,iso,x,d,theta,p,*fine_shape)
    check(np.allclose(baseline['rest_centers'],finer['rest_centers'],rtol=0,atol=1.e-12) and
          np.isclose(baseline['short_axis_initial_skin_width_mm'],finer['short_axis_initial_skin_width_mm'],rtol=1.e-13,atol=1.e-12),
          'Refinement changed actual finger centers or rest gap')
    projected=W.T@(source+gf)
    delta=W.T@(gf-stored_contact)
    addition=np.max(abs(prior+delta-projected))
    check(addition<1.e-9+1.e-8*np.max(abs(projected)),'Direct and increment-based full residuals disagree')
    coarse_r=np.max(abs(prior));delta_r=np.max(abs(delta));fine_r=np.max(abs(projected))
    doubled=W.T@(source+2*gf)
    result=dict(coarse=baseline,fine=finer,inputs=dict(x_sha256=raw(x),d_sha256=raw(d),W_sha256=raw(W),
                    original_shell_gradient_sha256=raw(source),signed_projected_total_sha256=raw(terminal['projected_total'])),
                coarse_contact_gradient_replay_l2=replay,same_field= difference(b,finer['quantities']),
                original_projected_inf=float(coarse_r),projected_contact_delta_inf=float(delta_r),
                triangle_lower=float(max(0.,delta_r-coarse_r)),triangle_upper=float(delta_r+coarse_r),
                new_full_projected_inf=float(fine_r),new_full_projected_l2=float(np.linalg.norm(projected)),
                incremental_direct_max_difference=float(addition),new_grid_stationary=bool(fine_r<=p.gtol),
                twice_penalty_same_field=dict(penalty_N_per_mm3=2*p.penalty,full_projected_inf=float(np.max(abs(doubled))),
                        stationary=bool(np.max(abs(doubled))<=p.gtol),evaluated_only=True),
                zero_new_shell_objective_traversals=True,zero_new_equilibria=True)
    return fine,projected,result
