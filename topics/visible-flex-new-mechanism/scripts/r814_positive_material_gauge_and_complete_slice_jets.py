"""R814. Exact finite-coordinate slice jets and numerical evaluations of the true integral gauge.

Rows may be called on a public science worker with actual fixed-label donor
jets. This module does not start or read a job; a transfer into any finite
space still needs native data, independent comparisons and physical gates.
"""
import numpy as np
from scipy.interpolate import CubicHermiteSpline


def product(a,b,mul):
    """Jet order (0,r,angle,rr); all products refer to the same real coordinates."""
    x,xr,xp,xrr=a;y,yr,yp,yrr=b
    return (mul(x,y),mul(xr,y)+mul(x,yr),mul(xp,y)+mul(x,yp),
            mul(xrr,y)+2*mul(xr,yr)+mul(x,yrr))


def div(a,b):
    x,dx,px,xx=a;y,dy,py,yy=b
    if not np.isfinite(y).all() or np.any(y<=0.):
        raise FloatingPointError('The physical reference has no positive angular connection at this material label.')
    h=x/y;hr=(dx-h*dy)/y;hp=(px-h*py)/y
    return (h,hr,hp,(xx-2*hr*dy-h*yy)/y)


def slice_coordinates(frame,angular_frame,u,v):
    """R0 jets and jets of its TRUE angular derivative R0_psi, then real scalar jets u,v.

    Each frame has columns (P,T,N) and four jets (0,r,psi,rr), so the
    angular_frame includes R0_rrpsi from the same native representative.
    """
    if any(len(q)!=4 for q in (frame,angular_frame,u,v)):
        raise ValueError('Complete native mixed radial/angle data required.')
    pick=lambda a,k:tuple(x[...,k] for x in a)
    P,T,N=(pick(frame,k) for k in range(3))
    Pp,Tp=(pick(angular_frame,k) for k in range(2))
    dot=lambda x,y:np.sum(x*y,axis=-1)
    ap=product(P,Tp,dot);bp=product(N,Tp,dot);cp=product(N,Pp,dot)
    den=tuple(-x for x in ap)
    up=product(u,bp,np.multiply);vp=product(v,cp,np.multiply)
    normal=div(tuple(y-x for x,y in zip(up,vp,strict=True)),den)
    scalar_vector=lambda x,y:x[...,None]*y
    p=product(u,P,scalar_vector);t=product(v,T,scalar_vector);n=product(normal,N,scalar_vector)
    return dict(y_yr_ypsi_yrr=tuple(a+b+c for a,b,c in zip(p,t,n,strict=True)),
                omega_normal=den[0],omega_body=np.stack((bp[0],-cp[0],den[0]),axis=-1))


def primitive(c,f):
    """Integral from zero of the zero-mean component (not its zero-mean primitive)."""
    out=np.zeros_like(c,dtype=complex);out[...,1:]=c[...,1:]/(1j*f[1:])
    out[...,0]=-out[...,1:].sum(axis=-1)
    return out


def circlemean(c,d):
    idx=(-np.arange(c.shape[-1]))%c.shape[-1]
    return np.sum(c*d[...,idx],axis=-1).real


def series(c,f,psi,k=0):
    return np.real(np.sum(c[...,None,:]*(1j*f)**k*np.exp(1j*psi[...,None]*f),axis=-1))


class Gauge:
    """One finite, C2 and periodic actual label from given finite J,z radial representatives.

    J and z are callable splines J(r,nu=k),z(r,nu=k) of complex Fourier
    coefficients, whose last dimension is the same odd angular count.
    Gamma is a literal Hermite primitive, built using the true mean and its
    derivative at each supplied node. Its off-node deviation is reported.
    """
    def __init__(self,r,J,z):
        self.r=np.asarray(r,float)
        if len(r)<2 or np.any(np.diff(self.r)<=0.):
            raise ValueError('Ordered genuine radial material labels required.')
        self.j,self.z=J,z
        count=J(self.r[:1],nu=0).shape[-1]
        if count%2!=1:raise ValueError('An odd complete real Fourier circle is required.')
        self.f=np.fft.fftfreq(count,1/count)
        h=self._row(self.r)
        self.rate=CubicHermiteSpline(self.r,h['rate'],h['rate_r'],axis=0,extrapolate=False)
        self.gamma=self.rate.antiderivative()
        self.outer_value=float(self.gamma(self.r[-1]))

    def _row(self,r):
        def canonical(c):
            c=np.asarray(c);rev=(-np.arange(c.shape[-1]))%c.shape[-1]
            return .5*(c+np.conj(c[...,rev]))
        literal=[self.j(r,nu=k) for k in range(3)]+[self.z(r,nu=k) for k in range(2)]
        real=[canonical(c) for c in literal]
        gap=np.stack([np.max(abs(c-u),axis=-1) for c,u in zip(literal,real,strict=True)])
        j,jr,jrr,z,zr=real
        m,mr,mrr=[x[...,0].real[:,None] for x in (j,jr,jrr)]
        if np.any(m<=0.):raise FloatingPointError('Nonpositive true mean density.')
        h=primitive(j,self.f)/m
        hr=(primitive(jr,self.f)-h*mr)/m
        hrr=(primitive(jrr,self.f)-2*hr*mr-h*mrr)/m
        mean=circlemean(j,z-m*hr);mm=m[:,0];mmr=mr[:,0]
        mean_r=circlemean(jr,z-m*hr)+circlemean(j,zr-mr*hr-m*hrr)
        return dict(real_coefficient_projection_gaps=gap,j=j,z=z,m=mm,mr=mmr,h=h,hr=hr,hrr=hrr,rate=mean/mm**2,
                    rate_r=mean_r/mm**2-2*mean*mmr/mm**3,G=1j*self.f*z-jr)

    def read(self,r,alpha,H=None,declared_G=None):
        r=np.atleast_1d(np.asarray(r,float));alpha=np.asarray(alpha,float)
        if alpha.ndim!=1 or np.any((r<self.r[0])|(r>self.r[-1])):
            raise ValueError('Use actual interior radii and a complete vector of material labels.')
        f=self.f;a=self._row(r);g=self.gamma(r)-self.outer_value;gp=self.rate(r);gpp=self.rate(r,nu=1)
        # Fixed r all-angle positivity, by the native sampled minimum and second derivative envelope.
        n=len(f);native=np.fft.ifft(n*a['j'],axis=-1).real
        lower=native.min(axis=1)-(np.pi/n)**2*np.sum(abs(f)**2*abs(a['j']),axis=1)/2
        if np.any(lower<=0.):
            i=int(np.argmin(lower));raise FloatingPointError(f'Unclosed label map at r={r[i]} lower={lower[i]}.')
        target=g[:,None]+np.mod(alpha[None,:]-g[:,None],2*np.pi)
        lo=np.zeros_like(target);hi=lo+2*np.pi;x=.5*(lo+hi)
        for _ in range(60):
            val=x+series(a['h'],f,x)+g[:,None]-target
            if np.max(abs(val))<1.e-14:break
            lo=np.where(val<0,x,lo);hi=np.where(val>0,x,hi)
            slope=1+series(a['h'],f,x,1);candidate=x-val/slope
            x=np.where(abs(val)<2.e-15,x,np.where((candidate>lo)&(candidate<hi),candidate,(lo+hi)/2))
        miss=abs(x+series(a['h'],f,x)+g[:,None]-target)
        if np.max(miss)>1.e-11:raise ArithmeticError('The actual lifted label inverse did not close.')
        D=1+series(a['h'],f,x,1);Dpsi=series(a['h'],f,x,2);Dr=series(a['hr'],f,x,1)
        directional=series(a['hr'],f,x)+gp[:,None];rr=series(a['hrr'],f,x)+gpp[:,None]
        xpa=1/D;xr=-directional/D
        xrr=-(rr+2*Dr*xr+Dpsi*xr**2)/D
        xra=-(Dr+Dpsi*xr)/D**2;xaa=-Dpsi/D**3
        j=series(a['j'],f,x);z=series(a['z'],f,x);m=a['m'][:,None]
        out=dict(source_psi=x+(alpha[None,:]-target),source_psi_wrapped=x,Theta_r=xr,Theta_a=xpa,Theta_rr=xrr,Theta_ra=xra,Theta_aa=xaa,
                 M=a['m'],Mprime=a['mr'],J_star=j*xpa,z_star=z+j*xr,G_star=series(a['G'],f,x)*xpa,
                 real_coefficient_projection_gaps=a['real_coefficient_projection_gaps'],actual_inverse_residual=miss,literal_density_residual=j*xpa-m,
                 literal_mean_z_star=a['m']*(a['rate']-gp),actual_gamma=g,
                 rate_integrand=a['rate'],literal_gamma_prime=gp,actual_minimum_J_lower=lower)
        for name,field in (('H',H),('G',declared_G)):
            if field is None:continue
            c=np.asarray(field(r,nu=0));rev=(-np.arange(len(f)))%len(f)
            physical=.5*(c+np.conj(c[...,rev]))
            out[name+'_real_coefficient_projection_gap']=np.max(abs(c-physical),axis=-1)
            if name=='H':out['H_star']=series(physical,f,x)*xpa
            else:out['structural_vs_literal_G']=series(physical-a['G'],f,x)
        return out
