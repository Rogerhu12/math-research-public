"""One explicit interior position and one fixed meridian metric for the returned 2a4c sphere."""
from fractions import Fraction
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline, BPoly

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
KEY=('X','Xt','Xu','Xtt','Xtu','Xuu')


def dot(a,b):
    return np.sum(a*b,axis=-1)


def step(t,a,b):
    w=b-a;x=np.clip((np.asarray(t)-a)/w,0,1)
    return np.stack((x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2/w,60*x*(1-x)*(1-2*x)/w**2))


def blend(A,B,f):
    # f = weight, t derivative, tt derivative; all angles use the same collar.
    d=B-A;w,wt,wtt=f[...,None];J=A+w*d
    J[1]+=wt*d[0];J[3]+=2*wt*d[1]+wtt*d[0];J[4]+=wt*d[2]
    return J


def compress(J,start,limit):
    X=J[0];r=np.linalg.norm(X,axis=-1);k=r>start
    if not np.any(k):return J
    out=J.copy();Q=J[:,k];z=Q[0];rr=r[k];gap=limit-start
    v=(rr-start)/gap;a=(1+v**4)**(-.25);rho=start+gap*v*a
    f=rho/rr;f1=(a**5-f)/rr;f2=(-5*v**3*a**9/gap-2*f1)/rr
    rt=dot(z,Q[1])/rr;ru=dot(z,Q[2])/rr
    out[0,k]=f[:,None]*z
    for j,b in ((1,rt),(2,ru)):out[j,k]=f[:,None]*Q[j]+(f1*b)[:,None]*z
    for i,j,n,b,c in ((1,1,3,rt,rt),(1,2,4,rt,ru),(2,2,5,ru,ru)):
        dd=(dot(Q[i],Q[j])+dot(z,Q[n])-b*c)/rr
        out[n,k]=f[:,None]*Q[n]+(f1*b)[:,None]*Q[j]+(f1*c)[:,None]*Q[i]+(f1*dd+f2*b*c)[:,None]*z
    return out


def phase(u,k,j,sine):
    h=u[...,None]*k+j*np.pi/2
    return (np.sin(h) if sine else np.cos(h))*k**j


class Atlas:
    """A single Hermite-by-Fourier position on the open active region, with two overlap strips."""
    def __init__(self,groups,op):
        self.op=op;self.edges=np.asarray(op['position_edges'])
        a,b,c,d=self.edges
        if not a<b<c<d:raise ValueError('Unordered overlaps')
        M=op['harmonics'];self.freq=(1+2*np.arange(M),1+2*np.arange(M),2*np.arange(M+1))
        eligible=[]
        for i,g in enumerate(groups):
            t=g['t'];ids=np.flatnonzero((t>=a-.04)&(t<=d+.04))
            if len(ids)<8 or len(g['u'])<4*M+4:continue
            order=ids[np.argsort(t[ids])];ts=t[order]
            if ts[0]>a or ts[-1]<d:continue
            # Avoid near-coincident old stations before Hermite division by their separation.
            keep=[order[0]]
            for j in order[1:]:
                if t[j]-t[keep[-1]]>=op['minimum_knot_gap']:keep.append(j)
            if t[keep[-1]]<d:continue
            ts=t[keep];eligible.append((max(np.diff(ts)),i,np.asarray(keep)))
        if not eligible:raise ValueError('No single old full layout spans the new open atlas')
        _,self.chart,indices=min(eligible,key=lambda a:(a[0],a[1]));g=groups[self.chart];self.t=g['t'][indices].copy()
        self.polys=[];self.coeff=[]
        for axis,k in enumerate(self.freq):
            rows=[]
            for i in indices:
                u=g['theta'][i];A=phase(u,k,0,axis==1);B=g['J'][[0,1,3],i,:,axis].T
                q,_,rank,_=np.linalg.lstsq(A,B,rcond=1.e-12)
                if rank!=len(k):raise ValueError('Angular primary trace lost rank')
                rows.append(q.T)
            values=np.asarray(rows);self.coeff.append(values)
            self.polys.append(BPoly.from_derivatives(self.t,values))
        self.lower,self.upper=op['inner_clip_start'],op['inner_clip_limit']
        self.radius=float(Fraction(op['parent_D_upper'])/2)
        if not 0<self.lower<self.upper<self.radius:raise ValueError('Insufficient spatial ball')
        self.room=self.radius-self.upper-5.e-13
        if Fraction.from_float(self.room)+Fraction.from_float(self.upper)>=Fraction(op['parent_D_upper'])/2:
            raise ValueError('Uniform correction reserve exceeds the true parent sphere')

    def inside(self,t,u):
        t,u=np.broadcast_arrays(t,u);shape=t.shape;t=t.ravel();u=u.ravel();Y=np.empty((6,len(t),3))
        if t.min()<self.t[0]-1.e-13 or t.max()>self.t[-1]+1.e-13:raise ValueError('Interior atlas evaluated past its span')
        for lo in range(0,len(t),1024):
            ix=slice(lo,min(len(t),lo+1024))
            for axis,(k,p) in enumerate(zip(self.freq,self.polys,strict=True)):
                C=[p(t[ix],nu=j) for j in range(3)]
                F=[phase(u[ix],k,j,axis==1) for j in range(3)]
                for n,(i,j) in enumerate(ORD):Y[n,ix,axis]=np.einsum('ij,ij->i',C[i],F[j])
        return compress(Y,self.lower,self.upper).reshape(6,*shape,3)

    def originals(self,g):
        t=np.broadcast_to(g['t'][:,None],g['theta'].shape)
        J=g['J'].copy();a,b,c,d=self.edges;take=(t>a)&(t<d)
        if not take.any():return J
        X=self.inside(t[take],g['theta'][take]);old=J[:,take]
        left=step(t[take],a,b);right=step(t[take],c,d)
        # These two derivative supports are disjoint.
        f=left-right
        J[:,take]=blend(old,X,f)
        return J


class NegativeRadius:
    """The original .15 shoulder metric at the left join, by its one-dimensional primitive."""
    def __init__(self,T,peak):
        self.T,self.peak=T,peak
        self.edges=np.array([0.,.045,.09,.91,1.]);self.dx=np.diff(self.edges)
        y=Polynomial([0,1]);S=Polynomial([0,0,0,0,35,-84,70,-20])
        self.law=[(y/2)**2,(1-S)*((1+y)/2)**2+S,Polynomial([1]),1-S]
        self.gate=[Polynomial([0]),S,Polynomial([1]),Polynomial([1])]
        self.integr=[q.integ(lbnd=0.) for q in self.law]
        self.sum=np.r_[0,np.cumsum([h*p(1.) for h,p in zip(self.dx,self.integr,strict=True)])]
        self.nodes,self.weights=leggauss(48);self.pbase=[1.]
        for j,h in enumerate(self.dx):self.pbase.append(self.pbase[-1]+self.T*h*self.intv(j,1.))

    def vel(self,j,z):
        y=self.peak*(self.sum[j]+self.dx[j]*self.integr[j](z))/self.sum[-1];g=self.gate[j](z)
        return .21*(y+g*(np.sin(y)-y))

    def intv(self,j,z):
        return z/2*(self.weights@self.vel(j,z*(1+self.nodes)/2))

    def at(self,t):
        t=np.asarray(t);x=np.maximum(t,0.)/self.T
        if x.max()>1+1.e-13:raise ValueError('Past fixed negative meridian')
        o=np.empty(t.size)
        for i,raw in enumerate(x.ravel()):
            j=min(np.searchsorted(self.edges[1:],raw,side='right'),3);z=(raw-self.edges[j])/self.dx[j]
            o[i]=self.pbase[j]+self.T*self.dx[j]*self.intv(j,z)
        return o.reshape(t.shape)


class Reference:
    """C2 shared metric on every open chart, stored once and frozen during all trials."""
    def __init__(self,t,speeds,disks,op):
        self.op=op;self.disk=disks;self.neg=NegativeRadius(*op['negative_controls'])
        a,b=op['reference_range'];knots=np.r_[[a]*4,op['reference_knots'],[b]*4]
        if not np.all(np.diff(knots)>=0):raise ValueError('Unsorted reference knots')
        n=len(knots)-4;b0=BSpline(knots,np.eye(n),3)
        use=(t>=a)&(t<=b);ts=t[use];w=np.sqrt(np.maximum(1e-8,np.gradient(ts)))
        B=w[:,None]*b0(ts);D2=np.diff(np.eye(n),n=2,axis=0)
        C=np.linalg.lstsq(np.vstack((B,op['profile_fairness']*D2)),
            np.vstack((w[:,None]*speeds[use],np.zeros((n-2,2)))),rcond=1e-12)[0]
        self.coeff=np.maximum(C,op['speed_floor']);self.knots=knots
        self.spline=BSpline(knots,self.coeff,3,extrapolate=False)
        # The finite metric is defined by the stored dyadic spline coefficients.
        # Differentiate those exact coefficients, then round each upper bound out.
        rat=Fraction.from_float;kt=[rat(float(x)) for x in knots]
        control=[[rat(float(x)) for x in row] for row in self.coeff];self.bounds=[];self.bound_fractions=[]
        for degree in (3,2):
            control=[[degree*(hi-lo)/(kt[i+degree+1]-kt[i+1]) for lo,hi in zip(v,q,strict=True)]
                     for i,(v,q) in enumerate(zip(control[:-1],control[1:],strict=True))]
            kt=kt[1:-1];upper=[max(abs(row[j]) for row in control) for j in range(2)]
            self.bound_fractions.append([str(x) for x in upper])
            self.bounds.append([np.nextafter(float(x),np.inf) for x in upper])
        self.bounds=np.asarray(self.bounds)
        w0,w1,w2,w3=op['reference_blends']
        if not a<=w0<w1<w2<w3<=b or w1>=self.neg.T:raise ValueError('Misplaced donor overlap')
        self.left=w1;self.right=w2

    def polar_radius(self,t):
        shape=t.shape;ss=self.op['pole_time']-t.ravel()
        s,ds,dds=self.disk._arc_jets(ss)
        C=self.disk.poly(s);k=self.disk.harm
        # C is the single-sided amplitude of Re sum C_k exp(iku); true ring mean by Parseval.
        measured=np.sqrt(.5*np.sum((k[None,:,None]*abs(C))**2,axis=(1,2)))
        # A true geodesic polar origin needs p(0)=0, p'(0)=1 and a smooth odd germ.
        # Fix its round metric independently of roundoff or small stretch in the spatial disk.
        curv=np.asarray(self.disk.polar).reshape(-1)
        K=float(np.prod(curv))
        ra,rb=self.op['polar_open_and_blend_radii']
        if len(curv)!=2 or not (K>0 and 0<ra<rb and rb*np.sqrt(K)<np.pi/2):
            raise ValueError('Invalid specified positive polar germ')
        omega=np.sqrt(K)
        smooth=np.sin(omega*ss)/omega
        wt=step(ss,ra,rb)[0]
        return ((1-wt)*smooth+wt*measured).reshape(shape)

    def at(self,t):
        t=np.asarray(t);shape=t.shape;t=t.ravel();v0,v1,v2,v3=self.op['reference_blends']
        H=self.spline(np.clip(t,self.op['reference_range'][0],self.op['reference_range'][1]))
        left=t<v1
        if left.any():
            p=self.neg.at(t[left]);f=step(t[left],v0,v1)[0,None].T
            H[left]=(1-f)*np.column_stack((np.ones(len(p)),p))+f*H[left]
        right=t>v2
        if right.any():
            p=self.polar_radius(t[right]);f=step(t[right],v2,v3)[0,None].T
            H[right]=(1-f)*H[right]+f*np.column_stack((np.ones(len(p)),p))
        return H.reshape(*shape,2)

    def interior(self,t,nu=0):
        t=np.asarray(t)
        if t.min()<self.left or t.max()>self.right:raise ValueError('Warp entered a donor blend')
        return self.spline(t,nu=nu)
