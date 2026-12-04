"""Eliminate the horizontal radius at saved material sites of one wide cylindrical annulus."""
import numpy as np
import r938_register_the_two_wide_hard_rims_in_a_cylindrical_chart_with_controlled_azimuth_and_meridian_speed as cyl


def base(R,eta,lam):
    T=lam**2*eta**2*R**(2*lam-2);b=R**(2*lam)/(1+T)
    return R**2,b


def radius(G,eta,lam,multiple=1.):
    A=multiple*G[...,0,0];B=multiple*G[...,1,1];C=multiple*G[...,0,1]
    lo=np.zeros_like(A);hi=np.sqrt(A)
    for _ in range(57):
        v=(lo+hi)/2;a,b=base(v,eta,lam);m=A-a;n=B-b
        inner=(m>=0)&(n>=0)&(m*n>=C*C)
        lo=np.where(inner,v,lo);hi=np.where(inner,hi,v)
    return (hi+lo)/2


def measured_coordinates(W,lam):
    z=W[...,0]+1j*W[...,1];r=np.abs(z[0])
    if np.min(r)<=0:raise ValueError('Physical azimuth undefined')
    sr=z[1]/z[0];ur=z[2]/z[0]
    j=np.stack((np.log(z[0]),sr,ur,z[3]/z[0]-sr**2,z[4]/z[0]-sr*ur,z[5]/z[0]-ur**2))
    ex=np.exp(-lam*j[0].real)
    e=cyl.multiply(W[...,2],cyl.chain(j.real,ex,-lam*ex,lam**2*ex))
    return r,j.imag,e


def read(W,p,v,lam,ball_R,eps):
    """All differentiations are in physical arclength and original material angle."""
    R,ph,eta=measured_coordinates(W,lam);E=eta[0]
    p=np.broadcast_to(np.asarray(p)[:,None],R.shape);v=np.broadcast_to(np.asarray(v)[:,None],R.shape)
    J=np.stack((np.stack((ph[1],ph[2]),axis=-1),np.stack((eta[1],eta[2]),axis=-1)),axis=-2)
    A=np.stack((np.stack((ph[3],ph[4]),axis=-1),np.stack((eta[3],eta[4]),axis=-1)),axis=-2)
    B=np.stack((np.stack((ph[4],ph[5]),axis=-1),np.stack((eta[4],eta[5]),axis=-1)),axis=-2)
    det=np.linalg.det(J)
    if np.any(det>=0):raise ValueError('The material register has a nonpositive oriented determinant')
    K=np.linalg.inv(J)
    kg=K.copy();kg[...,1,:]*=p[...,None];G=kg.swapaxes(-1,-2)@kg
    lower=radius(G,E,lam,1-eps);upper=radius(G,E,lam,1+eps);r=radius(G,E,lam)
    rf=lambda a: np.linalg.eigvalsh(a)[...,-1]
    inv=np.linalg.inv(np.linalg.cholesky(G))
    def hh(r):
        a,b=base(r,E,lam);h=np.zeros_like(G);h[...,0,0]=a;h[...,1,1]=b
        return h
    H=hh(r);M=G-H;me,w=np.linalg.eigh(M);ray=w[...,0]
    original_floor=abs(rf(inv@hh(R)@inv.swapaxes(-1,-2))-1)
    Z=E*r**lam;D=r*r+lam**2*Z**2;t=lam**2*E**2*r**(2*lam-2)
    Hr=np.zeros_like(H);Hr[...,0,0]=2*r
    Hr[...,1,1]=H[...,1,1]*(2*lam+(2-2*lam)*t/(1+t))/r
    He=-H[...,1,1]*2*lam**2*E*r**(2*lam-2)/(1+t)
    quad=lambda x:np.einsum('...i,...ij,...j->...',ray,x,ray)
    den=quad(Hr);rj=[]
    for i in range(2):
        sdir=K[...,0,i];udir=K[...,1,i]
        Jj=(sdir[...,None,None]*A+udir[...,None,None]*B)@K
        C=Jj.swapaxes(-1,-2)@G
        K1=K[...,1,:];dG=(2*p*v*sdir)[...,None,None]*(K1[...,None]*K1[...,None,:])-C-C.swapaxes(-1,-2)
        if i==1:dG[...,1,1]-=He
        rj.append(quad(dG)/den)
    q=np.stack((rj[0]/r,rj[1]/r+lam*E*r**(2*lam)/D),axis=-1)
    pred=H+D[...,None,None]*(q[...,None]*q[...,None,:])
    eig=np.linalg.eigvalsh(inv@pred@inv.swapaxes(-1,-2))
    gap=me[...,1]/np.max(np.linalg.eigvalsh(G),axis=-1)
    stable=gap>1e-7
    Rcap=np.exp(cyl.ceiling(E,ball_R,lam)[0])
    return dict(actual_horizontal=R,root_horizontal=r,window_lower=lower,window_upper=upper,ball_ceiling=Rcap,
        local_best_metric=original_floor,root_gap=gap,simple=stable,
        eliminated_metric=np.where(stable,np.maximum(abs(eig[...,0]-1),abs(eig[...,1]-1)),np.nan),
        measured_window_violation=np.maximum.reduce((lower-R,R-upper,np.zeros_like(R))),
        center_ball_incompatible=np.maximum(0.,lower-Rcap),root_world_radius=np.hypot(r,E*r**lam),
        reference_in_physical_coordinates=G,root_gradient_sh_physical=np.stack(rj,axis=-1),
        inverse_register=K)
