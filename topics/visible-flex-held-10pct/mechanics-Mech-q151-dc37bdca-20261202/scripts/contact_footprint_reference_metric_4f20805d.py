"""Extend the archived native Koiter metric to compact columns, keeping every old allowed coordinate unchanged."""
from copy import copy
from types import SimpleNamespace
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from koiter_block_tangent_kernel_4f20805d import local_material_tangent


def native_metric(shell,foot,H0,W0,source_gram,source_map):
    n,k=W0.shape
    cross=np.zeros((n,foot.size));self_block=np.zeros((foot.size,foot.size))
    g=shell.grid
    # Only nonzero shoulder rows contribute to either of the new blocks. Reuse the
    # original reference tensors, weights, node signs, and the old Fourier columns.
    for side in (1,-1):
        rows=np.flatnonzero((g.dq<0)&(g.side==side))
        for first in range(0,len(rows),4):
            ri=rows[first:first+4]
            if not foot.support_rows('shoulder',g.q[ri],side):continue
            J=foot.cartesian_columns('shoulder',g.q[ri,None],g.u[None,:],side)
            b=copy(shell);b.basis=copy(shell.basis)
            b.basis.B=[v[ri] for v in shell.basis.B]
            b.basis.extra=[v[:,ri] for v in shell.basis.extra]
            b.grid=SimpleNamespace(y0=g.y0[:,ri]);b.s=copy(shell.s)
            for name in ('a','b','ai'):
                setattr(b.s,name,tuple(v[ri] for v in getattr(shell.s,name)))
            b.s.detai=shell.s.detai[ri];b.s.weights=shell.s.weights[ri]
            b.jets=lambda _:b.grid.y0
            L=local_material_tangent(b,np.zeros(n))
            nr,nt=L.shape[:2]
            F=J[1:].transpose(1,2,0,3,4).reshape(nr,nt,15,foot.size)
            action=L@F
            for i in np.flatnonzero(np.any(F!=0,axis=(0,1,2))):
                cross[:,i]+=b.basis.adj(action[:,:,:,i].reshape(nr,nt,5,3).transpose(2,0,1,3))
            self_block+=F.reshape(-1,foot.size).T@action.reshape(-1,foot.size)
    oldaction=shell.hessian_action(np.zeros(n))
    probes=[]
    for factor in (.713,1.119):
        d=W0@(np.cos(factor*np.arange(k))/np.sqrt(k))
        v=oldaction(d);probes.append(float(np.linalg.norm(H0@d-v)/max(np.linalg.norm(v),np.finfo(float).tiny)))
    projected=W0.T@cross
    report=dict(original_H0_HVP_relative=probes,native_new_gram_eigenvalues=np.linalg.eigvalsh((self_block+self_block.T)/2).tolist(),
                native_vs_G5_local_gram_relative=float(np.linalg.norm(self_block-source_gram)/np.linalg.norm(source_gram)),
                old_columns_retained=k,local_columns_retained=foot.size)
    def fallback(reason):
        report.update(reference='G5-local-block-and-signed-old-coordinates',joint_native_metric_resolved=False,reason=reason)
        return source_map,np.zeros((k,foot.size)),report
    if max(probes)>2.e-8:return fallback('Archived old native reference action differs from current native HVP')
    # No old shell integration or eigenvalue solve is repeated. This factorization
    # uses the archived native H0 on the literal old allowed coordinates.
    native=W0.T@(H0@W0);native=(native+native.T)/2
    old_identity_error=0.
    for start in range(0,k,128):
        part=native[start:start+128].copy()
        row=np.arange(len(part));part[row,start+row]-=1.
        old_identity_error=max(old_identity_error,float(np.max(abs(part))))
    report['retained_old_metric_minus_identity_max_abs']=old_identity_error
    try:factor=cho_factor(native,check_finite=False)
    except np.linalg.LinAlgError:return fallback('The original allowed metric could not be Cholesky factored')
    lift=cho_solve(factor,projected,check_finite=False)
    S=self_block-projected.T@lift;S=(S+S.T)/2
    e,V=np.linalg.eigh(S)
    floor=32*np.finfo(float).eps*max(1.,np.linalg.norm(self_block,ord=2),np.linalg.norm(projected.T@lift,ord=2))*foot.size
    report.update(native_old_projection_solve_residual=float(np.linalg.norm(native@lift-projected)/max(np.linalg.norm(projected),np.finfo(float).tiny)),
                  native_Schur_eigenvalues=e.tolist(),native_Schur_roundoff_scale=float(floor))
    if not np.isfinite(e).all() or e[0]<=floor:return fallback('Native quadrature did not resolve a positive conditional metric on every added field')
    local=V/np.sqrt(e)
    coupling=lift@local
    cross_residual=projected@local-native@coupling
    # Evaluate the complete lower-right metric, including both subtractions.
    identity=local.T@self_block@local-coupling.T@projected@local-local.T@projected.T@coupling+coupling.T@native@coupling
    r1=float(np.max(abs(cross_residual))/max(1.,np.linalg.norm(native,ord=np.inf)**.5))
    r2=float(np.max(abs(identity-np.eye(foot.size))))
    report.update(joint_old_local_cross_scaled_abs_max=r1,joint_local_identity_abs_max=r2,
                  joint_old_local_cross_abs_max=float(np.max(abs(cross_residual))),
                  full_extended_native_gram_minus_identity_max_abs=max(old_identity_error,float(np.max(abs(cross_residual))),r2))
    if not np.isfinite([r1,r2]).all() or max(r1,r2)>1.e-7:return fallback('New columns did not replay their common native orthogonality and norm')
    report.update(reference='archived-native-old-and-orthogonalized-native-local',joint_native_metric_resolved=True)
    return local,coupling,report
