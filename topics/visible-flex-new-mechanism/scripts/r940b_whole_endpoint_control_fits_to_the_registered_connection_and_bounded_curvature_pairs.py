"""Fit two complete positive physical endpoints to the target connection and bounded curvature pairs."""
import numpy as np
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import symmetric_pull,fixed_connection
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import curvature_pair
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra


def end_targets(Y,X,h,radius):
    """Use the original g for the connection, curvature product and whitened tangents."""
    T=Y[:,1:3]
    g=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(g))
    C=np.linalg.cholesky(h);B=C@L@T
    nr=np.cross(B[:,0],B[:,1]);length=np.linalg.norm(nr,axis=1)
    if np.any(length<=0):raise ValueError('irregular endpoint target')
    nr/=length[:,None]
    II=(Y[:,3:]@nr[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    k,U=np.linalg.eigh(L@II@L.swapaxes(1,2))
    ref=spectra(X,h)[1].prod(axis=1);cap=.89/radius
    clipped=np.clip(k,-cap,cap);ok=abs(ref)<=cap*cap
    if np.any(ok):clipped[ok]=curvature_pair(k[ok],ref[ok],cap)
    W=C@U
    target=(W*clipped[:,None,:])@W.swapaxes(1,2)
    der=fixed_connection(X,h)@B+target.reshape(-1,4)[:,[0,1,3],None]*nr[:,None,:]
    return B,der,dict(reference_Gauss_min=float(ref.min()),reference_Gauss_max=float(ref.max()),
                      compatible_curvature_pairs=int(ok.sum()),material_labels=len(Y))


def controls(model,F,S,X,h,start,finish,tau,spread=.13):
    # A single least-squares control net realizes all these value, tangent and
    # second derivative rows. Their unconstrained pointwise targets need not integrate.
    L=np.linalg.inv(np.linalg.cholesky(h));W=symmetric_pull(L);G=fixed_connection(X,h)
    def stack(A):
        return np.concatenate((A[:,:1],.54*(L@A[:,1:3]),.11*(W@(A[:,3:]-G@A[:,1:3]))),axis=1).reshape(-1,A.shape[-1])
    A=stack(F);nearest=np.argmax(S[:,0]@model.centres.T,axis=0)
    mid=np.zeros((4,model.count,3));reports=[]
    for end,Y in ((0,start),(3,finish)):
        tr,sec,summary=end_targets(Y,X,h,tau)
        target=np.concatenate((Y[:,:1],tr,sec),axis=1)
        base=Y[nearest,0];reg=.026*np.sqrt(len(Y)/len(base))
        M=np.vstack((A,reg*np.eye(model.count)));Z=np.vstack((stack(target),reg*base))
        H=M.T@M;b=M.T@Z;P=np.linalg.lstsq(M,Z,rcond=1.e-10)[0]
        # Bound excursions of the rational hull controls. Projected gradient is
        # used only for the seed; the following common spatial solve can move every control.
        limit=spread*10*tau;lip=max(np.linalg.eigvalsh(H)[-1],1.e-16)
        for _ in range(26):
            V=P-(H@P-b)/lip-base
            P=base+V*np.minimum(1.,limit/np.maximum(1.e-18,np.linalg.norm(V,axis=1)))[:,None]
        mid[end]=P;summary['rms_actual_five_jet_objective']=float(np.linalg.norm(M@P-Z)/np.sqrt(Z.size))
        reports.append(summary)
    return mid,reports
