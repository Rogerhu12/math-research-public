"""One full regular polar disk with a hard outer circle, using signed Hopf moments."""
from functools import lru_cache
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.special import roots_legendre


@lru_cache(maxsize=None)
def gauss(order):
    return roots_legendre(order)


class Metric:
    """q=exp(-w) on x=r²; physical meridian density is 1/q, circumradius r/q."""
    def __init__(self,p,v,acc,a,b,cut):
        self.a,self.b,self.cut=a,b,cut
        end=1/p;d=(1+v)*end/2
        K=-acc/p
        dd=(K/4+d*d)/end-d
        z=1-cut
        P=np.array([5.,6.,7.]);self.powers=P.astype(int)
        self.co=np.linalg.solve(np.stack([P*0+1,P/z,P*(P-1)/z**2]),
                                [end-a-b,d-b,dd])
        self.outer=[p,v,acc]
        # On [0,cut], K equals 4ab. The truncated powers are C4.
    def jet(self,x):
        x=np.asarray(x);cut=self.cut; width=1-cut
        y=np.maximum(0.,(x-cut)/width)
        q=self.a+self.b*x;d=np.zeros_like(x)+self.b;dd=np.zeros_like(x)
        for j,c in zip(self.powers,self.co,strict=True):
            q=q+c*y**j
            d=d+c*j*y**(j-1)/width
            dd=dd+c*j*(j-1)*y**(j-2)/width**2
        return q,d,dd
    def geometry(self,r):
        x=np.asarray(r)**2
        q,d,dd=self.jet(x)
        return r/q,1-2*x*d/q,4*(q*(d+x*dd)-x*d*d)
    def arclength(self,r,order=32):
        # Integrate the mathematical meridian. The two smooth subintervals use separate Gauss nodes.
        r=np.atleast_1d(r);c=np.sqrt(self.cut)
        points,weights=gauss(order);value=np.zeros(r.shape)
        for lo,hi in ((0.,np.minimum(r,c)),(np.minimum(r,c),r)):
            mid=(lo+hi)/2;half=(hi-lo)/2
            y=mid[:,None]+half[:,None]*points
            value+=half*np.sum(weights/self.jet(y*y)[0],axis=-1)
        return value


def panels(left,right,break_at,order):
    left,right=np.broadcast_arrays(left,right)
    split=np.clip(break_at,left,right)
    points,weights=gauss(order)
    for a,b in ((left,split),(split,right)):
        h=(b-a)/2
        yield (a+b)[...,None]/2+h[...,None]*points,h[...,None]*weights


class Mode:
    """H_{+m}=H_{-m}=q³ r^m f(x); each column keeps both Hopf traces and physical H at r=1."""
    def __init__(self,m,metric,hb,qp,qn,nfree,precision):
        self.m=m;self.g=metric;self.qp=qp;self.qn=qn;self.hb=hb
        self.nfree=nfree;self.precision=precision
        q1=metric.jet(1.)[0]
        self.f0=hb/q1**3
        self.center=(np.sqrt(4*metric.a*metric.b)/metric.a**3-self.f0) if m==0 else 0.
        self.free=[Legendre.basis(i,domain=[0,1]) for i in range(nfree)]
        self.free_d=[h.deriv() for h in self.free]
        self.factor=None
        # Weight includes x^m, so the high-order Gauss rule integrates the full polynomial exactly
        # in exact arithmetic, with an explicit order and two non-overlapping polynomial pieces.
        moment=np.zeros(1+nfree);den=0.
        for x,w in panels(np.array(0.),np.array(1.),metric.cut,(m+1)//2+precision):
            f,df=self.unclamped(x)
            D=self.weight(x)[0]
            factor=w*x**m
            moment+=np.sum((factor*D)[:,None]*f,axis=0)
            den+=float(np.sum(factor*(1-x)*D*D))
        if not np.isfinite(den) or den<=1e-12:raise ValueError('Degenerate signed moment')
        wanted=np.zeros(nfree+1);wanted[0]=qn-q1*self.f0
        self.factor=(wanted-moment)/den

    def unclamped(self,x):
        x=np.asarray(x);f=np.empty((*x.shape,1+self.nfree));df=np.empty_like(f)
        f[...,0]=self.f0+(1-x)*self.center;df[...,0]=-self.center
        for j,(p,dp) in enumerate(zip(self.free,self.free_d,strict=True),1):
            f[...,j]=(1-x)*p(x)
            df[...,j]=-p(x)+(1-x)*dp(x)
        return f,df
    def weight(self,x):
        q,d,dd=self.g.jet(x)
        return 2*x*d-(self.m+1)*q,(1-self.m)*d+2*x*dd
    def value(self,x):
        f,df=self.unclamped(x);D,dx=self.weight(x)
        return f+((1-x)*D)[...,None]*self.factor,df+((1-x)*dx-D)[...,None]*self.factor

    def read(self,r,extra):
        r=np.asarray(r);x=r*r;m=self.m;cols=len(self.factor)
        # Q_-m/r^(m+2) = integral_0^1 t^(m+1) [q f'+3q'f](xt) dt.
        neg=np.zeros((len(r),cols))
        split=np.divide(self.g.cut,x,out=np.full_like(x,2.),where=x>0)
        for t,w in panels(np.zeros_like(x),np.ones_like(x),split,(m+1)//2+self.precision+extra):
            y=x[:,None]*t;q,d,_=self.g.jet(y);f,df=self.value(y)
            neg+=np.sum((w*t**(m+1))[...,None]*(q[...,None]*df+3*d[...,None]*f),axis=1)
        neg*=r[:,None]**(m+2)
        q=self.g.jet(x)[0]
        h=(q**3*r**m)[:,None]*self.value(x)[0]
        if m==0:return h,neg,None
        # The positive homogeneous solution r^(m-2) is regular, including m=2 at the pole.
        pos=np.zeros_like(neg);pos[:,0]=self.qp
        for y,w in panels(x,np.ones_like(x),self.g.cut,self.precision+extra):
            q,d,_=self.g.jet(y);f,df=self.value(y)
            pos-=np.sum(w[...,None]*((m*q+3*y*d)[...,None]*f+(y*q)[...,None]*df),axis=1)
        return h,pos*r[:,None]**(m-2),neg


class FullDisk:
    def __init__(self,metric,spectral,cfg,precision=None):
        self.g=metric;self.modes=[];self.columns=[];index=1
        depth=cfg['work_exact_quadrature_buffer'] if precision is None else precision
        for j,(h,qp,qn) in enumerate(spectral):
            m=2*j
            free=cfg['free_radial_degree']+1 if j<=cfg['free_half_modes'] else 0
            self.modes.append(Mode(m,metric,h,qp,qn,free,depth))
            self.columns.append(np.r_[0,np.arange(index,index+free)].astype(int))
            index+=free
        self.ncol=index
    def affine(self,r,u,extra=0):
        # Components (mean H, Re(Q)/W, Im(Q)/W). k=0 has exactly one polar moment.
        r=np.asarray(r);u=np.asarray(u)
        out=np.zeros((3,len(r),len(u),self.ncol))
        q2=self.g.jet(r*r)[0]**2
        for mode,cols in zip(self.modes,self.columns,strict=True):
            h,pos,neg=mode.read(r,extra);m=mode.m
            c=np.cos(m*u);s=np.sin(m*u)
            if m==0:hn,qe,qo=h,pos,np.zeros_like(pos)
            else:hn,qe,qo=2*h,pos+neg,pos-neg
            for k,idc in enumerate(cols):
                out[0,:,:,idc]+=hn[:,k,None]*c
                out[1,:,:,idc]+=(q2*qe[:,k])[:,None]*c
                out[2,:,:,idc]+=(q2*qo[:,k])[:,None]*s
        return out
    def fields(self,r,u,control,extra=0):
        # Collapse the scalar controls before sampling angular fields, to keep held reads compact.
        u=np.asarray(u);r=np.asarray(r);q2=self.g.jet(r*r)[0]**2
        out=np.zeros((3,len(r),len(u)))
        for mode,cols in zip(self.modes,self.columns,strict=True):
            h,p,n=mode.read(r,extra);a=control[cols];k=mode.m
            h=h@a;p=p@a;c=np.cos(k*u);s=np.sin(k*u)
            if k==0:out[0]+=h[:,None];out[1]+=(q2*p)[:,None]
            else:
                n=n@a;out[0]+=2*h[:,None]*c;out[1]+=(q2*(p+n))[:,None]*c
                out[2]+=(q2*(p-n))[:,None]*s
        return out
