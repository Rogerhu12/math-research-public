"""World ellipse inverse and a single marked C2 logarithm for real, finite cap traces.

The coefficients describe the complex horizontal position itself. Negative and positive
frequencies are independent. Diagnostic bounds use ordinary floating-point arithmetic.
"""
from math import factorial
import numpy as np

SIX = ((0,0), (1,0), (0,1), (2,0), (1,1), (0,2))


def _product(a, b):
    out = np.zeros(np.broadcast_shapes(a.shape,b.shape), dtype=complex)
    for i in range(3):
        for j in range(3):
            for k in range(i+1):
                for l in range(j+1):
                    out[i,j] += a[k,l]*b[i-k,j-l]
    return out


def _unit(shape):
    out = np.zeros(shape,dtype=complex)
    out[0,0] = 1.
    return out


def _exponential(u):
    d = u.copy()
    d[0,0] = 0.
    power = _unit(u.shape)
    total = power.copy()
    for k in range(1,5):
        power = _product(power,d)
        total += power/factorial(k)
    return np.exp(u[0,0])*total


def _inverse(u):
    if np.any(u[0,0]==0):
        raise ValueError("singular material Taylor division")
    d = -u/u[0,0]
    d[0,0] = 0.
    power = _unit(u.shape)
    total = power.copy()
    for _ in range(4):
        power = _product(power,d)
        total += power
    return total/u[0,0]


class CapTrace:
    """Exact declared finite Fourier cap in material phi; both radial derivative rows are supplied."""
    def __init__(self, frequency, coefficients):
        self.n = np.asarray(frequency)
        self.c = np.asarray(coefficients,dtype=complex)
        if (self.n.ndim != 1 or not np.issubdtype(self.n.dtype,np.integer)
                or len(np.unique(self.n)) != len(self.n) or self.c.shape != (3,len(self.n))
                or not np.isfinite(self.c).all()):
            raise ValueError("three finite radial coefficient vectors and distinct actual Fourier labels required")

    @classmethod
    def from_material_grid(cls, phi, world, degree):
        phi, world = np.asarray(phi,float),np.asarray(world,float)
        N = len(phi)
        if (not isinstance(degree,(int,np.integer)) or degree<1 or N<=2*degree
                or world.shape!=(6,N,3) or not np.isfinite(world).all()
                or not np.allclose(phi,2*np.pi*np.arange(N)/N,atol=4e-15,rtol=0)):
            raise ValueError("source needs full uniform, half-open angles and all six real Cartesian traces")
        raw=world[...,0]+1j*world[...,1]
        modes=np.arange(-degree,degree+1)
        ft=np.fft.fft(raw[[0,1,3]],axis=1)/N
        ans=cls(modes,ft[:,modes%N])
        got=ans.taylor(phi)
        mismatch=[float(np.max(abs(got[i,j]*factorial(i)*factorial(j)-raw[k])))
                  for k,(i,j) in enumerate(SIX)]
        tail=np.max(abs(ft[:,np.abs(np.rint(np.fft.fftfreq(N)*N))>degree]),axis=1,initial=0.)
        return ans,dict(source_length=N,degree=int(degree),six_max_differences=mismatch,
                        discarded_fourier_row_max=tail.tolist())

    def taylor(self,phi):
        phi=np.asarray(phi,float)
        if phi.ndim!=1 or not np.isfinite(phi).all():
            raise ValueError("a material angle vector is required")
        expn=np.exp(1j*self.n[:,None]*phi[None])
        blocks=np.empty((3,3,len(phi)),complex)
        for i in range(3):
            for j in range(3):
                blocks[i,j]=(self.c[i]*(1j*self.n)**j)@expn/(factorial(i)*factorial(j))
        return blocks


class Ellipse:
    def __init__(self,c,A,B):
        self.c,self.A,self.B=complex(c),complex(A),complex(B)
        if not np.isfinite([self.c,self.A,self.B]).all() or abs(self.A)<=abs(self.B):
            raise ValueError("true positive oriented ellipse required")

    def exterior(self,z):
        z=np.asarray(z,complex)
        v=(z-self.c)/self.A
        root=np.sqrt(v*v-4*self.B/self.A)
        # The larger root avoids the cancellation in the smaller root when B is close to zero.
        p,q=.5*(v+root),.5*(v-root)
        w=np.where(abs(p)>=abs(q),p,q)
        if np.any(abs(w)<1.) or not np.isfinite(w).all():
            raise ValueError("a physical trace leaves the exterior regular branch")
        if np.any(abs(self.A-self.B/w**2)==0.):
            raise ValueError("colliding world ellipse roots")
        return w


class MarkedTrace:
    """A real-valued lift on all angles, obtained from explicit sector bounds for z-c."""
    def __init__(self, trace, ellipse, divisions=257):
        if not isinstance(divisions,(int,np.integer)) or divisions<8:
            raise ValueError("insufficient sector partition")
        self.trace,self.ellipse,self.count=trace,ellipse,int(divisions)
        self.step=2*np.pi/self.count
        grid=self.step*np.arange(self.count)
        z=trace.taylor(grid)
        v=z[0,0]-ellipse.c
        m1=float(np.sum(abs(trace.n*trace.c[0])))
        m2=float(np.sum(abs(trace.n**2*trace.c[0])))
        half=.5*self.step
        self.min_radius=float(np.min(abs(v))-half*m1)
        self.max_radius=float(np.max(abs(v))+half*m1)
        if (self.min_radius<=abs(ellipse.A)+abs(ellipse.B) or np.min(abs(v))<=self.step*m1):
            raise ValueError("missing exterior separation or one-step argument-sector guard")
        rel=np.angle(np.roll(v,-1)*np.conj(v))
        self.degree=float(np.sum(rel)/(2*np.pi))
        if abs(self.degree-1)>1e-10:
            raise ValueError("source cap has a different actual material winding")
        self.value=v
        self.arg=np.angle(v[0]/ellipse.A)+np.r_[0.,np.cumsum(rel[:-1])]
        self.radial_angle_flux_lower=float(np.min(np.imag(v.conj()*z[0,1]))-half*self.max_radius*m2)

    def log_taylor(self, phi):
        phi=np.asarray(phi,float)
        z=self.trace.taylor(phi)
        e=self.ellipse
        w=e.exterior(z[0,0])
        turns=np.floor(phi/(2*np.pi))
        reduced=phi-2*np.pi*turns
        i=np.minimum((reduced/self.step).astype(int),self.count-1)
        # Both correction factors stay in the open right half-plane on their designated sector.
        arg=(self.arg[i]+np.angle((z[0,0]-e.c)/self.value[i])
             -np.angle(1+e.B/(e.A*w*w))+2*np.pi*turns)
        t0=np.log(abs(w))+1j*arg
        plus,minus=e.A*np.exp(t0),e.B*np.exp(-t0)
        p,q=plus-minus,plus+minus
        if np.any(abs(p)==0):raise ValueError("zero inverse derivative on the physical cap")
        dg=(1/p,-q/p**3,3*q*q/p**5-1/p**3,9*q/p**5-15*q**3/p**7)
        dz=z.copy();dz[0,0]=0.
        power=_unit(z.shape)
        out=np.zeros_like(z);out[0,0]=t0
        for k,c in enumerate(dg,start=1):
            power=_product(power,dz)
            out+=c*power/factorial(k)
        return out

    def variation(self,phi,dtrace,dc=0j,dA=0j,dB=0j):
        t=self.log_taylor(phi)
        plus,minus=_exponential(t),_exponential(-t)
        rhs=dtrace.taylor(phi)-complex(dA)*plus-complex(dB)*minus
        rhs[0,0]-=complex(dc)
        return _product(rhs,_inverse(self.ellipse.A*plus-self.ellipse.B*minus))

    def readout(self):
        return dict(min_radius=self.min_radius,max_radius=self.max_radius,winding=self.degree,
                    min_positive_angle_numerator=self.radial_angle_flux_lower,
                    positive_world_branch=abs(self.ellipse.A)-abs(self.ellipse.B),
                    directed_interval_certificate=False)


def nested_trace_report(inner,outer):
    a,b=inner.ellipse,outer.ellipse
    if (a.c,a.A,a.B)!=(b.c,b.A,b.B):
        raise ValueError("both actual physical rims need a common auxiliary ellipse")
    return dict(inner=inner.readout(),outer=outer.readout(),radial_separation=outer.min_radius-inner.max_radius,
                sampled_with_analytic_majorants=(inner.radial_angle_flux_lower>0 and outer.radial_angle_flux_lower>0
                                               and outer.min_radius>inner.max_radius))


def world_six(t,height,ellipse,dt=None,dheight=None,pose_direction=(0j,0j,0j)):
    """Physical unscaled material derivatives. The optional variation keeps both material labels fixed."""
    t,height=np.asarray(t,complex),np.asarray(height,float)
    if t.shape!=height.shape or t.shape[0]!=6:
        raise ValueError("matching complete six jets required")
    A,B=ellipse.A,ellipse.B
    plus,minus=np.exp(t[0]),np.exp(-t[0])
    j1,j2=A*plus-B*minus,A*plus+B*minus
    if np.any(t[0].real<0.) or np.any(abs(j1)==0) or not np.isfinite(j1).all():
        raise ValueError("ordinary Joukowski field leaves its positive material exterior")
    y=np.empty_like(t);y[0]=ellipse.c+j2
    y[1:3]=j1*t[1:3]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),start=3):
        y[k]=j1*t[k]+j2*t[i]*t[j]
    pos=np.stack((y.real,y.imag,height),axis=-1)
    if dt is None:return pos
    dt,dheight=np.asarray(dt,complex),np.asarray(dheight,float)
    if dt.shape!=t.shape or dheight.shape!=t.shape:
        raise ValueError("missing literal scalar or height six-jet direction")
    dc,dA,dB=pose_direction
    dj2=dA*plus+dB*minus+j1*dt[0]
    dj1=dA*plus-dB*minus+j2*dt[0]
    dy=np.empty_like(t);dy[0]=dc+dj2
    dy[1:3]=dj1*t[1:3]+j1*dt[1:3]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),start=3):
        dy[k]=dj1*t[k]+j1*dt[k]+dj2*t[i]*t[j]+j2*(dt[i]*t[j]+t[i]*dt[j])
    return pos,np.stack((dy.real,dy.imag,dheight),axis=-1)
