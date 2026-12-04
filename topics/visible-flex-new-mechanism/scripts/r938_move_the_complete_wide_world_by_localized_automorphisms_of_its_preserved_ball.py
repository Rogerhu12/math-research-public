"""Move a single physical world by a certified diffeomorphism of its original enclosing ball."""
from fractions import Fraction as F
from itertools import product
import numpy as np

flips=np.array(list(product((1.,-1.),repeat=3)))
ij=((1,1),(1,2),(2,2))


def scalar_product(a,b):
    c=np.empty_like(a*b)
    c[0]=a[0]*b[0]
    for i in (1,2):c[i]=a[0]*b[i]+a[i]*b[0]
    for l,(i,j) in enumerate(ij,3):
        c[l]=a[0]*b[l]+a[l]*b[0]+a[i]*b[j]+a[j]*b[i]
    return c


def dot(a,b):return scalar_product(a,b).sum(axis=-1,keepdims=True)


def constant(z):
    q=np.zeros_like(z);q[0]=1;return q


def positive_reciprocal(q):
    u=np.empty_like(q);u[0]=1/q[0]
    for i in (1,2):u[i]=-q[i]*u[0]**2
    for k,(i,j) in enumerate(ij,3):u[k]=2*q[i]*q[j]*u[0]**3-q[k]*u[0]**2
    return u


def maps(X,A):
    t=dot(X,X);p=dot(A,X);v=dot(A,A);one=constant(t)
    d=one+2*p+scalar_product(t,v)
    if np.min(d[0])<=0:raise ArithmeticError('Nonpositive Mobius denominator')
    return A+scalar_product(scalar_product(one-v,positive_reciprocal(d)),X+scalar_product(t,A))


def zero_change(X,A):
    one=constant(dot(X,X))
    return scalar_product(one+dot(X,X),A)-2*scalar_product(X,dot(X,A))


def term(X,item):
    center,h,axis,out,n=item
    P=np.zeros_like(X);center=np.asarray(center);axis=np.asarray(axis);out=np.asarray(out)
    for f in flips:
        y=X[0]-center*f
        take=np.einsum('ij,ij->i',y,y)<h*h
        if not np.any(take):continue
        q=X[:,take,:].copy();q[0]=y[take]/h;q[1:]/=h
        z=dot(q,q);w=constant(z)-z;S=scalar_product(w,scalar_product(w,w))
        if n:
            b=np.einsum('j,ikj->ik',axis*f,q)[...,None]
            S=scalar_product(S,b if n==1 else scalar_product(b,b))
        P[:,take,:]+=h*S*(out*f)
    return P


def deform(X,controls,c,R):
    X0=X/R;a=np.zeros_like(X0)
    for item,v in zip(controls,c,strict=True):
        if v:a+=v*term(X0,item)
    return R*maps(X0,a)


def derivative(X,control,R):
    x=X/R
    return R*zero_change(x,term(x,control))


def norm(v,axis=-1):return np.linalg.norm(v,axis=axis)


def normalized(v):
    d=norm(v)
    if not d>1e-13:raise ValueError('A local frame is singular')
    return v/d


def candidates(geometries,op,R,H,guards):
    # All sites occur on the current real sphere. Pick locations for curvature,
    # tangential strain, and the two ends of each worst oriented ball contact.
    cloud=[]
    for g in geometries:
        for key in (('curvature','metric','gauss_normalized') if g['material'] else ('curvature',)):
            order=np.argsort(g[key])[::-1]
            for j in order[:op['site_pool']]:cloud.append((float(g[key][j]/max(1e-12,g[key][order[0]])),g,int(j),key))
        for row in g['balls']:
            for j in row['base_indices']:
                if j>=0:cloud.append((2.0,g,int(j),'contact'))
    out=[];centers=[]
    for score,g,j,key in sorted(cloud,key=lambda x:-x[0]):
        X=g['X'];C=X[0,j]/R;f=np.where(C<0,-1.,1.);C=np.round(abs(C)*16384)/16384
        h=min(op['radius'],.94*(C[2]-guards[0]/R),.94*(norm(C-[0,0,H/R])-guards[1]/R))
        h=np.floor(h*16384)/16384
        if h<op['smallest_radius']:continue
        if any(norm(C-v)<op['separation']*min(h,k) for v,k in centers):continue
        v=g['principal_direction'][j]
        t=normalized((v[0]*X[1,j]+v[1]*X[2,j])*f);N=normalized(g['N'][j]*f)
        e=normalized(np.cross(t,N));centers.append((C,h))
        # Under reflection the complete polynomial scalar and output vector are
        # transported together. Linear tangent modes change strain at the center.
        terms=[(t,N,0),(t,N,2),(e,N,2),(t,t,1),(e,e,1),(t,e,1),(e,t,1)]
        for axis,d,n in terms:out.append([C.tolist(),h,axis.tolist(),d.tolist(),n])
        if len(centers)>=op['max_sites']:break
    if not centers:raise ValueError('No movable physical patch outside the two donor sets')
    return out


def certificate(controls,c,R,H,guards):
    # Inputs to this proof are all dyadic except R, which is its original exact
    # rational. Center the right guard on precisely the stored pole height.
    rf=F(R);hp=F(float(H))/rf;zl=F(guards[0])/rf;rd=F(guards[1])/rf
    support={}
    for (center,h,t,d,n),v in zip(controls,c,strict=True):
        C=tuple(F(float(w)) for w in center);h=F(float(h));amp=abs(F(float(v)))
        if len(C)!=3 or min(C)<0 or h<=0:raise ValueError('Bad compact support')
        if C[2]-h<=zl or sum((C[k]-(hp if k==2 else 0))**2 for k in range(3))<=(rd+h)**2:
            raise ArithmeticError('A closed support reaches a protected donor')
        U=F(1001,1000)
        if sum(F(float(q))**2 for q in d)>U**2 or sum(F(float(q))**2 for q in t)>U**2:
            raise ValueError('Unnormalized frozen direction')
        # |grad (1-|y|^2)^3|<2 for |y|<1. All vector coefficients use the
        # Euclidean norm. Include every reflected support, also on either mirror.
        for f in product((1,-1),repeat=3):
            vC=tuple(f[k]*C[k] for k in range(3));key=(vC,h)
            a,da=support.get(key,(0,0));amp0=amp*U**(n+1)
            support[key]=a+h*amp0,da+(2+n)*amp0
    maxima=[F(0),F(0)]
    for (C,h) in support:
        a=F(0);da=F(0)
        for (D,k),pair in support.items():
            if all(abs(x-y)<=h+k for x,y in zip(C,D,strict=True)) and sum((x-y)**2 for x,y in zip(C,D,strict=True))<=(h+k)**2:
                a+=pair[0];da+=pair[1]
        maxima[0]=max(a,maxima[0]);maxima[1]=max(da,maxima[1])
    a,da=maxima
    valid=a<1 and 2*da*(1+a)**2<(1-a)**2
    return dict(passed=bool(valid),parameter_norm_upper=str(a),parameter_derivative_upper=str(da),
        derivative_threshold=str((1-a)**2/(2*(1+a)**2)),symmetric_supports=len(support))


def cap_size(controls,c,R,H,guards):
    # The two exact sup bounds are homogeneous in c. A dyadic shrink using
    # those same two rational bounds needs no new pairwise support search.
    doc=certificate(controls,c,R,H,guards)
    if doc['passed']:return 1.,doc
    a=F(doc['parameter_norm_upper']);d=F(doc['parameter_derivative_upper']);lo=F(0);hi=F(1)
    for _ in range(32):
        m=(lo+hi)/2
        if m*a<1 and 2*m*d*(1+m*a)**2<(1-m*a)**2:lo=m
        else:hi=m
    return float(F(15,16)*lo),doc
