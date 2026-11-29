"""Scalar curvature source, complete RK development and a single C2 finite cylinder chart."""
import numpy as np
from scipy.interpolate import BPoly,CubicSpline
from scipy.special import comb
from scipy.optimize import brentq
from r888_displaced_oval_and_true_offset_cap import (
    named_angle,A,B,ASYM,OFFSET,ONSET,END,RISE,RIM,D0)
from r891_separator_support_and_whole_radial_target import base_clock

TAU=2*np.pi
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def nodes(n):
    first=brentq(lambda u:base_clock(u)[0]-ONSET,0,1,xtol=5e-16)
    trim=brentq(lambda u:base_clock(u)[3]-1,0,1,xtol=5e-16)
    # Common cuts at both physical source changes; dense cells through the physical turn.
    return np.unique(np.r_[np.linspace(0,first,5),np.linspace(first,trim,n+1),
                           np.linspace(trim,1,2*n+1),np.linspace(.985,1,9),7/8,31/32])


def mark(theta,order=0):
    if not order:return named_angle(theta)
    s=np.sin(theta);c=np.cos(theta);h=np.sqrt(A*A*c*c+B*B*s*s)
    er=A*A*B*B/h**3
    if order==1:return (OFFSET+er-8*ASYM*np.cos(3*theta))/D0
    return (-3*er*(B*B-A*A)*s*c/(h*h)+24*ASYM*np.sin(3*theta))/D0


def lift_shape(sh,grid,ang):
    return sh.sampled(np.asarray(grid)[:,None],np.asarray(ang)[None,:])


def stage(target,state,frame):
    S,P,X=state.T
    D,dp,K=target.values(S)
    c=np.cos(X);s=np.sin(X)
    m=c*frame["b1"]+s*frame["c1"]
    n=(-s*frame["b1"]+c*frame["c1"])/D
    return np.stack((m,n,dp*n),axis=-1)


def hermite(u,order):
    from numpy.polynomial import Polynomial
    polys=(Polynomial([0,0,0,10,-15,6]),Polynomial([0,0,0,-4,7,-3]),
           Polynomial([0,0,0,.5,-1,.5]))
    # Evaluate near each stop in its own small distance.  All change-of-basis
    # constants here are small exact integers or half-integers.
    u=np.asarray(u)
    flip=Polynomial([1.,-1.])
    return np.stack([np.where(u<=.5,p.deriv(order)(u),p.deriv(order)(flip)(1-u))
                     for p in polys],axis=-1)


class HardClock:
    """The real clock is specified by four endpoint derivatives and its exact integral.

    Interior equal Bernstein speeds are defined by this one affine formula.
    Only evaluations and the separate numerical floor are rounded.
    """
    def __init__(self,ell):
        self.ell=ell
        _,a0,ap0,_,_,_=base_clock(0.)
        _,_,_,_,yp,ypp=base_clock(1.)
        s1=-.35*yp;s11=-.35*ypp-6*END*OFFSET/.35*yp**2
        self.ends=np.array([[0.,a0,ap0],[ell,s1,s11]])
        n=24;left=[a0,a0+ap0/n];right=[s1-s11/n,s1]
        mid=((n+1)*ell-sum(left+right))/(n-3)
        self.speed=np.asarray(left+[mid]*(n-3)+right)
        if self.speed.min()<=0:raise ValueError("positive endpoint arclength clock failed")
        # Real primitive controls are the partial sums divided by n+1; their
        # last member is identically ell. Preserve that identity in evaluation.
        ctrl=np.r_[0.,np.cumsum(self.speed)/(n+1)]
        ctrl[-1]=ell
        self.poly=BPoly(ctrl[:,None],np.array([0.,1.]))

    def __call__(self,u,nu=0):
        val=self.poly(u,nu=nu)
        return np.where(u==0,self.ends[0,nu],np.where(u==1,self.ends[1,nu],val))


def baseline(ell):
    clock=HardClock(ell)
    return clock,clock.speed


def base_field(ell,clock,u,ang,i,j):
    u,ang=np.broadcast_arrays(u,ang)
    S=clock(u,nu=i) if j==0 else np.zeros_like(u)
    f=hermite(u,i)[...,0]
    th=(ang if j==0 else float(j==1))
    M=mark(ang,j)
    P=(M if i==0 else 0.)+f*(th-M)
    return np.stack(np.broadcast_arrays(S,P),axis=-1)


def integrate(sh,target,n,nang):
    if nang%2!=1:raise ValueError("odd real Fourier grid required")
    grid=nodes(n);theta=TAU*np.arange(nang)/nang;mid=(grid[1:]+grid[:-1])/2
    f=lift_shape(sh,grid,theta);fm=lift_shape(sh,mid,theta)
    def row(d,i):return {k:d[k][i] for k in ("b1","c1")}
    start=np.stack((np.zeros_like(theta),mark(theta),np.zeros_like(theta)),axis=-1)
    out=[start];slopes=[]
    for i,h in enumerate(np.diff(grid)):
        y=out[-1];left=row(f,i);right=row(f,i+1);middle=row(fm,i)
        k1=stage(target,y,left);k2=stage(target,y+h*k1/2,middle)
        k3=stage(target,y+h*k2/2,middle);k4=stage(target,y+h*k3,right)
        out.append(y+h*(k1+2*k2+2*k3+k4)/6);slopes.append(k1)
    Y=np.array(out);slopes=np.array(slopes+[stage(target,Y[-1],row(f,-1))])
    if not np.isfinite(Y).all():raise ValueError("nonfinite developed coordinate")
    # A piecewise quintic C2 interpolant. Interior slopes are RK vector fields;
    # second derivatives are the derivatives of one shared cubic through those slopes.
    acc=CubicSpline(grid,slopes,axis=0)(grid,1)
    clock,speed=baseline(target.length)
    arrays=[]
    for i,vec in enumerate((Y,slopes,acc)):
        arrays.append(vec[...,:2]-base_field(target.length,clock,grid[:,None],theta[None,:],i,0))
    start_jets=np.array([z[0] for z in arrays]);end_jets=np.array([z[-1] for z in arrays])
    # Literal interpolation controls rather than ideal ODE derivatives at the rims.
    # Lift both boundary defects with compactly specified degree-five Hermite data.
    corrected=[]
    for i,vec in enumerate(arrays):
        left=hermite(1-grid,i)*(-1)**i
        for j in range(3):left[:,j]*=(-1)**j
        right=hermite(grid,i)
        c=vec-np.einsum("uj,jad->uad",left,start_jets)-np.einsum("uj,jad->uad",right,end_jets)
        c[[0,-1]]=0.
        corrected.append(c)
    # Each knot has one shared stored Fourier series for each true 0/1/2 radial
    # derivative.  Adjacent cells evaluate these very same data. No independent
    # Bernstein/FFT endpoint rounding defines a second spatial representation.
    shared=np.fft.fft(np.asarray(corrected),axis=2)/nang
    val,first,second=shared;h=np.diff(grid)[:,None,None]
    ft=np.stack((val[:-1],val[:-1]+h*first[:-1]/5,
        val[:-1]+2*h*first[:-1]/5+h*h*second[:-1]/20,
        val[1:]-2*h*first[1:]/5+h*h*second[1:]/20,
        val[1:]-h*first[1:]/5,val[1:]))
    D,Dp,K=target.values(Y[...,0])
    freq=np.fft.fftfreq(nang,1/nang)
    rel=Y.copy();rel[...,1]-=mark(theta)
    yt=np.fft.ifft(np.fft.fft(rel,axis=1)*(1j*freq[None,:,None]),axis=1).real
    yt[...,1]+=mark(theta,1)
    co=np.cos(Y[...,2]);si=np.sin(Y[...,2])
    E=yt[...,0]-(co*f["b2"]+si*f["c2"])
    F=D*yt[...,1]-(-si*f["b2"]+co*f["c2"])
    G=yt[...,2]+f["p"]-Dp*yt[...,1]
    g=f["p_u"]+K*f["mu"]
    return dict(grid=grid,theta=theta,real_knots=Y,first=slopes,second=acc,
                start_defects=start_jets,end_defects=end_jets,coeff=ft,shared_knot_jets=shared,
                flat_target_speed=speed,curvature_density=g,gauss_integrals=np.trapezoid(K*f["mu"],grid,axis=0),
                transverse_defects=np.stack((E,F,G),axis=-1),
                maximum_sampled_coframe_distortion=float(np.max(np.hypot(E,F)*f["V"]/f["mu"])),
                world_nodes=f,minimum_mu=float(np.min(f["mu"])),length=float(target.length))


class Chart:
    def __init__(self,rec,blend=1.):
        self.grid=rec["grid"];self.coeff=rec["coeff"];self.shared=rec["shared_knot_jets"];self.blend=blend
        self.freq=np.fft.fftfreq(self.coeff.shape[2],1/self.coeff.shape[2])
        self.length=rec["length"]
        self.speed=rec["flat_target_speed"]
        self.clock=HardClock(self.length)
        self.deriv=[self.coeff]
        for i in range(2):
            a=self.deriv[-1]
            self.deriv.append((len(a)-1)*np.diff(a,axis=0)/np.diff(self.grid)[None,:,None,None])

    def parts(self,u,theta,orders):
        u,theta=np.broadcast_arrays(u,theta);shape=u.shape
        x=u.ravel();theta=theta.ravel()
        j=np.minimum(len(self.grid)-2,np.maximum(0,np.searchsorted(self.grid,x,side="right")-1))
        z=(x-self.grid[j])/(self.grid[j+1]-self.grid[j])
        phase=np.exp(1j*theta[:,None]*self.freq)
        result=[]
        for i,a in orders:
            h=self.grid[j+1]-self.grid[j]
            left=hermite(1-z,i)*(-1)**i;right=hermite(z,i)
            tmp=0.
            for order in range(3):
                scale=h**(order-i)
                tmp=tmp+(((-1)**order*scale*left[:,order])[:,None,None]*self.shared[order,j]+
                         (scale*right[:,order])[:,None,None]*self.shared[order,j+1])
            val=np.einsum("nm,nmd->nd",phase*(1j*self.freq)**a,tmp).real
            result.append((base_field(self.length,self.clock,x,theta,i,a)+self.blend*val).reshape(shape+(2,)))
        return result

    def lower_bounds(self):
        # Bernstein convex hulls in u and the sum of absolute Fourier coefficients in theta.
        # Arithmetic is binary64 and its outward roundoff remains unvalidated.
        x=self.deriv[0];k=self.freq[None,None,:,None]
        bound=lambda a:np.max(np.sum(abs(a),axis=2),axis=(0,1))*self.blend
        su,pu=bound(self.deriv[1]);sa,pa=bound(k*x)
        pmin=min(1.,(OFFSET+B*B/A-8*ASYM)/D0)
        pmax=max(1.,(OFFSET+A*A/B+8*ASYM)/D0)
        mark_error=np.pi*max(abs(1-pmin),abs(pmax-1))
        slope=np.min(self.speed)-su
        angular=pmin-pa
        det=slope*angular-sa*(1.875*mark_error+pu) if slope>0 and angular>0 else -1.e300
        return dict(radial=float(slope),angular=float(angular),det=float(det),
                    conversion_and_roundoff_certified=False)
