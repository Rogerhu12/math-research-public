"""Translation-invariant spectral functions of the complete finite character Gram on a marked harmonic torus."""
import numpy as np
from scipy.special import logsumexp
from exact_periods import Periods,gradient

WAVES=np.array([[0,0],[1,0],[0,1],[1,-1],[1,1],[2,-1],[1,-2]],dtype=int)


def density_data(P,x,b):
    x=x.reshape(*P.shape,3);w=1-2*(x@b)+(b@b)*(x*x).sum(-1)
    if np.min(w)<=0:raise ArithmeticError('marked torus has reached the conformal pole')
    rho=P.density/(w*w);z=np.exp((2j*np.pi)*(P.U@WAVES.T))
    zz=z.reshape(-1,len(WAVES));M=(zz.T*rho.reshape(-1))@zz.conj()/rho.sum()
    if np.max(abs(M-M.conj().T))>2e-11 or abs(np.trace(M).real-len(WAVES))>2e-11:
        raise ArithmeticError('weighted complex character Gram lost its Hermitian normalization')
    return x,w,rho,z,(M+M.conj().T)/2


def response(P,x,w,rho,z,W):
    area=rho.mean();Wz=z@W.T
    local=np.sum(z.conj()*Wz,axis=-1).real
    h=(local-(local*rho).sum()/rho.sum())/area
    pu=(2*(2j*np.pi*z*Wz.conj())@WAVES).real
    stress=.5*(h*rho)[...,None,None]*P.inverse
    for j in range(2):
        v=gradient(P.solve(rho*pu[...,j]/area),P.k,P.l);a=P.D[...,j]
        vstar=(P.inverse@v[...,None])[...,0];astar=(P.inverse@a[...,None])[...,0]
        trace=np.sum(v*astar,axis=-1)
        stress+=.5*P.density[...,None,None]*(vstar[...,None]*astar[...,None,:]+astar[...,None]*vstar[...,None,:]-trace[...,None,None]*P.inverse)
    return h,(2*stress@P.T/rho.size).reshape(-1,2,3)


def spectrum(P,x,b,with_loads=False):
    x,w,rho,z,M=density_data(P,x,b);e,V=np.linalg.eigh(M)
    if np.min(e)<-3e-10:raise ArithmeticError('character Gram lost positivity')
    values=[];loads=[];strength=.45
    for temp in (8.,-8.):
        a=temp*(e-1.);den=logsumexp(a);val=strength*(den-np.log(len(e)))/abs(temp)
        values.append(float(val))
        if with_loads:
            W=(V*(np.sign(temp)*strength*np.exp(a-den))[None,:])@V.conj().T
            h,Tload=response(P,x,w,rho,z,W)
            Xload=(-2*h*rho/w)[...,None]*(2*((b@b)*x-b))/rho.size
            loads.append((Xload.reshape(-1,3),Tload))
    return (np.array(values),loads) if with_loads else np.array(values)


def validate(P,x,b,dx,dT):
    shape=P.shape;dx=dx.reshape(-1,3);x=x.reshape(-1,3)
    values,loads=spectrum(P,x,b,True);h=2**-17
    FD=(spectrum(Periods(P.T+h*dT),x+h*dx,b)-spectrum(Periods(P.T-h*dT),x-h*dx,b))/(2*h)
    val=np.array([(xx*dx).sum()+(TT*dT.reshape(-1,2,3)).sum() for xx,TT in loads])
    shift=np.array([.176391973,-.311059]);pold=P.U
    try:
        P.U=pold+shift
        drift=np.max(abs(spectrum(P,x,b)-values))
    finally:P.U=pold
    err=np.max(abs(FD-val)/(1+abs(val)))
    if err>3e-6 or drift>2e-11:raise ArithmeticError(('true character spectra',err,drift))
    return values.tolist(),float(err),float(drift)
