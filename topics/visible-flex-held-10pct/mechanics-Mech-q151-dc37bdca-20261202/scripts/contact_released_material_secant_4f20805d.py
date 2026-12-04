"""Carry the measured material shift of one released shell as an additional displacement."""
from copy import copy

import numpy as np
from scipy.linalg import solve

from contact_F15_30deg_fine_4f20805d import check, raw


def secant_shell(original, parent, seed, guard):
    """Preserve the old trial space on every grid and add the same six-jet field everywhere."""
    sh = copy(original)
    sh.basis = copy(original.basis)
    sh.s = copy(original.s)
    sh.s.basis = sh.basis
    sh.size = original.size + 1
    sh.s.size = sh.size + 2
    step = seed['candidate']['step']
    phase = step * 2*np.pi/512
    rotation = np.asarray(seed['seed']['row_right_alignment_matrix'])
    translation = np.asarray(seed['seed']['alignment_translation_mm'])
    check(rotation.shape==(3,3) and np.linalg.det(rotation)>0 and
          np.allclose(rotation.T@rotation,np.eye(3),rtol=0,atol=2.e-12) and
          translation.shape==(3,) and parent.shape==(original.size,) and step<0,
          'Wrong signed material-shift seed or rigid registration')

    def sampled_shift(chart, q, u, side, old_jets):
        # Full, uniformly spaced angular grids admit an exact index permutation.
        u = np.asarray(u)
        n = len(u)
        count = round(step*n/512)
        if (step*n == count*512 and
                np.allclose(u,u[0]+np.arange(n)*(2*np.pi/n),rtol=0,atol=3.e-13)):
            return np.roll(old_jets,-count,axis=2)
        return original.sample(chart,q,(u+phase)%(2*np.pi),side).jets(parent)

    def difference(shifted, before):
        result = shifted@rotation
        result[0] += translation
        return result-before

    def sample(chart,q,u,side):
        old = original.sample(chart,q,u,side)
        before = old.jets(parent)
        added = difference(sampled_shift(chart,q,u,side,before),before)
        old.basis.extra = list(old.basis.extra) + [added]
        old.size = sh.size
        return old

    native = original.grid
    parent_native = original.jets(parent)
    added = np.empty_like(parent_native)
    replay = []
    for chart,mask in [('shoulder',native.dq<0),('cap',native.dq>=0)]:
        for side in (1,-1):
            ids = np.flatnonzero(mask & (native.side==side))
            max_error = np.zeros(6)
            for first in range(0,len(ids),4):
                guard()
                rows = ids[first:first+4]
                old = original.sample(chart,native.q[rows],native.u,side)
                before = old.jets(parent)
                # Use the actual sampled shifted field for the native target; the old
                # native field is the subtrahend to reproduce the target at coefficient 1.
                shifted = original.sample(chart,native.q[rows],(native.u+phase)%(2*np.pi),side).jets(parent)
                added[:,rows] = difference(shifted,parent_native[:,rows])
                independent = difference(sampled_shift(chart,native.q[rows],native.u,side,before),before)
                max_error = np.maximum(max_error,np.max(abs(added[:,rows]-independent),axis=(1,2,3)))
            replay.append(dict(chart=chart,side=side,rows=int(len(ids)),max_native_sampler_six_jet=max_error.tolist()))
    sh.basis.extra = list(original.basis.extra)+[added]
    sh.sample = sample
    er = np.stack((np.cos(native.u),np.sin(native.u),np.zeros_like(native.u)),axis=-1)
    observables = []
    for trig in (np.cos,np.sin):
        forces = np.zeros_like(native.y0[0])
        forces[sh.rings] = er*(2*trig(2*native.u)/(len(native.u)*len(sh.rings)))[:,None]
        observables.append(sh.position_adjoint(forces))
    sh.observables = np.asarray(observables)
    check(np.array_equal(sh.observables[:,:-1],original.observables),'The old waist readout changed')
    sh.gauge = sh.pose_rows(sh.registration_weights,native.yr[0])
    sh._reference = None
    return sh,dict(phase_rad=float(phase),native_vs_offgrid=replay,old_coefficients=int(original.size),
                   shift_alignment_determinant=float(np.linalg.det(rotation)),
                   native_secant_raw_sha256=raw(added),field='X_parent(q,u+s) @ R + t - X_parent(q,u); translation in the position jet only')


def preserve_frame(sh,A0,W0,H0,seed_x):
    """Border the signed old natural metric by the actual displacement without dropping a direction."""
    from q151_ritz import D
    n = sh.size-1
    check(A0.shape==(6,n) and W0.shape==(n,n-6) and H0.shape==(n,n),'Wrong physical parent frame')
    top = ((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None]
    A = sh.frame(top)
    row_scale = np.linalg.norm(A0,axis=1)
    mismatch = float(np.max(np.linalg.norm(A[:,:-1]-A0,axis=1)/row_scale))
    check(mismatch<2.e-10,'Upper body-frame gauge changed on the old directions')
    unit = np.zeros(sh.size);unit[-1] = 1.
    action = sh.hessian_action(np.zeros(sh.size))
    cross = action(unit)
    old_metric = W0.T@H0@W0
    particular = -np.linalg.lstsq(A[:,:n]/row_scale[:,None],A[:,-1]/row_scale,rcond=None)[0]
    border = W0.T@(H0@particular+cross[:n])
    beta = solve((old_metric+old_metric.T)/2,border,assume_a='pos')
    v = np.r_[particular-W0@beta,1.]
    measured = action(v)
    norm2 = float(v@measured)
    reconstructed = float(v[:-1]@H0@v[:-1]+2*v[:-1]@cross[:-1]+cross[-1])
    check(norm2>0 and np.isfinite(norm2) and abs(norm2-reconstructed)<=2.e-8*(1+abs(norm2)),
          'The new displacement has unresolved natural stiffness in the signed coordinate system')
    v /= np.sqrt(norm2)
    W = np.zeros((n+1,n-5));W[:-1,:-1]=W0;W[:,-1]=v
    hv = action(v)
    offdiag = float(np.linalg.norm(W0.T@hv[:-1]))
    new_norm = float(v@hv)
    gauge = float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    seed_constraint = float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@seed_x)))
    check(np.array_equal(W[:-1,:-1],W0) and gauge<1.e-7 and
          offdiag<2.e-6 and abs(new_norm-1)<2.e-7,'Bordered coordinate failed the actual natural HVP or top-pose gauge')
    check(seed_constraint<1.e-7,'Aligned negative-phase seed is outside the physical body-frame slice')
    return A,W,dict(added_natural_square=norm2,independent_reconstructed_square=reconstructed,
                     gauge_max_abs=gauge,seed_gauge_max_abs=seed_constraint,
                     old_A_relative=mismatch,new_normalized_squared_norm=new_norm,
                     measured_cross_old_l2=offdiag,old_shape_columns=W0.shape[1],
                     new_shape_columns=W.shape[1],world_pose_columns=6,full_coordinates=W.shape[1]+6,
                     A_raw_sha256=raw(A),W_raw_sha256=raw(W),old_W_raw_sha256=raw(W0))


def enable_released_newton(ctrl):
    """Use current full shape and pose derivatives for a trial preconditioner."""
    from contact_released_pose_tangent_4f20805d import assembled_pose_contact
    def local_matrix(rule,x,tail,guard,validated):
        try:
            hand,detail = assembled_pose_contact(ctrl,x,tail,ctrl.p.hessian_step,guard)
        except (ValueError,ArithmeticError) as error:
            return None,dict(direction='full-gradient L-BFGS-B',reason=str(error)[:400])
        hs,errors = rule.stream.tangent(x,ctrl.W)
        H = hand[1].copy()
        n = ctrl.W.shape[1]
        H[:n,:n] += hs
        return (H+H.T)/2,dict(direction='current shell and world-pose tangent',
                        shape_HVP_error=errors,hand_probe=detail['independent_full_world_HVPs'],
                        complete_dimension=len(H))
    ctrl.local_matrix = local_matrix
