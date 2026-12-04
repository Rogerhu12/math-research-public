"""Normalize complete gauge tangents using already measured physical natural matrices."""
import numpy as np
from scipy.linalg import cholesky, cho_factor, cho_solve, solve_triangular
from amplitude_multithickness_source_geometry_4f20805d import require


def install(shell, matrix, columns):
    require(columns.shape==(shell.size,shell.size-6) and matrix.shape==(shell.size,shell.size),
            'Wrong natural matrix or gauge-tangent dimension')
    attempts=[]
    for step in range(3):
        gram=columns.T@(matrix@columns)
        err=float(np.linalg.norm(gram-np.eye(gram.shape[0]),ord=np.inf))
        attempts.append(err)
        if err<1e-5 or step==2:
            break
        columns=solve_triangular(cholesky((gram+gram.T)*.5,lower=True),columns.T,lower=True).T
    pose=float(np.max(abs(shell.gauge@columns)))
    require(err<1e-5 and pose<1e-8,'Complete physical normalization or six gauge rows failed')
    shell._reference=matrix
    shell.whitening=columns
    shell.whitening_min=1.-err
    shell.last_whitened_min=1.-err
    return dict(whitened_gram_inf=attempts,gauge_inf=pose,tangent_directions=columns.shape[1],
                eliminated_material_directions=0)


def extend(shell, matrix, parent_solver):
    n=parent_solver.s.size
    W=parent_solver.W
    K=shell.gauge
    require(shell.size>n and W.shape==(n,n-6) and
            np.max(abs(K[:,:n]-parent_solver.s.gauge))<=1e-8 and
            np.array_equal(matrix[:n,:n],parent_solver.s._reference),
            'Different retained physical coordinates, body frame or measured natural matrix')
    scale=np.linalg.norm(K[:,:n],axis=1)[:,None]
    lift,_,rank,_=np.linalg.lstsq(K[:,:n]/scale,-K[:,n:]/scale,rcond=None)
    require(rank==6,'Rank-deficient gauge')
    HW=matrix[:n,:n]@W
    old=W.T@HW
    lift-=W@cho_solve(cho_factor((old+old.T)*.5),HW.T@lift+W.T@matrix[:n,n:])
    count=shell.size-n
    complement=np.vstack((lift,np.eye(count)))
    gram=complement.T@(matrix@complement)
    gram=(gram+gram.T)*.5
    eig=np.linalg.eigvalsh(gram)
    require(eig[0]>0,'An added physical displacement is unresolved at this precision')
    complement=solve_triangular(cholesky(gram,lower=True),complement.T,lower=True).T
    old_padded=np.vstack((W,np.zeros((count,W.shape[1]))))
    result=install(shell,matrix,np.column_stack((old_padded,complement)))
    return dict(**result,old_dimension=n,added_dimension=count,
                physical_complement_eigenvalues=eig.tolist())
