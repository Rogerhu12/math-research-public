"""Full physical scalar rows for the R836 material Dirichlet correction.

Unscaled six jets are ordered (0,r,phi,rr,rphi,phiphi). No radial or angular
finite differences, inferred third derivatives or source-metric residuals are
used to define the intervening target curvature.
"""
import numpy as np


def _dot(x, y):
    return np.einsum("...i,...i->...",x,y)


def _quad(c, inverse, d):
    return _dot(c,(inverse@d[...,None])[...,0])


def _gram(tangent):
    return tangent@np.swapaxes(tangent,-2,-1)


def design(parent, radius, E, Er, level):
    if not 0 <= level <= 1:
        raise ValueError("design level outside its material interval")
    parent=np.asarray(parent, dtype=float)
    radius,E,Er=map(np.asarray,(radius,E,Er))
    if (parent.ndim!=4 or parent.shape[0]!=6 or parent.shape[-1]!=3 or
            radius.shape!=(parent.shape[1],) or E.shape!=radius.shape or Er.shape!=radius.shape):
        raise ValueError("requires one complete parent tensor on true fixed material radii")
    U,V,UU,UV,VV=parent[1:]
    tangent=np.stack((U,V),axis=-2)
    G=_gram(tangent)
    target=np.zeros_like(G)
    target[...,0,0]=E[:,None]
    target[...,1,1]=radius[:,None]**2
    G=(1-level)*G+level*target
    Ginv=np.linalg.inv(G)
    if np.any(np.linalg.det(G)<=0) or np.any(G[...,0,0]<=0):
        raise ValueError("the actual common design metric is not positive")
    lower=(1-level)*np.stack([_dot(tangent,x[...,None,:]) for x in (UU,UV,VV)],axis=-2)
    lower[...,0,0]+=level*Er[:,None]/2
    lower[...,1,1]+=level*radius[:,None]
    lower[...,2,0]-=level*radius[:,None]
    linear=(1-level)*(_dot(UU,VV)-_dot(UV,UV))-level
    C0,C1,C2=np.moveaxis(lower,-2,0)
    K=(linear+_quad(C1,Ginv,C1)-_quad(C0,Ginv,C2))/np.linalg.det(G)
    return G,Ginv,lower,K


def actual_rows(world, G, Ginv, lower, K):
    """All ordinary scalar PDE, symmetric 3-Gram, actual curvatures, positive frame.

    The caller retains true rigid pieces/global physical rows, whole positive
    caps and independent quadrature, in addition to these ordinary quantities.
    """
    world=np.asarray(world, dtype=float)
    tangent=np.stack((world[1],world[2]),axis=-2)
    second=np.stack((world[3],world[4],world[5]),axis=-2)
    actual=_gram(tangent)
    Zgrad=tangent[...,2]
    Zsec=second[...,2]
    h=G-Zgrad[...,None]*Zgrad[...,None,:]
    det_h=np.linalg.det(h)
    if np.any(det_h<=0) or np.any(h[...,0,0]<=0):
        raise ValueError("the actual world height leaves the positive projection domain")
    Hinv=np.linalg.inv(h)
    Hlower=lower-Zsec[...,None]*Zgrad[...,None,:]
    up=(lower@Ginv)
    HessZ=Zsec-(up@Zgrad[...,None])[...,0]
    s2=det_h/np.linalg.det(G)
    dar=(HessZ[...,0]*HessZ[...,2]-HessZ[...,1]**2)/np.linalg.det(G)-K*s2
    horizontal_hess=second[...,:2]-(Hlower@Hinv)@tangent[...,:2]
    tr=np.stack((Hinv[...,0,0],2*Hinv[...,0,1],Hinv[...,1,1]),axis=-1)
    harmonic=(tr[...,None,:]@horizontal_hess)[...,0,:]
    normal=np.cross(world[1],world[2])
    area=np.linalg.norm(normal,axis=-1)
    if np.any(area<=0) or not np.isfinite(area).all():
        raise ValueError("finite physical immersion has a singular material tangent")
    normal=normal/area[...,None]
    form=_dot(second,normal[...,None,:])
    bb=np.stack((np.stack((form[...,0],form[...,1]),axis=-1),
                 np.stack((form[...,1],form[...,2]),axis=-1)),axis=-2)
    def normalized(matrix,metric):
        factor=np.linalg.cholesky(metric)
        first=np.linalg.solve(factor,matrix)
        return np.swapaxes(np.linalg.solve(factor,np.swapaxes(first,-2,-1)),-2,-1)
    defect=normalized(actual-G,G)
    form_orthogonal=normalized(bb,actual)
    tangent_xy=tangent[...,:2]
    horizontal_gram=_gram(tangent_xy)
    horizontal_metric=normalized(horizontal_gram,h)
    eig=np.linalg.eigvalsh(horizontal_metric)
    low=np.sqrt(np.maximum(0.,eig[...,0]))
    high=np.sqrt(np.maximum(0.,eig[...,1]))
    projected_j=np.linalg.det(tangent_xy)
    signed_low=np.sign(projected_j)*low
    a=(high+signed_low)/2
    b=(high-signed_low)/2
    return dict(gram=actual,defect=defect,
                dirichlet_integrand=.5*np.sqrt(det_h)*(high-signed_low)**2,
                horizontal_determinant=projected_j,beltrami_positive_amplitude=a,
                beltrami_reverse_amplitude=b,height_positive=s2,
                ordinary_relative_eta=np.max(abs(np.linalg.eigvalsh(defect)),axis=-1),
                curvature=np.linalg.eigvalsh(form_orthogonal),normal=normal,
                horizontal_laplacian=harmonic,darboux=dar,curvature_h=-dar/s2**2,
                target_curvature=K,horizontal_metric=h,horizontal_metric_inverse=Hinv)
