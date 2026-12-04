"""Keep the true two-jet on both hard rings while transporting its angular tail over a shorter height interval."""
import numpy as np
from numpy.polynomial import Polynomial as Poly

class Spectrum:
    def __init__(self,seed,count):
        self.seed=seed;self.phi=2*np.pi*np.arange(count)/count
        d=seed.data(self.phi)
        # All finite Fourier coefficients below define just the smooth part.
        # Subtraction from the original functions leaves their exact remainder.
        self.c=np.fft.rfft(d['co'][:,0],axis=-1)/count
        self.a=np.fft.rfft(d['amp'][0])/count
        self.axes=np.array([0.,np.pi/2]);self.native=seed.data(self.axes)['amp'][0]
    def low(self,a,phi,degree):
        k=np.arange(degree+1);c=a[...,:degree+1].copy();c[...,1:]*=2
        osc=np.exp(1j*k[:,None]*phi)
        return np.stack([(c@((1j*k[:,None])**j*osc)).real/(2 if j==2 else 1) for j in range(3)],axis=-2)

class SameBump:
    def __init__(self,base,width):
        self.base=base;self.knots=np.unique(np.r_[base.knots,width,1-width])
    def __call__(self,x,i):return self.base(x,i)

class Localized:
    def __init__(self,spectrum,degree,width,amplitude_release):
        self.spectrum=spectrum;self.seed=seed=spectrum.seed;self.P=seed.P;self.Q=seed.Q
        self.target=seed.target;self.B=SameBump(seed.B,width);self.edges=seed.edges;self.end_width=seed.end_width
        self.degree=degree;self.width=width;self.release=amplitude_release;self.cache={}
        self.jet_at=np.stack([seed.base(np.array([end]),j)[0]*((-1 if end else 1)**j) for end in (0,1) for j in range(3)])
        self.missing=spectrum.native-spectrum.low(spectrum.a,spectrum.axes,degree)[0]
        s=Poly([1,0,0,-10,15,-6]);p=Poly([0,1])
        self.profiles=[(p**j/(2 if j==2 else 1))*s(Poly([0,1/width])) for j in range(3)]
    def base(self,x,i):
        raw=self.seed.base(x,i);added=[]
        for right in (False,True):
            a=1-x if right else x;sg=(-1 if right else 1)**i
            for p in self.profiles:added.append(np.where(a<self.width,sg*p.deriv(i)(a),0.))
        return np.column_stack((raw,*added))
    def data(self,phi):
        key=phi.tobytes()
        if key in self.cache:return self.cache[key]
        d=self.seed.data(phi);smooth=self.spectrum.low(self.spectrum.c,phi,self.degree)
        tail=d['co']-smooth;ends=np.einsum('ji,ian->jan',self.jet_at,tail)
        sm_amp=self.spectrum.low(self.spectrum.a,phi,self.degree)
        for j in range(3):
            fac=2 if j==2 else 1
            b=(2**j*np.cos(2*phi+j*np.pi/2)/2)/fac
            m=.5 if j==0 else 0.
            sm_amp[j]+=self.missing@np.stack((m+b,m-b))
        out=dict(d,co=np.vstack((smooth,ends)),amp=(1-self.release)*d['amp']+self.release*sm_amp)
        self.cache[key]=out;return out
