"""Full actual marked double-Enneper six-jet and exact global marking proof."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import importlib.util
import math
import numpy as np
from scipy.interpolate import BSpline

HERE=Path(__file__).parent
spec=importlib.util.spec_from_file_location('seed',HERE/'3f95_strong_double_enneper_seed.py')
seed=importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)


def exact_norm(A,B,n):
    k=[Q(0)]*5+[Q(i,n) for i in range(n+1)]+[Q(1)]*5
    def f(x):
        x=[[Q(float(v)) for v in row] for row in x]
        dx=[[5*(b-a)/(k[j+6]-k[j+1])/Q(29,20) for a,b in zip(x[j],x[j+1])]
            for j in range(len(x)-1)]
        return x,dx
    a,da=f(A)
    b,db=f(B)
    M=[max(sum(map(abs,row)) for row in da),
       max(sum(abs(v)*3*j for j,v in enumerate(row)) for row in a),
       max(sum(map(abs,row)) for row in db),
       max(sum(abs(v)*3*(j+1) for j,v in enumerate(row)) for row in b)]
    limit=sum(v*v for v in M)
    assert limit < 1
    return dict(frobenius_squared_rational=f'{limit.numerator}/{limit.denominator}',
                frobenius_upper=math.nextafter(math.sqrt(math.nextafter(float(limit),math.inf)),math.inf))


class Mark:
    def __init__(self,path,expected=None):
        p=Path(path)
        self.sha=hashlib.sha256(p.read_bytes()).hexdigest()
        if expected is not None and expected!=self.sha:
            raise ValueError('material position SHA mismatch')
        with np.load(p,allow_pickle=False) as d:
            self.n,self.m=int(d['n']),int(d['m'])
            x=d['x']
        n,m=self.n,self.m
        assert n>=2 and n&(n-1)==0 and len(x)==(n-1)*(2*m+1)
        q=(n-1)*(m+1)
        A=np.pad(x[:q].reshape(n-1,m+1),((3,3),(0,0)))
        B=np.pad(x[q:].reshape(n-1,m),((3,3),(0,0)))
        self.proof=exact_norm(A,B,n)
        k=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
        self.splines=[BSpline(k,C,5,extrapolate=False) for C in (A,B)]
        self.controls=(A,B)

    def chart(self,s,v):
        s=np.atleast_1d(s)
        v=np.atleast_1d(v)
        # Global extension by zero is C2, and all three end control rows are zero.
        aa=np.clip((s-seed.R)/seed.L,0.,1.)
        zeros=np.broadcast_to(np.zeros(1),(len(s),len(v)))
        ds=[]
        for i,(spl,x0) in enumerate(zip(self.splines,(s[:,None]+zeros,v[None,:]+zeros))):
            k=np.arange(i,self.m+1)*3
            angle=v[:,None]*k
            rows=(np.cos(angle), -k*np.sin(angle), -k*k*np.cos(angle)) if i==0 else (
                  np.sin(angle), k*np.cos(angle), -k*k*np.sin(angle))
            def one(a,b):
                return (spl(aa,nu=a)/seed.L**a)@rows[b].T
            ds.append((x0+one(0,0),1-i+one(1,0),i+one(0,1),one(2,0),one(1,1),one(0,2)))
        return ds

    def jets(self,s,u,alpha=seed.UPPER,lower=False,phase=0.,keys=seed.KEYS,cartesian=False):
        s,u=np.atleast_1d(s),np.atleast_1d(u)
        if lower:
            return seed.jets(s,u,seed.LOWER,True,0.,keys,cartesian)
        v=u-phase
        (a,i,k,ia,iu,ku),(b,j,l,ja,ju,lu)=self.chart(s,v)
        r,z,p,q=seed.coefficients(np.clip(a,0.,seed.R+seed.L),alpha)
        c,si=np.cos(6*b),np.sin(6*b)
        C,S=np.cos(3*b),np.sin(3*b)
        def one(d,ang):
            rr,zz,pp,bb=(val[d] for val in (r,z,p,q))
            if ang==0: t=(rr-pp*c,pp*si,zz+bb*C)
            if ang==1: t=(5*pp*si,rr+5*pp*c,-3*bb*S)
            if ang==2: t=(-rr+25*pp*c,-25*pp*si,-9*bb*C)
            return np.stack(t,axis=-1)
        P,V,U,A,B,D=(one(*ij) for ij in seed.KEYS)
        i,j,k,l,ia,iu,ku,ja,ju,lu=(t[...,None] for t in (i,j,k,l,ia,iu,ku,ja,ju,lu))
        table={(0,0):P,(1,0):i*V+j*U,(0,1):k*V+l*U,
               (2,0):i*i*A+2*i*j*B+j*j*D+ia*V+ja*U,
               (1,1):i*k*A+(i*l+j*k)*B+j*l*D+iu*V+ju*U,
               (0,2):k*k*A+2*k*l*B+l*l*D+ku*V+lu*U}
        theta=b+phase if cartesian else b-v
        co,si=np.cos(theta),np.sin(theta)
        def rotated(y):
            x,vv,z=y[...,0],y[...,1],y[...,2]
            return np.stack([co*x-si*vv,si*x+co*vv,z],axis=-1)
        return [rotated(table[ij]) for ij in keys]


if __name__=='__main__':
    import sys,json
    F=Mark(sys.argv[1])
    s,u=.877,np.linspace(.08,.95,11)
    h=1e-5
    J=lambda s,u:F.jets(s,u,phase=.19,cartesian=True)
    P,V,U,A,B,D=J(s,u)
    Dx=[(a-b)/(2*h) for a,b in zip(J(s+h,u),J(s-h,u))]
    Du=[(a-b)/(2*h) for a,b in zip(J(s,u+h),J(s,u-h))]
    err=max(np.max(abs(a-b)) for a,b in [(V,Dx[0]),(U,Du[0]),(A,Dx[1]),(B,Dx[2]),(B,Du[1]),(D,Du[2])])
    assert err<2e-7
    print(json.dumps(dict(field=F.sha,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),fd=float(err),**F.proof)))
