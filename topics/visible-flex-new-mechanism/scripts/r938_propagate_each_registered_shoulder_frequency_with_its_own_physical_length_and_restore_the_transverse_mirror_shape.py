"""Propagate the full shoulder traces by their individual angular frequencies on a physical polar disk."""
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator,PPoly
import r938_extend_the_exactly_closed_physical_meridians_to_one_disk_while_preserving_the_four_mirrors_of_every_angular_band as parent

sp=parent.sp


class RestoredRadius(parent.Radius):
    def __init__(self,mer,data,canonical):
        self.m=mer;self.windows=data['windows'];self.z=data['amplitudes']
        w=data['multiplier_controls'].copy()
        w[0]=w[1]=max(mer.rate(i,np.array([0.]))[0][0] for i in range(2))
        w[-1]=max(data['ell'])*mer.r
        self.w=BSpline(np.r_[np.zeros(3),data['multiplier_breaks'],np.ones(3)],w,3)
        self.acc=PPoly(canonical['polar_acceleration_coefficients'],canonical['polar_acceleration_breaks'])
        self.v=self.acc.antiderivative();self.p=self.v.antiderivative();self.K0=self.true_k(np.array([0.]))[0]
    def transverse(self,s,endvalues):
        x=np.clip(s/self.m.R,0.,1.);a=self.m.values(s)[1]*self.m.r
        t=.015*(4*x*(1-x))**2
        den=a.sum(axis=1)+np.hypot(a[:,0]-a[:,1],t*a[:,0]*a[:,1])
        w=self.w(x);shift=np.zeros_like(x)
        for z,(l,r) in zip(self.z,self.windows):
            xx=np.clip((x-l)/(r-l),0.,1.);shift+=z*64*xx**3*(1-xx)**3
        coef=2*(w+w*(1-w)*shift)/self.m.r
        ell=np.tile(endvalues,(len(s),1))
        np.divide(coef[:,None]*a[:,::-1],den[:,None],out=ell,where=(x<1-1e-12)[:,None]&(den>0)[:,None])
        return ell


def propagators(t,gamma):
    # Signed t is rho minus R. B[radial derivative, prescribed derivative]
    # has identity two-jet at t=0 for every individual Fourier mode.
    g=np.asarray(gamma)[None,:];t=np.asarray(t)[:,None];z=g*t
    E=np.exp(z)
    C0=1-z+z*z/2;C1=t*(1-z);C2=t*t/2+z*0
    D0=g*z*z/2;D1=1-z-z*z;D2=t*(1+z/2)
    A0=g*g*z*(1+z/2);A1=-g*z*(3+z);A2=1+2*z+z*z/2
    return E[None,None]*np.stack([np.stack([C0,C1,C2]),np.stack([D0,D1,D2]),np.stack([A0,A1,A2])])


class Spectrum:
    def __init__(self,mer,radius,ruling,surface,opts):
        self.mer=mer;self.radius=radius;self.ruling=ruling;self.R=mer.R
        self.mir=np.arange(4)*np.pi/2;self.distance=opts['true_seam_distance']
        self.cache={};self.low=surface.low
        count=opts['angular_source_count']
        if count%2:raise ValueError('Use an even angular transform')
        u0=np.arange(count)*2*np.pi/count;D=self.residual(u0)
        self.k=np.arange(count//2+1);self.coeff=np.fft.rfft(D[:,0],axis=1)/count
        self.coeff[:,1:-1]*=2
        self.axis=self.residual(self.mir)[:,:2]
        self.cached_low_source=surface
    def residual(self,u):
        W=self.ruling.rectangle(self.distance,u)[0]*np.array([1.,-1.,1.])[:,None,None,None]
        return W-self.low(np.array([self.R]),u)[:,:,0]
    def angular(self,u):
        key=np.asarray(u).tobytes()
        if key not in self.cache:
            h=parent.hermite_basis(u,self.mir);k=self.k
            proj=np.einsum('ipmc,pjmu->ijuc',self.axis,h,optimize=True)
            E=np.exp(1j*np.outer(k,u));F=np.exp(1j*np.outer(k,self.mir))
            terms=[]
            for j in range(3):
                er=(1j*k[:,None])**j*E
                for p in range(2):er-=((1j*k[:,None])**p*F)@h[p,j]
                if j<2:er[:,np.isin(u,self.mir)]=0.
                terms.append(er)
            angular=np.stack(terms)
            # The last residual is the genuine full original rim less every resolved
            # Fourier mode and the full low Hermite polynomial. Its own modal
            # continuation occupies the same physical width as the Nyquist band.
            projected_modes=np.stack([np.einsum('ikc,ku->iuc',self.coeff,a,optimize=True).real for a in angular],axis=1)
            tail=self.residual(u)-proj-projected_modes
            self.cache[key]=angular,tail,proj
        return self.cache[key]


class Surface(parent.Disk):
    def __init__(self,mer,radius,ruling,data,held,canonical,opts,design,spectrum=None):
        self.mer=mer;self.radius=radius;self.ruling=ruling;self.R=mer.R;self.H=mer.H
        self.ell=data['ell'];self.angles=mer.angles;self.B=1/mer.r
        self.mir=np.arange(4)*np.pi/2;self.axis_side=np.array([0,1,0,1])
        self.intvel=[lambda s,i=i:mer.values(s)[0][0,:,i] for i in range(2)]
        self.hard_distance=opts['true_seam_distance'];self.width=self.R*design['outer_width']
        self.spec=Spectrum(mer,radius,ruling,self,opts) if spectrum is None else spectrum
        self.rate=design['angular_decay']/float(data['Pj'])
        new=np.r_[held['rho']/self.R,1-np.geomspace(2e-11,.12,231),np.geomspace(2e-9,.07,115),np.linspace(0,1,opts['force_stations']),
                  np.exp(canonical['log_radius_knots']),1-self.width/self.R]
        self.trace_s=self.R*parent.extension.separated(np.clip(np.r_[0.,new,1.],0.,1.),1.)
        self.trace_s[-1]=self.R
        self.y=np.log(self.trace_s[1:]/self.R)
        dd=self.force(self.trace_s[1:])
        self.force_pre_closure=dd[-1].copy()
        smooth=sp.cutoff(self.R-self.trace_s[1:],self.width)[0]
        dd-=smooth[:,None,None]*dd[-1:].copy();dd[-1]=0
        self.dtab=dd;self.forces=PchipInterpolator(self.y,dd,axis=0,extrapolate=False)
        self.F=self.forces.antiderivative(2);self.F1=self.F.derivative()
    def base(self,s,u,blocks=None):
        base=self.low(s,u)
        k=self.spec.k;co=self.spec.coeff;R=self.R;g=self.rate
        angular,tail,proj=self.spec.angular(u)
        for start in range(0,len(s),24):
            end=min(start+24,len(s));sl=slice(start,end);t=s[sl]-R
            if np.all(-t>=self.width):continue
            B=propagators(t,g*k);c,dc,ddc=sp.cutoff(-t,self.width);dc=-dc
            # Product rule for the common C2 radial window.
            B[2]=c[None,:,None]*B[2]+2*dc[None,:,None]*B[1]+ddc[None,:,None]*B[0]
            B[1]=c[None,:,None]*B[1]+dc[None,:,None]*B[0]
            B[0]*=c[None,:,None]
            d=np.einsum('aits,isc->atsc',B,co,optimize=True)
            hc=sp.cardinal(t,self.width,1)
            for i in range(3):
                for j in range(3):
                    bulk=np.einsum('tkc,ku->tuc',d[i],angular[j],optimize=True).real
                    remainder=np.einsum('at,auc->tuc',B[i,:,:,-1],tail[:,j],optimize=True)
                    common=np.einsum('at,auc->tuc',hc[i],proj[:,j],optimize=True)
                    base[i,j,sl]+=bulk+remainder+common
        return base
    def force(self,s):
        Y=self.base(s,self.mir)
        T=Y[1,0];T=T/np.linalg.norm(T,axis=-1,keepdims=True)
        et=np.column_stack((-np.sin(self.mir),np.cos(self.mir),np.zeros(4)))
        N=np.cross(T,et[None]);p,v,k=self.radius.evaluate(s)
        target=self.radius.transverse(s,self.ell)
        return -p[:,None,None]*v[:,None,None]*T-p[:,None,None]**2*target[:,self.axis_side,None]*N-Y[0,2]
