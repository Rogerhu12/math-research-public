"""Odd homogeneous conormal lift. Row arrays use a world vector in their last coordinate."""
import numpy as np
from itertools import product


def axes():
    raw=[v for v in product((-1,0,1),repeat=3) if v!=(0,0,0) and next(i for i in v if i)>0]
    a=np.asarray(raw,dtype=float)
    return a/np.linalg.norm(a,axis=1)[:,None]


def vector_product(A,p):
    return np.einsum('pij,pj->pi',A,p)


def matrix_rows(A,U):
    return U@A.swapaxes(-1,-2)


def project(n,U):
    return U-np.sum(U*n[:,None,:],axis=-1)[:,:,None]*n[:,None,:]


def coefficients(n,a,lam):
    z=n@a;scale=3*(1+lam)
    q=1+lam*z**4
    g=4*(n+lam*z[:,None]**3*a)
    h=8*n[:,:,None]*n[:,None,:]+4*np.eye(3)[None]+12*lam*z[:,None,None]**2*np.outer(a,a)
    U=g/(4*scale*np.sqrt(q)[:,None])
    K=h/(4*scale*np.sqrt(q)[:,None,None])-g[:,:,None]*g[:,None,:]/(8*scale*q[:,None,None]**1.5)
    return z,q,g,h,U,K


def third(n,a,lam,terms,V,x):
    # Returns D^3 Phi[v,x,·] for each row v; all arguments are evaluated at |n|=1.
    z,q,g,h,_,_=terms
    nx=np.sum(n*x,axis=1);vx=np.einsum('pia,pa->pi',V,x);nv=np.einsum('pia,pa->pi',V,n)
    av=V@a;ax=x@a
    f=8*(V*nx[:,None,None]+x[:,None,:]*nv[:,:,None]+n[:,None,:]*vx[:,:,None])
    f+=24*lam*z[:,None,None]*a*av[:,:,None]*ax[:,None,None]
    gx=np.sum(g*x,axis=1);gv=np.einsum('pia,pa->pi',V,g)
    hx=vector_product(h,x);hv=matrix_rows(h,V);vhx=np.einsum('pia,pa->pi',V,hx)
    mixed=gv[:,:,None]*hx[:,None,:]+gx[:,None,None]*hv+vhx[:,:,None]*g[:,None,:]
    value=f/(4*np.sqrt(q)[:,None,None])-mixed/(8*q[:,None,None]**1.5)
    value+=3*gv[:,:,None]*gx[:,None,None]*g[:,None,:]/(16*q[:,None,None]**2.5)
    return value/(3*(1+lam))


def variations(x,T,n,N,directions,lam=3.):
    dv=[];dt=[];dn=[]
    for a in directions:
        t=coefficients(n,a,lam);U,K=t[-2:]
        dv.append(vector_product(K,x))
        dt.append(matrix_rows(K,T)+third(n,a,lam,t,N,x))
        k=matrix_rows(K,N)
        dn.append(-project(n,k)+N*np.sum(n*U,axis=1)[:,None,None]+n[:,None,:]*np.einsum('pia,pa->pi',N,U)[:,:,None])
    return np.stack(dv,axis=-1),np.stack(dt,axis=-1),np.stack(dn,axis=-1)


def world(x,T,n,N,directions,c,lam=3.):
    if np.min(c)<-1e-14 or np.sum(c)>=.9:raise ValueError('conormal coefficients outside the global diffeomorphism cone')
    J=np.repeat(np.eye(3)[None],len(x),axis=0);H=n.copy()
    use=[]
    for a,co in zip(directions,c):
        if co==0:continue
        t=coefficients(n,a,lam)
        H-=co*t[-2];J-=co*t[-1];use.append((a,co,t))
    I=np.linalg.inv(J);y=vector_product(I,x)
    # Each DU_a is self-adjoint, so J^{-T}=J^{-1}.
    rhs=T.copy()
    for a,co,t in use:rhs+=co*third(n,a,lam,t,N,y)
    dy=matrix_rows(I,rhs)
    length=np.linalg.norm(H,axis=1);m=H/length[:,None]
    dm=project(m,matrix_rows(J,N))/length[:,None,None]
    return y,dy,m,dm


def focal(T,N,dT=None,dN=None,limit=85):
    G=T@T.swapaxes(-1,-2);L=np.linalg.inv(np.linalg.cholesky(G));A=L@N
    k,V=np.linalg.eigh(A@A.swapaxes(-1,-2))
    p=np.argsort(k[:,1])[-limit:];q=V[p,:,1];a=np.einsum('pi,pij->pj',q,L[p])
    if dT is None:return k[p,1],p
    X=np.einsum('pi,pia->pa',a,T[p]);Z=np.einsum('pi,pia->pa',a,N[p])
    rows=2*(np.einsum('pi,piam,pa->pm',a,dN[p],Z)-k[p,1,None]*np.einsum('pi,piam,pa->pm',a,dT[p],X))
    return k[p,1],p,rows


def check(x,T,n,N,directions):
    # Compare the analytic response to a true forward+centered difference from an interior point.
    v=(1.1+np.cos(np.arange(len(directions))*.739))*.017
    _,dT,dN=variations(x,T,n,N,directions)
    h=2**-13
    yp=world(x,T,n,N,directions,2*h*v);ym=world(x,T,n,N,directions,h*v)
    sec=[(-3*u+4*b-a)/(2*h) for u,b,a in zip((T,N),(ym[1],ym[3]),(yp[1],yp[3]))]
    err=max(np.max(abs(sec[0]-dT@v))/(1+np.max(abs(T))),np.max(abs(sec[1]-dN@v))/(1+np.max(abs(N))))
    orth=np.max(abs(np.sum(yp[1]*yp[2][:,None],axis=-1)))
    if err>4e-7 or orth>3e-10:raise ArithmeticError(('world tangent/physical normal derivative',err,orth))
    return [float(err),float(orth)]
