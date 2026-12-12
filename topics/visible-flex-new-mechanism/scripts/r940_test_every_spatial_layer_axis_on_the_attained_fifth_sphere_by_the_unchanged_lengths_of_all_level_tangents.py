"""Find a verifiable three-dimensional separator for every layerwise rigid motion of a fixed terminal world."""
from fractions import Fraction

import numpy as np
import clarabel
from scipy.optimize import linprog
from scipy.sparse import csc_matrix,eye,hstack,vstack


def symvec(a):
    return np.stack([a[...,0,0],np.sqrt(2)*a[...,0,1],a[...,1,1],np.sqrt(2)*a[...,0,2],np.sqrt(2)*a[...,1,2],a[...,2,2]],axis=-1)


def selector(z,ref):
    T=ref[:,1:3];W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));U=W@z[:,1:3]
    G=U@U.swapaxes(1,2);J=np.array([[0.,-1.],[1.,0.]])
    V=J@U;B=V.swapaxes(1,2)@V
    L=V.swapaxes(1,2)@(G-np.eye(2))@V
    tr=np.trace(B,axis1=1,axis2=2)
    return L/tr[:,None,None],B/tr[:,None,None]


def exact_test(A,lam):
    # Exact binary rationals for the reported matrices and weights. The geometric
    # statement on the native surface separately requires a validated jet enclosure.
    toq=Fraction.from_float
    M=[[sum(toq(float(w))*toq(float(x[i,j])) for x,w in zip(A,lam)) for j in range(3)] for i in range(3)]
    norm=np.linalg.eigvalsh(np.asarray(M,dtype=float))[0]
    if norm<=0:return None
    d=Fraction(int(norm*2**32*.75),2**32)
    C=[[M[i][j]-(d if i==j else 0) for j in range(3)] for i in range(3)]
    m0=C[0][0];m1=m0*C[1][1]-C[0][1]**2
    m2=(C[0][0]*(C[1][1]*C[2][2]-C[1][2]**2)-C[0][1]*(C[0][1]*C[2][2]-C[1][2]*C[0][2])+
        C[0][2]*(C[0][1]*C[1][2]-C[1][1]*C[0][2]))
    if d<=0 or min(m0,m1,m2)<=0:return None
    return [d.numerator,d.denominator]


def separate(L,B,q,e,keep):
    p=len(q);sign=np.r_[np.ones(p),-np.ones(p)];A=np.concatenate((L-e*B,-L-e*B))
    A=.5*(A+A.swapaxes(1,2));vec=symvec(A);n=len(A)
    row=csc_matrix(np.r_[np.ones(n),0.][None,:]);neg=hstack((-eye(n),csc_matrix((n,1))))
    con=csc_matrix(np.column_stack((-vec.T,symvec(np.eye(3)))))
    mat=vstack((row,neg,con),format='csc')
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=130
    sol=clarabel.DefaultSolver(csc_matrix((n+1,n+1)),np.r_[np.zeros(n),-1.],mat,
                               np.r_[1.,np.zeros(n+6)],[clarabel.ZeroConeT(1),clarabel.NonnegativeConeT(n),clarabel.PSDTriangleConeT(3)],opts).solve()
    if sol.x is None:return dict(epsilon=e,status=str(sol.status),certified_margin=None)
    lam=np.maximum(0.,np.asarray(sol.x[:-1]));lam/=lam.sum()
    target=lam@vec
    eq=np.vstack((np.ones(n),vec.T))
    lp=linprog(np.zeros(n),A_eq=eq,b_eq=np.r_[1.,target],bounds=(0.,None),method='highs')
    if lp.success:
        v=np.maximum(lp.x,0.);v/=v.sum()
        if np.max(abs(v@vec-target))<1e-7:lam=v
    ids=np.flatnonzero(lam>1e-12);lam=lam[ids];lam/=lam.sum()
    actual=np.einsum('i,ipq->pq',lam,A[ids]);margin=float(np.linalg.eigvalsh(actual)[0])
    d=exact_test(A[ids],lam) if keep and margin>1e-9 else None
    out=dict(epsilon=e,status=str(sol.status),margin=margin,certified_margin=d)
    if keep and d:
        out['witness']=[dict(material=q[i%p].tolist(),sign=int(sign[i]),weight=float(w),matrix=A[i].tolist()) for i,w in zip(ids,lam)]
    return out


def run(z,ref,q):
    L,B=selector(z,ref)
    # A finite set of real material points supplies a necessary test even when
    # different levels may undergo unrelated arbitrary three-dimensional motions.
    scores=np.linalg.norm(L,axis=(1,2))
    ids=np.unique(np.r_[np.argsort(scores)[-96:],np.linspace(0,len(q)-1,min(112,len(q)),dtype=int)])
    L=L[ids];B=B[ids];q=q[ids]
    tested=[];lo=0.;hi=max(.05,float(np.max(abs(np.linalg.eigvalsh(L))))*3)
    first=separate(L,B,q,1.e-6,True);tested.append(first)
    if first.get('certified_margin') is None:return dict(stations=len(ids),thresholds=tested)
    lo=1e-6
    for _ in range(16):
        mid=(hi+lo)/2;v=separate(L,B,q,mid,False)
        if v.get('margin',-1.)>1e-8:lo=mid
        else:hi=mid
    tested.append(separate(L,B,q,lo,True))
    return dict(stations=len(ids),thresholds=tested)
