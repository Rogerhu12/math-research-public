"""Full first variation of Gaussian curvature and area in a smooth common tensor."""
import numpy as np
from scipy import sparse


def intrinsic(h, variation=None):
    g=h[:,0]
    inverse=np.linalg.inv(g)
    det=np.linalg.det(g)
    def terms(a):
        e,f,k=a[:,:,0,0],a[:,:,0,1],a[:,:,1,1]
        g11=np.stack([e[:,1]/2,f[:,1]-e[:,2]/2],axis=1)
        g12=np.stack([e[:,2],k[:,1]],axis=1)/2
        g22=np.stack([f[:,2]-k[:,1]/2,k[:,2]/2],axis=1)
        return f[:,4]-(e[:,5]+k[:,3])/2,g11,g12,g22
    bil=lambda x,m,y:np.einsum("ti,tij,tj->t",x,m,y)
    base,j1,j2,j3=terms(h)
    K=(base+bil(j2,inverse,j2)-bil(j1,inverse,j3))/det
    if variation is None:
        return K,np.sqrt(det)
    delta,a,b,c=terms(variation)
    m=variation[:,0]
    inv_delta=-inverse@m@inverse
    trace=np.einsum("tij,tji->t",inverse,m)
    num=delta+2*bil(b,inverse,j2)+bil(j2,inv_delta,j2)
    num-=bil(a,inverse,j3)+bil(j1,inverse,c)+bil(j1,inv_delta,j3)
    return num/det-K*trace,np.sqrt(det)*trace/2


def all_columns(h,z,n,m,common):
    # The parent Cholesky two-jet is fixed. Each finite update is affine in
    # the supplied field S, so its first variation follows by direct products.
    h0,h1,h2=h[:,:,0,0],h[:,:,0,1],h[:,:,1,1]
    root=common.real.power(h0,.5)
    beta=common.real.mul(h1,common.real.power(root,-1))
    gamma=common.real.power(h2-common.real.mul(beta,beta),.5)
    coeff=[common.real.mul(a,b) for a,b in ((root,root),(root,beta),(root,gamma),(beta,beta),(beta,gamma),(gamma,gamma))]
    basis=[b.tocsc() for b in common.real.fit.spline_all(z,n,m)[:6]]
    allK=np.zeros((len(z),3*n*m));allA=np.zeros_like(allK)
    for j in range(n*m):
        B=np.column_stack([b[:,j:j+1].toarray()[:,0] for b in basis])
        factors=[common.real.mul(c,B) for c in coeff]
        l2,lb,lc,b2,bc,c2=factors
        zero=np.zeros_like(l2)
        directions=((l2,lb,b2),(zero,lc/np.sqrt(2),np.sqrt(2)*bc),(zero,zero,c2))
        for axis,(e,f,g) in enumerate(directions):
            delta=np.stack((e,f,f,g),axis=-1).reshape(len(z),6,2,2)
            allK[:,3*j+axis],allA[:,3*j+axis]=intrinsic(h,delta)
    return sparse.csr_matrix(allK),sparse.csr_matrix(allA)


def verify(h,z,n,m,common):
    Kjac,Ajac=all_columns(h,z,n,m,common)
    rng=np.random.default_rng(371924)
    u=rng.standard_normal((n,m,3));u/=np.max(abs(u))
    # The first variation above is real and explicit. As an independent
    # evaluation, apply an imaginary finite coefficient to the unmodified
    # nonlinear six-jet/curvature implementation. No eigenvalue branch enters.
    eps=2.e-17
    hc=common.metric_correction(h.astype(np.complex128),z,1j*eps*u,True)
    k,a=common.intrinsic_curvature(hc)
    est=np.stack((k.imag/eps,a.imag/eps),axis=1)
    pred=np.column_stack((Kjac@u.ravel(),Ajac@u.ravel()))
    error=float(np.max(abs(est-pred)/(1+abs(pred))))
    k0,a0=common.intrinsic_curvature(h)
    j0,b0=intrinsic(h)
    zero=float(max(abs(k0-j0).max(),abs(a0-b0).max()))
    if error>1e-8 or zero>1e-9:
        raise ArithmeticError(("complete common metric curvature column",zero,error))
    return Kjac,Ajac,dict(complex_step_error=error,parent_reproduction_error=zero)
