"""Two components of the trace-free covariant Hessian on an actual Cartesian surface.

All inputs are taken at the same material labels. A shape column differentiates
both the tangential connection and the physical least-squares measure.
"""
import numpy as np


def dots(a,b):
    return np.sum(a*b,axis=-1)


def surface(six,direction):
    Y = np.asarray(six,dtype=float)
    dY = np.asarray(direction,dtype=float)
    if Y.shape!=dY.shape or Y.shape[-2:]!=(6,3):
        raise ValueError('two same-label complete six by three world fields required')
    U,V = Y[...,1,:],Y[...,2,:]
    dU,dV = dY[...,1,:],dY[...,2,:]
    C = np.cross(U,V)
    dC = np.cross(dU,V)+np.cross(U,dV)
    mu = np.linalg.norm(C,axis=-1)
    E,F,G = dots(U,U),dots(U,V),dots(V,V)
    if np.any(mu<=0.) or np.any(E<=0.) or not np.isfinite(Y).all() or not np.isfinite(dY).all():
        raise ValueError('irregular actual surface chart')
    n = C/mu[...,None]
    dm = dots(n,dC)
    dn = (dC-n*dm[...,None])/mu[...,None]
    dE,dF,dG = 2*dots(U,dU),dots(U,dV)+dots(dU,V),2*dots(V,dV)
    uu,up,pp = Y[...,3,:],Y[...,4,:],Y[...,5,:]
    duu,dup,dpp = dY[...,3,:],dY[...,4,:],dY[...,5,:]
    Cu = np.cross(uu,V)+np.cross(U,up)
    Cp = np.cross(up,V)+np.cross(U,pp)
    dCu = np.cross(duu,V)+np.cross(uu,dV)+np.cross(dU,up)+np.cross(U,dup)
    dCp = np.cross(dup,V)+np.cross(up,dV)+np.cross(dU,pp)+np.cross(U,dpp)
    derivative_mu = np.stack((dots(n,Cu),dots(n,Cp)),axis=-1)
    delta_derivative_mu = np.stack((dots(dn,Cu)+dots(n,dCu),dots(dn,Cp)+dots(n,dCp)),axis=-1)
    h = np.stack((np.stack((E,F),axis=-1),np.stack((F,G),axis=-1)),axis=-2)
    dh = np.stack((np.stack((dE,dF),axis=-1),np.stack((dF,dG),axis=-1)),axis=-2)
    inv = np.stack((np.stack((G,-F),axis=-1),np.stack((-F,E),axis=-1)),axis=-2)/mu[...,None,None]**2
    return dict(Y=Y,dY=dY,h=h,dh=dh,inv=inv,mu=mu,dmu=dm,
                mu_gradient=derivative_mu,dmu_gradient=delta_derivative_mu)


def rows(field,jet,djet):
    """Input scalar jet order is u, phi, uu, u-phi, phi-phi."""
    p = np.asarray(jet,dtype=float)
    dp = np.asarray(djet,dtype=float)
    Y,dY = field['Y'],field['dY']
    if p.shape!=dp.shape or p.shape!=(*Y.shape[:-2],5):
        raise ValueError('scalar jets do not have the actual point and derivative axes')
    h,dh,I = field['h'],field['dh'],field['inv']
    mu,dm = field['mu'],field['dmu']
    E,F = h[...,0,0],h[...,0,1]
    dE,dF = dh[...,0,0],dh[...,0,1]
    gradient = np.einsum('...ab,...b->...a',I,p[...,:2])
    dgradient = np.einsum('...ab,...b->...a',I,dp[...,:2]-np.einsum('...ab,...b->...a',dh,gradient))
    tangents,dtangents = Y[...,1:3,:],dY[...,1:3,:]
    Z = np.einsum('...a,...ai->...i',gradient,tangents)
    dZ = np.einsum('...a,...ai->...i',dgradient,tangents)+np.einsum('...a,...ai->...i',gradient,dtangents)
    P = p[...,2:]-np.einsum('...ai,...i->...a',Y[...,3:,:],Z)
    dP = dp[...,2:]-np.einsum('...ai,...i->...a',dY[...,3:,:],Z)-np.einsum('...ai,...i->...a',Y[...,3:,:],dZ)
    A,B,C = np.moveaxis(P,-1,0)
    dA,dB,dC = np.moveaxis(dP,-1,0)
    t = F/E
    dt = (dF-t*dE)/E
    first = A/E
    dfirst = (dA-first*dE)/E
    middle = (B-t*A)/mu
    dmiddle = (dB-dt*A-t*dA-middle*dm)/mu
    remaining = C-2*t*B+t*t*A
    dremaining = dC-2*t*dB+t*t*dA+2*dt*(t*A-B)
    last = E*remaining/(mu*mu)
    dlast = (dE*remaining+E*dremaining)/(mu*mu)-2*last*dm/mu
    residual = np.stack((first-last,2*middle),axis=-1)
    derivative = np.stack((dfirst-dlast,2*dmiddle),axis=-1)
    # In the oriented orthonormal frame the true Lie derivative has diagonal
    # (-r1,r1) and mixed entries r0; its relative operator norm is the Euclidean
    # norm of these two rows. Signed entries, including actual zeros, are kept.
    return residual,derivative


def mean_radial_jet(field,weights):
    """Scalar primitive of the actual mean area density. Only its derivatives enter."""
    mu,dm = field['mu'],field['dmu']
    if mu.ndim!=2:
        raise ValueError('whole named longitude grid needed at every radius')
    w = np.asarray(weights,dtype=float)
    if w.shape!=(mu.shape[-1],) or np.any(w<=0.) or not np.isfinite(w).all():
        raise ValueError('invalid positive periodic quadrature')
    w = w/w.sum()
    def make(a,b):
        jet = np.zeros((*mu.shape,5))
        jet[...,0] = (a@w)[:,None]
        jet[...,2] = (b@w)[:,None]
        return jet
    return make(mu,field['mu_gradient'][...,0]),make(dm,field['dmu_gradient'][...,0])


def measured_operator(six,direction,basis,angle_weights,radial_weights,lift_jet=None):
    """Both quotient components for the mean-area primitive and every free potential mode."""
    f = surface(six,direction)
    psi,dpsi = mean_radial_jet(f,angle_weights) if lift_jet is None else lift_jet
    base,dbase = rows(f,psi,dpsi)
    shape = psi.shape
    phi_weights = np.asarray(angle_weights,dtype=float)
    wu = np.asarray(radial_weights,dtype=float)
    if wu.shape!=(shape[0],) or np.any(wu<=0.) or not np.isfinite(wu).all():
        raise ValueError('invalid complete meridian quadrature')
    factor = np.sqrt(wu[:,None]*phi_weights[None,:]*f['mu'])
    dfactor = .5*factor*f['dmu']/f['mu']
    A,dA = [],[]
    for mode in basis:
        mode = np.broadcast_to(np.asarray(mode,dtype=float),shape)
        a,da = rows(f,mode,np.zeros_like(mode))
        A.append((a*factor[...,None]).ravel())
        dA.append((da*factor[...,None]+a*dfactor[...,None]).ravel())
    if not A:
        raise ValueError('at least one clamped potential mode required')
    return dict(A=np.stack(A,axis=1),dA=np.stack(dA,axis=1),
                b=(base*factor[...,None]).ravel(),
                db=(dbase*factor[...,None]+base*dfactor[...,None]).ravel(),
                physical_factor=factor,delta_physical_factor=dfactor,
                radial_density=psi[:,0,0],delta_radial_density=dpsi[:,0,0])


def fitted_center(op,penalty):
    """One full-rank anchored minimum, retaining the actual singular values and center."""
    A,b = op['A'],op['b']
    if not np.isfinite(penalty) or penalty<=0:
        raise ValueError('a fixed positive regularization is required for this differentiable trial')
    U,s,V = np.linalg.svd(A,full_matrices=False)
    if len(s)!=A.shape[1] or not np.isfinite(s).all():
        raise ArithmeticError('insufficient physical rows for the full potential basis')
    a = -V.T@((s/(s*s+penalty))*(U.T@b))
    r = b+A@a
    return dict(amplitudes=a,residual=r,singular_values=s,right_vectors=V,penalty=float(penalty))


def fitted_column(op,center):
    """Full shape derivative of the reoptimized potential on the same material grid."""
    A,dA,db = op['A'],op['dA'],op['db']
    a,r,s,V = (center[k] for k in ('amplitudes','residual','singular_values','right_vectors'))
    direct = db+dA@a
    g = dA.T@r+A.T@direct
    da = -V.T@((V@g)/(s*s+center['penalty']))
    return dict(amplitudes=da,residual=direct+A@da)
