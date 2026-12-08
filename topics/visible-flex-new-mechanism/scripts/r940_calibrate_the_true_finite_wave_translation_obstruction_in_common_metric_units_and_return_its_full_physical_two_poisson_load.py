"""Use both marked flat lattices in the finite-wave registration test, and assemble its actual physical two-Poisson cotangent."""
import numpy as np
from strip_minimax import price,test,values


def unit_hodge(H):
    H=np.asarray(H,float);H=.5*(H+H.T);d=np.linalg.det(H)
    if d<=0 or H[0,0]<=0:raise ValueError('positive marked Hodge form required')
    return H/np.sqrt(d)


def shortest_square(A):
    A=.5*(A+A.T);hi=min(np.diag(A));lo=np.linalg.eigvalsh(A)[0]
    if lo<=0:raise ValueError('invalid flat lattice')
    n=int(np.ceil(np.sqrt(hi/lo)));ids=np.arange(-n,n+1);v=np.stack(np.meshgrid(ids,ids,indexing='ij'),-1).reshape(-1,2)
    v=v[np.any(v!=0,axis=1)];s=np.einsum('pi,ij,pj->p',v,A,v)
    return float(s.min())


def scale_at(k,H0,H1,eps):
    K=(1+eps)/(1-eps);a=shortest_square(H0);b=shortest_square(np.linalg.inv(H0))
    cq=4/(np.pi*np.sqrt(3*np.pi*a*b))+np.sqrt(2*np.log(2)/np.pi)/(1-2.**(-1./K))
    xi=np.sqrt(np.einsum('pi,ij,pj->p',k,H1,k))
    return 2+2*np.pi*xi*cq/np.sqrt(1-eps**2)


def relative(k,p,q,H0,H1):
    """Floating common-error bracket for one direction of the necessary registration test.
    q is the source coefficient. p is the target coefficient and receives the common phase.
    """
    H0,H1=map(unit_hodge,(H0,H1));k=np.asarray(k)
    s=scale_at(k,H0,H1,0.)
    initial=price(k,p,q,s)
    # For positive epsilon these coordinate budgets increase, so this supplies a true starting upper.
    upper=min(.9999,initial['upper']+1e-10);lower=0.;beta=initial['translation'];pool=initial['working'].tolist()
    if np.max(values(k,p,q,scale_at(k,H0,H1,upper),beta))>upper+1e-10:
        raise ValueError('initial upper is outside the handled metric range')
    for _ in range(40):
        if upper-lower<7e-13:break
        e=(upper+lower)/2;s=scale_at(k,H0,H1,e)
        while True:
            ids=np.asarray(pool)
            proposal=test(k[ids],p[ids],q[ids],s[ids],e,beta)
            if proposal is None:lower=e;break
            residual=values(k,p,q,s,proposal)[0];idx=int(np.argmax(residual))
            if residual[idx]<=e+4e-12:upper=e;beta=proposal;break
            if idx in pool:lower=e;break
            pool.append(idx)
    s=scale_at(k,H0,H1,upper)
    realized=float(np.max(values(k,p,q,s,beta)))
    return dict(lower=lower,upper=max(upper,realized),translation=beta,working=np.asarray(pool),scale=s)


def physical_weights(o,k,weights):
    import exact_periods as hp
    rho=o.density;mass=rho.sum();k=np.asarray(k)
    phases=np.exp(2j*np.pi*(o.U@k.T));m=np.einsum('ij,ijk->k',rho,phases)/mass
    w=np.asarray(weights).conj()
    val=np.real((phases-m)@w)/mass
    src=rho[...,None]*np.real(((2j*np.pi*phases)*w)@k)/mass
    Z=np.stack([hp.gradient(o.solve(src[...,j]),o.k,o.l) for j in range(2)],axis=-1)
    V=Z@o.D.swapaxes(-1,-2);V=-.5*(V+V.swapaxes(-1,-2))
    return (.5*(rho*val+np.sum(V*o.C,axis=(-1,-2)))[...,None,None]*o.inverse
            -rho[...,None,None]*(o.inverse@V@o.inverse))
