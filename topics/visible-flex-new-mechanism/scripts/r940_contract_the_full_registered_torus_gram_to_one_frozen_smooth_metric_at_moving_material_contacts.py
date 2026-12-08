"""Exact contact response of a compact ambient map on a moving C² torus."""
import numpy as np
import r940_change_the_actual_tangent_gram_at_moving_torus_contacts_while_preserving_their_full_world_shape_operators as contact

def symmetric_power(A,power):
    values,frame=np.linalg.eigh((A+A.swapaxes(-1,-2))/2)
    if np.any(values<=0):
        raise ValueError("strict positive material tensor required")
    return (frame*np.exp(power*np.log(values))[:,None,:])@frame.swapaxes(-1,-2)

def moving_map(W,target,strength,maximum_radius=2.4,exponent=5):
    """Build the full ambient two-jet, including its physical shape correction."""
    _,U,_=contact.frame(W)
    B=W[:,1:3]@U
    inv=np.linalg.inv(B)
    D=inv@target@inv.swapaxes(-1,-2)
    A=symmetric_power(D,.5*strength)
    E=A-np.eye(2)
    # Select the free transverse differential to minimize the matrix
    # correction in the physical tangent frame; the anchor metric is
    # independent of this choice. Clip to the range of A^2 eigenvalues.
    _,_,S=contact.frame(W)
    Q=A.swapaxes(-1,-2)@S@A
    denom=np.sum(S*S,axis=(1,2))
    gamma=np.ones(len(W))
    np.divide(np.sum(S*Q,axis=(1,2)),denom,out=gamma,where=denom>1e-20)
    e=np.linalg.eigvalsh(A)
    gamma=np.clip(gamma,e[:,0]**2,e[:,1]**2)
    controls=np.stack((E[:,0,0],E[:,0,1],E[:,1,1],gamma-1-np.trace(E,axis1=1,axis2=2)),axis=1)
    radius=contact.radii(W[:,0],maximum=maximum_radius,fraction=.475,power=8)
    return contact.ContactMap(W,controls,radius),B@D@B.swapaxes(-1,-2)

def check_anchor(W,H,alpha,maximum_radius):
    M,_=moving_map(W,H,alpha,maximum_radius)
    new=M.apply(W)
    reference=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    expected=np.linalg.inv(np.linalg.cholesky(H))
    def log_distance(G):
        return np.max(abs(np.log(np.linalg.eigvalsh(expected@G@expected.swapaxes(-1,-2)))),axis=1)
    T=new[:,1:3]
    gram=T@T.swapaxes(1,2)
    n,U,S=contact.frame(W);n1,U1,S1=contact.frame(new)
    err=float(np.max(abs(log_distance(gram)-(1-alpha)*log_distance(reference))))
    if err>2e-10:raise ArithmeticError('finite contact contraction mismatch '+str(err))
    return dict(log_contraction_error=err,position_error=float(np.max(abs(new[:,0]-W[:,0]))),
        normal_error=float(np.max(abs(n1-n))),shape_operator_error=float(np.max(abs(U@S@U.swapaxes(1,2)-U1@S1@U1.swapaxes(1,2)))),
        min_support_radius=float(min(M.radius)),**M.norms())
