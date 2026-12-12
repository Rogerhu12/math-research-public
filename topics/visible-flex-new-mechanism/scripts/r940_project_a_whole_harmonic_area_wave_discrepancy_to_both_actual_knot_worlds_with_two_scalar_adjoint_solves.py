"""Differentiate a multivariate harmonic-area comparison on two independently moving tori."""
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
from direct_accepted_dyadic_world_and_protected_controls import harm


def half_lattice(radius):
    return np.array([(i,j) for i in range(radius+1) for j in range(-radius,radius+1)
                     if i*i+j*j<=radius*radius and (i>0 or j>0)],int)


class Section:
    def __init__(self,T,q,k):
        self.shape=T.shape[:2];self.h=harm.PeriodicForms(T);self.k=k
        # Recover the two zero-mean periodic potentials of the computed harmonic forms.
        exact=self.h.forms-np.eye(2)
        f=np.fft.fft2(exact,axes=(0,1))
        chi=np.fft.ifft2(np.einsum('...i,...ia->...a',-1j*self.h.k,f)/self.h.lap[...,None],axes=(0,1)).real
        self.u=q.reshape(*self.shape,2)+chi
        self.phase=np.exp(2j*np.pi*np.einsum('...i,ki->...k',self.u,k))
        self.mass=self.h.jac/self.h.area
        self.wave=np.mean(self.phase*self.mass[...,None],axis=(0,1))
        self.weight=1/(1+np.sum(k*k,axis=1))

    def gradient(self,coefs):
        # Functional Re sum coefs_k dM_k. Its dependence on all waves is already combined here.
        values=np.real(self.phase@coefs)
        g=np.real((self.phase*(2j*np.pi*coefs))@self.k)
        density=self.mass
        centered=(values-np.mean(density*values))*density
        stress=.5*centered[...,None,None]*self.h.inv
        for d in range(2):
            f=density*g[...,d];source=np.fft.fft2(f-f.mean())/self.h.lap
            flux=np.fft.ifft2(1j*self.h.k*source[...,None],axes=(0,1)).real
            xi=self.h.solve(flux)
            stress-=self.h.energy_stress(xi,self.h.forms[...,d])
        return (2*stress@self.h.tangent)/np.prod(self.shape)


def price(a,b,ngrid=256,smooth=2e-6):
    if not np.array_equal(a.k,b.k):raise ValueError('different harmonic lattice')
    k=a.k;w=a.weight
    c=w*a.wave*b.wave.conj()
    z=np.zeros((ngrid,ngrid),complex)
    z[k[:,0]%ngrid,k[:,1]%ngrid]=c
    grid=(np.fft.ifft2(z)*ngrid**2).real
    i=np.unravel_index(np.argmax(grid),grid.shape)
    def objective(beta):
        v=c*np.exp(2j*np.pi*(k@beta))
        return -float(v.real.sum()),(2*np.pi*v.imag)@k
    seed=np.asarray(i)/ngrid
    opt=minimize(objective,seed,jac=True,method='BFGS',options={'gtol':2e-13,'maxiter':32})
    beta=opt.x if opt.fun<=objective(seed)[0] else seed
    phase=np.exp(2j*np.pi*(k@beta));gap=phase*a.wave-b.wave
    sq=float(w@(abs(gap)**2));val=np.sqrt(sq+smooth*smooth)
    coefs=w*gap.conj()/val
    hess=4*np.pi**2*(abs(c)@np.sum(k*k,axis=1))
    upper_corr=grid[i]+hess/(4*ngrid**2)
    sq_lower=max(0.,float(w@(abs(a.wave)**2+abs(b.wave)**2)-2*upper_corr))
    return dict(beta=(beta%1).tolist(),value=float(val-smooth),unsmoothed=float(np.sqrt(sq)),
                phase_lower_on_computed_waves=float(np.sqrt(sq_lower))),phase*coefs,-coefs


def row(section,coefs,B):
    h=section.h
    force=section.gradient(coefs)
    q=B.x.reshape(*section.shape,2)
    v=.007*np.stack((np.sin(2*np.pi*(q[...,0]+q[...,1])),np.cos(2*np.pi*(2*q[...,0]-q[...,1]))),axis=-1)
    # A true material transport changes this mean-zero harmonic gauge only by a common translation.
    delta=np.einsum('...i,...ic->...c',v,h.tangent)
    tr=np.stack([h.grad(delta[...,j]) for j in range(3)],axis=-1)
    velocity=np.mean(np.einsum('...ia,...i->...a',h.forms,v),axis=(0,1))
    translation=2*np.pi*(np.imag(coefs*section.wave)@section.k)
    test=dict(direct=float(np.sum(force*tr)),gauge=float(translation@velocity),
              phase_derivative_norm=float(np.linalg.norm(translation)))
    f=force.reshape(-1,2,3)
    return csr_matrix((B.b[1].T@f[:,0]+B.b[2].T@f[:,1]).T.reshape(1,-1)),test


def pair_rows(T,T0,q,B,sh,initial=None,radius=5):
    k=half_lattice(radius)
    a=Section(T.reshape(*sh,2,3),q,k)
    b=initial if initial is not None else Section(T0.reshape(*sh,2,3),q,k)
    summary,c,d=price(a,b)
    ra,ta=row(a,c,B);rb,tb=row(b,d,B)
    summary['tangential_transport_quadrature_test']=[ta,tb]
    return summary,ra,rb,b


def finite_difference(T,T0,dT,dT0,q,sh,radius=4):
    k=half_lattice(radius);q=q.reshape(*sh,2)
    h=2**-13
    T,T0,dT,dT0=[v.reshape(*sh,2,3) for v in (T,T0,dT,dT0)]
    a=Section(T,q,k);b=Section(T0,q,k)
    info,ca,cb=price(a,b);beta=np.array(info['beta'])
    pred=np.sum(a.gradient(ca)*dT)+np.sum(b.gradient(cb)*dT0)
    # Fix the feasible common translation for the local derivative. A unique optimal phase is unnecessary here.
    def value(s):
        x=Section(T+s*dT,q,k);y=Section(T0+s*dT0,q,k)
        err=np.exp(2j*np.pi*(k@beta))*x.wave-y.wave
        return np.sqrt(x.weight@(abs(err)**2)+(2e-6)**2)-2e-6
    fd=(value(h)-value(-h))/(2*h)
    if abs(fd-pred)>3e-7*max(1.,abs(pred)):raise ArithmeticError(('two changing harmonic sections',fd,pred))
    return dict(fd=float(fd),adjoint=float(pred),difference=float(abs(fd-pred)),modes=len(k))
