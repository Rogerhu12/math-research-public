"""Actual two-component transverse spatial shear, with both focal and chord signs in a finite inner cone."""
import numpy as np
from flint import arb

N=21
WIDTH=1/6
CENTERS=np.arange(-(N//2),N//2+1)
# One orthogonal rational frame used at a time. Every update has ambient determinant one.
FRAMES=[(np.array([[1,0,0],[0,1,0],[0,0,1]]),1),
        (np.array([[0,1,0],[0,0,1],[1,0,0]]),1),
        (np.array([[0,0,1],[1,0,0],[0,1,0]]),1),
        (np.array([[3,4,0],[-4,3,0],[0,0,5]]),5),
        (np.array([[0,3,4],[0,-4,3],[5,0,0]]),5),
        (np.array([[4,0,3],[-3,0,4],[0,-5,0]]),5)]
# Pythagorean attitude matrices extend the initial coordinate frames while leaving
# every endpoint evaluation rational. Opposite input axes generate the same class.
def axis_key(v,d):
    import math
    j=next(k for k in v if k)
    g=math.gcd(int(d),math.gcd(*(int(abs(k)) for k in v)))
    return tuple((1 if j>0 else -1)*int(k)//g for k in v)+(int(d)//g,)

seen={axis_key(m[0],d) for m,d in FRAMES}
for w in (1,2):
    for x in range(3):
        for y in range(-2,3):
            for z in range(-2,3):
                den=w*w+x*x+y*y+z*z
                if den>10:continue
                R=np.array([[w*w+x*x-y*y-z*z,2*(x*y-z*w),2*(x*z+y*w)],
                            [2*(x*y+z*w),w*w-x*x+y*y-z*z,2*(y*z-x*w)],
                            [2*(x*z-y*w),2*(y*z+x*w),w*w-x*x-y*y+z*z]])
                key=axis_key(R[0],den)
                if key not in seen:FRAMES.append((R,den));seen.add(key)

for numer,den in FRAMES:
    if not np.array_equal(numer@numer.T,den**2*np.eye(3,dtype=int)):raise ArithmeticError('nonorthogonal axis frame')


def basis(s,order):
    """The derivative profile is a cubic. Its primitive is fixed to zero at minus infinity."""
    d=np.asarray(s)[...,None]/WIDTH-CENTERS
    if order==0:
        out=np.zeros_like(d)
        # Restrict the cancellation formula to the nonconstant compact transition.
        mid=(d>-2)&(d<2);z=d[mid]
        out[mid]=WIDTH*sum(k*np.maximum(0,z+j)**4 for j,k in zip((2,1,0,-1,-2),(1,-4,6,-4,1)))/24
        out[d>=2]=WIDTH
        return out
    a=abs(d);sg=np.sign(d)
    if order==1:
        return np.where(a<1,(4-6*a*a+3*a**3)/6,np.maximum(0,2-a)**3/6)
    if order==2:
        return np.where(a<1,sg*(-12*a+9*a*a)/6,-sg*np.maximum(0,2-a)**2/2)/WIDTH
    raise ValueError('shear jet order')


def directed_xyz(x,ticks,denom,frame):
    names,dd=FRAMES[frame]
    a,b,c=[[arb(int(k))/dd for k in row] for row in names]
    s=sum((u*v for u,v in zip(a,x)),arb(0))
    ar=[]
    for j in CENTERS:
        z=6*s-int(j)
        if z>=2:v=arb(1)/6
        elif z<=-2:v=arb(0)
        else:v=sum((k*((z+h+abs(z+h))/2)**4 for h,k in zip((2,1,0,-1,-2),(1,-4,6,-4,1))),arb(0))/144
        ar.append(v)
    B=[sum((arb(int(v))*u for v,u in zip(row,ar)),arb(0))/denom for row in ticks]
    return np.array([x[j]+B[0]*b[j]+B[1]*c[j] for j in range(3)],object)


def values(frame,X,C,order):
    names,d=FRAMES[frame];dirs=names/d
    return (basis(np.asarray(X)@dirs[0],order)@C.T)@dirs[1:]


def jets(frame,F,C):
    a=FRAMES[frame][0][0]/FRAMES[frame][1];X=F[:,0];U=F[:,1:3];v=U@a
    d0=values(frame,X,C,0);d1=values(frame,X,C,1);d2=values(frame,X,C,2)
    out=F.copy();out[:,0]+=d0;out[:,1:3]+=v[:,:,None]*d1[:,None,:]
    fac=np.stack((v[:,0]**2,v[:,0]*v[:,1],v[:,1]**2),axis=1)
    out[:,3:6]+=(F[:,3:6]@a)[:,:,None]*d1[:,None,:]+fac[:,:,None]*d2[:,None,:]
    return out


def root_lines():
    grid=[0,.5,.75,1,4/3,2]
    for a,b in zip(grid,grid[1:]):yield 2*a*b/(a+b),2/(a+b)
    yield 2*grid[-1],0.


def windows(frame,p,n,e,scalar,r,other=None):
    """Return coeff[2,N] @ c <= rhs. For a chord use e=d/sqrt(D); scalar includes its sign."""
    names,dd=FRAMES[frame];a,b,c=names/dd;trans=np.array((b,c))
    bn=trans@n;be=trans@e;na=n@a;s=a@p;v=e@a
    Bp=basis(s,1);U=-(na*bn[:,None])*Bp
    if other is None:
        V=(2*v*be[:,None])*Bp
        w=r*v*v*bn[:,None]*basis(s,2)
    else:
        d=other-p;length=np.linalg.norm(d);span=a@d
        delta=basis(s+span,0)-basis(s,0)
        V=2*be[:,None]*delta/length
        w=(2*r/length**2)*bn[:,None]*(delta-span*Bp)
    # U and V are the variable portions of the positive support lengths 1+U,1+V.
    for u,z in root_lines():
        for sign in (-1,1):
            yield sign*w-u*U-z*V, u+z-1-sign*scalar


def geometry(frame,F,r,per=6):
    from scipy.spatial import cKDTree
    X=F[:,0];T=F[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    II=np.einsum('nac,nc->na',F[:,[3,4,4,5]],n).reshape(-1,2,2)
    vals,vec=np.linalg.eigh(W@II@W.swapaxes(-1,-2))
    for k in (0,1):
        for p in np.argsort(abs(vals[:,k]))[-per:]:
            e=vec[p,:,k]@W[p]@T[p];e/=np.linalg.norm(e)
            yield from windows(frame,X[p],n[p],e,r*vals[p,k],r)
    tree=cKDTree(X)
    for sign in (-1,1):
        _,ix=tree.query(X+sign*r*n,k=3)
        qi=np.broadcast_to(np.arange(len(X))[:,None],ix.shape);keep=qi!=ix
        q,p=qi[keep],ix[keep];d=X[p]-X[q];dd=np.einsum('ni,ni->n',d,d)
        if min(dd)<=0:raise ArithmeticError('duplicate physical foot')
        z=2*r*np.einsum('ni,ni->n',n[q],d)/dd
        for i in np.argsort(sign*z)[-per:]:
            yield from windows(frame,X[q[i]],n[q[i]],d[i]/np.sqrt(dd[i]),z[i],r,X[p[i]])
