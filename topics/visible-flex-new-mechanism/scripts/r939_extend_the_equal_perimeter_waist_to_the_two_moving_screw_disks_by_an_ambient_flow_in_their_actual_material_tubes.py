"""Ambient isotopy in the actual material tubes of a pair of moving spherical-metric screw caps.

The first two material derivatives of the flow satisfy the differentiated Eulerian ODE.
The inverse tube solves one strictly increasing scalar equation. Distances along the tube
are measured in its cylindrical radius coordinate, not along the surface normal.
"""
import numpy as np
from scipy.interpolate import BPoly, PPoly
from scipy.integrate import solve_ivp

S = 1.10
CUT = .832
OUTER = .932
SHELL = .16
INNER = .010
QUAD = np.polynomial.legendre.leggauss(8)
PAIRS = ((1, 1, 3), (1, 2, 4), (2, 2, 5))


class Jet:
    __array_priority__ = 1000

    def __init__(self, data):
        self.x = np.asarray(data)

    @classmethod
    def constant(cls, value):
        v = np.asarray(value)
        return cls(np.stack([v] + [np.zeros_like(v) for _ in range(5)]))

    def __add__(self, other):
        if isinstance(other, Jet):
            return Jet(self.x + other.x)
        a = self.x.copy()
        a[0] += other
        return Jet(a)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.x)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if not isinstance(other, Jet):
            return Jet(self.x * other)
        a, b = self.x, other.x
        result = a*b[0] + b*a[0]
        result[0] = a[0]*b[0]
        for i, j, k in PAIRS:
            result[k] += a[i]*b[j] + a[j]*b[i]
        return Jet(result)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if not isinstance(other, Jet):
            return Jet(self.x / other)
        v = other.x[0]
        return self * other.compose(1/v, -1/v**2, 2/v**3)

    def compose(self, value, first, second):
        out = self.x * first
        out[0] = value
        for i, j, k in PAIRS:
            out[k] += second*self.x[i]*self.x[j]
        return Jet(out)

    def take(self, mask):
        return Jet(self.x[:, mask])

    def sincos(self):
        s, c = np.sin(self.x[0]), np.cos(self.x[0])
        return self.compose(s,c,-s), self.compose(c,-s,-c)

    def sqrt(self):
        r = np.sqrt(self.x[0])
        return self.compose(r, .5/r, -.25/r**3)


def argument(y, x):
    a, b = x.x, y.x
    r2 = a[0]**2 + b[0]**2
    result = (a[0]*b - b[0]*a) / r2
    result[0] = np.arctan2(b[0],a[0])
    for i,j,k in PAIRS:
        result[k] += (a[i]*b[j]-b[i]*a[j]-2*result[j]*(a[0]*a[i]+b[0]*b[i]))/r2
    return Jet(result)


def step(t):
    x = np.clip(t.x[0],0.,1.)
    return t.compose(x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x))


def rotate(mat, vector):
    return [sum(a*b for a,b in zip(row,vector)) for row in mat]


def rotation(axis, a):
    i, j = ((1,2),(2,0),(0,1))[axis]
    c, s = np.cos(a), np.sin(a)
    r = np.eye(3); d = np.zeros((3,3))
    r[i,i]=r[j,j]=c; r[j,i]=s; r[i,j]=-s
    d[i,i]=d[j,j]=-s;d[j,i]=c;d[i,j]=-c
    return r,d


def primitive(nodes, integrand):
    # Analytic real even integrand. The complex step supplies the endpoint
    # derivative used in the Hermite representation of its integral.
    q,w=QUAD
    span=nodes[1]-nodes[0]
    samples=nodes[:-1,None]+span*(1+q[None,:])/2
    raw=integrand(samples)
    parts=np.einsum('in...,n->i...',raw,w)*span/2
    val=np.concatenate((np.zeros_like(parts[0:1]),np.cumsum(parts,axis=0)))
    val-=val[len(val)//2].copy()
    d=integrand(nodes)*span/5
    d2=integrand(nodes+1.e-22j).imag/1.e-22*span**2/20
    ctr=np.stack((val,val+d,val+2*d+d2,val-2*d+d2,val-d,val))
    ctr=np.concatenate((ctr[:3,:-1],ctr[3:,1:]))
    return [PPoly.from_bernstein_basis(BPoly(ctr[:,:,i],nodes)) for i in range(4)]


def compose_fun(poly,x):
    v=x.x[0]
    return x.compose(poly(v),poly(v,nu=1),poly(v,nu=2))


class ScrewFrame:
    def __init__(self,t,fit,samples):
        q=fit['q'];self.t=t
        self.wide=bool(fit.get('spread_rigid_motion',False))
        self.outer=1.04 if self.wide else OUTER
        self.shell=.26 if self.wide else SHELL
        self.dp=fit['pitch'];self.dh=fit['h']-.69
        self.p=t*self.dp;self.h=.69+t*self.dh
        l=self.p/S;dl=self.dp/S;h=self.h;dh=self.dh
        def integrands(e):
            d=np.cos(e)**2
            g=np.sqrt(1-l*l/d-h*h*(1-d))
            dg=(-l*dl/d-h*dh*(1-d))/g
            b=-l*g/(h*(d-l*l))
            db=-(dl*g+l*dg)/(h*(d-l*l))-b*(dh/h-2*l*dl/(d-l*l))
            return np.stack((S*g,b,S*dg,db),axis=-1)
        extent=1.06 if self.wide else 1.
        self.grid=np.linspace(-extent,extent,2*samples+1)
        self.z,self.b,self.zt,self.bt=primitive(self.grid,integrands)
        self.K=self.z(self.grid)-self.p*self.h*self.b(self.grid)
        if np.min(np.diff(self.K))<=0:raise ArithmeticError('Nonpositive meridian inverse')
        p0=np.array([0.,0.,1.44]);self.dP=np.array(q[:3])-p0;self.P=p0+t*self.dP
        rates=[q[4],q[3],q[5]]
        R,D=zip(*(rotation(i,t*v) for i,v in enumerate(rates)))
        self.O=R[0]@R[1]@R[2]
        self.dO=rates[0]*D[0]@R[1]@R[2]+rates[1]*R[0]@D[1]@R[2]+rates[2]*R[0]@R[1]@D[2]
        u,v=q[8:10];m=np.array([[0.,-u,0.],[u,0.,v],[0.,-v,0.]])
        a=np.sqrt(1-t*t*(u*u+v*v));beta=t*t/(1+a)
        self.Q=np.eye(3)+t*m+beta*(m@m)
        self.dQ=m+(t/a)*(m@m)
        self.r0=S*h*np.sqrt(1-l*l)
        self.dr0=S*dh*np.sqrt(1-l*l)-S*h*l*dl/np.sqrt(1-l*l)
        v0=[Jet.constant(np.array([v])) for v in (0.,0.,1.)]
        ep,bp=self.angles(rotate(self.Q,v0))
        po,do=self.local(v0,ep,bp,Jet.constant(np.array([0.])))
        self.pole=np.array([f.x[0,0] for f in po])
        self.dpole=np.array([f.x[0,0] for f in do])

    @staticmethod
    def angles(s):
        y=s[1].x[0];c=np.sqrt(1-y*y)
        return s[1].compose(-np.arcsin(y),-1/c,-y/c**3), argument(s[0],s[2])

    def inverse(self,W):
        # Points outside this open tube have zero Eulerian velocity. First remove
        # every point beyond the single real branch before taking an inverse.
        order=np.flatnonzero(W[0,:,2]>.022)
        if not len(order):return order,None
        y=[Jet(W[:,order,i])-self.P[i] for i in range(3)]
        f=[v+c for v,c in zip(rotate(self.O.T,y),self.pole)]
        f[2]=f[2]+self.r0
        rr=np.hypot(f[1].x[0],f[2].x[0]);th=np.arctan2(f[1].x[0],f[2].x[0])
        k0=f[0].x[0]-self.p*self.h*th
        ok=(rr>(.08 if self.wide else .16))&(abs(th)<(2.8 if self.wide else 2.5))&(k0>self.K[0])&(k0<self.K[-1])
        if not np.any(ok):return order[:0],None
        f=[v.take(ok) for v in f];order=order[ok];k0=k0[ok]
        az=argument(f[1],f[2]);k=f[0]-self.p*self.h*az
        e=np.interp(k0,self.K,self.grid)
        p=self.p*self.h
        for _ in range(2):
            e-=(self.z(e)-p*self.b(e)-k0)/(self.z(e,1)-p*self.b(e,1))
        d=self.z(e,1)-p*self.b(e,1);dd=self.z(e,2)-p*self.b(e,2)
        eta=k.compose(e,1/d,-dd/d**3)
        v=self.h*(az-compose_fun(self.b,eta))
        sn,cs=eta.sincos();sv,cv=v.sincos()
        unit=rotate(self.Q.T,[cs*sv,-sn,cs*cv])
        rad=S*self.h*(cs*cs-(self.p/S)**2).sqrt()
        delta=(f[1]*f[1]+f[2]*f[2]).sqrt()-rad
        ok=(unit[2].x[0]>np.cos(self.outer))&(abs(delta.x[0])<self.shell)
        if not np.any(ok):return order[:0],None
        return order[ok],([a.take(ok) for a in unit],eta.take(ok),v.take(ok),delta.take(ok))

    def local(self,unit,eta,v,delta):
        sval,c=eta.sincos();root=(c*c-(self.p/S)**2).sqrt()
        r=S*self.h*root
        var=rotate(self.dQ,unit);sv,cv=v.sincos()
        de=-var[1]/c;dv=(cv*var[0]-sv*var[2])/c
        dr=S*self.dh*root-S*self.h*(sval*c*de+self.p*self.dp/S**2)/root
        az=v/self.h+compose_fun(self.b,eta)
        da=(dv-v*(self.dh/self.h))/self.h+compose_fun(self.bt,eta)+compose_fun(self.b.derivative(),eta)*de
        si,co=az.sincos();r=r+delta
        pos=[compose_fun(self.z,eta)+self.p*v,r*si,r*co-self.r0]
        vel=[compose_fun(self.zt,eta)+compose_fun(self.z.derivative(),eta)*de+self.dp*v+self.p*dv,
             dr*si+r*co*da,dr*co-r*si*da-self.dr0]
        return pos,vel

    def push(self,unit,delta):
        e,v=self.angles(rotate(self.Q,unit))
        y,_=self.local(unit,e,v,delta)
        y=rotate(self.O,[f-a for f,a in zip(y,self.pole)])
        return np.stack([f.x for f in [a+b for a,b in zip(y,self.P)]],axis=2)

    def rate(self,W):
        ans=np.zeros_like(W)
        if self.wide:
            xyz=[Jet(W[:,:,j]) for j in range(3)]
            scale=step((xyz[2]-.018)/(.59-.018))*step((16.-sum(z*z for z in xyz))/7.)
            rot=rotate(self.dO@self.O.T,[z-c for z,c in zip(xyz,self.P)])
            rigid=[v+c for v,c in zip(rot,self.dP)]
            ans=np.stack([(scale*v).x for v in rigid],axis=2)
        idx,data=self.inverse(W)
        if not len(idx):return ans
        unit,e,v,d=data
        c0,c1=np.cos(CUT),np.cos(self.outer)
        chi=step((unit[2]-c1)/(c0-c1))*step((self.shell-d)/(self.shell-INNER))*step((d+self.shell)/(self.shell-INNER))
        pos,vel=self.local(unit,e,v,d)
        ro=rotate(self.dO,[a-b for a,b in zip(pos,self.pole)])
        rv=rotate(self.O,[a-b for a,b in zip(vel,self.dpole)])
        velocity=[a+b+c for a,b,c in zip(ro,rv,self.dP)]
        if self.wide:velocity=[a-b.take(idx) for a,b in zip(velocity,rigid)]
        ans[:,idx]+=np.stack([(chi*v).x for v in velocity],axis=2)
        return ans


class Motion:
    def __init__(self,fit,order):
        self.fit=fit;self.order=order;self.initial=ScrewFrame(0.,fit,order)
        self.frames={}

    def frame(self,t):
        key=float(t)
        if key not in self.frames:
            self.frames[key]=ScrewFrame(key,self.fit,self.order)
            if len(self.frames)>120:self.frames.pop(next(iter(self.frames)))
        return self.frames[key]

    def apply(self,W,tau,rtol):
        shape=W.shape;W=W.reshape(6,-1,3);result=W.copy()
        if tau==0:return result.reshape(shape),dict(rhs=0,native=0,transported=0)
        # A plateau in the material tube remains a plateau throughout the flow.
        ids,coord=self.initial.inverse(W);hard=np.zeros(W.shape[1],bool)
        if len(ids):
            u,_,_,d=coord
            k=(u[2].x[0]>np.cos(CUT)+1.e-11)&(abs(d.x[0])<INNER-1.e-11)
            hard[ids[k]]=True
            if np.any(k):result[:,ids[k]]=self.frame(tau).push([a.take(k) for a in u],d.take(k))
        # Continuous support of the field lies above .022; its reflection acts on the lower half.
        take=(~hard)&(W[0,:,2]>(.018 if self.initial.wide else .022))
        if np.any(take):
            val=np.ascontiguousarray(W[:,take]);ss=val.shape
            def rhs(t,y):return self.frame(t).rate(y.reshape(ss)).ravel()
            sol=solve_ivp(rhs,(0.,tau),val.ravel(),method='DOP853',rtol=rtol,atol=rtol*.015,
                          t_eval=[tau],max_step=.06)
            if not sol.success:raise ArithmeticError(sol.message)
            result[:,take]=sol.y[:,-1].reshape(ss);n=sol.nfev
        else:n=0
        return result.reshape(shape),dict(rhs=n,native=int(hard.sum()),transported=int(take.sum()))
