"""Recover closed unit tangents and their two radial primitives without third derivatives."""
import numpy as np


def normalized(v):
    return v / np.linalg.norm(v,axis=-1,keepdims=True)


def tangent_median(v):
    scale=float(np.mean(np.linalg.norm(v,axis=1)))
    if scale<=0 or not np.isfinite(scale):
        raise ValueError("zero tangent field")
    c=np.zeros(3)
    for iteration in range(35):
        d=v-c;rho=np.linalg.norm(d,axis=1)
        if rho.min()<2.e-6*scale:raise ValueError("median meets a source direction")
        t=d/rho[:,None]
        H=(np.eye(3)[None,:,:]-t[:,:,None]*t[:,None,:])/rho[:,None,None]
        J=H.mean(0);err=np.linalg.norm(t.mean(0))
        if err<1.2e-13:break
        dc=np.linalg.solve(J,t.mean(0));original=rho.mean()
        accepted=False
        for k in range(16):
            trial=c+dc*(.5**k);after=np.linalg.norm(v-trial,axis=1)
            if after.min()<=1.e-6*scale:continue
            if after.mean()<=original+3.e-16*scale and np.linalg.norm(normalized(v-trial).mean(0))<err:
                c=trial;accepted=True;break
        if not accepted:raise ValueError("insufficient median decrease")
    else:raise ValueError("median not converged")
    return c,rho,t,H,J


def columns(X,W):
    # X and W each have immutable physical order 0,x,u,xx,xu,uu at all angular nodes.
    # W adds to X_u. Its pos, x, u and xx columns are used here.
    d=X[:,2]+W[:,0];dx=X[:,4]+W[:,1];du=X[:,5]+W[:,2];xx=X[:,3]
    c,rho,t,H,J=tangent_median(d)
    times=lambda m,v:np.einsum("nij,nj->ni",m,v)
    cx=np.linalg.solve(J,times(H,dx).mean(0))
    v=dx-cx;tx=times(H,v);tu=times(H,du)
    ru=np.einsum("ni,ni->n",t,du)
    Hu=-(t[:,:,None]*tu[:,None,:]+tu[:,:,None]*t[:,None,:]+H*ru[:,None,None])/rho[:,None,None]
    tv=np.einsum("ni,ni->n",t,v)
    B=-2*tx*(tv/rho)[:,None]-t*np.sum(tx*tx,axis=1)[:,None]
    core=times(H,W[:,3])-times(Hu,xx)+B
    cxx=np.linalg.solve(J,core.mean(0))
    integrand=core-H@cxx
    boundary=times(H,xx)
    # Integral T_xx over [b,u] = primitive(integrand)(u)-primitive(integrand)(b)
    #                              +boundary(u)-boundary(b).
    report=dict(min_relative_separation=float(rho.min()/rho.mean()),
                min_scaled_median_eigenvalue=float(np.linalg.eigvalsh(J)[0]*rho.mean()),
                closure=float(np.linalg.norm(t.mean(0))),c=c,cx=cx,cxx=cxx)
    return t,tx,tu,integrand,boundary,report


def row_samples(X,p,p_x,p_xx,anchor,anchor_x,anchor_xx,direction=None):
    """Return all six jets in the periodic signed-arclength convention at given bearings."""
    n=len(X)
    W=np.zeros_like(X) if direction is None else direction
    t,tx,tu,radial_second,edge,report=columns(X,W)
    K=np.fft.rfftfreq(n,d=1/n)
    # The primitive always has zero constant. Mean closure and the solvability
    # conditions have already been enforced by the median system.
    def coeff(a):
        return np.fft.rfft(a,axis=0)/n
    def primitive(a):
        b=coeff(a);b[0]=0.;b[1:]/=(1j*K[1:,None]);return b
    def at(a,u):
        phase=np.exp(1j*np.atleast_1d(u)[:,None]*K)
        scale=np.full(len(K),2.);scale[0]=1.
        if n%2==0:scale[-1]=1.
        return ((phase*scale)@a).real
    def data(u):
        b,b1,b2=anchor,anchor_x,anchor_xx
        u=np.atleast_1d(u)
        # All center derivatives use the native point and its true moving angular origin.
        A=[at(coeff(X[:,j]),b)[0] for j in range(6)]
        c=A[0];c1=A[1]+A[2]*b1;c2=A[3]+2*b1*A[4]+b1*b1*A[5]+b2*A[2]
        def arc(d):
            k=primitive(d);return at(k,u)-at(k,b)
        tb=at(coeff(t),b)[0];txb=at(coeff(tx),b)[0];tub=at(coeff(tu),b)[0]
        l=arc(t);lx=arc(tx)-tb*b1
        lxx=arc(radial_second)+at(coeff(edge),u)-at(coeff(edge),b)-2*txb*b1-tub*b1**2-tb*b2
        T=at(coeff(t),u);Tx=at(coeff(tx),u);Tu=at(coeff(tu),u)
        return np.stack([c+p*l,c1+p_x*l+p*lx,p*T,
                         c2+p_xx*l+2*p_x*lx+p*lxx,p_x*T+p*Tx,p*Tu],axis=1)
    return data,report
