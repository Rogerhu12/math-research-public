"""Finite bending and opposed-ball tests for a true ambient displacement X -> X+e f(X)."""
import numpy as np


def field(X,T,N,II,e,f,df,H,acc=None):
    """Use unit parent normal N and the convention II=-N dot X_ij."""
    e=np.asarray(e)
    if e.shape!=(3,) or abs(e@e-1)>4e-13:raise ValueError('Choose a single unit spatial direction')
    rate=1+df@e
    ne=N@e
    n=rate[:,None]*N-ne[:,None]*df
    den=np.linalg.norm(n,axis=1)
    if np.any(den<=0):raise ValueError('The candidate has a singular first form')
    PX=np.einsum('nij,nj->ni',T,df)
    Y=X+f[:,None]*e
    W=T+PX[:,:,None]*e
    h=np.einsum('nim,nmk,njk->nij',T,H,T)
    D=rate[:,None,None]*II-ne[:,None,None]*h
    b=D/den[:,None,None]
    G=W@W.transpose(0,2,1)
    invL=np.linalg.inv(np.linalg.cholesky(G))
    K,v=np.linalg.eigh(invL@b@invL.transpose(0,2,1))
    out=dict(X=Y,T=W,frame=W,N=n/den[:,None],n=n,area_factor=den,
             II=b,D=D,G=G,I=G,K=K,V=invL.transpose(0,2,1)@v,rate=rate)
    if acc is not None:
        out['acc']=acc+(h+np.einsum('nijk,nk->nij',acc,df))[:,:,:,None]*e
    return out


def origin(X,T,N,II):
    G=T@T.transpose(0,2,1)
    return dict(X=X,T=T,N=N,n=N,area_factor=np.ones(len(X)),II=II,D=II,G=G,I=G)


def bend_margins(parent,Y,B,with_ray=False):
    """Return the two minimum eigenvalues in the parent's intrinsic unit frame.

    The returned signed ordinate is a curvature margin at the zero step. A negative
    margin away from zero means that this finite sufficient test did not certify it.
    Both dictionaries must be in the same original area normalization.
    """
    P=parent['T'];a=parent['area_factor'];C=a[:,None,None]*P
    lo=np.einsum('ni,ni->n',parent['N'],Y['n'])
    # Failed orientations are reported separately; using 1 here avoids invalid divisions.
    safe=np.where(lo>0,lo,1.)
    cross=C@Y['T'].transpose(0,2,1)
    gram=cross+cross.transpose(0,2,1)-(C@C.transpose(0,2,1))/safe[:,None,None]
    G=parent['G'];white=np.linalg.inv(np.linalg.cholesky(G))
    out=[];rays=[]
    for sign in (-1.,1.):
        M=B*gram+sign*Y['D']
        K,V=np.linalg.eigh(white@M@white.transpose(0,2,1))
        out.append(np.where(lo>0,K[:,0]/a,-np.inf))
        if with_ray:rays.append((white.transpose(0,2,1)@V)[:,:,0])
    ans=np.stack(out,axis=1)
    return (ans,lo,np.stack(rays,axis=1)) if with_ray else (ans,lo)


def ordered_margins(parent,Y,src,dst,r):
    """Two finite sufficient chord margins and two actual ball margins."""
    src,dst=np.asarray(src),np.asarray(dst)
    dp=parent['X'][dst]-parent['X'][src]
    d=Y['X'][dst]-Y['X'][src]
    c=parent['area_factor'][src,None]*dp
    lo=np.einsum('ij,ij->i',parent['N'][src],Y['n'][src])
    ell=np.where(lo>0,lo,1.)
    chord=2*np.einsum('ij,ij->i',c,d)-np.einsum('ij,ij->i',c,c)/ell
    normal=2*r*np.einsum('ij,ij->i',Y['n'][src],d)
    outer=np.stack((chord-normal,chord+normal),axis=1)
    outer[lo<=0]=-np.inf
    actual=np.einsum('ij,ij->i',d,d)[:,None]+np.column_stack((-normal,normal))/Y['area_factor'][src,None]
    return outer/parent['area_factor'][src,None],actual


def bend_cut(parent,Y,j,s,v,e,B,fgrad,fhess,T_original,N_original,II_original):
    """At a fixed material ray return the gradient of its sufficient Schur margin.

    fgrad[m,c] and fhess[m,c,c] are the physical gradients/Hessians for one site
    and all coefficients. s=-1 or +1 chooses B*Gram + s*D. All arrays describing
    the original base refer to the same fixed underlying original X.
    """
    oldP=parent['T'][j];a=parent['area_factor'][j]
    W=v@T_original
    c=a*(v@oldP)
    dP=(fgrad@W)[:,None]*e
    gradn=(fgrad@e)[:,None]*N_original-(N_original@e)*fgrad
    lo=parent['N'][j]@Y['n'][j]
    if lo<=0:raise ValueError('An orientation cut is needed first')
    dD=(v@II_original@v)*(fgrad@e)-(N_original@e)*np.einsum('i,mij,j->m',W,fhess,W)
    return (B*(2*(dP@c)+(c@c)/lo**2*(gradn@parent['N'][j]))+s*dD)/a
