"""Minimize the anchored-annulus energy over all free vertices and one genuine moving rigid core."""
import math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu


def material_basis(g,world):
    # At a soft upper/lower anchor the three first columns are its signed
    # physical core coordinates and the last is plus/minus one; hard sites
    # occupy the middle three columns. The two rigid variables are common.
    n=len(g['ids']);idx=g['anchor'];hard=g['hard']
    Y=np.r_[world[0,g['ids']],-world[0,g['ids']],hard,-hard]
    B=np.zeros((len(Y),7));soft=idx<2*n
    B[idx[soft],:3]=Y[idx[soft]];B[idx[~soft],3:6]=Y[idx[~soft]]
    B[idx[soft],6]=np.where(idx[soft]<n,1.,-1.)
    return B


def minimize(g,B,c,component=1):
    a,b=g['edges'].T;free=g['free'];known=g['anchor']
    M=coo_matrix((np.r_[c,c,-c,-c],(np.r_[a,b,a,b],np.r_[a,b,b,a])),shape=(len(B),len(B))).tocsc()
    z=B.copy()
    if len(free):z[free]=splu(M[free,:][:,free]).solve(-(M[free,:][:,known]@B[known]))
    dz=z[b]-z[a];E=dz.T@(dz*c[:,None]);beta=E[6,6]
    if beta<=0:raise ArithmeticError('the actual signed core translation was not anchored')
    block=E[:6,:6]-np.outer(E[:6,6],E[6,:6])/beta
    U,_,Vt=np.linalg.svd(block[:3,3:6]);orient=np.sign(np.linalg.det(Vt.T@U.T))
    R=(Vt.T*[-1.,-1.,component*orient])@U.T
    h=-(R@E[:3,6]+E[3:6,6])/beta
    X=z[:,:3]@R.T+z[:,3:6]+z[:,6,None]*h
    energy=float(c@np.sum((X[b]-X[a])**2,axis=1))
    return X,z,R,h,energy


def determinant(A):
    # Integer Bareiss, with a row pivot also for indefinite shift matrices.
    n=len(A);m=[[int(x) for x in row] for row in A];prior=1;sign=1
    for k in range(n-1):
        idx=next((i for i in range(k,n) if m[i][k]),None)
        if idx is None:return 0
        if idx!=k:m[k],m[idx]=m[idx],m[k];sign=-sign
        v=m[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                q=v*m[i][j]-m[i][k]*m[k][j]
                m[i][j]=q//prior
        prior=v
    return sign*m[-1][-1]


def quaternion_minimum(C,component):
    # q=(w,x,y,z), true R(q) from the standard rotation polynomial.
    # tr(R C) traps the entire orientation group of the chosen component.
    if component<0:C=C.copy();C[:,0]*=-1
    tr=int(np.trace(C));sk=np.array([C[1,2]-C[2,1],C[2,0]-C[0,2],C[0,1]-C[1,0]],dtype=object)
    K=np.zeros((4,4),dtype=object);K[0,0]=tr;K[0,1:]=sk;K[1:,0]=sk
    K[1:,1:]=C+C.T-tr*np.eye(3,dtype=object)
    lo=min(int(K[i,i])-sum(abs(int(K[i,j])) for j in range(4) if i!=j) for i in range(4))-1
    hi=min(int(K[i,i]) for i in range(4))+1
    while hi-lo>1:
        mid=(lo+hi)//2;H=K-mid*np.eye(4,dtype=object)
        if all(determinant(H[:k,:k])>0 for k in range(1,5)):lo=mid
        else:hi=mid
    return lo


def integer_bound(g,B,weights,P,J,component=1):
    edges=g['edges'];a,b=edges.T;idx=g['anchor'];L=P*J
    c=np.maximum(1,np.rint(weights/max(weights)*2**19)).astype(np.int64)
    raw=np.rint(B*P).astype(np.int64);X,z,R,h,energy=minimize(g,raw/P,c.astype(float),component)
    flows=np.rint(J*c[:,None]*(z[b]-z[a]))
    if not np.isfinite(flows).all() or max(abs(flows).ravel())>=2**52:raise ArithmeticError('integer flow initialization overflowed')
    F=flows.astype(np.int64).astype(object);div=np.zeros((len(B),7),dtype=object)
    np.add.at(div,a,-F);np.add.at(div,b,F)
    for i in g['order']:
        if i not in g['pred']:continue
        j,k=g['pred'][i];v=div[i].copy()
        F[k]+=v if a[k]==i else -v;div[j]+=v;div[i]=0
    if np.any(div[g['free']]):raise ArithmeticError('a basis flow failed exact equilibrium')
    if np.max(abs(F))>=2**62:raise ArithmeticError('the archived basis flow exceeds its signed integer format')
    A=raw[idx].astype(object).T@div[idx];M=A+A.T
    for v,w in zip(F,c):
        den=int(w)*J
        # Per entry the nearest-integer discrepancy has magnitude <= 1/2.
        # Adding four units to the diagonal dominates the entire 7x7 error.
        M-=(2*P*np.outer(v,v)+den)//(2*den)
    M-=4*len(c)*np.eye(7,dtype=int)
    pivot=int(M[6,6])
    if pivot<=0:raise ArithmeticError('no positive certified signed-translation block')
    H=pivot*M[:6,:6]-np.outer(M[:6,6],M[6,:6])
    low=int(np.trace(H))+2*quaternion_minimum(H[:3,3:6],component)
    budget=sum(int(x)*int(y) for x,y in zip(c,g['cap']))
    # In these variables L cancels between the lower energy and upper budget.
    # Each permitted initial and final edge coordinate box follows the
    # original graph certificate. Only the terminal rounding remains here.
    if low<=0:lower=0
    else:
        scale=10**12;nom=math.isqrt(scale**2*low//(pivot*budget))
        d=scale**2*3*sum(map(int,c))*L;den=P**2*budget
        pad=math.isqrt(d//den)
        if pad*pad*den<d:pad+=1
        lower=max(0,nom-pad)**2
    return dict(lower_numerator=lower,lower_denominator=10**24,integer_matrix=M,
                integer_pivot=pivot,quaternion_energy=low,weighted_budget=budget,
                conductance=c,flows=F.astype(np.int64),anchor_basis=raw[idx],
                rounded_pose=R,rounded_shift=h)


def assess(g,world,P,J,component=1,steps=38):
    B=material_basis(g,world);a,b=g['edges'].T;U=g['cap']/(P*J)
    w=np.ones(len(U))/len(U);record=None;best_upper=np.inf
    for k in range(steps):
        c=w/U;X,z,R,h,E=minimize(g,B,c,component)
        q=np.sum((X[b]-X[a])**2,axis=1)/U
        upper=float(max(q));lower=float(w@q)
        if record is None or lower>record[0]:record=(lower,c.copy())
        if upper<best_upper:best_upper,pose,shift,placed=upper,R.copy(),h.copy(),X.copy()
        grad=np.clip(q/max(1.,lower)-1.,-1.,4.)
        w*=np.exp(min(.75,3./np.sqrt(k+1))*grad);w/=w.sum();w=.9996*w+.0004/len(w)
    cert=integer_bound(g,B,record[1],P,J,component)
    return cert,dict(upper=best_upper,pose=pose,shift=shift,placement=placed)
