"""Nonlinear geometry / linear elastic Koiter shell, mm-N-MPa units.
Covariant natural metric and curvature retained. No plastic constitutive law.
"""
import numpy as np

def forms(jets,orientation=None):
    x,p,q,pp,pq,qq=jets
    cr=np.cross(p,q);jac=np.linalg.norm(cr,axis=-1)
    if np.any(jac<=0):raise ValueError('Singular polar coordinate: do not sample r=0')
    n=cr/jac[...,None]
    if orientation is None:orientation=np.where(np.sum(x*n,axis=-1)>=0,1.,-1.)
    n=n*np.asarray(orientation)[...,None]
    a=np.empty(jac.shape+(2,2));b=np.empty_like(a)
    a[...,0,0]=np.sum(p*p,-1);a[...,0,1]=a[...,1,0]=np.sum(p*q,-1);a[...,1,1]=np.sum(q*q,-1)
    b[...,0,0]=np.sum(pp*n,-1);b[...,0,1]=b[...,1,0]=np.sum(pq*n,-1);b[...,1,1]=np.sum(qq*n,-1)
    return a,b,jac,n

def vector(t):return np.stack([t[...,0,0],t[...,1,1],t[...,0,1]],axis=-1)

def contraction(a0,nu):
    """Q_nu(a0^-1 T)=v(T)^T K v(T), v=(T00,T11,T01)."""
    inv=np.linalg.inv(a0);a,b,c=inv[...,0,0],inv[...,0,1],inv[...,1,1]
    k=np.empty(a.shape+(3,3))
    k[...,0,0]=a*a;k[...,1,1]=c*c
    k[...,0,1]=k[...,1,0]=(1-nu)*b*b+nu*a*c
    k[...,0,2]=k[...,2,0]=2*a*b;k[...,1,2]=k[...,2,1]=2*b*c
    k[...,2,2]=2*((1-nu)*a*c+(1+nu)*b*b)
    return k

def quadratic(v,k):return np.einsum('...i,...ij,...j->...',v,k,v,optimize=True)

def eig_generalized(t,a0):
    z=np.linalg.inv(a0)@t;tr=z[...,0,0]+z[...,1,1]
    det=z[...,0,0]*z[...,1,1]-z[...,0,1]*z[...,1,0]
    dis=np.sqrt(np.maximum(0.,tr*tr-4*det))
    return np.stack([(tr-dis)/2,(tr+dis)/2],-1)

def surface_fields(a,b,a0,b0,E=1300.,nu=.38,h=.6):
    mid=(a-a0)/2;db=b-b0;hh=np.asarray(h)[...,None,None]
    ep=np.stack([eig_generalized(mid+sgn*hh*db/2,a0) for sgn in (-1,1)],axis=-2)
    sp=E/(1-nu*nu)*np.stack([ep[...,0]+nu*ep[...,1],ep[...,1]+nu*ep[...,0]],axis=-1)
    vm=np.sqrt(np.maximum(0.,sp[...,0]**2-sp[...,0]*sp[...,1]+sp[...,1]**2))
    return ep,vm

def energy(a,b,a0,b0,area_weights,E=1300.,nu=.38,h=.6):
    k=contraction(a0,nu);da=vector(a-a0);db=vector(b-b0)
    return (float(np.sum(area_weights*E*np.asarray(h)/(8*(1-nu*nu))*quadratic(da,k))),
            float(np.sum(area_weights*E*np.asarray(h)**3/(24*(1-nu*nu))*quadratic(db,k))))

def moment_spectra(f,f0,k,weights,modes=(0,2,4,6,8,12,18)):
    """DFT in alpha of integral exp(i*m*u) Q(f(u-alpha)-f0(u)).
    Natural metric may depend on u. Reuses Fourier transforms. weights includes du,dq.
    Real part of exp(-i*m*phi) times each moment gives cosine thickness weighting.
    """
    # An angle-independent offset cancels identically under every shift. Center
    # before squaring: otherwise O(1) cancellation obscures O(1e-14) metric energy.
    center=np.mean(f,axis=1,keepdims=True)
    f,f0=f-center,f0-center
    n=f.shape[1];out=np.zeros((len(modes),n),complex)
    for i in range(3):
        for j in range(i,3):
            fw=np.fft.fft(weights*k[...,i,j]*(1 if i==j else 2),axis=1)
            fp=np.conj(np.fft.fft(f[...,i]*f[...,j],axis=1))
            for im,m in enumerate(modes):out[im]+=np.sum(np.roll(fw,m,axis=1)*fp,axis=0)
    kf0=np.einsum('...ij,...j->...i',k,f0,optimize=True)
    for i in range(3):
        fw=np.fft.fft(weights*kf0[...,i],axis=1);fp=np.conj(np.fft.fft(f[...,i],axis=1))
        for im,m in enumerate(modes):out[im]-=2*np.sum(np.roll(fw,m,axis=1)*fp,axis=0)
    const=np.sum(np.fft.fft(weights*quadratic(f0,k),axis=1),axis=0)
    for im,m in enumerate(modes):out[im,0]+=n*const[(-m)%n]
    return out

_PHASE_CACHE={}
def evaluate_spectrum(c,alpha,derivative=0):
    n=len(c);freq=np.fft.fftfreq(n,1/n);a=np.asarray(alpha,dtype=float)
    key=(n,a.tobytes()) if a.size>100 else None
    matrix=_PHASE_CACHE.get(key) if key is not None else None
    if matrix is None:
        matrix=np.exp(1j*np.outer(a,freq))
        if key is not None:
            if len(_PHASE_CACHE)>5:_PHASE_CACHE.clear()
            _PHASE_CACHE[key]=matrix
    return (matrix@(c*(1j*freq)**derivative)/n).real

def real_weighted_spectrum(c,modes,m,angle):
    z=c[list(modes).index(m)]*np.exp(-1j*m*angle)
    return (z+np.conj(z[(-np.arange(len(z)))%len(z)]))/2

def thickness_spectrum(mem,bend,modes,h=.6,delta=0.,mode=2,angle=0.):
    mm=real_weighted_spectrum(mem,modes,0,0);bb=real_weighted_spectrum(bend,modes,0,0)
    if delta==0:return h*mm,h**3*bb
    cm=real_weighted_spectrum(mem,modes,mode,angle);cb=real_weighted_spectrum(bend,modes,mode,angle)
    c2=real_weighted_spectrum(bend,modes,2*mode,angle);c3=real_weighted_spectrum(bend,modes,3*mode,angle)
    return h*mm+delta*cm,(h**3+1.5*h*delta**2)*bb+(3*h*h*delta+.75*delta**3)*cb+1.5*h*delta**2*c2+.25*delta**3*c3

def harmonic_table(c,cutoff=1e-7):
    n=len(c);ret=[]
    for m in range(n//2):
        fac=1 if m==0 else 2;ac=fac*c[m].real/n;bs=-fac*c[m].imag/n
        if m==0 or np.hypot(ac,bs)>cutoff:
            ret.append(dict(mode=m,cosine_J=ac/1000,sine_J=bs/1000,torque_amplitude_Nm=m*np.hypot(ac,bs)/1000))
    return ret
