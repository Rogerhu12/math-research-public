"""Construct finite patch coefficients from both actual material stretch eigenvalues and a curvature target."""
import numpy as np


def marked_shear(T,N,II,G0,radius,budget,sign=1,reference_II=None):
    """T has the two spatial tangent rows. II uses the sign -N dot X_ij."""
    T=np.asarray(T);N=np.asarray(N);L=np.linalg.cholesky(G0)
    normalize=np.linalg.inv(L)
    mu,v=np.linalg.eigh(normalize@(T@T.T)@normalize.T)
    basis=normalize.T@v[:,::-1];large,small=np.sqrt(mu[::-1])
    P=T.T@basis
    t=P[:,0]/large
    c=np.clip(1.,small*small,large*large)
    d=np.sqrt(max(0.,large*large-c));s=np.sqrt(max(0.,c-small*small))
    e=(d*t+np.sqrt(c)*N)/large;e/=np.linalg.norm(e)
    direction=t-e*(t@e);direction/=np.linalg.norm(direction)
    other=np.cross(e,direction);other/=np.linalg.norm(other)
    E=np.stack((direction,other),axis=1);M=E.T@P
    g=np.linalg.solve(M.T,np.array((-d,sign*s)))
    area=c/(large*small);form=basis.T@II@basis
    if reference_II is None:
        val,U=np.linalg.eigh(form/(area*c))
        desired=c*(U*np.clip(val,-budget,budget))@U.T
    else:
        desired=basis.T@reference_II@basis
    mi=np.linalg.inv(M);H=mi.T@(form-area*desired)@mi/(N@e)
    H=(H+H.T)*.5
    coeff=np.array([0.,g[0],g[1],radius*H[0,0],radius*H[0,1],radius*H[1,1]])
    # For a circular support window (1-|s|^2)^5 the transverse linear and quadratic factors
    # have zero longitudinal derivative. The extrema below include the taper itself.
    gradcost=(4/5)**4*np.linalg.norm(g)
    hesscost=(10/(3*np.sqrt(3)))*(3/11)**1.5*(8/11)**4*radius*np.linalg.norm(H,2)
    # Retain terms due to floating nonorthogonality of the two imported axes.
    ne=np.linalg.norm(e);op=np.linalg.norm(E,2);defect=np.linalg.norm(E.T@e)
    delta=defect/ne
    # In the taper term bound the nonperpendicular residual with |s|<=1.
    excess=10*delta*np.linalg.norm(g)+5*radius*np.linalg.norm(H,2)*(2*op*delta+delta**2)
    cost=ne*(gradcost*op+hesscost*op**2+excess)+defect*(np.linalg.norm(g)+radius*np.linalg.norm(H,2)*op)
    return dict(axis=e,first=direction,second=other,coeff=coeff,basis=basis,area=area,c=c,
                desired=desired,before=np.array([small,large]),taper_cost=cost)
