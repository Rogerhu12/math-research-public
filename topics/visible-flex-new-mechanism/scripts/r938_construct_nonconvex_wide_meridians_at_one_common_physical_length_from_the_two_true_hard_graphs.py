"""Construct a complete nonconvex radius graph by a convex arclength equation on each retained world azimuth."""
from math import comb
from types import SimpleNamespace
import numpy as np
from scipy.special import ellipeinc
from scipy.optimize import brentq
from scipy.interpolate import PPoly
from numpy.polynomial import Polynomial as Poly
import r938_match_the_original_wide_rim_jets_exactly_in_an_ordered_cylindrical_annulus as A

const=A.const;times=A.times
def uj(a):return a[0]
def us(a,b):return np.stack((a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0]))
def ui(a):
    if np.any(abs(a[0])<1e-12):raise ArithmeticError('Singular physical chart')
    v=1/a[0];return np.stack((v,-a[1]*v*v,(a[1]**2*v-a[2])*v*v))
def trig(x):
    v=A.expjet(1j*x);return v.imag,v.real
def power(x,k):return A.expjet(k*A.logjet(x))
def atan(x):return A.logjet(const(np.ones_like(x[0,0]))+1j*x).imag
def ellipt(y,h):
    v=y[0,0];B=const(v);dy=y-B;out=const(ellipeinc(np.arcsin(v),h*h))
    knots,weights=np.polynomial.legendre.leggauss(3);one=const(np.ones_like(v))
    for k,w in zip((knots+1)/2,weights/2):
        z=B+k*dy;z2=times(z,z)
        out+=w*times(dy,power(times(one-h*h*z2,power(one-z2,-1)),.5))
    return out

class Port:
    def __init__(self,source,t,analytic=None):
        self.source=source;self.t=t;self.cap=analytic;self.cache={}
        if analytic is None:self.spec=np.stack([w[0] for w in source.coefficients(np.array([t]))])
    def raw(self,t,u):
        S,H,cut,h,axis,L=self.cap
        th=const(np.full_like(t[0,0],cut+L/S))-t*(L/S);st,ct=trig(th);su,cu=trig(u)
        x,y=times(st,cu),times(st,su)
        if axis:x,y=y,-x
        w=atan(times(x,power(ct,-1)))/h;sn,cs=trig(w)
        rr=S*h*power(const(np.ones_like(y[0,0]))-times(y,y),.5)
        X=times(rr,sn);Y=S*ellipt(y,h);Z=const(np.full_like(y[0,0],H-S*h))+times(rr,cs)
        return np.stack((-Y,X,Z) if axis else (X,Y,Z),axis=-1)
    def read(self,phi):
        target=np.asarray(phi);key=target.tobytes()
        if key in self.cache:return self.cache[key]
        # Exact scalar angular root before its rectangular Taylor inverse.
        src=target.copy()
        for _ in range(15):
            if self.cap is None:
                k=np.arange(self.spec.shape[1]);P=np.zeros((len(src),3));U=P.copy()
                for a in range(0,len(src),96):
                    ix=slice(a,a+96);osc=np.exp(1j*src[ix,None]*k)
                    P[ix]=(osc@self.spec[0]).real;U[ix]=((osc*(1j*k))@self.spec[0]).real
            else:
                u=const(src);u[0,1]=1.;v=self.raw(const(np.full_like(src,self.t)),u);P=v[0,0];U=v[0,1]
            C=P[:,0]+1j*P[:,1];der=((U[:,0]+1j*U[:,1])/C).imag
            err=np.angle(C*np.exp(-1j*target))
            if der.min()<=0:raise ArithmeticError('Physical azimuth reverses at a donor')
            if max(abs(err))<1.e-13:break
            src-=np.clip(err/der,-.34,.34)
        else:raise ArithmeticError('Hard angle root did not close')
        u=const(src);u[0,1]=1.;td=const(np.full_like(src,self.t));td[1,0]=1.
        wanted=const(target);wanted[0,1]=1.
        table=A.source_table(SimpleNamespace(spec=self.spec),src) if self.cap is None else None
        for j in range(5):
            D=(A.substituted(table,u-const(src)) if self.cap is None else self.raw(td,u))
            C=D[...,0]+1j*D[...,1];log=A.logjet(C)
            if j<4:
                err=log.imag-wanted;err[0,0]=0.;u-=err/der
        R=A.expjet(log.real);Z=D[...,2]
        if np.min(Z[1,0])<=1.e-6:raise ArithmeticError('Hard meridian fails positive physical height at fixed azimuth')
        rz=us(R[1],ui(Z[1]));rzz=2*us(R[2]-us(rz,Z[2]),ui(us(Z[1],Z[1])))
        sq=us(R[1],R[1])+us(Z[1],Z[1]);v0=np.sqrt(sq[0]);v1=sq[1]/(2*v0)
        speed=np.stack([v0,v1,(sq[2]-v1*v1)/(2*v0)])
        self.cache[key]=Z[0],R[0],rz,rzz,dict(speed=speed,minimum_azimuth_rate=float(der.min()),minimum_height_rate=float(Z[1,0].min()),angle_residual=float(max(abs(np.angle(C[0,0]*np.exp(-1j*target))))))
        return self.cache[key]

    def material(self,u):
        td=const(np.full_like(u,self.t));td[1,0]=1.;U=const(u);U[0,1]=1.
        D=self.raw(td,U) if self.cap is not None else A.substituted(A.source_table(SimpleNamespace(spec=self.spec),u),U-const(u))
        ph=A.logjet(D[...,0]+1j*D[...,1]).imag;ph[0,0]=u+np.angle((D[0,0,:,0]+1j*D[0,0,:,1])*np.exp(-1j*u))
        return ph,D[...,2]

def basis(x,p,d=0):
    x=np.asarray(x);n=p-d
    B=np.stack([comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)],axis=-1)
    D=np.eye(p+1)
    for j in range(d):D=np.diff(D,axis=0)*(p-j)
    return B@D

class Bump:
    """Integrate a symmetric, bounded physical radial acceleration with both endpoint moments zero."""
    def __init__(self,blend,tilt):
        w=blend;knots=np.array([0,w,.25-w,.25+w,.75-w,.75+w,1-w,1.])
        S=Poly([0,0,0,10,-15,6]);blocks=[];base=[];mid=[]
        for j,(a,b) in enumerate(zip(knots[:-1],knots[1:])):
            t=Poly([0,1/(b-a)])
            A=S(t) if j==0 else 1-S(t) if j==6 else Poly([1])
            C=S(t) if j==2 else 1-S(t) if j==4 else Poly([1]) if j==3 else Poly([0])
            base.append(A);mid.append(A*C)
        area=lambda f:sum(float(p.integ()(b-a)) for p,a,b in zip(f,knots[:-1],knots[1:]))
        c=area(base)/area(mid)
        ps=[p-c*m for p,m in zip(base,mid)];n=max(len(p.coef) for p in ps)
        co=np.stack([np.pad(p.coef,(0,n-len(p.coef)))[::-1] for p in ps],axis=1)
        B=PPoly(co,knots).antiderivative(2);norm=float(B(.5))
        self.knots=knots;self.B=B;self.norm=norm;self.tilt=tilt
        if max(abs(B(1.)),abs(B(1.,1)))>1e-10 or norm<=0:raise ArithmeticError('Radial bump lost its two hard endpoint moments')
    def __call__(self,x,i):
        b=self.B(x,i)/self.norm;v=1+self.tilt*(2*x-1)
        return b*v+(i*2*self.tilt*self.B(x,i-1)/self.norm if i else 0.)

class World:
    def __init__(self,P,Q,B,negative,length,quad,edges=(),end_width=.22):
        self.P=P;self.Q=Q;self.B=B;self.edges=edges;self.end_width=end_width;self.sign=-1 if negative else 1;self.target=length;self.quad=quad;self.cache={}
        nodes,weight=np.polynomial.legendre.leggauss(quad)
        br=np.unique(np.r_[B.knots,end_width,1-end_width]);d=np.diff(br)
        self.xq=(br[:-1,None]+d[:,None]*(nodes+1)/2).ravel();self.wq=(d[:,None]*weight/2).ravel()
    def base(self,x,i):
        p=Poly([0,0,.5])*Poly([1,0,0,-10,15,-6])(Poly([0,1/self.end_width]));f=p.deriv(i)
        left=np.where(x<self.end_width,f(x),0.);right=np.where(1-x<self.end_width,(-1)**i*f(1-x),0.)
        return np.column_stack((basis(x,5,i),left,right))
    def data(self,phi):
        key=phi.tobytes()
        if key in self.cache:return self.cache[key]
        Z,R,p,k,ca=self.P.read(phi);Y,A,q,h,cb=self.Q.read(phi)
        D=Y-Z;dd=us(D,D)
        if np.min(D[0])<=.15:raise ArithmeticError('Physical hard heights overlap')
        V=us(D,p);U=us(D,q);W=us(dd,k);T=us(dd,h)
        cL=6*(A-R)-4*V-2*U;cR=-6*(A-R)+2*V+4*U
        co=np.stack((R,R+V/5,R+2*V/5+cL/20,A-2*U/5+cR/20,A-U/5,A,W-cL,T-cR))
        f=np.einsum('qx,xjn->jqn',self.base(self.xq,1),co)
        b=self.sign*self.B(self.xq,1)
        def lengths(a):return self.wq@np.hypot(D[0],f[0]+b[:,None]*a)
        roots=np.zeros(len(phi));edge=np.zeros_like(Z)
        for port,weight in self.edges:edge+=port.read(phi)[4]['speed']*weight
        start=lengths(roots)+edge[0]
        if self.target is not None:
            if np.max(start)>=self.target:raise ArithmeticError('Common target does not exceed the base length')
            lo=np.zeros(len(phi));hi=np.full(len(phi),.12)
            for _ in range(9):
                fail=lengths(hi)+edge[0]<self.target
                if not np.any(fail):break
                hi[fail]*=2
            else:raise ArithmeticError('Common length root not bracketed')
            for _ in range(53):
                mid=(lo+hi)/2;high=lengths(mid)+edge[0]>self.target;hi=np.where(high,mid,hi);lo=np.where(high,lo,mid)
            roots=(lo+hi)/2
        g=f[0]+b[:,None]*roots
        v=np.hypot(D[0],g);weight=self.wq[:,None]
        one=np.sum(weight*b[:,None]*g/v,axis=0)
        if self.target is None:
            a1=np.zeros_like(roots);a2=a1
        else:
            if min(one)<=1e-6:raise ArithmeticError('Nonsimple length branch')
            a1=-(edge[1]+np.sum(weight*(D[0]*D[1]+g*f[1])/v,axis=0))/one
            dg=f[1]+b[:,None]*a1
            a2=-(edge[2]+np.sum(weight*((D[0]*D[2]+g*f[2])/v+(g*D[1]-D[0]*dg)**2/(2*v**3)),axis=0))/one
        amp=self.sign*np.stack((roots,a1,a2))
        out=dict(Z=Z,D=D,co=co,amp=amp,start=start,first=ca,second=cb,root_slope=one,work_lengths=lengths(roots)+edge[0],edge_lengths=edge[0])
        self.cache[key]=out;return out
    def evaluate(self,x,phi):
        phi=np.asarray(phi);x=np.asarray(x);v=self.data(phi);co=v['co'];a=v['amp']
        B=[self.base(x,j) for j in range(3)]
        T=[np.einsum('xi,ijn->jxn',b,co)+self.B(x,k)[None,:,None]*a[:,None,:] for k,b in enumerate(B)]
        R,Rx,Rxx=T;Z=v['Z'][:,None,:]+x[None,:,None]*v['D'][:,None,:];D=v['D'][:,None,:]
        nr=np.stack([np.cos(phi),np.sin(phi),np.zeros_like(phi)],axis=-1);nt=np.stack([-np.sin(phi),np.cos(phi),np.zeros_like(phi)],axis=-1)
        ez=np.array([0.,0.,1.]);mul=lambda v,n:v[:,:,None]*n
        X=mul(R[0],nr)+mul(Z[0],ez);Xx=mul(Rx[0],nr)+mul(D[0],ez);Xu=mul(R[1],nr)+mul(R[0],nt)+mul(Z[1],ez)
        Xxx=mul(Rxx[0],nr);Xxu=mul(Rx[1],nr)+mul(Rx[0],nt)+mul(D[1],ez);Xuu=mul(2*R[2]-R[0],nr)+mul(2*R[1],nt)+mul(2*Z[2],ez)
        return np.stack((X,Xx,Xu,Xxx,Xxu,Xuu)),R[0]
