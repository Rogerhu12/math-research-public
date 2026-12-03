"""A ball-bounded curve/height/radius map between two registered material collars.

The central graph uses azimuth and invariant height Z/R^lambda. Its supported
join to the same parent and to the emitted analytic-disk approximation is a
direct Euclidean combination of complete jets of actual positions.
"""
import numpy as np
from r938_fit_a_complete_wide_sphere_with_the_full_positive_disk_clamped_at_its_physical_rim import ORDERS


def given(a):
    a=np.asarray(a)
    return np.stack((a,0*a,0*a,0*a,0*a,0*a))


def product(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
        a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
        a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
        a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]))


def chain(a,y,p,q):
    return np.stack((y,p*a[1],p*a[2],p*a[3]+q*a[1]**2,
                     p*a[4]+q*a[1]*a[2],p*a[5]+q*a[2]**2))


def exp(a):
    z=np.exp(a[0])
    return chain(a,z,z,z)


def log(a):
    if np.min(a[0])<=0:raise ValueError('A positive scalar lost its domain')
    return chain(a,np.log(a[0]),1/a[0],-1/a[0]**2)


def radial_limit(eta,L,lam):
    # m=log M, e^(2m)+eta^2 e^(2 lambda m)=L^2 has exactly one root.
    e=eta[0];hi=np.full_like(e,np.log(L));lo=hi-1.
    def val(m):return np.exp(2*m)+e**2*np.exp(2*lam*m)-L**2
    while np.any(val(lo)>0):lo-=2.
    for _ in range(52):
        mid=(lo+hi)*.5;above=val(mid)>0
        hi=np.where(above,mid,hi);lo=np.where(above,lo,mid)
    m=(lo+hi)*.5;b=np.exp(2*lam*m);aa=np.exp(2*m)
    gm=2*(aa+lam*e**2*b);d=-2*e*b/gm
    dd=-(2*b+8*lam*e*b*d+4*(aa+lam**2*e**2*b)*d*d)/gm
    return chain(eta,m,d,dd)


def invariants(J,L,lam):
    x,y,Z=[J[...,i] for i in range(3)]
    r2=product(x,x)+product(y,y);lr=log(r2)*.5
    R=np.exp(lr[0]);r=exp(lr)
    ph=given(np.arctan2(y[0],x[0]))
    for i in (1,2):
        ph[i]=(x[0]*y[i]-y[0]*x[i])/r2[0]
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        ph[k]=(x[0]*y[k]-y[0]*x[k])/r2[0]-(r[i]*ph[j]+r[j]*ph[i])/R
    eta=product(Z,exp(-lam*lr))
    vv=log(radial_limit(eta,L,lam)-lr)
    return ph,eta,vv


def fixed_azimuth(data,ph):
    # Three radial traces at fixed PHI, using original time- and angle-jets.
    a=-ph[1]/ph[2];b=-(ph[3]+2*a*ph[4]+a*a*ph[5])/ph[2]
    return np.stack((data[0],data[1]+a*data[2],
                 data[3]+2*a*data[4]+a*a*data[5]+b*data[2]))


class Fourier:
    """Fixed real trigonometric polynomial, including one original even Nyquist."""
    def __init__(self,values,origin=0.,modes=None):
        n=values.shape[-1];last=n//2 if modes is None else min(n//2,modes)
        k=np.arange(last+1);a=np.fft.rfft(values,axis=-1)[...,:last+1]/n
        weights=np.full(len(k),2.);weights[0]=1.
        if n%2==0 and last==n//2:weights[-1]=1.
        self.c=a*(weights*np.exp(-1j*k*origin));self.k=k

    def at(self,u,j=0):
        shape=np.shape(u)
        if len(shape)==2 and shape[0]>1 and np.all(u==u[:1]):
            v=self.at(u[0],j)
            return np.broadcast_to(v[...,None,:],(*v.shape[:-1],*shape))
        u=np.ravel(u)
        a=(self.c*(1j*self.k)**j).reshape(-1,len(self.k))
        # Avoid a full grid-by-modes temporary in the frozen fine reads.
        out=np.empty((len(a),len(u)))
        for start in range(0,len(u),2048):
            ids=slice(start,start+2048)
            out[:,ids]=(a@np.exp(1j*self.k[:,None]*u[ids])).real
        return out.reshape((*self.c.shape[:-1],*shape))



def wrap(v):
    return (v+np.pi)%(2*np.pi)-np.pi


class Rim:
    def __init__(self,J,u,L,lam,length,nref,modes):
        # Reconstruct the three primitive physical traces in the source label.
        # The raw derivative fields are used only to report their disagreement.
        native=Fourier(np.stack((J[0],J[1],J[3])).transpose(0,2,1),u[0])
        def physical(at):
            q=native.at(at).swapaxes(1,2)
            u1=native.at(at,1).swapaxes(1,2);u2=native.at(at,2).swapaxes(1,2)
            return np.stack((q[0],q[1],u1[0],q[2],u1[1],u2[0]))
        self.raw_gap=np.linalg.norm(physical(u)-J,axis=-1).max(1)
        phi=np.arange(nref)*2*np.pi/nref;labels=phi.copy()
        for _ in range(18):
            X=physical(labels);height,_,_=invariants(X,L,lam)
            if min(height[2])<=.02:raise ValueError('Rim azimuth fails the registration gate')
            h=wrap(height[0]-phi)/height[2];labels-=np.clip(h,-.55,.55)
            if abs(h).max()<8e-14:break
        Jphi=physical(labels);az,eta,field=invariants(Jphi,L,lam)
        if abs(wrap(az[0]-phi)).max()>4e-12:raise ValueError('Azimuth registration failed')
        raw,_,_=invariants(physical(phi),L,lam)
        lift=np.stack((wrap(raw[0]-phi),length*raw[1],length**2*raw[3]))
        self.angular=Fourier(lift,modes=modes)
        scale=np.array([1.,length,length**2])[:,None]
        self.eta=Fourier(fixed_azimuth(eta,az)*scale,modes=modes)
        self.field=Fourier(fixed_azimuth(field,az)*scale,modes=modes)
        self.read=dict(sampled_min_azimuth_source=float(az[2].min()),
            sampled_min_fixed_azimuth_height_speed=float((self.eta.at(phi)[1]/length).min()),
            variable_azimuth_solve_error=float(abs(wrap(az[0]-phi)).max()),raw_cartesian_trace_gaps=self.raw_gap.tolist(),
            raw_min_ball_room=float((L-np.linalg.norm(Jphi[0],axis=-1)).min()))


def polynomial(x,co):
    y=given(0*x[0]+co[-1])
    for c in reversed(co[:-1]):
        y=product(y,x);y[0]+=c
    return y


def smooth(x):
    active=(x[0]>0)&(x[0]<1);q=polynomial(x,[0.,0.,0.,10.,-15.,6.]);q[:,~active]=0.
    q[0,x[0]>=1]=1.;return q


def primitives(x,width):
    # Left cutoff chi=1−smooth(s/width), and integrals of chi and s*chi.
    b=np.clip(x[0]/width,0.,1.);p=1.-(10*b**3-15*b**4+6*b**5)
    dp=-(30*b*b*(1-b)**2)/width
    g0=width*(b-2.5*b**4+3*b**5-b**6)
    g1=width**2*(b*b/2-2*b**5+2.5*b**6-6*b**7/7)
    return chain(x,g0,p,dp),chain(x,g1,x[0]*p,p+x[0]*dp)


def value(field,angle):
    v=field.at(angle[0]);d=field.at(angle[0],1);dd=field.at(angle[0],2)
    return np.stack([chain(angle,v[i],d[i],dd[i]) for i in range(3)])


class Bridge:
    """Separate physical flow radius, invariant height and increasing material azimuth."""
    def __init__(self,left,right,t0,t1,options):
        self.l=left;self.r=right;self.t0=t0;self.t1=t1;self.options=options
        self.L=options['origin_limit'];self.lam=options['lambda']
        angle=np.arange(4096)*2*np.pi/4096
        E=left.eta.at(angle);F=right.eta.at(angle);self.width=None
        for w in options['speed_widths']:
            gap=F[0]-E[0];center=(gap-.5*w*(E[1]+F[1])-w*w*(E[2]-F[2])/7)/(1-w)
            reserve=min(center.min(),np.min(E[1]-w*abs(E[2])),np.min(F[1]-w*abs(F[2])))
            if reserve>1e-5:
                self.width=w;break
        self.field_width=options['field_width']
        FL=left.field.at(angle);FR=right.field.at(angle)
        while self.field_width>.004 and max(np.max(self.field_width*abs(FL[1])+self.field_width**2*abs(FL[2])/2),
                    np.max(self.field_width*abs(FR[1])+self.field_width**2*abs(FR[2])/2))>1.3:
            self.field_width*=.75
        self.report=dict(field_width=self.field_width,sampled_min_height_gap=float((F[0]-E[0]).min()),chosen_width=self.width,
                         coarse_positive_center_and_rim_speed=float(reserve))
        if self.width is None:raise ValueError('No positive sampled two-ended invariant-height speed')
        self.freq=np.array(options['frequencies']);self.nb=options['radial_modes']
        self.dim=2*self.nb*len(self.freq)+self.nb*np.count_nonzero(self.freq)

    def prepare(self,t,u):
        nt,nu=len(t),len(u);xx=np.broadcast_to((t[:,None]-self.t0)/(self.t1-self.t0),(nt,nu))
        x=given(xx.copy());x[1]=1/(self.t1-self.t0)
        U=given(np.broadcast_to(u,(nt,nu)).copy());U[2]=1.
        one=given(0.*xx+1.);y=one-x
        if min(xx.ravel())< -1e-12 or max(xx.ravel())>1+1e-12:raise ValueError('Bridge called past the rims')
        # Local time Taylor corrections and a convex blend of the end lifts.
        l,r=value(self.l.angular,U),value(self.r.angular,U);w=self.width
        s=smooth(x);xl=one-smooth(x/w);xr=one-smooth(y/w)
        ph=U+product(one-s,l[0])+product(s,r[0])
        ph+=product(xl,product(x,l[1])+.5*product(product(x,x),l[2]))
        ph+=product(xr,-product(y,r[1])+.5*product(product(y,y),r[2]))
        env=product(product(product(x,x),x),product(product(y,y),y))*64.
        return x,U,ph,env

    def jets(self,t,u,z,coordinates=False):
        x,U,ph,env=self.prepare(t,u);one=given(1.+0*x[0]);y=one-x
        def family(offset,freq,angle,sine=False):
            out=given(0*x[0]);rq=x*2-one
            for i in range(self.nb):
                # Shifted Legendre polynomials on the physical interval.
                poly=np.polynomial.Legendre.basis(i).convert(kind=np.polynomial.Polynomial).coef
                spatial=product(env,polynomial(rq,poly))
                ac=given(0*x[0])
                for k in freq:
                    a=k*angle
                    if sine:mode=chain(a,np.sin(a[0]),np.cos(a[0]),-np.sin(a[0]))
                    else:mode=chain(a,np.cos(a[0]),-np.sin(a[0]),-np.cos(a[0]))
                    ac+=z[offset]*mode;offset+=1
                out+=product(spatial,ac)
            return out,offset
        dph,p=family(0,self.freq[self.freq!=0],U,True);ph+=dph
        l,r=value(self.l.eta,ph),value(self.r.eta,ph);w=self.width
        c=(r[0]-l[0]-.5*w*(l[1]+r[1])-w*w*(l[2]-r[2])/7)/(1-w)
        j0,j1=primitives(x,w);k0,k1=primitives(y,w)
        eta=l[0]+product(c,x)+product(l[1]-c,j0)+product(l[2],j1)
        eta+=product(r[1]-c,given(0*x[0]+w/2)-k0)-product(r[2],given(0*x[0]+w*w/7)-k1)
        dh,p=family(p,self.freq,ph);eta+=dh
        lf,rf=value(self.l.field,ph),value(self.r.field,ph);sw=smooth(x)
        z0=product(one-sw,lf[0])+product(sw,rf[0])
        z0+=product(one-smooth(x/self.field_width),product(x,lf[1])+.5*product(product(x,x),lf[2]))
        z0+=product(one-smooth(y/self.field_width),-product(y,rf[1])+.5*product(product(y,y),rf[2]))
        dz,p=family(p,self.freq,ph);z0+=dz
        if p!=len(z):raise ValueError('Control layout mismatch')
        if coordinates:return ph,eta,z0
        M=radial_limit(eta,self.L,self.lam)
        if np.max(z0[0])>5. or np.min(z0[0])< -32.:raise ValueError('Degenerate flow radius or numerical room')
        lr=M-exp(z0);R=exp(lr)
        cp=chain(ph,np.cos(ph[0]),-np.sin(ph[0]),-np.cos(ph[0]))
        sp=chain(ph,np.sin(ph[0]),np.cos(ph[0]),-np.sin(ph[0]))
        X=np.stack((product(R,cp),product(R,sp),product(eta,exp(self.lam*lr))),axis=-1)
        det=ph[2]*eta[1]-ph[1]*eta[2]
        return X,dict(min_phi_u=float(ph[2].min()),min_quotient_jac=float(det.min()),
                      min_fixed_phi_eta_t=float((det/np.maximum(1e-15,ph[2])).min()),
                      max_log_radius_parameter=float(z0[0].max()))


def join(a,b,t,left,right):
    x=given(np.broadcast_to((t[:,None]-left)/(right-left),a.shape[1:3]).copy());x[1]=1/(right-left)
    W=smooth(x)
    return np.stack([a[...,k]+product(W,b[...,k]-a[...,k]) for k in range(a.shape[-1])],axis=-1)
