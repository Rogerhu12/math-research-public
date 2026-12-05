"""Apply the homogeneous smoothed maximum of polar gauges directly to a true Cartesian six-jet."""
import numpy as np


def scale_jet(ratio,width):
    """Evaluate 1/M(1,ratio), its first derivative and its second derivative in the physical radius ratio."""
    t=(ratio-1)/(ratio+1)
    small=t<=-width;large=t>=width;middle=~(small|large)
    M=np.ones_like(ratio);first=np.zeros_like(ratio);second=np.zeros_like(ratio)
    M[large]=ratio[large];first[large]=1.
    if middle.any():
        r=ratio[middle];u=t[middle];s=u/width
        # The same compact even kernel 15(1-s²)²/16 as the wide polar-gauge construction.
        F=.5+(15/16)*(s-2*s**3/3+s**5/5)
        G=u*F+width*(5/32)*(1-s*s)**3
        Gpp=(15/(16*width))*(1-s*s)**2
        M[middle]=1+(1+r)*G
        first[middle]=G+2*F/(1+r)
        second[middle]=4*Gpp/(1+r)**3
    scale=1/M
    return scale,-first*scale**2,2*first**2*scale**3-second*scale**2


def capped(F,budget,width):
    """The concentric ball bound changes true horizontal scale at fixed z and bearing."""
    X,T,A,N=F['X'],F['T'],F['acc'],F['N'];z=X[:,2];R=np.linalg.norm(X[:,:2],axis=1)
    if np.max(abs(z))>=budget:raise ValueError('A true hard height exceeds the spatial radius budget')
    inv=1/np.sqrt(budget**2-z*z);ratio=R*inv
    patch=(ratio-1)/(ratio+1)>-width
    details=dict(affected=int(patch.sum()),total=len(X),max_original_radius=float(np.max(np.linalg.norm(X,axis=1))),
                 max_ratio=float(ratio.max()),min_true_upper_clearance=float((budget-abs(z)).min()))
    if not patch.any():return F,details
    use=np.flatnonzero(patch);x=X[use];t=T[use];a=A[use];v=inv[use];r=R[use];zz=z[use]
    er=x[:,:2]/r[:,None];et=np.c_[-er[:,1],er[:,0]];dz=t[:,:,2];dzz=a[:,:,:,2]
    dr=np.einsum('ni,nji->nj',er,t[:,:,:2]);rr=np.einsum('ni,nji->nj',et,t[:,:,:2])
    drr=np.einsum('ni,njki->njk',er,a[:,:,:,:2])+rr[:,:,None]*rr[:,None,:]/r[:,None,None]
    vz=zz*v**3;vzz=v**3+3*zz**2*v**5
    di=v[:,None]*dr+(r*vz)[:,None]*dz
    dij=(drr*v[:,None,None]+vz[:,None,None]*(dr[:,:,None]*dz[:,None,:]+dz[:,:,None]*dr[:,None,:])
         +(r*vzz)[:,None,None]*dz[:,:,None]*dz[:,None,:]+(r*vz)[:,None,None]*dzz)
    s,sp,spp=scale_jet(ratio[use],width)
    ds=sp[:,None]*di;dss=spp[:,None,None]*di[:,:,None]*di[:,None,:]+sp[:,None,None]*dij
    Y=X.copy();P=T.copy();B=A.copy();Y[use,:2]=s[:,None]*x[:,:2]
    P[use,:,:2]=s[:,None,None]*t[:,:,:2]+ds[:,:,None]*x[:,None,:2]
    B[use,:,:,:2]=(s[:,None,None,None]*a[:,:,:,:2]+ds[:,:,None,None]*t[:,None,:,:2]+ds[:,None,:,None]*t[:,:,None,:2]
                  +dss[:,:,:,None]*x[:,None,None,:2])
    n=N.copy();vel_cross=np.cross(t[:,0],t[:,1]);orient=np.sign(np.sum(vel_cross*N[use],axis=1))
    raw=np.cross(P[use,0],P[use,1]);n[use]=orient[:,None]*raw/np.linalg.norm(raw,axis=1)[:,None]
    I=P@P.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(I));II=-np.einsum('nijk,nk->nij',B,n)
    K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
    return dict(X=Y,T=P,acc=B,N=n,I=I,K=K),details
