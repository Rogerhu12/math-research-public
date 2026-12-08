"""Three complex harmonic coefficients at k=(1,-1),(2,0),(3,1) modulo one torus translation."""
import numpy as np
import exact_periods as hp

FREQUENCIES=np.array([[1,-1],[2,0],[3,1]])
RELATION=np.array([1.,-2.,1.])


def physical_moments(o):
    mass=o.density/o.density.sum()
    angle=2*np.pi*(o.U@FREQUENCIES.T)
    return np.sum(mass[...,None]*np.exp(1j*angle),axis=(0,1))


def physical_load(o,cotangent):
    """Real symmetric cotangent: df = sum S_ab dG_ab for df = Re sum conj(c) dm."""
    rho=o.density; weighted=rho.sum(); phases=np.exp(2j*np.pi*(o.U@FREQUENCIES.T))
    m=np.sum(rho[...,None]*phases,axis=(0,1))/weighted
    c=np.asarray(cotangent).conj();vjac=np.real((phases-m)@c)/weighted
    source=rho[...,None]*np.real((2j*np.pi*phases*c)@FREQUENCIES)/weighted
    Z=np.stack([hp.gradient(o.solve(source[...,i]),o.k,o.l) for i in range(2)],axis=-1)
    V=Z@o.D.swapaxes(-1,-2);V=-.5*(V+V.swapaxes(-1,-2))
    return .5*(rho*vjac+np.sum(V*o.C,axis=(-1,-2)))[...,None,None]*o.inverse-rho[...,None,None]*(o.inverse@V@o.inverse)


def quotient(p,q,scale=(1.,1.,1.)):
    """Minimize max_i |e^(2πik_i beta)p_i-q_i|/scale_i. Return realizing phases and a real-envelope load."""
    p=np.asarray(p,complex); q=np.asarray(q,complex); scale=np.asarray(scale,float)
    if np.any(scale<=0):raise ValueError('each moment scale must be positive')
    a,b=abs(p),abs(q)
    d=(a-b)/scale;active=int(np.argmax(abs(d)));lower=float(abs(d[active]))
    valid=(a*b)>0
    phase0=np.angle(p*np.conj(q)); defect=float(np.angle(np.exp(1j*(RELATION@phase0))))
    def angles(r):
        x=np.ones(3)
        x[valid]=(a[valid]**2+b[valid]**2-(scale[valid]*r)**2)/(2*a[valid]*b[valid])
        return np.where(valid,np.arccos(np.clip(x,-1,1)),np.pi)
    alpha=angles(lower)
    branch=(valid.all() and float(abs(RELATION)@alpha)<abs(defect)-3e-14)
    r=lower
    # On the angular branch the active sum is <pi until the root (possibly equal at the root).
    if branch:
        hi=float(max((a+b)/scale));lo=lower
        for _ in range(58):
            mid=(lo+hi)/2
            if abs(RELATION)@angles(mid)<abs(defect):lo=mid
            else:hi=mid
        r=hi;alpha=angles(r)
    # Construct residual phases with exactly the prescribed integral relation. For a zero
    # coefficient its unrestricted residual phase is assigned last to absorb the entire mismatch.
    delta=np.zeros(3)
    if valid.all():
        capacity=float(abs(RELATION)@alpha)
        if capacity>0:delta=np.sign(RELATION)*alpha*(defect/capacity)
    else:
        j=np.flatnonzero(~valid)[0];delta[j]=defect/RELATION[j]
    beta=delta-phase0
    rot=np.exp(1j*np.array([beta[0],beta[1],2*beta[1]-beta[0]]))
    real=float(max(abs(rot*p-q)/scale))
    if abs(real-r)>2e-7*(1+r):raise ArithmeticError(('translation quotient realization',real,r))
    gp=np.zeros(3,complex);gq=gp.copy()
    if branch:
        sin=np.maximum(np.sin(alpha),1e-14)
        rw=abs(RELATION)/sin
        denominator=np.sum(rw*scale**2*r/(a*b))
        ca=rw*(a*a-b*b+(scale*r)**2)/(2*a*a*b)
        cb=rw*(b*b-a*a+(scale*r)**2)/(2*b*b*a)
        sig=np.sign(defect)
        gp=(ca*p/a+1j*sig*RELATION*p/(a*a))/denominator
        gq=(cb*q/b-1j*sig*RELATION*q/(b*b))/denominator
    elif a[active]*b[active]>0:
        j=active;sg=np.sign(d[j])/scale[j];gp[j]=sg*p[j]/a[j];gq[j]=-sg*q[j]/b[j]
    return r,gp,gq,dict(branch='angle' if branch else 'modulus',rotation=rot,angle=defect,
                         realized=real,modulus_lower=lower,half_windows=alpha)
