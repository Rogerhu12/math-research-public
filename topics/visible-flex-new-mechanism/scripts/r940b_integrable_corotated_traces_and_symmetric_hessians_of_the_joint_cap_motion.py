"""A common smooth Cartesian lift of two measured cap poses from rotated physical first and second differentials."""
import numpy as np
from scipy.linalg import lstsq
from scipy.spatial.transform import Rotation
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import LENGTH
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import profiles,fixed_connection,symmetric_pull
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('B1_integrable_corotated_one_form_and_its_symmetric_covariant_derivative_between_both_measured_caps')
def prolong(model,records,cap_coefficients):
    q=np.asarray(cap_coefficients).copy();q[24:]=0.
    if model.free_caps:raise ValueError('the pose lift requires the basis with two clamped open caps')
    mats=[];rhs=[];skew=[]
    for t,X,S,h,x0,orientation,contacts,material,F in records:
        if not material:continue
        U=profiles(t);w=np.tensordot(U,q[:24].reshape(2,2,6),axes=1)[:,:3]
        R0,R1=Rotation.from_rotvec(w).as_matrix()
        rel=Rotation.from_matrix(R0.T@R1).as_rotvec()
        # A trace target in SO(3), with complete stationary neighborhoods at both ends.
        # The geometric interpolation is only used to propose a single final integrable position.
        lo=np.cos(np.pi*.32/LENGTH);hi=-np.cos(np.pi*1.16/LENGTH)
        z=(lo-S[:,0,2])/(lo-hi);x=np.clip(z,0.,1.);xi=-S[:,1:3,2]/(lo-hi)
        lam=x**3*(10.+x*(-15.+6.*x));ld=30.*x*x*(1.-x)**2
        O=R0@Rotation.from_rotvec(lam[:,None]*rel).as_matrix()
        rotated=np.einsum('nij,nkj->nki',O,X[:,1:]);T=rotated[:,:2]
        dotO=np.einsum('nij,nkj->nki',O,np.cross(rel,X[:,1:3])) # partial with respect to lambda
        dlam=ld[:,None]*xi;C=rotated[:,2:].copy()
        curl=dotO[:,1]*dlam[:,0,None]-dotO[:,0]*dlam[:,1,None]
        for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            C[:,k]+=.5*(dlam[:,i,None]*dotO[:,j]+dlam[:,j,None]*dotO[:,i])
        Y=model.apply(X,F,t,q);cov=fixed_connection(X,X[:,1:3]@X[:,1:3].swapaxes(1,2))
        L=np.linalg.inv(np.linalg.cholesky(h));W=symmetric_pull(L)
        dT=L@(T-Y[:,1:3]);dH=W@((C-Y[:,3:])-cov@(T-Y[:,1:3]))
        raw=F[1];B=np.concatenate([u*raw for u in U],axis=2)
        da=L@B[:,1:3];db=W@(B[:,3:]-cov@B[:,1:3])
        root=np.sqrt(len(S))
        mats.extend((da.reshape(-1,2*model.k)/root,.045*model.D*db.reshape(-1,2*model.k)/root))
        rhs.extend((dT.reshape(-1,3)/root,.045*model.D*dH.reshape(-1,3)/root))
        skew.append((t,float(np.max(np.linalg.norm(curl,axis=1)/np.sqrt(np.linalg.det(h))))))
    A=np.vstack(mats);b=np.vstack(rhs);s=np.maximum(np.linalg.norm(A,axis=0),.015)
    C=lstsq(np.vstack((A/s,.04*np.eye(2*model.k))),np.vstack((b,np.zeros((2*model.k,3)))),lapack_driver='gelsd')[0]/s[:,None]
    q[24:]=C.ravel()
    return q,dict(central_symmetric_jet_fit=float(np.linalg.norm(A@C-b)),before=float(np.linalg.norm(b)),
        measured_antisymmetric_position_integrability_defect=skew,exact_cartesian_cap_trace=True,
        operator_norm_of_three_Gram_still_requires_original_surface=True)
