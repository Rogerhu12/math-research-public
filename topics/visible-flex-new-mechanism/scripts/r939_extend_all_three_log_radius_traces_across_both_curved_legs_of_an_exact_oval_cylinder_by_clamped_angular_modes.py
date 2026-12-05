"""A positive spatial log-radius graph from the six registered material traces of each curved leg."""
import math
import numpy as np
from numpy.polynomial import polynomial as poly
from scipy.linalg import solve
import r938_build_two_strictly_ordered_log_radius_height_graphs_between_a_tilted_nonround_cylinder_and_both_actual_wide_hard_collars as legs
g=legs.graph


def boundary_data(left,right,angle):
    p=angle
    D=right.z(p)-left.z(p)
    return [left.logR(p),D*left.logR_z(p),D*D*left.logR_zz(p),
            right.logR(p),D*right.logR_z(p),D*D*right.logR_zz(p)]


def powers(mu):
    # The six fundamental initial jets of (d_t²−mu²)^3, in a regular basis at mu=0.
    q=np.zeros((43,6))
    for j in range(6):q[j,j]=1/math.factorial(j)
    for n in range(len(q)-6):
        one=(n+6)*(n+5)
        two=one*(n+4)*(n+3)
        three=two*(n+2)*(n+1)
        q[n+6]=3*mu**2*q[n+4]/one-3*mu**4*q[n+2]/two+mu**6*q[n]/three
    return [poly.polyder(q,m=i,axis=0) for i in range(3)]


class Mode:
    def __init__(self,order,length,values):
        self.mu=order*length
        self.power=powers(self.mu) if self.mu<=2.5 else None
        rows=[self.basis(t,i) for t in (0.,1.) for i in range(3)]
        mat=np.stack(rows)
        # Normalize rows and columns separately for disparate physical endpoint derivatives.
        row=np.maximum(1.,np.abs(mat).max(axis=1));mat=mat/row[:,None]
        col=np.maximum(1e-12,np.abs(mat).max(axis=0));scaled=mat/col
        self.q=solve(scaled,values/row)/col
        self.error=float(max(abs(np.stack(rows)@self.q-values)))

    def basis(self,t,deriv):
        t=np.asarray(t);mu=self.mu
        if self.power is not None:
            return np.moveaxis(poly.polyval(t,self.power[deriv]),0,-1)
        out=[]
        for x,sg in ((t,1),(1.-t,-1)):
            decay=np.exp(-mu*x)
            for j in range(3):
                y=0.
                for i in range(min(j,deriv)+1):
                    y+=math.comb(deriv,i)*math.perm(j,i)*(-mu)**(deriv-i)*x**(j-i)
                out.append(sg**deriv*y*decay)
        return np.stack(out,axis=-1)

    def trace(self,t):
        return [self.basis(t,i)@self.q for i in range(3)]


def fourier(c,p):
    angle=p.a[0]
    m=np.arange(len(c));x=np.exp(1j*angle[...,None]*m)
    return p.chain(np.real(x@c),np.real(x@(1j*m*c)),np.real(x@(-m*m*c)))


def collar(t,width,order,side):
    x=t if side==0 else 1-t
    z=x/width
    z=z.chain(np.minimum(z.a[0],1.),(z.a[0]<1.).astype(float),0.)
    return (1-g.smooth(z))*x.power(order)*((-1.)**(side*order)/math.factorial(order))


class SpectralLeg(legs.Leg):
    def __init__(self,left,right,L,opts):
        super().__init__(left,right,L,opts)
        self.K=int(opts['spectral_degree']);n=int(opts['spectrum_samples'])
        if 2*self.K>=n:raise ValueError('No Nyquist coefficient in the independent positive harmonics')
        u=np.arange(n)*2*np.pi/n
        p=g.Jet(u,0.,1.)
        data=boundary_data(left,right,p)
        coeff=np.fft.rfft(np.stack([x.a[0] for x in data]),axis=1)[:,:self.K+1]/n
        coeff[:,1:]*=2
        Z=(right.z(u)-left.z(u)).mean();R=np.exp(.5*(right.logR(u)+left.logR(u))).mean()
        self.rate=opts['angular_length']*Z/R
        if self.rate<=0:raise ValueError('Invalid mean physical geometry for the angular length')
        self.modes=[Mode(i,self.rate,coeff[:,i]) for i in range(self.K+1)]
        self.coeff=coeff;self.width=float(opts['tail_width'])
        self.endpoint_error=max(x.error for x in self.modes)
        if not 0<self.width<.5 or self.endpoint_error>2e-9:raise ValueError('Clamped spatial mode is inaccurate')

    def radial_graph(self,t,p):
        H=t*0.;a=p.a[0]
        for k,M in enumerate(self.modes):
            h,dh,ddh=M.trace(t.a[0])
            v=t.chain(h.real,dh.real,ddh.real);w=t.chain(h.imag,dh.imag,ddh.imag)
            H+=v*(k*p).cos()-w*(k*p).sin()
        L,R=self.edges;z0=L.z(p);D=R.z(p)-z0
        # Restore the full angular functions, including all unresolved harmonics and interpolation error.
        # Subtract the actual mode endpoint jets, so even the linear-system error cancels at both ends.
        for j,h in enumerate(boundary_data(L,R,p)):
            H+=collar(t,self.width,j%3,j//3)*(h-fourier(self.endvalues[j],p))
        radius=H.exp();z=z0+D*t
        return np.stack([(radius*p.cos()).a,(radius*p.sin()).a,z.a],axis=-1)

    @property
    def endvalues(self):
        if not hasattr(self,'_ends'):
            self._ends=np.asarray([[M.trace(t)[i] for M in self.modes] for t in (0.,1.) for i in range(3)])
        return self._ends


class World(legs.World):
    def __init__(self,c,L,u,W0,W1,opts):
        if not 0<opts['seam']<.25:raise ValueError('Overlapping hard-end restores')
        self.c,self.L,self.options=c,L,opts
        a=c.jets(np.full_like(u,c.s0),u);b=c.jets(np.full_like(u,c.s1),u)
        left,mid0,mid1,right=[g.Edge(u,legs.rigid(w,c,False)) for w in (W0,a,b,W1)]
        self.legs=[SpectralLeg(left,mid0,c.s0,opts),SpectralLeg(mid1,right,L-c.s1,opts)]
        self.axes=[(0.,c.s0),(c.s1,L)]
