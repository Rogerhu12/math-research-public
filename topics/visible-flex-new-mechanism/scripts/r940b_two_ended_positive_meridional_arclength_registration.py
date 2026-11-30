"""One positive two-dimensional radial registration of the same R940B material, identical on both open joins."""
from functools import lru_cache
from numpy.polynomial import Polynomial
import numpy as np
from scipy.interpolate import CubicSpline

from r940b_full_latitude_length_centers_and_physical_second_derivatives import compose
from r940b_returned_vertical_spine_and_registered_equal_length_meridians import (
    L,total_length,material_integral,number,density,density_prime)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

GATES=np.array([1/32,1/8,7/8,31/32])


def normalized_arclength(t):
    return material_integral(number(t))/total_length()


def physical_coordinate(z):
    lo=np.zeros_like(z);hi=np.full_like(z,L);t=L*z
    for _ in range(12):
        value=normalized_arclength(t)-z
        left=value<0;lo=np.where(left,t,lo);hi=np.where(left,hi,t)
        nt=t-total_length()*value/density(t)
        within=(nt>=lo)&(nt<=hi)
        t=np.where(abs(value)<3e-15,t,np.where(within,nt,(lo+hi)/2))
    if np.any(abs(normalized_arclength(t)-z)>2e-12):
        raise ArithmeticError('original material arclength inverse residual')
    return t


def window(lo,hi):
    a,b,c,d=GATES
    if hi<=a or lo>=d:return Polynomial([0.])
    if lo>=b and hi<=c:return Polynomial([1.])
    y=Polynomial([(lo-a)/(b-a),(hi-lo)/(b-a)]) if hi<=b else Polynomial([(d-lo)/(d-c),-(hi-lo)/(d-c)])
    return 10*y**3-15*y**4+6*y**5


def integral(coeff,dx):
    n,deg,m=coeff.shape;I=np.zeros((n,deg+1,m),dtype=coeff.dtype)
    I[:,1:]=coeff*dx[:,None,None]/np.arange(1,deg+1)[None,:,None]
    at_end=I.sum(axis=1);I[1:,0]=np.cumsum(at_end,axis=0)[:-1]
    return I


def polyval(coeff,x):
    r=np.zeros_like(x)
    for j in reversed(range(coeff.shape[-1])):r=r*x+coeff[:,j]
    return r


def periodic(spectrum,angles,deriv):
    k=np.arange(1,spectrum.shape[-1])
    ft=np.exp(1j*angles[:,None]*k)*(1j*k)**deriv
    vals=2*np.einsum('ijm,am->iaj',spectrum[:,:,1:],ft,optimize=True).real
    if not deriv:vals+=spectrum[:,:,0].real[:,None,:]
    return vals


class RadialMap:
    # w is zero on two true open end collars. Inside its plateau the exact
    # arclength normalization would make E/m^2 constant on each fixed meridian.
    def __init__(self,knots,Q,W):
        self.z=knots;self.Q=Q;self.W=W
        self.totalW=float(W[-1].sum())
        self.dx=np.diff(knots)
        self.Qs=Q[:,1:]*np.arange(1,Q.shape[1])[None,:,None]/self.dx[:,None,None]
        self.Qss=self.Qs[:,1:]*np.arange(1,self.Qs.shape[1])[None,:,None]/self.dx[:,None,None]
        self.Ws=W[:,1:]*np.arange(1,W.shape[1])/self.dx[:,None]
        self.Wss=self.Ws[:,1:]*np.arange(1,self.Ws.shape[1])/self.dx[:,None]

    @lru_cache(maxsize=24)
    def tables(self,key):
        angles=np.frombuffer(key)
        return tuple(periodic(g,angles,n) for g,n in ((self.Q,0),(self.Q,1),(self.Q,2),
                    (self.Qs,0),(self.Qs,1),(self.Qss,0)))

    def solve(self,t,p,gain):
        if not 0<=gain<=1:raise ValueError('positive clock mixture')
        n=len(t)
        if not gain or n==0:
            J=np.broadcast_to(np.eye(2),(n,2,2)).copy()
            return t,J,np.zeros((n,2,2,2))
        if n>192 and len(np.unique(p))>150:
            parts=[self.solve(t[i:i+128],p[i:i+128],gain) for i in range(0,n,128)]
            return tuple(np.concatenate(x) for x in zip(*parts,strict=True))
        unique,j=np.unique(np.mod(p,2*np.pi),return_inverse=True)
        Q,Qp,Qpp,Qz,Qzp,Qzz=self.tables(number(unique))
        end=Q[-1].sum(axis=-1)[j];ep=Qp[-1].sum(axis=-1)[j];epp=Qpp[-1].sum(axis=-1)[j]
        if np.any(end<=0) or not np.all(np.isfinite(end)):raise ArithmeticError('nonpositive full meridional density')
        r=gain*self.totalW/end;el=ep/end
        want=normalized_arclength(t)
        def point(z):
            k=np.clip(np.searchsorted(self.z,z,side='right')-1,0,len(self.dx)-1)
            x=(z-self.z[k])/self.dx[k]
            return k,x,z-gain*polyval(self.W[k],x)+r*polyval(Q[k,j],x)
        lo=np.zeros_like(t);hi=np.ones_like(t)
        z=want.copy()
        for _ in range(18):
            k,x,val=point(z)
            positive=1-gain*polyval(self.Ws[k],x)+r*polyval(Qz[k,j],x)
            if np.any(positive<=0):raise ArithmeticError('lost positive radial map')
            f=val-want;left=f<0
            lo=np.where(left,z,lo);hi=np.where(left,hi,z)
            nz=z-f/positive
            z=np.where(abs(f)<4e-15,z,np.where((nz>=lo)&(nz<=hi),nz,(lo+hi)/2))
        outside=(want<=GATES[0])|(want>=GATES[-1]);z=np.where(outside,want,z)
        k,x,val=point(z)
        if np.max(abs(val-want))>3e-12:raise ArithmeticError('positive radial inverse residual')
        u=physical_coordinate(z);u=np.where(outside,t,u)
        f,fp,fpp,fz,fzp,fzz=(polyval(v[k,j],x) for v in (Q,Qp,Qpp,Qz,Qzp,Qzz))
        Cz=1-gain*polyval(self.Ws[k],x)+r*fz
        Czz=-gain*polyval(self.Wss[k],x)+r*fzz
        Cp=r*(fp-f*el);Czp=r*(fzp-fz*el)
        Cpp=r*(fpp-2*el*fp+(2*el*el-epp/end)*f)
        S=total_length();zu=density(u)/S;zuu=density_prime(u)/S
        Ft=Cz*zu;Ftt=Czz*zu*zu+Cz*zuu;Ftp=Czp*zu
        ux=density(t)/S/Ft;up=-Cp/Ft
        J=np.zeros((n,2,2));H=np.zeros((n,2,2,2));J[:,0,0]=ux;J[:,0,1]=up;J[:,1,1]=1
        H[:,0,0,0]=(density_prime(t)/S-Ftt*ux*ux)/Ft
        H[:,0,0,1]=H[:,0,1,0]=-(Ftt*up+Ftp)*ux/Ft
        H[:,0,1,1]=-(Ftt*up*up+2*Ftp*up+Cpp)/Ft
        J[outside]=np.eye(2);H[outside]=0.
        return u,J,H


@measured('positive_meridional_arclength_field_from_true_fixed_material_labels')
def build(surface,nr=80,angles=65,kind='radial'):
    if angles%2!=1:raise ValueError('odd complete ring sampling')
    z=np.unique(np.r_[np.linspace(0,1,nr+1),GATES,normalized_arclength(np.array([.1,.12325,4.72675,4.75]))])
    t=physical_coordinate(z);p=2*np.pi*np.arange(angles)/angles
    a,b=np.meshgrid(t,p,indexing='ij');y=surface.six('tube',a.ravel(),b.ravel()).reshape(len(t),angles,6,3)
    T=y[:,:,1];P=y[:,:,2]
    if kind=='transverse':
        unit=P/np.linalg.norm(P,axis=-1)[...,None]
        T=T-np.sum(T*unit,axis=-1)[...,None]*unit
    elif kind!='radial':raise ValueError('unknown meridian speed')
    ratio=np.linalg.norm(T,axis=-1)/density(t)[:,None]
    eps=.04
    if np.any(ratio<=eps) or not np.all(np.isfinite(ratio)):raise ArithmeticError('degenerate physical meridian')
    # Squaring after interpolation makes the actual finite field everywhere positive.
    spl=CubicSpline(z,np.sqrt(ratio-eps),axis=0);dx=np.diff(z)
    cc=np.swapaxes(spl.c[::-1],0,1)*dx[:,None,None]**np.arange(4)[None,:,None]
    M=2*angles-1
    full=np.fft.irfft(np.fft.rfft(cc,axis=-1)/angles,n=M,axis=-1)*M
    win=np.zeros((len(dx),6))
    for i,(lo,hi) in enumerate(zip(z[:-1],z[1:],strict=True)):
        w=window(lo,hi).coef;win[i,:len(w)]=w
    poly=np.zeros((len(dx),12,M))
    for j in range(4):
        for k in range(4):
            for l in range(6):poly[:,j+k+l]+=win[:,l,None]*full[:,j]*full[:,k]
    poly[:,:6]+=eps*win[:,:,None]
    Q=integral(np.fft.rfft(poly,axis=-1)/M,dx)
    W=integral(win[:,:,None],dx)[:,:,0]
    return RadialMap(z,Q,W),dict(type=kind,angular_order=angles,radial_nodes=len(z),
        sampled_speed_min=float(np.min(ratio)),sampled_speed_max=float(np.max(ratio)),
        guaranteed_positive_square_floor=eps,open_fixed_arclength=[GATES[0],GATES[-1]])


class Registered:
    def __init__(self,surface,clock,gain):self.surface,self.clock,self.gain=surface,clock,gain
    def six(self,k,t,p):
        if k!='tube' or not self.gain:return self.surface.six(k,t,p)
        u,J,H=self.clock.solve(t,p,self.gain)
        return compose(self.surface.six(k,u,p),J,H)
