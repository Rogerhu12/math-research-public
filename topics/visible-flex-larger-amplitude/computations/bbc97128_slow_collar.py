"""Independent slow-onset potential layer in the physical flat-collar transition."""
from math import comb
import numpy as np
from numpy.polynomial import legendre

SLOTS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def radial_basis(q,degree):
    """q-jets through order three of C(q) P_j(2q-1) on 0<q<1."""
    q=np.asarray(q,dtype=float)
    out=np.zeros((4,len(q),degree+1))
    # At distance <=1e-8 even the third derivative is below binary64 range.
    use=(q>1.e-8)&(q<1.-1.e-8)
    if not np.any(use):return out
    x=q[use];y=1.-x
    z=1/np.sqrt(y)-1/np.sqrt(x)
    z1=.5*(y**-1.5+x**-1.5)
    z2=.75*(y**-2.5-x**-2.5)
    z3=1.875*(y**-3.5+x**-3.5)
    lc=-abs(z)-2*np.log1p(np.exp(-abs(z)))
    C=np.exp(lc);sign=-np.tanh(.5*z)
    factors=[np.ones_like(x),sign*z1,sign*z2+(1-6*C)*z1*z1,
             sign*z3+3*(1-6*C)*z1*z2+sign*(1-12*C)*z1**3]
    masks=[]
    for factor in factors:
        f=np.zeros_like(x);active=factor!=0.
        f[active]=np.sign(factor[active])*np.exp(lc[active]+np.log(abs(factor[active])))
        masks.append(f)
    basis=np.eye(degree+1)
    pol=[2.**j*legendre.legval(2*x-1,legendre.legder(basis,j,axis=0)).T for j in range(4)]
    for a in range(4):
        out[a,use]=sum(comb(a,j)*masks[j][:,None]*pol[a-j] for j in range(a+1))
    return out


def add_slow(P,t,u,L,width,transition,coef,dP=None,columns=None,log_length=None):
    """Add physical slow-layer jets after fast blending, writing coefficient and log L derivatives."""
    if coef.size==0 or (dP is None and not np.any(coef)):return P
    t=np.atleast_1d(t);u=np.atleast_1d(u);d=L*(1-t);q=(d-width)/transition
    use=np.flatnonzero((q>0)&(q<1))
    if len(use)==0:return P
    radial=radial_basis(q[use],coef.shape[0]-1)
    k=2*np.arange(coef.shape[1]);cos=np.cos(u[:,None]*k);sin=np.sin(u[:,None]*k)
    angular=(cos,-k*sin,-k*k*cos)
    nt,nu=len(t),len(u)
    for slot,(a,b) in enumerate(SLOTS):
        radial_scale=(-L/transition)**a
        val=(radial[a]@coef)@angular[b].T
        P[slot].reshape(nt,nu)[use]+=radial_scale*val
        if dP is None:continue
        jac=dP[slot].reshape(nt,nu,-1)
        block=(radial[a][:,None,:,None]*angular[b][None,:,None,:]).reshape(len(use),nu,coef.size)
        jac[use,:,columns]+=radial_scale*block
        if log_length is not None:
            nxt=(radial[a+1]@coef)@angular[b].T
            jac[use,:,log_length]+=radial_scale*(a*val+(d[use]/transition)[:,None]*nxt)
    return P


def check_slow():
    """Independent physical t,u and log L directions, including both zero boundaries."""
    rng=np.random.default_rng(52039)
    cf=rng.normal(size=(8,5))*.02;L,w,v=1.7,.11,.45
    q=np.array([-.02,0.,.013,.091,.24,.45,.5,.7,.96,.985,1.,1.02])
    t=1-(w+v*q)/L;u=np.array([.09,.33,.74,1.17])
    n=len(t)*len(u);m=cf.size
    def evaluate(t,u,L,c):
        return add_slow(np.zeros((6,len(t)*len(u))),t,u,L,w,v,c)
    dP=np.zeros((6,n,m+1));base=add_slow(np.zeros((6,n)),t,u,L,w,v,cf,dP,slice(0,m),m)
    h=1.e-6;direction=rng.normal(size=cf.shape)
    fd=(evaluate(t,u,L,cf+h*direction)-evaluate(t,u,L,cf-h*direction))/(2*h)
    chain=(evaluate(t,u,L*np.exp(h),cf)-evaluate(t,u,L*np.exp(-h),cf))/(2*h)
    scales=lambda a,b:np.max(abs(a-b),axis=1)/np.maximum(1.,np.max(abs(a),axis=1))
    coeff= scales(fd,dP[:,:,:m]@direction.ravel());logL=scales(chain,dP[:,:,m])
    spatial=[]
    for slot,parent,axis in [(1,0,0),(2,0,1),(3,1,0),(4,1,1),(5,2,1)]:
        up=evaluate(t+h if axis==0 else t,u+h if axis else u,L,cf)[parent]
        dn=evaluate(t-h if axis==0 else t,u-h if axis else u,L,cf)[parent]
        spatial.append(float(np.max(abs((up-dn)/(2*h)-base[slot]))/max(1.,np.max(abs(base[slot])))))
    outside=np.where((q<0)|(q>1))[0];outside_error=float(abs(base.reshape(6,len(t),len(u))[:,outside]).max())
    if max(max(coeff),max(logL),max(spatial),outside_error)>1.e-5:raise ArithmeticError("independent slow layer jets disagree")
    return dict(coefficient_jet_relative=coeff.tolist(),logL_jet_relative=logL.tolist(),spatial_relative=spatial,outside=outside_error)
