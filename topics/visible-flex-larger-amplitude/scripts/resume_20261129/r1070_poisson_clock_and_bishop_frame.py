"""Fixed Poisson measure and one finite C2 quaternion frame for the R1067 joint."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly, CubicSpline
from scipy.signal import fftconvolve
from scipy.special import roots_legendre
from r1036_wide_sphere_geometry import prod, pure, zrot, qmat

A, B, WIDTH = 1.02, 4.65, 3.63
M, SOURCE = .24, .45
TAU = 2*np.pi

def poisson_moments(count, potential_order, terms, source_count):
    c = M*M/16
    q = 2*np.sqrt(SOURCE)
    x, w = roots_legendre(source_count)
    x = -1+q*np.exp(.25j*np.pi*x)
    w = .5*w
    degree = 4*potential_order+3
    potential = np.zeros((degree+1,degree+1))
    from math import comb
    for k in range(potential_order+1):
        n = 4*k+3
        col = np.asarray([comb(n,i) for i in range(n+1)],float)
        potential[:n+1,:n+1] += 48*c**2*(k+1)*c**(2*k)*np.outer(col,col)
    n = count+1+terms*(degree+1)
    powers = x[None,:]**np.arange(n)[:,None]
    table = (powers.real*w)@powers.real.T+(powers.imag*w)@powers.imag.T
    moments = table[:count+1,0].copy()
    for _ in range(terms):
        index = np.arange(len(table)-1)
        d = index[:,None]-index[None,:]
        normal = table[np.maximum(d,0),np.maximum(-d,0)]
        green = (table[1:,1:]-normal)/(4*(index[:,None]+1)*(index[None,:]+1))
        table = fftconvolve(green,potential[::-1,::-1],mode="valid")
        moments += table[:count+1,0]
    return moments


class Donor:
    def __init__(self, settings):
        self.settings = dict(settings)
        moments=poisson_moments(settings["moments"],settings["potential_order"],
                                settings["neumann_terms"],settings["source_quadrature"])
        n=settings["clock_samples"]
        t=TAU*np.arange(n)/n
        series=np.zeros(n//2+1,complex)
        series[:len(moments)]=moments
        killed=np.fft.irfft(series,n=n)*n/TAU
        w=M*(1+np.exp(1j*t))**2/4
        lratio=np.sqrt((1+(SOURCE*M)**2)/(1-(SOURCE*M)**2)*
                       (1-abs(w)**2)/(1+abs(w)**2))
        density=killed*lratio
        self.mass=float(TAU*density.mean())
        density/=self.mass
        if not np.all(np.isfinite(density)) or density.min()<=0:
            raise ArithmeticError("nonpositive finite physical Poisson density")
        # An actual periodic positive-density spline, with its own true primitive
        # and bracketed inverse. The knot values come from the same Neumann source.
        half=n//2
        theta=np.linspace(-np.pi,np.pi,n+1)
        density=np.r_[density[half:],density[:half+1]]
        density[-1]=density[0]
        cs=CubicSpline(theta,density,bc_type="periodic")
        anti=cs.antiderivative()
        self.normal=float(anti(np.pi)-anti(-np.pi))
        self.dens=cs
        self.anti=anti
        self.theta=theta
        self.rad=A+WIDTH*(anti(theta)-anti(-np.pi))/self.normal
        self.rad[0],self.rad[-1]=A,B
        if np.any(np.diff(self.rad)<=0):
            raise ArithmeticError("non-increasing finite Poisson abscissae")
        # Global lower bound on every *cubic* density, using its derivative extrema.
        extremizers=cs.derivative().roots(discontinuity=False,extrapolate=False)
        points=np.r_[theta,extremizers[np.isfinite(extremizers)]]
        self.density_min=float(np.min(cs(points))/self.normal)
        if self.density_min<=0:
            raise ArithmeticError("physical angular clock lost positivity inside a cubic")
        knots=np.linspace(A,B,settings["frame_knots"])
        def ode(r,quat):
            om,_=self.omega(r)
            return .5*prod(quat,pure(om))
        sol=solve_ivp(ode,(B,A),[1.,0.,0.,0.],t_eval=knots[::-1],method="DOP853",
                      rtol=3.e-14,atol=7.e-16,max_step=.016)
        if not sol.success or len(sol.t)!=len(knots):
            raise ArithmeticError("whole physical Bishop integration failed: "+sol.message)
        quat=sol.y[:,::-1].T.copy()
        quat/=np.linalg.norm(quat,axis=-1,keepdims=True)
        om,dom=self.omega(knots)
        qr=.5*prod(quat,pure(om))
        qrr=.5*(prod(qr,pure(om))+prod(quat,pure(dom)))
        self.poly=BPoly.from_derivatives(knots,list(zip(quat,qr,qrr)))
        self.coeff=np.asarray(self.poly.c).copy()
        self.frame_count=len(knots)
        self.inner=self.frame(A)[0]
        self.tilt=float(np.arccos(np.clip(self.inner[2,2],-1,1)))
        self.moments=moments

    def inverse(self,r):
        r=np.asarray(r,float)
        i=np.clip(np.searchsorted(self.rad,r,side="right")-1,0,len(self.rad)-2)
        lo=self.theta[i].copy();hi=self.theta[i+1].copy()
        t=lo+(hi-lo)*(r-self.rad[i])/(self.rad[i+1]-self.rad[i])
        for _ in range(46):
            err=A+WIDTH*(self.anti(t)-self.anti(-np.pi))/self.normal-r
            if np.max(abs(err),initial=0.)<4e-15:
                break
            done=abs(err)<4e-15
            lo=np.where((err<0)&~done,t,lo);hi=np.where((err>0)&~done,t,hi)
            trial=t-err*self.normal/(WIDTH*self.dens(t))
            t=np.where(done,t,np.where((trial>lo)&(trial<hi),trial,(lo+hi)/2))
        return np.where(r<=A,-np.pi,np.where(r>=B,np.pi,t))

    def omega(self,r):
        r=np.asarray(r,float);t=self.inverse(r);z=np.exp(1j*t)
        w=M*(1+z)**2/4;dw=.5j*M*(1+z)*z
        h=1-abs(w)**2
        u=2*w/h;ut=2*dw/h+4*w*np.real(np.conj(w)*dw)/h**2
        ur=ut*self.normal/(WIDTH*self.dens(t))
        u=np.where((r<=A)|(r>=B),0.,u);ur=np.where((r<=A)|(r>=B),0.,ur)
        om=np.stack((u.real,u.imag,np.zeros_like(r)),-1)/r[...,None]
        dom=(np.stack((ur.real,ur.imag,np.zeros_like(r)),-1)-om)/r[...,None]
        return om,dom

    def frame(self,r):
        r=np.asarray(r,float);q=self.poly(r);qr=self.poly(r,1);qrr=self.poly(r,2)
        length=np.linalg.norm(q,axis=-1,keepdims=True)
        unit=q/length
        a=np.sum(unit*qr,axis=-1,keepdims=True)
        first=(qr-a*unit)/length
        b=np.sum(first*qr+unit*qrr,axis=-1,keepdims=True)
        second=(qrr-b*unit-2*a*first)/length
        return qmat(unit,first,second)

    def inner_frame(self,phase):
        q=zrot(float(phase))
        return q@self.inner@q.T
