"""A smooth convex mother, its exact parallel body, and two perpendicular material disks."""
import numpy as np
from scipy.interpolate import BSpline

D = .74
SMOOTH = .012
RHO = 1/3
R = 1+RHO
PORT = .62
FREE = .68
ROUND = .760
RAMP = .018
FREQUENCY = 75
MARKS = [(-.18,-.13,.085,.000002,.25),(.18,-.13,.085,.000002,.375),
         (-.18,.13,.085,.000002,.50),(.18,.13,.085,.000004,.675)]
SIGNED_LABEL_BOUND = np.sqrt(2)*PORT


class Jet:
    """Value and the two first and three second derivatives in (u,p)."""
    def __init__(self,v,u=0.,p=0.,uu=0.,up=0.,pp=0.):
        self.v,self.u,self.p,self.uu,self.up,self.pp=np.broadcast_arrays(v,u,p,uu,up,pp)
    def __add__(self,a):
        a=jet(a)
        return Jet(*[x+y for x,y in zip(self.six(),a.six())])
    __radd__=__add__
    def __neg__(self):return Jet(*[-x for x in self.six()])
    def __sub__(self,a):return self+(-jet(a))
    def __rsub__(self,a):return jet(a)+(-self)
    def __mul__(self,a):
        a=jet(a)
        return Jet(self.v*a.v,self.u*a.v+self.v*a.u,self.p*a.v+self.v*a.p,
                   self.uu*a.v+2*self.u*a.u+self.v*a.uu,
                   self.up*a.v+self.u*a.p+self.p*a.u+self.v*a.up,
                   self.pp*a.v+2*self.p*a.p+self.v*a.pp)
    __rmul__=__mul__
    def six(self):return self.v,self.u,self.p,self.uu,self.up,self.pp
    def chain(self,v,d,dd):
        return Jet(v,d*self.u,d*self.p,d*self.uu+dd*self.u*self.u,
                   d*self.up+dd*self.u*self.p,d*self.pp+dd*self.p*self.p)


def jet(a):return a if isinstance(a,Jet) else Jet(a)
def sn(a):return a.chain(np.sin(a.v),np.cos(a.v),-np.sin(a.v))
def cs(a):return a.chain(np.cos(a.v),-np.sin(a.v),-np.cos(a.v))


def length(a,zero_ok=False):
    value=np.sqrt(np.maximum(a.v,0.))
    if not zero_ok and np.any(value<=0):raise ArithmeticError('a nonzero normal was required')
    safe=np.where(value>0,value,1.)
    return a.chain(value,.5/safe,-.25/safe**3)


def smooth(x):
    t=np.clip(x,0.,1.)
    return t**3*(10-15*t+6*t*t)


def smooth_d(x):
    t=np.clip(x,0.,1.)
    return 30*t*t*(1-t)**2


def smooth_dd(x):
    t=np.clip(x,0.,1.)
    return 60*t*(1-t)*(1-2*t)


def integral(x):
    t=np.clip(x,0.,1.)
    return t**4*(2.5-3*t+t*t)+np.maximum(x-1.,0.)


def tilt_clock(u):
    width=np.pi-2*ROUND;rate=np.pi/(2*(width-RAMP));s=u.v-ROUND
    a=s/RAMP;b=(s-width+RAMP)/RAMP
    v=np.pi/2-rate*RAMP*(integral(a)-integral(b))
    v=np.where(s<=0,np.pi/2,np.where(s>=width,0.,v))
    return u.chain(v,-rate*(smooth(a)-smooth(b)),-rate*(smooth_d(a)-smooth_d(b))/RAMP)


def minimum(a):
    width=2*SMOOTH;t=(a.v-D+SMOOTH)/width
    m=np.where(t<=0,a.v,np.where(t>=1,D,D-SMOOTH+width*(t-integral(t))))
    dm=1-smooth(t);dd=-smooth_d(t)/width;ddd=-smooth_dd(t)/width**2
    return a.chain(m,dm,dd),a.chain(dm,dd,ddd)


def cutoff(distance,inner,outer):
    z=(distance.v-inner)/(outer-inner)
    return distance.chain(1-smooth(z),-smooth_d(z)/(outer-inner),-smooth_dd(z)/(outer-inner)**2)


def moving_six(u,p):
    u,p=np.broadcast_arrays(u,p);u=Jet(u.ravel(),u=1.);p=Jet(p.ravel(),p=1.)
    alpha=tilt_clock(u);ca,sa=cs(alpha),sn(alpha)
    su,cu,cp,sp=sn(u),cs(u),cs(p),sn(p)
    nx=ca*su*cp+sa*cu;ny=su*sp;nz=-sa*su*cp+ca*cu
    x,g=minimum(nx);negz,h=minimum(-nz);z=-negz
    normal=[h*nx,g*h*ny,g*nz]
    radius=length(sum(v*v for v in normal))
    inv=radius.chain(1/radius.v,-1/radius.v**2,2/radius.v**3)
    x,y,z=[c+RHO*inv*v for c,v in zip((x,ny,z),normal)]
    # This genuine negative-curvature patch is on the free spherical bridge.
    dist=length(x*x+(y-R)*(y-R)+z*z,zero_ok=True)
    eta=cutoff(dist,.04,.22)
    y=y+eta*(1-cs(FREQUENCY*x))*(1/FREQUENCY**2)
    return np.stack([np.stack(v.six(),axis=1) for v in (x,y,z)],axis=-1)


def marked_six(six,u):
    u=np.asarray(u).ravel();ret=six.copy()
    active=u>=np.pi-FREE
    if not np.any(active):return ret
    x=Jet(*ret[active,:,0].T);y=Jet(*ret[active,:,1].T)
    bump=jet(np.zeros_like(x.v))
    for cx,cy,rad,h,ex in MARKS:
        t=((x-cx)*(x-cx)+(y-cy)*(y-cy))*(1/rad**2)
        r=np.clip(t.v,0.,1.);g=1-r;b=1+ex/2
        f=g**5*(1+r**b)
        df=-5*g**4*(1+r**b)+g**5*b*r**(b-1)
        safe=np.where(r>0,r,1.)
        ddf=20*g**3*(1+r**b)-10*g**4*b*r**(b-1)+g**5*b*(b-1)*safe**(b-2)
        bump=bump+h*t.chain(f,df,ddf)
    ret[active,:,2]-=np.stack(bump.six(),axis=1)
    return ret


def rotate(six,beta):
    t=np.asarray(beta);c,s=np.cos(t),np.sin(t);out=six.copy()
    out[:,:,0]=c*six[:,:,0]+s*six[:,:,1];out[:,:,1]=-s*six[:,:,0]+c*six[:,:,1]
    return out


def radial_splines(u,n):
    # Removing the first and last three cubic controls leaves each new
    # Cartesian vector field clamped through order two at both planar ports.
    total=n+6;knots=np.r_[[FREE]*4,np.linspace(FREE,np.pi-FREE,total-2)[1:-1], [np.pi-FREE]*4]
    B=BSpline(knots,np.eye(total)[:,3:-3],3,extrapolate=False)
    u=np.asarray(u);on=(u>FREE)&(u<np.pi-FREE)
    out=np.zeros((3,len(u),n))
    for j in range(3):out[j,on]=B(u[on],nu=j)
    return out


def designs(u,p,n,m):
    u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
    b=radial_splines(u,n)
    angles=[[np.ones_like(p),np.zeros_like(p),np.zeros_like(p)]]
    for j in range(1,m+1):
        c,s=np.cos(j*p),np.sin(j*p)
        angles.extend(((c,-j*s,-j*j*c),(s,j*c,-j*j*s)))
    a=np.array(angles).transpose(1,2,0)
    return np.stack([(b[i,:,:,None]*a[j,:,None,:]).reshape(len(u),-1)
                     for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]],axis=1)


class Sphere:
    def __init__(self,config):
        self.cfg=config;self.n=config['radial_controls'];self.m=config['angular_harmonics']
        self.rank=self.n*(2*self.m+1);self.cache={}

    def raw(self,u,p):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        key=(u.tobytes(),p.tobytes())
        if key not in self.cache:
            if len(self.cache)>=48:self.cache.clear()
            self.cache[key]=(moving_six(u,p),designs(u,p,self.n,self.m))
        return self.cache[key]

    def six(self,u,p,q,beta=0.):
        u,p=np.broadcast_arrays(u,p)
        base,phi=self.raw(u,p+beta)
        v=base+phi@q.reshape(self.rank,3)
        return marked_six(rotate(v,beta),u)

    def shifts(self,q):
        blocks=q.reshape(self.n,2*self.m+1,3)
        # The nonnegative clamped radial splines sum to at most one.
        # Each real sine/cosine pair is bounded by the operator norm.
        return float(max(np.linalg.norm(b[0])+sum(np.linalg.svd(b[j:j+2],compute_uv=False)[0]
                         for j in range(1,2*self.m+1,2)) for b in blocks))

    def new_metric(self,u,q):
        u=np.asarray(u);n=self.cfg['metric_angles'];p=2*np.pi*np.arange(n)/n
        U,P=np.meshgrid(u,p,indexing='ij');raw,phi=self.raw(U,P)
        Y=(raw+phi@q.reshape(self.rank,3)).reshape(len(u),n,6,3)
        tang=Y[:,:,1:3]
        return np.mean(tang@np.swapaxes(tang,-2,-1),axis=1)
