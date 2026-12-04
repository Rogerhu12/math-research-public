"""Physical cylindrical coordinates for a wide bridge with two hard boundary jets."""
import numpy as np
from scipy.interpolate import BSpline
import r938_make_one_whole_wide_bridge_from_the_two_released_mirrors_and_frequency_resolved_hard_rim_jets as cart

QUARTER = np.pi / 2
JETS = cart.JETS


def chain(j, y, g, h):
    return np.stack((y, g*j[1], g*j[2], g*j[3]+h*j[1]**2,
                     g*j[4]+h*j[1]*j[2], g*j[5]+h*j[2]**2))


def multiply(a, b):
    return np.stack((a[0]*b[0], a[1]*b[0]+a[0]*b[1], a[2]*b[0]+a[0]*b[2],
                     a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
                     a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
                     a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]))


def ceiling(eta, pole_radius, lam):
    """Log horizontal radius of the centered ball at orbit height eta."""
    x=np.full(eta.shape,np.log(pole_radius),dtype=np.result_type(eta,float))
    # For lambda in (0,1], the scalar defining function is increasing and convex.
    # Newton starting at log(pole_radius) stays above the unique root.
    for _ in range(32):
        c=np.exp(2*x);v=np.exp(2*lam*x);b=v*eta**2;d=c+lam*b
        step=(c+b-pole_radius**2)/(2*d)
        x-=step
        if np.max(abs(step))<2e-15:break
    c=np.exp(2*x);v=np.exp(2*lam*x);b=v*eta**2;d=c+lam*b
    if np.max(abs(c+b-pole_radius**2))>3e-12:raise ValueError('Unresolved implicit radius of the ball')
    g=-eta*v/d
    h=-((2*c+2*lam**2*b)*g*g+4*lam*eta*v*g+v)/d
    return x,g,h


def compose_angle(a, phi):
    """Input derivatives of a(s,phi) are physical, including its radial column."""
    return np.stack((a[0], a[1]+a[2]*phi[1], a[2]*phi[2],
                     a[3]+2*a[4]*phi[1]+a[5]*phi[1]**2+a[2]*phi[3],
                     (a[4]+a[5]*phi[1])*phi[2]+a[2]*phi[4],
                     a[5]*phi[2]**2+a[2]*phi[5]))


def spatial(phi, eta, gap, radius, lam):
    """rho=log R_max(eta)-exp(gap) ensures the full position is in the ball."""
    E=chain(eta,*ceiling(eta[0],radius,lam))
    y=np.exp(gap[0]);rho=E-chain(gap,y,y,y);R=np.exp(rho[0])
    Rj=chain(rho,R,R,R);zj=np.exp(lam*rho[0])
    c=np.cos(phi[0]);s=np.sin(phi[0])
    return np.stack((multiply(Rj,chain(phi,c,-s,-c)),multiply(Rj,chain(phi,s,c,-s)),
                     multiply(eta,chain(rho,zj,lam*zj,lam**2*zj))),axis=-1)


class Port:
    def __init__(self,hard):
        # Retain precisely the three independent physical traces from one Fourier position.
        self.spec=cart.mirrored(cart.transform(hard[[0,1,3]]))
    def material(self,u):
        v=cart.evaluate(self.spec[:,None],u)[:,0]
        z=v[...,0]+1j*v[...,1]
        if np.min(abs(z[0]))<.01:raise ValueError('Hard port approaches the cylindrical axis')
        base=np.log(abs(z[0]))+1j*(u+np.angle(z[0]*np.exp(-1j*u)))
        d=z[1]/z[0];a=z[2]/z[0]
        log=np.stack((base,d,a,z[3]/z[0]-d*d,z[4]/z[0]-d*a,z[5]/z[0]-a*a))
        return log.real,log.imag,v[...,2]
    def inverse(self,phi):
        lo=np.zeros_like(phi);hi=np.full_like(phi,QUARTER)
        u=phi.copy()
        for _ in range(44):
            _,p,_=self.material(u);res=p[0]-phi
            if np.max(abs(res))<1e-13:break
            lo=np.where(res<0,u,lo);hi=np.where(res>0,u,hi)
            dest=u-res/p[2];u=np.where((dest>=lo)&(dest<=hi),dest,(lo+hi)/2)
        _,p,_=self.material(u)
        if np.max(abs(p[0]-phi))>3e-12 or np.min(p[2])<=0:raise ValueError('Hard angular inverse lost its branch')
        return u
    def boundary(self,q,radius,lam):
        v,phi,Z=self.material(q);angular=phi[[0,1,3]].copy();angular[0]-=q
        u=self.inverse(q);v,phi,Z=self.material(u)
        Rpow=np.exp(-lam*v[0]);eta=multiply(Z,chain(v,Rpow,-lam*Rpow,lam**2*Rpow))
        h=chain(eta,*ceiling(eta[0],radius,lam))-v
        if np.min(h[0])<=0:raise ValueError('A hard position reaches the chosen ball')
        gap=chain(h,np.log(h[0]),1/h[0],-1/h[0]**2)
        du=-phi[1]/phi[2];ddu=-(phi[3]+2*phi[4]*du+phi[5]*du**2)/phi[2]
        def fixed(v):
            return np.stack((v[0],v[1]+v[2]*du,v[3]+2*v[4]*du+v[5]*du**2+v[2]*ddu))
        return np.stack((angular,fixed(eta),fixed(gap)))


def half_spectrum(v,odd):
    """Single amplitude for each mode 2k on the mirrored physical quarter."""
    n=v.shape[-1]-1
    if odd:
        vv=v.copy();vv[...,0]=0.;vv[...,-1]=0.
        ext=np.concatenate((vv,-vv[...,-2:0:-1]),axis=-1)
    else:ext=np.concatenate((v,v[...,-2:0:-1]),axis=-1)
    c=np.fft.rfft(ext,axis=-1)/(2*n);c[...,1:-1]*=2
    if odd:
        coeff=-c.imag;coeff[...,0]=0.;coeff[...,-1]=0.
    else:coeff=c.real.copy()
    return coeff


def harmonic(u, nm, odd, order):
    k=2*np.arange(nm);a=np.asarray(u)[...,None]*k+order*np.pi/2
    return (np.sin(a) if odd else np.cos(a))*k**order


def controls(edge,br,L):
    """Quintic clamped radial control curves; edge contains derivatives in physical s."""
    br=np.asarray(br);t=np.r_[[0.]*5,br,[1.]*5];m=len(t)-6
    C=np.zeros((edge.shape[1],m,edge.shape[-1]))
    for side in (0,1):
        v=edge[side];b=(br if side==0 else 1-br[::-1])*L;sg=1-2*side
        d0=v[:,0];d1=sg*v[:,1];d2=v[:,2]
        c1=d0+b[1]/5*d1;c2=c1+b[2]/5*(d1+b[1]/4*d2)
        for row,a in enumerate((d0,c1,c2)):C[:,row if side==0 else -1-row]=a
    grev=np.array([np.mean(t[j+1:j+6]) for j in range(m)])
    rel=(grev[3:-3]-grev[2])/(grev[-3]-grev[2])
    C[:,3:-3]=C[:,2,None]+rel[None,:,None]*(C[:,-3,None]-C[:,2,None])
    return t,C,grev


def scalar_bound(coeff,odd,n,lower=True):
    """Numerical analytic interpolation inequality, including every retained mode."""
    u=np.linspace(0.,QUARTER,n+1);k=2*np.arange(coeff.shape[-1])
    rows=coeff@harmonic(u,len(k),odd,0).T
    e=(QUARTER/n)**2*(abs(coeff)@(k*k))/8
    return rows.min(axis=-1)-e if lower else rows.max(axis=-1)+e


class Graph:
    def __init__(self,ports,L,radius,lam,xknots,angular_samples,modes,proof_samples):
        self.L=L;self.radius=radius;self.lam=lam;self.ports=ports
        if not (0<lam<=1 and 2<=modes<=angular_samples):raise ValueError('Invalid cylindrical chart size')
        u=np.linspace(0.,QUARTER,angular_samples+1)
        edge=np.stack([p.boundary(u,radius,lam) for p in ports])
        data=np.stack([half_spectrum(edge[:,i],i==0)[...,:modes] for i in range(3)],axis=1)
        self.t,self.C,self.grev=controls(data,xknots,L)
        self.rad=BSpline(self.t,np.eye(self.C.shape[1]),5)
        self.proof_samples=proof_samples
    def bounds(self,C):
        k=2*np.arange(C.shape[-1])
        angle=scalar_bound(C[0]*k,False,self.proof_samples)+1
        scale=np.array([5/(self.t[i+6]-self.t[i+1])/self.L for i in range(C.shape[1]-1)])
        speed=scalar_bound(np.diff(C[1],axis=0)*scale[:,None],False,self.proof_samples)
        return dict(azimuth_lower=float(angle.min()),height_speed_lower=float(speed.min()),
                    azimuth_row=int(np.argmin(angle)),height_speed_row=int(np.argmin(speed)))
    def field(self,c,x,u,odd):
        r=[self.rad(x,nu=i)/self.L**i@c for i in range(3)]
        if u.ndim==1:
            return np.stack([r[i]@harmonic(u,c.shape[1],odd,j).T for i,j in JETS])
        # All angular evaluations on each material ring use its own physical azimuth.
        if u.shape[0]!=len(x):raise ValueError('Different radial layouts')
        return np.stack([np.einsum('rk,ruk->ru',r[i],harmonic(u,c.shape[1],odd,j),optimize=True)
                         for i,j in JETS])
    def jets(self,x,u,C=None):
        C=self.C if C is None else C
        x=np.asarray(x);u=np.asarray(u)
        phi=self.field(C[0],x,u,True);phi[0]+=u;phi[2]+=1
        e=self.field(C[1],x,phi[0],False);g=self.field(C[2],x,phi[0],False)
        eta=compose_angle(e,phi);gap=compose_angle(g,phi)
        return spatial(phi,eta,gap,self.radius,self.lam),dict(
            azimuth_u=phi[2],height_s_at_fixed_azimuth=e[1],height=eta[0],log_gap=gap[0])
