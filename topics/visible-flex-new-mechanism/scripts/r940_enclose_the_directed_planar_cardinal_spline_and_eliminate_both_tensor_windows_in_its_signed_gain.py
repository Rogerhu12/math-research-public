"""Fast contraction and directed endpoint bounds for a cubic planar ambient shear."""
from fractions import Fraction
import math
import numpy as np
from flint import arb
from planar_shear_full_gram import N, STEP, DIM


def endpoint_basis(t):
    def value(u):
        if u >= 2:
            return Fraction(0)
        if u >= 1:
            return (2-u)**3/6
        return (4-6*u*u+3*u**3)/6
    u=abs(t)
    lo=max(0.,math.nextafter(float(u.lower()),-math.inf))
    hi=math.nextafter(float(u.upper()),math.inf)
    if not (math.isfinite(lo) and math.isfinite(hi) and (lo==0 or arb(lo)<=u) and arb(hi)>=u):
        raise ArithmeticError(('directed planar input',str(t),lo,hi))
    a,b=value(Fraction(hi)),value(Fraction(lo))
    if not 0<=a<=b<=Fraction(2,3):
        raise ArithmeticError('invalid cardinal range')
    center,rad=(a+b)/2,(b-a)/2
    return arb(center.numerator)/center.denominator+arb(0,(arb(rad.numerator)/rad.denominator).upper())


def directed_point(x,C,den,frame):
    nums,k=frame
    E=np.array([[arb(int(j))/int(k) for j in v] for v in nums],object)
    z=E[1:]@np.asarray(x,object)
    w=[[endpoint_basis(s*8/3-i) for i in range(-N//2+1,N//2+1)] for s in z]
    out=sum((arb(int(C[i*N+j]))*w[0][i]*w[1][j] for i,j in np.argwhere(C.reshape(N,N)!=0)),arb(0))/int(den)
    return np.array([x[i]+E[0,i]*out for i in range(3)],object)


def local_values(x,axes,C,order):
    shape=x.shape[:-1]
    coord=(x.reshape(-1,3)@axes[1:].T)/STEP
    offsets=np.arange(-1,3)
    cells=np.floor(coord).astype(int)[:,:,None]+offsets
    u=coord[:,:,None]-cells
    ok=(cells>=-N//2+1)&(cells<=N//2)
    cells=np.clip(cells+N//2,0,N-1)
    local=C.reshape(N,N)[cells[:,0,:,None],cells[:,1,None,:]]
    v=abs(u);two=np.maximum(2-v,0);one=np.maximum(1-v,0)
    B=[ok*(two**3-4*one**3)/6]
    if order>=1:B.append(ok*np.sign(u)*(-3*two**2+12*one**2)/(6*STEP))
    if order>=2:B.append(ok*(two-4*one)/STEP**2)
    ids=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)][:1 if order==0 else 3 if order==1 else 6]
    out=np.stack([np.einsum('pi,pij,pj->p',B[i][:,0],local,B[j][:,1],optimize=False) for i,j in ids],axis=-1)
    return out.reshape(*shape,len(ids))


def perturb_tangent(X,T,axes,C):
    d=local_values(X,axes,C,1)[...,1:3]
    return ((T@axes[1:].T)@d[...,None])*axes[0]


def jets(F,axes,C):
    b=local_values(F[:,0],axes,C,2)
    proj=F[:,1:3]@axes[1:].T
    H=proj@b[:,[3,4,4,5]].reshape(-1,2,2)@proj.swapaxes(-1,-2)
    out=F.copy();out[:,0]+=b[:,0,None]*axes[0]
    out[:,1:3]+=(proj@b[:,1:3,None])*axes[0]
    out[:,3:6]+=((F[:,3:6]@axes[1:].T)@b[:,1:3,None]+H[:,[0,0,1],[0,1,1],None])*axes[0]
    return out


def gram_polynomials(T,D):
    C=np.cross(T[:,0],T[:,1])
    V=np.cross(D[:,0],T[:,1])+np.cross(T[:,0],D[:,1])
    def dot(x,y):
        return np.sum(x*y,axis=tuple(range(1,x.ndim)))
    return np.stack((dot(T,T),2*dot(T,D),dot(D,D),dot(C,C),2*dot(C,V),dot(V,V)),axis=-1)


def spectrum(P,x):
    tr=(P[...,2]*x+P[...,1])*x+P[...,0];de=(P[...,5]*x+P[...,4])*x+P[...,3]
    gap=np.sqrt(np.maximum(0.,tr*tr-4*de))
    return np.stack((1-(tr-gap)/2,(tr+gap)/2-1),axis=-1)


def feasible(active,eps):
    tr,de=active[:,:3],active[:,3:]
    l,u=1-eps,1+eps
    rows=np.concatenate((-tr,tr,de-u*tr,de-l*tr)).copy()
    rows[:,0]+=np.repeat([2*u,-2*l,u*u,l*l],len(active))
    windows=[(-1.,1.)]
    for c,b,a in rows:
        a,b,c=map(float,(a,b,c))
        roots=[]
        if a==0:
            if b:roots=[-c/b]
        else:
            delta=b*b-4*a*c
            if delta>=0:
                q=-.5*(b+math.copysign(math.sqrt(delta),b))
                roots=[q/a,c/q] if q else [0.]
        cut=sorted(set([-1.,1.]+[z for z in roots if -1<z<1]))
        ans=[]
        for x,y in zip(cut,cut[1:]):
            z=(x+y)/2
            if (a*z+b)*z+c>=0:ans.append((x,y))
        for z in roots:
            if -1<=z<=1 and not any(i<=z<=j for i,j in ans):ans.append((z,z))
        windows=[(max(i,x),min(j,y)) for i,j in windows for x,y in ans if max(i,x)<=min(j,y)]
        if not windows:break
    return windows
