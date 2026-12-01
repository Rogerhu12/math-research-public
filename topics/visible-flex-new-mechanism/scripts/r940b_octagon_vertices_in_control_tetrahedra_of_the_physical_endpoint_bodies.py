"""Find rationally certified planar disks inside the four actual B1 spatial control hulls."""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import Delaunay,QhullError
from scipy.spatial.transform import Rotation


def fq(v):return Q(float(v))


def sub(a,b):return tuple(x-y for x,y in zip(a,b,strict=True))


def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))


def rotation_rows(q):
    x,y,z,w=map(fq,q);d=x*x+y*y+z*z+w*w
    if not d:raise ValueError('zero physical rotation quaternion')
    # First two COLUMNS of the proper active rotation, stored as vectors.
    return [[1-2*(y*y+z*z)/d,2*(x*y+z*w)/d,2*(x*z-y*w)/d],
            [2*(x*y-z*w)/d,1-2*(x*x+z*z)/d,2*(y*z+x*w)/d]]


OCT=[(a,b) for a in (-1,1) for b in (-Q(1,2),Q(1,2))]
OCT+= [(b,a) for a,b in OCT]


def corners(q):
    u,v=rotation_rows(q)
    return [tuple(a*x+b*y for x,y in zip(u,v,strict=True)) for a,b in OCT]


def four(P,z,ids):
    a,b,c,d=[P[i] for i in ids];ab,ac,ad,x=sub(b,a),sub(c,a),sub(d,a),sub(z,a)
    den=det(ab,ac,ad)
    if not den:return None
    w=[det(x,ac,ad)/den,det(ab,x,ad)/den,det(ab,ac,x)/den]
    w=[1-sum(w),*w]
    if min(w)<0:return None
    return dict(control_indices=list(map(int,ids)),weights=list(map(str,w)))


def proof(P,E,tri,octant):
    A=np.vstack((P.T,np.ones(len(P))));records=[]
    for z in octant:
        p=np.array(z,float);ids=int(tri.find_simplex(p)) if tri is not None else -1
        cert=four(E,z,tri.simplices[ids]) if ids>=0 else None
        if cert is None:
            lp=linprog(np.linspace(0.,1.,len(P)),A_eq=A,b_eq=np.r_[p,1.],bounds=(0.,None),method='highs')
            if lp.success:
                # Numerical weights propose tetrahedra only. Each containment is checked over Q.
                ix=np.argsort(lp.x)[::-1][:min(9,len(P))]
                for c in combinations(ix,4):
                    cert=four(E,z,c)
                    if cert:break
        if cert is None:return None
        records.append(cert)
    return records


def quaternions(P):
    _,_,V=np.linalg.svd(P-P.mean(axis=0),full_matrices=False)
    out=[]
    for basis in (V,np.eye(3)):
        for i,j in ((0,1),(0,2),(1,2)):
            a,b=basis[i],basis[j]
            for angle in (0.,np.pi/8):
                u=np.cos(angle)*a+np.sin(angle)*b;v=-np.sin(angle)*a+np.cos(angle)*b
                R=np.stack((u,v,np.cross(u,v)),axis=1)
                out.append(Rotation.from_matrix(R).as_quat())
    return out


def optimize(P,verts):
    # For eight vertices use eight independent convex combinations with one center and radius.
    n=len(P);L=len(verts);A=np.zeros((4*L,L*n+4));rhs=np.zeros(4*L)
    for i in range(L):
        ix=slice(i*n,(i+1)*n);A[4*i,ix]=1.;rhs[4*i]=1.
        A[4*i+1:4*i+4,ix]=P.T;A[4*i+1:4*i+4,-4:-1]=-np.eye(3)
        A[4*i+1:4*i+4,-1]=-np.asarray(verts[i],float)
    cost=np.zeros(L*n+4);cost[-1]=-1.
    return linprog(cost,A_eq=A,b_eq=rhs,bounds=[(0.,None)]*(L*n)+[(None,None)]*3+[(0.,2.)],method='highs')


def fit(points):
    P=np.asarray(points,float);E=[tuple(map(fq,p)) for p in P];best=Q(0);proof0=None
    try:tri=Delaunay(P)
    except QhullError:tri=None
    for q in quaternions(P):
        v=corners(q);lp=optimize(P,v)
        if not lp.success or lp.x[-1]<=float(best):continue
        # Move a little into the interior for an exact tetrahedral replay.
        ctr=.999*lp.x[-4:-1]+.001*P.mean(axis=0);ce=tuple(map(fq,ctr))
        for f in (.997,.985,.94,.8,.55,.25):
            h=Q(int(np.floor(lp.x[-1]*f*(1<<34))),1<<34)
            if h<=best:break
            vertices=[tuple(a+h*b for a,b in zip(ce,z,strict=True)) for z in v]
            rec=proof(P,E,tri,vertices)
            if rec is not None:
                best=h;proof0=dict(radius=str(h),center=list(map(float,ctr)),quaternion=list(map(float,q)),
                    octagon_vertices=[[str(x) for x in z] for z in vertices],tetrahedra=rec);break
    return proof0


def sqrt_bounds(x,bits=55):
    h=1<<bits;q=isqrt(x.numerator*h*h//x.denominator);lo=Q(q,h)
    return lo,lo if lo*lo==x else Q(q+1,h)
