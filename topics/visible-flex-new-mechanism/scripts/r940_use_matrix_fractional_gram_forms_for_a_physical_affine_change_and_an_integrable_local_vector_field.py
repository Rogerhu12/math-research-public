"""Finite Gram cones for an ambient SPD change and additive material-field derivatives."""
import numpy as np


def symmetric(matrix):
    return .5*(matrix+matrix.swapaxes(-2,-1))


def factors(P):
    values,V=np.linalg.eigh(symmetric(P))
    if np.min(values)<=0:
        raise ArithmeticError('the common physical affine matrix lost rank')
    return (V*np.sqrt(values))@V.T,(V/np.sqrt(values))@V.T


def quadratic_cones(T,D,P,S=None):
    """The fixed material-domain target can be whitened before calling this routine."""
    P=symmetric(P)
    if np.linalg.eigvalsh(P)[0]<=0:raise ArithmeticError("indefinite physical affine change")
    Pinv=np.linalg.inv(P)
    center=T@P@T.swapaxes(-1,-2)
    cross=T@D.swapaxes(-1,-2)
    linear=symmetric(center+cross+cross.swapaxes(-1,-2))
    upper=symmetric(linear+D@Pinv@D.swapaxes(-1,-2))
    if S is None:
        return upper,linear
    support=D@S.swapaxes(-1,-2)
    lower=symmetric(linear+support+support.swapaxes(-1,-2)-S@P@S.swapaxes(-1,-2))
    return upper,lower


def active_ray_derivative(a,h,P,upper,reference=None):
    """Return the two gradients of the signed excess for a batch of fixed material rays."""
    b=h@np.linalg.inv(symmetric(P))
    c=np.zeros_like(a) if reference is None else reference
    # For a lower ray, the sign is reversed because its defect is 1-ray_energy.
    z=np.where(upper[:,None],b,c)
    sig=np.where(upper,1.,-1.)
    gradP=sig[:,None,None]*(a[:,:,None]*a[:,None,:]-z[:,:,None]*z[:,None,:])
    gradh=2*sig[:,None]*(a+z)
    return gradP,gradh


def covariance_basis():
    B=np.zeros((6,3,3))
    for k,(i,j) in enumerate(((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))):
        B[k,i,j]=B[k,j,i]=1
    return B


def physical_jets(Y,dual_jet,P):
    A,Ainv=factors(P)
    return Y@A+dual_jet@Ainv


def audit(T,D,P,S):
    U,L=quadratic_cones(T,D,P,S)
    Y=physical_jets(T,D,P)
    identity=float(np.max(np.abs(Y@Y.swapaxes(-1,-2)-U)))
    lower_slack=float(np.min(np.linalg.eigvalsh(U-L)))
    if identity>1e-10*(1+np.max(np.abs(U))) or lower_slack < -1e-11:
        raise ArithmeticError(('mixed finite physical Gram audit',identity,lower_slack))
    # Check a fixed active direction on each side of the spectral window.
    v=np.tile(np.array([.6,-.8]),(len(T),1));upper=np.arange(len(T))%2==0
    a=np.einsum('ni,nij->nj',v,T);h=np.einsum('ni,nij->nj',v,D);s=np.einsum('ni,nij->nj',v,S)
    gP,gh=active_ray_derivative(a,h,P,upper,s)
    dP=np.array([[.18,.07,-.02],[.07,-.09,.035],[-.02,.035,.11]])
    dD=.12*T-.036*np.roll(T,1,axis=-1)
    dh=np.einsum('ni,nij->nj',v,dD)
    def ray(step):
        u,l=quadratic_cones(T,D+step*dD,P+step*dP,S)
        M=np.where(upper[:,None,None],u,-l)
        return np.einsum('ni,nij,nj->n',v,M,v)
    eps=2**-18
    measured=(ray(eps)-ray(-eps))/(2*eps)
    expected=np.einsum('nij,ij->n',gP,dP)+np.einsum('ni,ni->n',gh,dh)
    err=float(np.max(abs(measured-expected)/(1+abs(expected))))
    if err>2e-7:raise ArithmeticError(('mixed active ray derivative',err))
    return identity,lower_slack,err
