"""Embed the retained compact pressure tangent and twelve direct phase columns in one native Koiter metric."""
from copy import copy
from types import SimpleNamespace
import numpy as np
from scipy.linalg import cho_factor,cho_solve,eigh,lstsq
from contact_F15_30deg_fine_4f20805d import check,raw
from koiter_block_tangent_kernel_4f20805d import local_material_tangent


def material_border(shell,foot):
    """Use the actual native shoulder rows to calculate the bulk-local and local-local natural blocks."""
    n=shell.size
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
    return cross,(self_block+self_block.T)/2


def extend(phase_bulk,actual_shell,foot,bulk_phase_H0,old_A,old_W,*,saved_border=None,saved_modes=None,guard=lambda:None):
    from q151_ritz import D
    n=phase_bulk.size;nl=foot.size;n0=n-12;total=n+nl
    check(len(phase_bulk.basis.extra)==27 and actual_shell.size==total and nl in (36,72)
          and old_W.shape==(n0+nl,n0+nl-len(old_A)) and old_A.shape==(6,len(old_W)) and
          bulk_phase_H0.shape==(n,n),'Different measured free-bottom contact chart')
    keep=np.r_[np.arange(n0),np.arange(n,total)];added=np.arange(n0,n)
    guard()
    if saved_border is None:cross,small=material_border(phase_bulk,foot)
    else:cross,small=saved_border
    check(cross.shape==(n,nl) and small.shape==(nl,nl),'Different pressure patch border')
    H=np.empty((total,total));H[:n,:n]=bulk_phase_H0;H[:n,n:]=cross;H[n:,:n]=cross.T;H[n:,n:]=small
    native=actual_shell.hessian_action(np.zeros(total));err=[]
    for omega in (.619,1.117):
        guard();v=np.cos(omega*(1+np.arange(total)));v/=np.linalg.norm(v);true=native(v)
        delta=float(np.linalg.norm(H@v-true)/np.linalg.norm(true))
        check(delta<2e-8,'The joint natural matrix failed its physical Koiter HVP');err.append(delta)
    measured=actual_shell.frame(((actual_shell.grid.d<=.1*D)&(actual_shell.grid.side==1))[:,None])
    norms=np.linalg.norm(old_A,axis=1);old_rows_error=float(max(np.linalg.norm(measured[:,keep]-old_A,axis=1)/norms))
    check(old_rows_error<2e-10 and not np.count_nonzero(measured[:,n:]),'The compact field changed an upper physical row')
    A=measured.copy();A[:,keep]=old_A
    oldw=np.zeros((total,old_W.shape[1]));oldw[keep]=old_W
    if saved_modes is None:
        lift,_,rank,_=lstsq(old_A/norms[:,None],A[:,added]/norms[:,None],lapack_driver='gelsy')
        check(rank==6,'Lost an upper physical constraint')
        columns=np.zeros((total,12));columns[keep]=-lift;columns[added]=np.eye(12)
        # Compute only the added allowed columns, without diagonalizing or altering the retained directions.
        G=oldw.T@(H@oldw);G=(G+G.T)/2;cross_allowed=oldw.T@(H@columns)
        try:
            corr=cho_solve(cho_factor(G,check_finite=False),cross_allowed,check_finite=False)
            old_solve='Cholesky'
        except np.linalg.LinAlgError:
            val,V=eigh(G);floor=max(1e-10,1e-13*float(val[-1]))
            check(val[0]>=-1e-9*max(1.,val[-1]),'Indefinite retained native reference')
            corr=V@((V.T@cross_allowed)/np.maximum(val,floor)[:,None]);old_solve='symmetric solve with denominator lower bounds'
        columns-=oldw@corr
        G=columns.T@(H@columns);val,V=eigh((G+G.T)/2);floor=max(1e-10,1e-13*float(val[-1]))
        check(np.isfinite(val).all() and val[0]>=-1e-9*max(1.,val[-1]),'Indefinite conditional phase metric')
        new=(columns@V)/np.sqrt(np.maximum(val,floor))
        meta=dict(old_reference_solve=old_solve,added_natural_eigenvalues=val.tolist(),denominator_lower_bound=floor)
    else:
        new,meta=saved_modes
        check(new.shape==(total,12),'Different saved set of new directions')
    W=np.column_stack((oldw,new));res=float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    check(W.shape==(total,total-6) and np.array_equal(W[keep,:old_W.shape[1]],old_W)
          and not np.any(W[added,:old_W.shape[1]]) and np.linalg.matrix_rank(new[added])==12 and res<1e-7,
          'Missing phase directions or different retained tangent')
    actual_shell._reference=H
    diag=dict(native_reference_HVP_relatives=err,retained_pose_rows_relative=old_rows_error,joint_constraint_inf=res,
              old_allowed=old_W.shape[1],target_shell_allowed=W.shape[1],physical_size=total,
              old_coordinate_indices_sha256=raw(keep),added_coordinate_indices=added.tolist(),
              old_A_sha256=raw(old_A),old_W_sha256=raw(old_W),joint_H0_sha256=raw(H),joint_A_sha256=raw(A),joint_W_sha256=raw(W))
    return dict(A=A,W=W,kept=keep,added=added,cross=cross,small=small,phase_modes=new,phase_preconditioner=meta,checks=diag)
