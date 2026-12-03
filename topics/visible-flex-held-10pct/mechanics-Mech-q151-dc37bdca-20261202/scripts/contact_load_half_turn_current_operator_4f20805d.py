"""Compare the actual contact operators under a half turn and exchanged finger labels on one signed shell field."""
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw


def compare_half_turn(control,x,d,source_shell_gradient,original_gradient,original_head,other_theta,guard):
    from contact_loaded_tangent_4f20805d import assemble_loaded,validate_loaded
    W=control.W;p=control.p;cp=control.cp;k=control.stiffness
    soft=k is not None
    check(abs(abs(other_theta-control.theta)-np.pi)<1.e-12 and original_head['dimension']==W.shape[1]+2*soft
          and source_shell_gradient.shape==x.shape and original_gradient.shape==(original_head['dimension'],),
          'The operator comparison needs the same retained shell and a half turn')
    perm=np.arange(original_head['dimension'])
    if soft:perm[-2:]=perm[-2:][::-1].copy()
    H1,g1,ids1,m1=assemble_loaded(cp,x,control.theta,d,p.penalty,W,spring_stiffness=k,guard=guard)
    swapped=d[::-1].copy()
    H2,g2,ids2,m2=assemble_loaded(cp,x,other_theta,swapped,p.penalty,W,spring_stiffness=k,guard=guard)
    validation=validate_loaded(cp,x,other_theta,swapped,p.penalty,W,H2,g2,ids2,m2,p.hessian_step,
                               spring_stiffness=k,guard=guard)
    flipped={(1-f,*tail) for f,*tail in ids2}
    delta=H2[np.ix_(perm,perm)]-H1
    norm=float(np.linalg.norm((delta+delta.T)/2,'fro'))
    u1,cg1,gd1,t1,stats1=cp.value(x,control.theta,d,p.penalty)
    u2,cg2,gd2,t2,stats2=cp.value(x,other_theta,swapped,p.penalty)
    full=W.T@(source_shell_gradient+cg2)
    if soft:full=np.r_[full,gd2+k*swapped]
    g1check=W.T@(source_shell_gradient+cg1)
    if soft:g1check=np.r_[g1check,gd1+k*d]
    check(np.max(abs(g1check-original_gradient))<1.e-8 and abs(np.max(abs(g1check))-original_head['projected_inf'])<1.e-8,
          'The given full spectrum and gradient belong to a different reference field')
    reference=original_head['active_side_lowest'];tol=original_head['tolerance'];lower=reference-norm
    source_positive=original_head['classification']=='resolved_positive' and reference>tol
    same_ids=flipped==ids1
    edge_free=m1['nodes_within_contact_boundary_band']==m2['nodes_within_contact_boundary_band']==0
    sampled_tests=validation['all_probed_HVPs_consistent'] and validation['all_probed_active_sets_unchanged']
    equilibrated=(np.max(abs(full))<=p.gtol and np.max(abs(control.rows@x))<1.e-7 and
                   control.ex.pose_branch(x,p.end=='sync')['proper_pose'])
    return dict(source_theta_deg=float(np.rad2deg(control.theta)),new_theta_deg=float(np.rad2deg(other_theta)),
        x_sha256=raw(x),source_d_mm=d.tolist(),new_d_mm=swapped.tolist(),shell_gradient_sha256=raw(source_shell_gradient),
        unchanged_shell_x_and_W=True,source_full_allowed=int(len(original_gradient)),new_full_allowed=int(len(full)),
        source_original_spectrum=original_head,new_stationary_proper=bool(equilibrated),
        virtual_full_gradient_inf=float(np.max(abs(full))),permuted_full_gradient_inf_difference=float(np.max(abs(full[perm]-original_gradient))),
        source_active_nodes=len(ids1),new_active_nodes=len(ids2),active_set_symmetric_difference_after_label_swap=len(flipped^ids1),
        original_contact_boundary=m1,new_contact_boundary=m2,new_signed_contact_validation=validation,
        projected_symmetric_contact_and_spring_difference_Frobenius=norm,
        unsymmetrized_difference_Frobenius=float(np.linalg.norm(delta,'fro')),
        minimum_eigenvalue_lower_from_full_current_source=lower,existing_spectrum_resolution=tol,
        qualified_virtual_positive_finite_equilibrium=bool(source_positive and same_ids and edge_free and sampled_tests and equilibrated and lower>tol),
        direct_contact_energy_difference_J=float((u2-u1)/1000),drive_torque_difference_Nm=float((t2-t1)/1000),
        exchanged_finger_reaction_difference_N=(gd1-gd2[::-1]).tolist(),
        new_shell_integral_evaluations=0,new_full_shell_spectrum_assemblies=0,new_equilibrium_solves=0,
        actual_opposite_history_propagated=False,
        scope='Both matrices are the current finite-dimensional, double-precision contact and spring tangents. The shell tangent is identical at the shared shell field. The stated Weyl comparison applies to the virtual opposite control and does not identify a history reached from a separate seed.')
