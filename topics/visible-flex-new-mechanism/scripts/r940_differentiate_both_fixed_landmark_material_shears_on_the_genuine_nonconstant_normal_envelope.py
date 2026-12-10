"""Pull back the true nonconstant-radius surface by the two positively oriented, landmark-anchored material shears."""
import numpy as np
from scipy.sparse import hstack,vstack
from positive_registered_final_world import SIZE,CDEN,FixedMarks,layer,det_margin
from affine_conformal_rows import Basis


def move(q,t,coef,marks):
    z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();U=np.zeros((len(q),2,2,2))
    if np.any(coef):layer(z,J,U,coef.reshape(2,*SIZE).transpose(1,2,0),marks,t)
    return z%1.,J


def rows(A,t,q,H,S=None,active=None):
    if S is None:S=A.frame(t,q)
    T=S.T;G=T@T.swapaxes(-1,-2)
    step=2**-16;der=[]
    for k in range(2):
        b=step*np.eye(2)[k];left=A.frame(t,(q-b)%1).T;right=A.frame(t,(q+b)%1).T
        der.append((right@right.swapaxes(-1,-2)-left@left.swapaxes(-1,-2))/(2*step))
    der=np.stack(der,axis=1);basis=Basis(q,*SIZE,1);eta,grad,_,i=A.marks.mask(q,t)
    anchor=Basis(A.marks.q,*SIZE,0).b[0].tocsr()[i]
    value=(basis.b[0]-anchor.multiply((1-eta)[:,None])).tocsr()
    dv=[(basis.b[k+1]+anchor.multiply(grad[:,k,None])).tocsr() for k in range(2)]
    def action(D,sel):
        u=2*D@G[sel];adv=np.einsum('pij,paij->pa',D,der[sel])
        return hstack([value[sel].multiply(adv[:,k,None])+dv[0][sel].multiply(u[:,0,k,None])+
                       dv[1][sel].multiply(u[:,1,k,None]) for k in range(2)],format='csr')
    L=np.linalg.inv(np.linalg.cholesky(H));a,b=L[:,0],L[:,1];allp=np.arange(len(q))
    ab=a[:,:,None]*b[:,None,:]
    full=vstack([action(a[:,:,None]*a[:,None,:],allp),action((ab+ab.swapaxes(-1,-2))/np.sqrt(2),allp),
                 action(b[:,:,None]*b[:,None,:],allp)],format='csr')
    z=L@G@L.swapaxes(-1,-2)-np.eye(2);ev,V=np.linalg.eigh(z);sign=np.array([-1.,1.]);errs=ev*sign
    i,j=np.unravel_index(np.argsort(errs.ravel())[-200:],errs.shape)
    v=(L.swapaxes(-1,-2)@V)[i,:,j]
    if active is not None:i,j,v=active
    signed=sign[j]*(np.einsum('pi,pij,pj->p',v,G[i],v)-1.)
    return full,action(sign[j,None,None]*v[:,:,None]*v[:,None,:],i),signed
