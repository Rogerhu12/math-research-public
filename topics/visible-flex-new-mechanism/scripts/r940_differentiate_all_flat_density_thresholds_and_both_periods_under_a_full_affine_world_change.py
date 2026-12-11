"""Finite full-affine world variation of metric eigenvalues, two periods and every flat-density threshold."""
import numpy as np
from exact_periods import Periods
from complete_unmarked_flat_density_thresholds import Distribution,loads,peak
from balanced_area_transport_on_the_torus import Transport

E=np.zeros((6,3,3))
for k,(i,j) in enumerate(((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))):
    E[k,i,j]=E[k,j,i]=1


def matrix(c):
    return np.eye(3)+np.einsum('i,ijk->jk',c,E)


def coords(H):
    z=np.linalg.det(H)**.5
    return np.array([np.log(H[0,0]/z),H[0,1]/z])


def tensor_rows(T,A):
    U=T@A.T;v,q=np.linalg.eigh(U@U.swapaxes(1,2));out=[]
    for j,sg in enumerate((-1.,1.)):
        val=sg*(v[:,j]-1);ix=np.argsort(val)[-24:]
        root=np.einsum('ni,nij->nj',q[ix,:,j],T[ix]);end=root@A.T
        rows=2*sg*np.einsum('nd,ide,ne->ni',end,E,root)
        out.append((rows,val[ix],0))
    return out


def harmonic_rows(T,A,target,other,method):
    V=T@A.T;p=Periods(V);d=Distribution(V,p)
    if method=='transport':
        t=Transport(d,other);val=t.dual;sg=1.;gradient=t.gradient(d)
    else:
        val,t,sg=peak(d,other);gradient=loads(d,t,sg)
    dV=np.einsum('...ab,kcb->k...ac',T,E)
    a=np.einsum('nmij,knmij->k',gradient,dV)/np.prod(T.shape[:2])
    dG=dV@V.swapaxes(-1,-2)+V@dV.swapaxes(-1,-2)
    tr=np.einsum('nmij,knmij->knm',p.inverse,dG)
    dC=.5*tr[...,None,None]*p.C[None]-p.density[...,None,None]*(p.inverse@dG@p.inverse)
    H=p.H;dh=(p.D.swapaxes(-1,-2)@dC@p.D).mean((1,2))
    ratio=coords(H);dt=.5*np.einsum('ij,dij->d',np.linalg.inv(H),dh)
    grad=np.vstack((dh[:,0,0]/H[0,0]-dt,dh[:,0,1]/np.sqrt(np.linalg.det(H))-ratio[1]*dt))
    return (a[None],np.array([val]),2),[(s*grad,s*(ratio-target),1) for s in (-1,1)],d,t,sg


def contact_rows(F,A,r,fun):
    X=F[:,0]@A.T;T=F[:,1:3]@A.T;H=F[:,[3,4,4,5]]@A.T
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1,keepdims=True)
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    II=np.einsum('nij,nj->ni',H,n).reshape(-1,2,2)
    k,V=np.linalg.eigh(L@II@L.swapaxes(1,2))
    ev=V.swapaxes(1,2)@(L@T)
    hits=np.empty((len(X),2));ix=np.empty((len(X),2),np.int32)
    fun(len(X),np.ascontiguousarray(X),np.ascontiguousarray(n),hits,ix)
    D=X[ix]-X[:,None];s=(D*D).sum(-1)
    if s.min()<=0:raise ArithmeticError('new coincident actual feet')
    v=np.concatenate((ev,D/np.sqrt(s)[...,None]),axis=1)
    kk=r*np.c_[k,2*np.einsum('nic,nc->ni',D,n)/s]
    cuts=[];K=E@np.linalg.inv(A)
    for sg in (-1,1):
        p,j=np.unravel_index(np.argsort((sg*kk).ravel())[-20:],kk.shape)
        normal=np.einsum('nd,kde,ne->nk',n[p],K,n[p])
        direction=np.einsum('nd,kde,ne->nk',v[p,j],K,v[p,j])
        cuts.append((sg*kk[p,j,None]*(normal-2*direction),sg*kk[p,j]-.99997,None))
    return cuts,np.array([abs(kk[:,:2]).max(),-kk[:,2:].min(),kk[:,2:].max()])


def price(T,Th,F,A,r,fun,other,target,method):
    U=T@A.T;v=np.linalg.eigvalsh(U@U.swapaxes(1,2))
    d=Distribution(Th@A.T)
    if method=='transport':val=Transport(d,other).value;t=None
    else:val,t,_=peak(d,other)
    return np.r_[1-v[:,0].min(),v[:,1].max()-1,max(abs(coords(d.p.H)-target)),val,d.affinity],t
