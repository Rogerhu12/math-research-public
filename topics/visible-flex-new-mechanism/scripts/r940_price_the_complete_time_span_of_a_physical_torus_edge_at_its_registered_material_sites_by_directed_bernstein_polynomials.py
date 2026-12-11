"""All-time tests at registered material sites of a straight physical section edge.

The input jet arrays are treated as exact binary data. Bounds for the underlying
smooth material chart and a covering of material space are separate requirements.
A negative endpoint bound supplies an actual interpolation parameter witness.
"""
import math
import numpy as np


def down(x):
    return np.nextafter(x,-np.inf)


def up(x):
    return np.nextafter(x,np.inf)


class I:
    def __init__(self,lo,hi=None):
        if isinstance(lo,I):
            if hi is not None:raise ValueError('interval and separate upper endpoint')
            self.lo,self.hi=lo.lo,lo.hi
            return
        self.lo=np.asarray(lo,dtype=float)
        self.hi=self.lo if hi is None else np.asarray(hi,dtype=float)

    def __add__(self,y):
        if not isinstance(y,I):y=I(y)
        return I(down(self.lo+y.lo),up(self.hi+y.hi))

    __radd__=__add__

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __sub__(self,y):
        return self+(-y)

    def __mul__(self,y):
        if not isinstance(y,I):y=I(y)
        a=self.lo*y.lo;b=self.lo*y.hi;c=self.hi*y.lo;d=self.hi*y.hi
        return I(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),
                 up(np.maximum(np.maximum(a,b),np.maximum(c,d))))

    __rmul__=__mul__

    def ratio(self,p,q):
        if not (p>0 and q>0):raise ValueError('positive integer rational multiplier required')
        return I(down(down(self.lo*p)/q),up(up(self.hi*p)/q))

    def __getitem__(self,key):
        return I(self.lo[key],self.hi[key])

    def __len__(self):
        return len(self.lo)

    def col(self,j):
        return I(self.lo[...,j],self.hi[...,j])

    def take(self,rows):
        return I(self.lo[rows],self.hi[rows])


def times(a,b):
    n,m=len(a)-1,len(b)-1
    c=[]
    for k in range(n+m+1):
        parts=[(a[i]*b[k-i]).ratio(math.comb(n,i)*math.comb(m,k-i),math.comb(n+m,k))
               for i in range(max(0,k-m),min(n,k)+1)]
        c.append(sum(parts[1:],parts[0]))
    return c


def add(a,b,sign=1):
    if len(a)<len(b):a=times(a,[I(1.)]*(1+len(b)-len(a)))
    if len(b)<len(a):b=times(b,[I(1.)]*(1+len(a)-len(b)))
    return [x+y if sign==1 else x-y for x,y in zip(a,b)]


def dot(a,b):
    return add(add(times(a[0],b[0]),times(a[1],b[1])),times(a[2],b[2]))


def cross(a,b):
    return [add(times(a[(k+1)%3],b[(k+2)%3]),times(a[(k+2)%3],b[(k+1)%3]),-1)
            for k in range(3)]


def factors(a,b):
    return [[a.col(j),b.col(j)] for j in range(3)]


def norm2(a):
    return dot(a,a)


def factor(a,x):
    return [v*x for v in a]


def signed_interval(p,max_depth=16,strict=False):
    """Count undecided and disproved site rows and give the first true point."""
    n=np.size(p[0].lo)
    bad=set();lost=set();example=None;visits=np.zeros(n,dtype=int)
    if not all(np.all(np.isfinite(x.lo)) and np.all(np.isfinite(x.hi)) for x in p):
        raise ArithmeticError("nonfinite Bernstein data")
    stack=[(p,np.arange(n),0,0)]
    while stack:
        q,rows,k,depth=stack.pop()
        skip=np.array([int(i) in bad or int(i) in lost for i in rows],dtype=bool) if (bad or lost) else np.zeros(len(rows),dtype=bool)
        visits[rows]+=1
        lo=np.stack([x.lo for x in q]);good=np.all(lo>0. if strict else lo>=0.,axis=0)
        left=q[0].hi<0.;right=q[-1].hi<0.
        rejected=left|right
        if np.any(rejected):
            j=int(np.flatnonzero(rejected)[0])
            if example is None:example=(int(rows[j]),int(k+int(right[j] and not left[j])),int(2**depth))
            bad.update(map(int,rows[rejected]))
        newly_limited=(visits[rows]>=128)&~(good|rejected|skip)
        lost.update(map(int,rows[newly_limited]))
        take=np.flatnonzero(~(good|rejected|skip|newly_limited))
        if len(take)==0:continue
        if depth==max_depth:
            lost.update(map(int,rows[take]));continue
        work=[x.take(take) for x in q];L=[work[0]];R=[work[-1]]
        while len(work)>1:
            work=[(x+y).ratio(1,2) for x,y in zip(work[:-1],work[1:])]
            L.append(work[0]);R.append(work[-1])
        addr=rows[take]
        stack.append((R[::-1],addr,2*k+1,depth+1))
        stack.append((L,addr,2*k,depth+1))
    return dict(negative=len(bad),undecided=len(lost-bad),witness=example)


def pose(Rticks):
    t=np.array(Rticks,dtype=np.int64)
    if t.shape!=(4,) or np.max(abs(t))>2**25 or not np.any(t):raise ValueError('quaternion ticks out of range')
    x,y,z,w=t
    den=int(t@t)
    raw=np.array([[den-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
        [2*(x*y+z*w),den-2*(x*x+z*z),2*(y*z-x*w)],
        [2*(x*z-y*w),2*(y*z+x*w),den-2*(x*x+y*y)]],dtype=np.int64)
    if np.max(abs(raw))>=2**53 or den>=2**53:raise ArithmeticError('rotation numerator needs wider arithmetic')
    return [[I(down(float(c)/den),up(float(c)/den)) for c in row] for row in raw]


def rotate(u,R):
    # Geometric rows multiply the rotation on the right.
    parts=[sum((u.col(k)*R[k][j] for k in range(3)),I(0.)) for j in range(3)]
    return I(np.stack([x.lo for x in parts],axis=-1),np.stack([x.hi for x in parts],axis=-1))


def tangent(left,right,R):
    a=factors(I(left[:,0]),rotate(I(right[:,0]),R))
    b=factors(I(left[:,1]),rotate(I(right[:,1]),R))
    return a,b


def scale_polynomial(beta):
    if isinstance(beta,tuple):
        if len(beta)!=2 or min(beta)<=0:raise ValueError('positive endpoint denominators required')
        return [I(a) for a in beta]
    return [I(1.),I(1.)+I(beta).ratio(1,2),I(1.)]


def metric(left,right,R,epsilon,depth=16,beta=0.):
    a,b=tangent(left,right,R)
    N=cross(a,b);D=norm2(N);T=add(norm2(a),norm2(b))
    bounds=[];q=scale_polynomial(beta)
    for side in (-1,1):
        e=I(1.)+side*I(epsilon)
        tr=add(T,factor(q,2*e),-1)
        det=add(add(D,factor(times(T,q),e),-1),factor(times(q,q),e*e))
        if side==-1:
            bounds.extend((signed_interval(tr,depth),signed_interval(det,depth)))
        elif isinstance(beta,tuple) or beta!=0.:
            bounds.extend((signed_interval([-x for x in tr],depth),signed_interval(det,depth)))
        else:
            for k in (0,-1):
                bounds.extend((signed_interval([-tr[k]],0),signed_interval([det[k]],0)))
    return bounds


def focal(left,right,R,r,depth=16,beta=0.):
    a,b=tangent(left[:,1:3],right[:,1:3],R)
    g00=norm2(a);g01=dot(a,b);g11=norm2(b)
    N=cross(a,b);D=norm2(N)
    h=[dot(N,factors(I(left[:,j]),rotate(I(right[:,j]),R))) for j in (3,4,5)]
    det_h=add(times(h[0],h[2]),times(h[1],h[1]),-1)
    r2=I(r)*I(r)
    tr=add(add(times(g11,h[0]),times(g00,h[2])),factor(times(g01,h[1]),2),-1)
    q=scale_polynomial(beta)
    t=add(times(D,D),factor(times(q,det_h),r2))
    # Both traces >=0 and both determinants >=0 for I +/- r S.
    tm=add(factor(times(times(D,D),D),4),factor(times(q,times(tr,tr)),r2),-1)
    dm=add(times(t,t),factor(times(q,times(D,times(tr,tr))),r2),-1)
    return [signed_interval(D,depth,strict=True)]+[signed_interval(z,depth) for z in (tm,t,dm)]


def two_feet(left,right,R,r,base,other,depth=16,beta=0.):
    a,b=tangent(left[base,1:3],right[base,1:3],R)
    N=cross(a,b)
    u=I(left[other,0])-I(left[base,0])
    v=I(right[other,0])-I(right[base,0])
    d=factors(u,rotate(v,R))
    D=norm2(N);l=norm2(d);c=dot(N,d)
    q=scale_polynomial(beta)
    return [signed_interval(l,depth,strict=True),signed_interval(add(times(D,times(l,l)),factor(times(q,times(c,c)),4*I(r)*I(r)),-1),depth)]


def active_pairs(F,G,ticks,fun):
    # Pair selection supplies witnesses. It makes no claim about unselected pairs.
    from scipy.spatial.transform import Rotation
    R=Rotation.from_quat(ticks).as_matrix()
    H=G@R
    pairs=[]
    for v in (0.,.125,.25,.5,.75,.875,1.):
        J=(1-v)*F+v*H
        N=np.cross(J[:,1],J[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
        X=np.ascontiguousarray(J[:,0]);N=np.ascontiguousarray(N)
        idx=np.empty((len(F),2),np.int32);ratio=np.empty((len(F),2))
        fun(len(F),X,N,ratio,idx)
        d=X[idx]-X[:,None]
        metric=np.abs(2*np.einsum('pib,pb->pi',d,N)/np.einsum('pib,pib->pi',d,d))
        for col in (0,1):
            chosen=np.argsort(metric[:,col])[-48:]
            pairs.extend(zip(chosen.tolist(),idx[chosen,col].tolist()))
    return np.unique(np.asarray(pairs,dtype=int),axis=0)


def verify(F,G,white_a,white_b,ticks,r,eps,fun,beta=0.):
    if beta<=-4.:raise ValueError("nonpositive interior scale denominator")
    R=pose(ticks)
    m=metric(white_a,white_b,R,eps,beta=beta)
    k=focal(F,G,R,r,beta=beta)
    pairs=active_pairs(F,G,ticks,fun)
    p=two_feet(F,G,R,r,pairs[:,0],pairs[:,1],beta=beta)
    for row in p:
        if row['witness'] is not None:
            i,a,b=row['witness'];row['pair']=pairs[i].tolist()
    return dict(metric=m,focal=k,pair=p,ordered_pairs=len(pairs))

def rotate_jet(whole,R):
    x=I(whole)
    return rotate(x,R)


def verify_spatial_piece(F,G,ticks,r,base,other,node,mesh,denominators,depth=15):
    """Cover the whole mesh piece and supplied full endpoint material boxes.

    Each entry of F,G encloses the value, both tangent vectors and three
    spatial Hessian vectors throughout its entire material rectangle.
    """
    if mesh<1 or mesh&(mesh-1) or not 0<=node<mesh:
        raise ValueError('exact dyadic restriction required')
    R=pose(ticks);F=I(F);G=rotate_jet(G,R)
    v=I(node/mesh);w=I((node+1)/mesh)
    left=(I(1.)-v)*F+v*G;right=(I(1.)-w)*F+w*G
    ident=[[I(float(i==j)) for j in range(3)] for i in range(3)]
    return dict(focal=focal(left,right,ident,r,depth,beta=denominators),
                ordered=two_feet(left,right,ident,r,base,other,depth,beta=denominators))
