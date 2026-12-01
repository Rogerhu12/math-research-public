"""The order-m Cayley rotation from one physical spatial Taylor jet on an immersed sphere."""
from math import comb
import numpy as np


def frame_coefficients(tangents):
    """Inputs are ordinary power coefficients of two physical coordinate tangents, n x 2 x 3 each."""
    m=len(tangents)-1
    X=tangents[0]
    l1=np.sqrt(np.sum(X[:,0]*X[:,0],axis=1))
    e1=X[:,0]/l1[:,None]
    h21=np.sum(X[:,1]*e1,axis=1)
    rem=X[:,1]-h21[:,None]*e1
    l2=np.sqrt(np.sum(rem*rem,axis=1))
    e2=rem/l2[:,None]
    E=np.stack((e1,e2),axis=1)
    n0=np.cross(e1,e2)
    D=[E]
    for T in tangents[1:]:
        d1=T[:,0]/l1[:,None]
        d2=(T[:,1]-h21[:,None]*d1)/l2[:,None]
        D.append(np.stack((d1,d2),axis=1))
    # H(t)=D(t)D(t)^T-I mod t^(m+1). H(0)=0 exactly for the analytic frame.
    H=[np.zeros((len(X),2,2),dtype=X.dtype)]
    H.extend(sum(D[i]@D[n-i].swapaxes(1,2) for i in range(n+1)) for n in range(1,m+1))
    unit=np.tile(np.eye(2,dtype=X.dtype),(len(X),1,1))
    inv=[unit]+[unit*0 for j in range(m)]
    power=[unit]+[unit*0 for j in range(m)]
    c=1.
    for j in range(1,m+1):
        power=[unit*0]+[sum(power[i]@H[k-i] for i in range(k)) for k in range(1,m+1)]
        c*=(-.5-j+1)/j
        for k in range(j,m+1):inv[k]+=c*power[k]
    ortho=[sum(inv[i]@D[k-i] for i in range(k+1)) for k in range(m+1)]
    zero=np.zeros_like(e1)
    u=[zero];tr=[np.full(len(X),4,dtype=X.dtype)]
    for j in range(1,m+1):
        n=sum(np.cross(ortho[i][:,0],ortho[j-i][:,1]) for i in range(j+1))
        R=ortho[j].swapaxes(1,2)@E+n[:,:,None]*n0[:,None,:]
        axial=np.stack((R[:,2,1]-R[:,1,2],R[:,0,2]-R[:,2,0],R[:,1,0]-R[:,0,1]),axis=1)
        tr.append(np.trace(R,axis1=1,axis2=2))
        u.append((axial-sum(tr[i][:,None]*u[j-i] for i in range(1,j)))/4)
    return np.stack(u)


def material_rotation(six):
    """No material third derivatives are required for the two spatial derivatives of the target coframe."""
    u=frame_coefficients([s[:,1:3] for s in six])
    eps=1.e-22;du=[]
    for ids in ((3,4),(4,5)):
        tangent=[s[:,1:3].astype(complex)+1j*eps*s[:,ids,:] for s in six]
        du.append(frame_coefficients(tangent).imag/eps)
    return u,np.stack(du,axis=2)


def polynomial_value(co,t):
    y=co[-1].copy()
    for v in co[-2::-1]:y=t*y+v
    return y


def cayley(q,T):
    mu=np.sum(q*q,axis=1)
    v=np.cross(q[:,None,:],T)
    return T+2*(v+np.cross(q[:,None,:],v))/(1+mu)[:,None,None]


def evaluate(co,dc,t,Y):
    u=polynomial_value(co,t);d=polynomial_value(dc,t);T=Y[:,1:3]
    c=2*(d-np.cross(u[:,None,:],d))
    raw=np.cross(c[:,0],T[:,1])-np.cross(c[:,1],T[:,0])
    curl=cayley(u,raw[:,None,:])[:,0]/(1+np.sum(u*u,axis=1))[:,None]
    return cayley(u,T),curl


def coframe_numerator(co,T,jets):
    """Power coefficients for (1+|u|²)(dY−R(u)dX), with true material covectors supplied by the caller."""
    m=len(co)-1;grade=max(2*m+len(jets)-1,2*m)
    z=np.zeros_like(T)
    den=[np.ones(len(T))]+[sum(np.sum(co[i]*co[n-i],axis=1) for i in range(max(0,n-m),min(n,m)+1))
                                 for n in range(1,2*m+1)]
    B=[np.cross(q[:,None,:],T) for q in co]
    Q=[T*0 for _ in range(grade+1)]
    for k in range(grade+1):
        actual=sum((den[k-i][:,None,None]*(jets[i]-T if i==0 else jets[i])
                    for i in range(max(0,k-2*m),min(k,len(jets)-1)+1)),start=z)
        first=B[k] if k<=m else z
        second=sum((np.cross(co[i][:,None,:],B[k-i]) for i in range(max(0,k-m),min(k,m)+1)),start=z)
        Q[k]=actual-2*(first+second)
    return np.asarray(Q),np.asarray(den)


def bernstein(co,cell):
    """Convert a batched power series directly on a finite time subinterval."""
    lo,hi=cell;n=len(co)-1
    a=[(hi-lo)**i*sum(comb(j,i)*lo**(j-i)*co[j] for j in range(i,n+1)) for i in range(n+1)]
    return np.stack([sum((comb(i,j)/comb(n,j))*a[j] for j in range(i+1)) for i in range(n+1)])


def read_all_times(co,source,actual,grid,cuts):
    T=grid.L@source[:,1:3];J=[grid.L@v[:,1:3] for v in actual]
    N,D=coframe_numerator(co,T,J)
    # Elevate the positive denominator to the common numerator degree.
    den=np.pad(D,((0,len(N)-len(D)),(0,0)))
    rows=[]
    for a,b in zip(cuts[:-1],cuts[1:]):
        bn=bernstein(N,(a,b));bd=bernstein(den,(a,b))
        floor=float(np.min(bd))
        if floor>0:
            r=np.linalg.norm(bn,axis=(-1,-2))/bd
        else:
            # D(t)=1+|u|²>=1 even when an individual Bernstein controls is nonpositive.
            r=np.linalg.norm(bn,axis=(-1,-2))
        k,i=np.unravel_index(np.argmax(r),r.shape);v=float(r[k,i])
        rows.append(dict(cell=[a,b],coframe_upper=v,Gram_sufficient_upper=2*v+v*v,
                         material=grid.labels[i].tolist(),control=int(k),denominator_control_min=floor))
    return rows
