"""Periodic Galerkin transfer for the R788 central cylinder.

The returned field is a real Fourier series in angle and an explicitly defined
piecewise quintic in material x. Its six jets are those of that physical field.
The independently transported frame is not used to replace its angular Gram.
"""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
import r781_round_three_lobe_spatial_rings as reference


def project(values, n):
    old=len(values)
    if old==n:return np.asarray(values)
    result=np.zeros((n//2+1,)+values.shape[1:],complex)
    source=np.fft.rfft(values,axis=0)/old
    count=min(len(source),len(result));result[:count]=source[:count]
    return np.fft.irfft(result*n,n=n,axis=0)


def angular(values, degree=1):
    n=len(values);freq=np.arange(n//2+1).reshape((-1,)+(1,)*(values.ndim-1))
    return np.fft.irfft((1j*freq)**degree*np.fft.rfft(values,axis=0),n=n,axis=0)


def primitive(values):
    n=len(values);coeff=np.fft.rfft(values,axis=0)
    f=np.arange(1,len(coeff)).reshape((-1,)+(1,)*(values.ndim-1))
    coeff[1:]/=1j*f;coeff[0]=0.
    return np.fft.irfft(coeff,n=n,axis=0)


def polar_frame(theta):
    nr=np.stack((np.cos(theta),np.zeros_like(theta),np.sin(theta)),axis=-1)
    gt=np.stack((-np.sin(theta),np.zeros_like(theta),np.cos(theta)),axis=-1)
    ey=np.array([0.,1.,0.])
    return nr,gt,ey


def initial(theta, epsilon, harmonic):
    nr,gt,ey=polar_frame(theta)
    h=epsilon*np.cos(harmonic*theta)
    dh=-harmonic*epsilon*np.sin(harmonic*theta);h2=-harmonic**2*h
    ch,sh=np.cos(h),np.sin(h);small=-2*np.sin(h/2)**2
    delta=dh**2-sh**2;sqrt=np.sqrt(1.+delta)
    Berr=-reference.R*delta/(sqrt*(1.+sqrt))
    p=-(ch**2*sh+ch*h2+2*dh**2*sh)/sqrt**3
    DG=small[:,None]*gt+sh[:,None]*ey
    G=gt+DG
    U=-sh[:,None]*gt+ch[:,None]*ey
    # n=(-ch*n_rad+h' U)/sqrt, with the zero-perturbation value -n_rad.
    inv_change=-delta/(sqrt*(1.+sqrt))
    dn=(-small/sqrt-inv_change)[:,None]*nr+(dh/sqrt)[:,None]*U
    n=-nr+dn
    DE=-np.cross(DG,-nr)-np.cross(gt,dn)-np.cross(DG,dn)
    dF=reference.R*primitive(DG)
    return np.column_stack((p,(2.25/reference.R)*Berr,DE,DG,dn,dF))


def stations(subdivisions):
    H=reference.HALF;ell=reference.ELL;edge=ell*reference.ROUND
    local=np.array([0.,edge,ell-edge,ell,H-ell,H-ell+edge,H-edge])
    # Generate each rational half-wave boundary only once before subdivision.
    # Two floating representations of the same j/6 must not create a zero-width cell.
    knots=np.r_[np.concatenate([j*H+local for j in range(6)]),1.]
    rows=[np.linspace(a,b,subdivisions,endpoint=False) for a,b in zip(knots[:-1],knots[1:])]
    return np.r_[np.concatenate(rows),1.]


class TransferFailure(RuntimeError):
    def __init__(self, message, partial):
        super().__init__(message)
        self.partial=partial


class PeriodicCentralTransfer:
    def __init__(self, epsilon, *, harmonic=2, modes=8, subdivisions=3, order=20,
                 rtol=2.e-9, atol=1.e-14, max_step=.003, denominator_floor=.04):
        if modes<2*harmonic+1 or int(modes)!=modes or subdivisions<1:
            raise ValueError("insufficient or invalid angular/material discretization")
        self.n=2*int(modes)+1
        self.padded=4*int(modes)+1
        self.theta=2*np.pi*np.arange(self.padded)/self.padded
        self.nr,self.gt,self.ey=polar_frame(self.theta)
        self.order=order
        active_n=8*int(modes)+1
        value=project(initial(2*np.pi*np.arange(active_n)/active_n,epsilon,harmonic),self.n)
        knots=stations(subdivisions)
        self.history=[]
        self.evaluations=0
        self.denominator_floor=float(denominator_floor)
        self.min_B=np.inf
        self._samples=[(1.,value.copy())]
        for upper,lower in zip(knots[:0:-1],knots[-2::-1]):
            def pinch(x,y):
                a,q,b,K,s,d,B0=self.geometry(x)
                wide=project(y.reshape(self.n,14),self.padded)
                return np.min(B0+wide[:,1]/d)-self.denominator_floor
            pinch.terminal=True;pinch.direction=0
            try:
                result=solve_ivp(self.rhs,(upper,lower),value.ravel(),method="DOP853",
                     rtol=rtol,atol=atol,max_step=min(max_step,upper-lower),events=pinch)
            except (FloatingPointError,ValueError,OverflowError) as err:
                raise TransferFailure(str(err),dict(last_completed_x=float(upper),
                    nfev=self.evaluations,min_trial_B=float(self.min_B))) from err
            self.evaluations+=int(result.nfev)
            if not result.success or result.t[-1]>lower+1.e-12:
                raise TransferFailure(result.message,dict(last_completed_x=float(upper),
                    last_integrated_x=float(result.t[-1]),nfev=self.evaluations,min_trial_B=float(self.min_B)))
            value=result.y[:,-1].reshape(self.n,14)
            self._samples.append((float(lower),value.copy()))
            self.history.append([float(lower),int(result.nfev),float(np.max(np.abs(value[:,:2])))])
        data=[]
        for x,v in reversed(self._samples):
            rhs=self.rhs(x,v.ravel()).reshape(self.n,14)
            # Project the physical position and both actual axial derivatives at the knot.
            # The resulting quintic representation is independently differentiated below.
            data.append(np.stack([np.fft.rfft(w,axis=0)/self.n for w in
                        (v[:,11:14],v[:,2:5],rhs[:,2:5])]))
        self.curve=BPoly.from_derivatives(knots,data,extrapolate=False)
        self.first=self.curve.derivative(1);self.second=self.curve.derivative(2)


    @lru_cache(maxsize=8192)
    def geometry(self,x):
        h,hp,_=reference.wave(np.array([float(x)]));q=float(.6*h[0]);qp=float(.6*hp[0])
        # The exact initial radius is evaluated by the same phase-zero R781 quadrature.
        f=reference.chart_jet("cylinder",np.array([0.]),np.array([x-.5]),0.,self.order)
        a=float(f[0,0,0]);co=np.cos(q)
        return a,q,-np.sin(q)/a,qp*co/a,a*co/reference.R,2.25*co**3/a,a/co


    def rhs(self,x,y):
        v=project(y.reshape(self.n,14),self.padded)
        a,q,b,K,s,d,B0=self.geometry(x);cq,sq=np.cos(q),np.sin(q)
        P,D=v[:,0],v[:,1]
        p=P/s;err=D/d;B=B0+err
        self.min_B=min(self.min_B,float(np.min(B)))
        if np.any(np.abs(B)<1.e-10):
            raise FloatingPointError("working Gauss-Codazzi reciprocal curvature reached zero")
        ang=angular(v[:,:2]);pp,dd=ang[:,0],ang[:,1]
        p_rhs=(p*pp+K*B*s/d*dd)/a-b*P*(p*p+K*(2*B0*err+err*err))
        D_rhs=(-B*d/s*pp+p*dd)/a-b*d*(p*p*B+K*(3*B0*err*err+err**3))
        oldE=-sq*self.nr+cq*self.ey;oldn=-cq*self.nr-sq*self.ey
        de,dg,dn,df=v[:,2:5],v[:,5:8],v[:,8:11],v[:,11:14]
        T=p/B;deltaL=p*p/B+K*err;L=deltaL+K*B0
        ex=deltaL[:,None]*oldn+L[:,None]*dn
        gx=T[:,None]*(oldn+dn)
        nx=-deltaL[:,None]*oldE-L[:,None]*de-T[:,None]*(self.gt+dg)
        out=np.column_stack((p_rhs,D_rhs,ex,gx,nx,de))
        if not np.all(np.isfinite(out)):
            raise FloatingPointError("nonfinite working periodic right-hand side")
        return project(out,self.n).ravel()


    def chart_jet(self,e,v):
        aa,bb=np.broadcast_arrays(np.asarray(e,float),np.asarray(v,float))
        x=bb.ravel()+.5;t=aa.ravel()/reference.R
        vals=self.curve(x);dx=self.first(x);dxx=self.second(x)
        k=np.arange(vals.shape[1]);phase=np.exp(1j*t[:,None]*k[None,:])
        weight=(2.-(k==0))*phase
        def ev(c,ord):
            return np.real(np.einsum("nk,nkd->nd",weight*(1j*k/reference.R)**ord,c))
        change=np.stack((ev(vals,0),ev(vals,1),ev(dx,0),ev(vals,2),ev(dx,1),ev(dxx,0)),axis=1)
        result=reference.chart_jet("cylinder",aa.ravel(),bb.ravel(),0.,self.order)+change
        return result.reshape(aa.shape+(6,3))
