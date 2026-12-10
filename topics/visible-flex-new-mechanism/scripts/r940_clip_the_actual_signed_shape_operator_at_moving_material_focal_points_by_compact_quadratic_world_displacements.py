"""Compact physical curvature changes with zero displacement and unchanged tangent Gram at prescribed material centers."""
import numpy as np


def tensors(T,n,N,r,goal):
    G=T@T.swapaxes(-1,-2)
    v,V=np.linalg.eigh(G)
    if v.min()<=0:raise ArithmeticError('singular base tangent')
    inv=(V*v[:,None,:]**(-.5))@V.swapaxes(1,2);U=inv@T
    b=-T@N.swapaxes(1,2);S=inv@((b+b.swapaxes(1,2))/2)@inv
    curv,Q=np.linalg.eigh(S)
    diff=np.clip(curv,-goal/r,goal/r)-curv
    physical=U.swapaxes(1,2)@(Q*diff[:,None,:])@Q.swapaxes(1,2)@U
    return physical,np.max(abs(diff),axis=1),curv


def apply(F,T,n,N,centers,axes,C,radius):
    Y=F.copy();J=np.broadcast_to(np.eye(3),(len(F),3,3)).copy()
    Hess=np.zeros((len(F),2,2,3))
    for center,axis,curv in zip(centers,axes,C):
        if not np.any(curv):continue
        v=F-center;d2=(v*v).sum(1);use=d2<radius**2
        if not use.any():continue
        x=v[use];Tv=T[use]
        z=1-d2[use]/radius**2
        eta=z**4;grad=-8*z[:,None]**3*x/radius**2
        second=(48*z[:,None,None]**2*x[:,:,None]*x[:,None,:]/radius**4
                -8*z[:,None,None]**3*np.eye(3)/radius**2)
        gx=x@curv;h=(gx*x).sum(1)/2
        dh=eta[:,None]*gx+h[:,None]*grad
        H=(eta[:,None,None]*curv+h[:,None,None]*second+gx[:,:,None]*grad[:,None,:]+grad[:,:,None]*gx[:,None,:])
        Y[use]+=(eta*h)[:,None]*axis
        J[use]+=dh[:,:,None]*axis
        Hess[use]+=(Tv@H@Tv.swapaxes(1,2))[:,:,:,None]*axis
    U=T@J;volume=np.cross(U[:,0],U[:,1])
    mag=np.linalg.norm(volume,axis=1)
    if mag.min()<=1e-12:raise ArithmeticError('rank loss in a compact curvature correction')
    keep=np.sign((np.cross(T[:,0],T[:,1])*n).sum(1));nu=keep[:,None]*volume/mag[:,None]
    b=-T@N.swapaxes(1,2)
    nj=np.einsum('ni,nij,nj->n',n,J,nu)
    second=b*nj[:,None,None]+np.einsum('nija,na->nij',Hess,nu)
    return Y,U,nu,-second@np.linalg.solve(U@U.swapaxes(1,2),U)


def compact_controls(t,T,n,N,r,radius,goal,gain):
    curv,norm,k=tensors(T,n,N,r,goal)
    # The separate maxima of sqrt(v)(1-v)^4 and 4 v^(3/2)(1-v)^3 sum to less than .44.
    # Thus the simultaneous, possibly overlapping displacement has global Lipschitz constant below .8.
    raw=.44*radius*norm.sum()
    taper=min(1.,12.*float(t),12.*(1.-float(t)))
    weight=taper*min(gain,.8/max(raw,1e-30))
    return weight*curv,raw*weight,k
