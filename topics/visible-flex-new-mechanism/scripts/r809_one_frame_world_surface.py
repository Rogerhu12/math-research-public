"""One literal radial primitive and material angle for an R809 approximate or exact field.

All radial/angle position and curvature reads differentiate the same finite
curve. Numeric topology margins below are ordinary floating estimates.
"""
import numpy as np
from scipy.interpolate import CubicHermiteSpline


def coef(v):
    v=np.asarray(v)
    if v.ndim!=3 or v.shape[1]%2!=1 or not np.isfinite(v).all():
        raise ValueError('Need a true finite odd ring for every radial row.')
    return np.fft.fft(v,axis=1)/v.shape[1]


def smooth(t):
    """Quintic 0-to-1 step, including its first two actual t derivatives."""
    u=np.clip(t,0.,1.)
    return u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2,60*u*(1-u)*(1-2*u)


def smooth_r(r,a,b):
    h=b-a
    if h<=0.:
        raise ValueError('A genuine positive physical collar width is required.')
    z,d,e=smooth((r-a)/h)
    return z,d/h,e/h**2


def product(a,b):
    return a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]


def angular(coefficients,frequency,psi,order):
    """Coordinates on axis -1; optional independent material inverse angles per radius."""
    c=coefficients*(1j*frequency)[None,:,None]**order
    if psi.ndim==1:
        return np.einsum('nk,rkc->rnc',np.exp(1j*psi[:,None]*frequency),c,optimize=True).real
    if psi.ndim!=2 or len(psi)!=len(c):
        raise ValueError('Incorrect actual angular labels.')
    return np.stack([(np.exp(1j*x[:,None]*frequency)@v).real for x,v in zip(psi,c,strict=True)])


class Surface:
    def __init__(self,r,velocity,velocity_r,inner_jet,outer_jet,inner_width,outer_width):
        """Inputs use four real components (Phi-psi, Xx, Xy, Xz).

        velocity=(z,mP+r z T); velocity_r is its own radial derivative.
        inner_jet and outer_jet have shape (3,N,4) in the same auxiliary
        angle and the same true radius. They prescribe value,r,rr at that
        actual seam. Raw finite coefficients at nonrigid cuts must come from
        the corresponding genuine parent representative for exact sewing.
        """
        self.r=np.asarray(r,float)
        if len(r)<2 or self.r.ndim!=1 or np.any(np.diff(self.r)<=0.):
            raise ValueError('Invalid actual radial partition.')
        self.a,self.b=self.r[[0,-1]]
        self.iw,self.ow=float(inner_width),float(outer_width)
        if min(self.iw,self.ow)<=0. or self.iw+self.ow>self.b-self.a:
            raise ValueError('Overlapping or empty positive seam corrections.')
        v,d=coef(velocity),coef(velocity_r)
        left,right=coef(inner_jet),coef(outer_jet)
        if v.shape!=d.shape or v.shape[0]!=len(r) or v.shape[2]!=4 or left.shape!=right.shape or left.shape!=(3,v.shape[1],4):
            raise ValueError('Inconsistent frame development or true seam jets.')
        self.frequency=np.fft.fftfreq(v.shape[1],1/v.shape[1])
        self.vel=CubicHermiteSpline(self.r,v,d,axis=0,extrapolate=False)
        self.integral=self.vel.antiderivative()
        self.outer0=right[0]-self.integral(self.b)
        self.jump=left[0]-self.integral(self.a)-self.outer0
        self.left=(left[1]-v[0],left[2]-d[0])
        self.right=(right[1]-v[-1],right[2]-d[-1])

    def coefficients(self,r):
        r=np.atleast_1d(np.asarray(r,float))
        if np.any(r<self.a) or np.any(r>self.b):
            raise ValueError('Requested a radius outside the actually developed interval.')
        u,d,e=smooth_r(r,self.a,self.b)
        chi=[q[:,None,None] for q in (1.-u,-d,-e)]
        y=[self.integral(r)+self.outer0+chi[0]*self.jump,
           self.vel(r)+chi[1]*self.jump,self.vel(r,nu=1)+chi[2]*self.jump]
        for side,start,stop,trace,pivot in ((-1,self.a,self.a+self.iw,self.left,self.a),
                                            (1,self.b-self.ow,self.b,self.right,self.b)):
            v,v1,v2=smooth_r(r,start,stop)
            mask=(1.-v,-v1,-v2) if side==-1 else (v,v1,v2)
            x=(r-pivot)[:,None,None];l,h=trace
            correction=product(tuple(a[:,None,None] for a in mask),
                                (x*l+x*x*h/2,l+x*h,h+np.zeros_like(x)))
            y=[a+b for a,b in zip(y,correction,strict=True)]
        return y

    def jacobian_estimate(self,co):
        n=len(self.frequency)
        k=self.frequency
        lattice=np.fft.ifft(n*(1j*k[None,:])*co[:,:,0],axis=1).real+1.
        second=np.sum(abs(k[None,:])**3*abs(co[:,:,0]),axis=1)
        return np.min(lattice,axis=1)-(np.pi/n)**2*second/2

    def inverse(self,co,phi,r):
        lo=np.zeros((len(co),len(phi)))
        w0=np.sum(co[:,:,0],axis=1).real
        target=w0[:,None]+np.mod(np.asarray(phi)[None,:]-w0[:,None],2*np.pi)
        hi=lo+2*np.pi
        x=np.clip(target-w0[:,None],0.,2*np.pi)
        lower=self.jacobian_estimate(co)
        if np.any(lower<=0.):
            i=int(np.argmin(lower));n=len(self.frequency)
            val=1.+np.fft.ifft(n*1j*self.frequency*co[i,:,0]).real;j=int(np.argmin(val))
            raise FloatingPointError(f'Material map unclosed at r={r[i]:.17g}, J_lower={lower[i]:.17g}, '
                                     f'smallest native node psi={2*np.pi*j/n:.17g}, J={val[j]:.17g}.')
        for _ in range(64):
            diff=x+angular(co[:,:,:1],self.frequency,x,0)[...,0]-target
            if np.max(abs(diff))<2.e-14:
                break
            lo=np.where(diff<0.,x,lo);hi=np.where(diff>0.,x,hi)
            J=1.+angular(co[:,:,:1],self.frequency,x,1)[...,0]
            trial=x-diff/J
            x=np.where(abs(diff)<2.e-15,x,np.where((trial>lo)&(trial<hi),trial,(lo+hi)/2))
        error=np.max(abs(x+angular(co[:,:,:1],self.frequency,x,0)[...,0]-target),axis=1)
        if np.any(error>1.e-11):
            i=int(np.argmax(error));raise ArithmeticError(f'Material inverse unclosed at r={r[i]:.17g}, actual angular error={error[i]:.17g}.')
        return x,error

    def read(self,r,phi):
        r=np.atleast_1d(np.asarray(r,float))
        c,cr,crr=self.coefficients(r)
        psi,inverse_error=self.inverse(c,np.asarray(phi,float),r)
        f=lambda a,k:angular(a,self.frequency,psi,k)
        y,yr,yrr,yp,yrp,ypp=f(c,0),f(cr,0),f(crr,0),f(c,1),f(cr,1),f(c,2)
        X,Xr,Xrr,Xp,Xrp,Xpp=(item[...,1:] for item in (y,yr,yrr,yp,yrp,ypp))
        j=1.+yp[...,:1];z=yr[...,:1]
        zr,jr,jp=(item[...,:1] for item in (yrr,yrp,ypp))
        n=-z/j
        Fp=Xp/j
        Fr=Xr+n*Xp
        Frr=Xrr+2*n*Xrp+n*n*Xpp-(zr+2*n*jr+n*n*jp)*Fp
        Frp=(Xrp+n*Xpp-(jr+n*jp)*Fp)/j
        Fpp=(Xpp-jp*Fp)/j**2
        rr=r[:,None,None]
        six=(X,Fr,Fp/rr,Frr,Frp/rr,Fpp/rr**2)
        return dict(six=six,unscaled=(X,Fr,Fp,Frr,Frp,Fpp),inverse_psi=psi,
                    material_phi=np.asarray(phi,float),inverse_error=inverse_error,
                    estimated_all_angle_J_lower=self.jacobian_estimate(c),
                    literal_J=j[...,0],literal_z=z[...,0])
