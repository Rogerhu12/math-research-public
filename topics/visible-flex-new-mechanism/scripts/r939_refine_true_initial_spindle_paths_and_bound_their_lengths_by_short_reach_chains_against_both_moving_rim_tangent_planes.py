"""Use the old initial Gram only to search, then certify finite initial point chains and true end planes."""
from fractions import Fraction as F
from math import isqrt
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.optimize import minimize

TAU=2*np.pi


class Metric:
    def __init__(self,a,n=384):
        u=a['u'];x,group=np.unique(a['x'].round(13),return_inverse=True)
        L=np.linalg.cholesky(a['G']);val=np.c_[np.log(L[:,0,0]),L[:,1,0],np.log(L[:,1,1])]
        U=TAU*np.arange(n)/n;rings=[]
        for i in range(len(x)):
            ids=np.flatnonzero(group==i);az=np.mod(u[ids],TAU)
            az,ind=np.unique(az.round(13),return_index=True);y=val[ids[ind]]
            spl=CubicSpline(np.r_[az,az[0]+TAU],np.r_[y,y[:1]],axis=0,bc_type='periodic')
            rings.append(spl((U-az[0])%TAU+az[0]))
        self.x=np.r_[0,x,1];v=np.array(rings);v=np.r_[v[:1],v,v[-1:]]
        self.s=CubicSpline(np.r_[U,TAU],np.concatenate([v,v[:,:1]],axis=1),axis=1,bc_type='periodic')

    def read(self,x,u):
        k=np.clip(np.searchsorted(self.x,x)-1,0,len(self.x)-2)
        t=((x-self.x[k])/(self.x[k+1]-self.x[k]))[:,None]
        u=u%TAU;us=self.s.x;j=np.clip(np.searchsorted(us,u,side='right')-1,0,len(us)-2);h=(u-us[j])[:,None]
        def at(k):
            c=self.s.c[:,j,k,:]
            return ((c[0]*h+c[1])*h+c[2])*h+c[3],(3*c[0]*h+2*c[1])*h+c[2]
        v,d=at(k);w,e=at(k+1);p=(1-t)*v+t*w;g=(1-t)*d+t*e
        a,b,c=np.exp(p[:,0]),p[:,1],np.exp(p[:,2]);da,db,dc=a*g[:,0],g[:,1],c*g[:,2]
        return np.c_[a*a,a*b,b*b+c*c],np.c_[2*a*da,a*db+b*da,2*(b*db+c*dc)]


class Paths:
    def __init__(self,metric,knots,cells,order):
        self.metric=metric;t=np.r_[[0.]*3,knots,[1.]*3]
        self.b=BSpline(t,np.eye(len(t)-4),3);self.cells=np.unique(np.r_[0,1,knots,cells])
        self.x,self.w=self.nodes(order);self.B,self.D=self.table(self.x)

    def nodes(self,order):
        t,w=np.polynomial.legendre.leggauss(order);h=np.diff(self.cells)[:,None]/2
        return (self.cells[:-1,None]+h*(1+t)).ravel(),(h*w).ravel()

    def table(self,x):
        return np.c_[np.ones_like(x),x,self.b(x)[:,1:-1]],np.c_[np.zeros_like(x),np.ones_like(x),self.b(x,1)[:,1:-1]]

    def length(self,c):
        du=self.D@c
        v,d=self.metric.read(self.x,self.B@c)
        E,Fv,G=v.T;speed=np.sqrt(E+2*Fv*du+G*du*du)
        gu=(d[:,0]+2*du*d[:,1]+du*du*d[:,2])/(2*speed)
        return self.w@speed,(self.w*gu)@self.B+(self.w*(Fv+G*du)/speed)@self.D


def direction(k):
    a,b=k
    return np.r_[2*a,2*b,1-a*a-b*b]/(1+a*a+b*b)


class Search:
    def __init__(self,paths,lower,upper,r,eps):
        self.paths,self.lower,self.upper,self.r,self.eps=paths,lower,upper,r,eps
        self.nc=paths.B.shape[1]

    def ends(self,c):
        a=self.lower(c[0]%TAU);b=self.upper((c[0]+c[1])%TAU)
        n=np.stack([a[3:],b[3:]]);n/=np.linalg.norm(n,axis=1)[:,None]
        return b[:3]-a[:3],n

    def hard(self,c,k):
        delta,n=self.ends(c);w=direction(k);p=np.clip(abs(n@w),0,1)
        return (-(delta@w)-self.r*np.sum(np.arcsin(p)-p))/w[2]

    def objective(self,v):
        nc=self.nc;c,k=v[:nc],v[nc:];w=direction(k);L,J=self.paths.length(c)
        f=np.sqrt(1+self.eps)*L;value=f/w[2]+self.hard(c,k)
        grad=np.r_[np.sqrt(1+self.eps)*J/w[2],0.,0.]
        for i in (0,1,nc,nc+1):
            h=1e-6;p=v.copy();m=v.copy();p[i]+=h;m[i]-=h
            grad[i]+=(self.hard(p[:nc],p[nc:])-self.hard(m[:nc],m[nc:]))/(2*h)
            if i>=nc:grad[i]+=f*(1/direction(p[nc:])[2]-1/direction(m[nc:])[2])/(2*h)
        return value,grad

    def fit(self,a,d):
        c=np.zeros(self.nc);c[0]=a;c[1]=d;delta,_=self.ends(c)
        v=delta+np.array([0,0,.147]);v/=np.linalg.norm(v)
        seed=np.r_[c,v[:2]/(1+v[2])]
        bounds=[(a-1.2,a+1.2),(-1.65,1.65)]+[(-1.1,1.1)]*(self.nc-2)+[(-.37,.37)]*2
        opt=minimize(self.objective,seed,method='L-BFGS-B',jac=True,bounds=bounds,options=dict(maxiter=150,ftol=1e-13,gtol=2e-7,maxls=24))
        return opt.x,float(opt.fun),int(opt.nit)


def sqrt_upper(v):
    scale=1<<74
    root=isqrt(v.numerator*scale*scale//v.denominator)
    return F(root if root**2*v.denominator==v.numerator*scale**2 else root+1,scale)


def certificate(points,lo,hi,normals,k,r,eps,eta,eta_n):
    data=[[F(float(v)) for v in p] for p in points];length=F(0);maximum=F(0);K=1<<74
    for a,b in zip(data,data[1:]):
        d=sqrt_upper(sum((x-y)**2 for x,y in zip(a,b)))+2*eta;t=d/(2*r)
        if t>=1:raise ValueError('A reach-chain chord is too long')
        arc=2*r*(t+t**3/(3*(1-t*t)))
        length+=F(-((-arc.numerator*K)//arc.denominator),K);maximum=max(maximum,d)
    a,b=[F(float(x)) for x in k];den=1+a*a+b*b;w=[2*a/den,2*b/den,(1-a*a-b*b)/den]
    if w[2]<=0:raise ValueError('Direction lacks positive height')
    zero=sum((F(float(y))-F(float(x)))*z for x,y,z in zip(lo,hi,w))-2*eta
    loss=F(0)
    for n in normals:
        x=max(F(0),abs(sum(F(float(y))*z for y,z in zip(n,w)))-eta_n)
        if x>1:raise ValueError('Normal error enclosure inconsistent')
        loss+=r*(x**3/6+3*x**5/40+5*x**7/112+35*x**9/1152+63*x**11/2816)
    return dict(fixed=(sqrt_upper(1+eps)*length-zero-loss)/w[2],
                general=(sqrt_upper((1+eps)/(1-eps))*length-zero-loss)/w[2],
                length=length,largest_chord=maximum,projected_zero=zero,turn_loss=loss,
                disjoint_above=(F(355,113)*r-zero)/w[2])
