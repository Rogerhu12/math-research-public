"""Change the curvature of an actual osculating cylinder while preserving its axial and circular arclength on the central patch."""
import numpy as np
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import dotjets,power,times


def product(a,b):
    return times(a,b[:,:,None])[:,:,0]


def plus(a,value):
    b=a.copy();b[:,0]+=value
    return b


def scalar(a,f,first,second):
    val=a[:,0];d=first(val);dd=second(val);out=d[:,None]*a
    out[:,0]=f(val);out[:,3]+=dd*a[:,1]**2
    out[:,4]+=dd*a[:,1]*a[:,2];out[:,5]+=dd*a[:,2]**2
    return out


def cutoff(r2):
    # The independent variable is the squared Euclidean radius divided by R squared. This has no square-root singularity.
    lo=.16;den=1.-lo;x=np.clip((r2[:,0]-lo)/den,0.,1.);w=1.-x**3*(10.+x*(-15.+6.*x))
    dw=-30.*x*x*(1.-x)**2/den;dd=-60.*x*(1.-x)*(1.-2.*x)/den**2
    out=r2*dw[:,None];out[:,0]=w;out[:,3]+=dd*r2[:,1]**2;out[:,4]+=dd*r2[:,1]*r2[:,2];out[:,5]+=dd*r2[:,2]**2
    return out


def time_window(t,center,width):
    if width is None:return 1.
    x=min(1.,abs(float(t)-center)/width)
    return 1.-x**3*(10.+x*(-15.+6.*x))


def principal(y):
    T=y[1:3];g=T@T.T;L=np.linalg.inv(np.linalg.cholesky(g));frame=L@T
    n=np.cross(frame[0],frame[1]);n/=np.linalg.norm(n)
    h=(y[3:6]@n)[[0,1,1,2]].reshape(2,2);v,U=np.linalg.eigh(L@h@L.T)
    return n,v,U.T@frame


class OsculatingCylinder:
    def __init__(self,center,tangent,normal,k0,k1,radius,time=0.,width=None):
        self.center=np.asarray(center,float);self.e=np.asarray(tangent,float);self.n=np.asarray(normal,float)
        self.k0=float(k0);self.k1=float(k1);self.radius=float(radius);self.time=float(time);self.width=width
        if self.radius<=0 or abs(self.k0)*self.radius>=.7 or (width is not None and width<=0):raise ValueError('invalid Fermi chart collar')
        if abs(self.e@self.n)>2.e-8 or max(abs(np.linalg.norm(self.e)-1.),abs(np.linalg.norm(self.n)-1.))>2.e-8:
            raise ValueError('nonorthonormal osculating frame')
    def spec(self):
        return dict(center=self.center.tolist(),tangent=self.e.tolist(),normal=self.n.tolist(),k0=self.k0,k1=self.k1,
                    radius=self.radius,time=self.time,width=self.width)
    def global_bounds(self,gain=1.):
        r=self.radius;k=abs(self.k0);m=1.-k*r;u=r/m;dk=abs(gain*(self.k1-self.k0))
        delta=dk*(.5*u*u+r*u)
        # On the full supporting ball |s|<=r/m and |h|<=r. The quintic cutoff acts on squared radius.
        grad=dk*np.hypot((r+(1.+k*r)*u)/m,u)+delta*2.*(15./8.)/(.84*r)
        return dict(maximum_world_displacement=delta,maximum_world_differential_change=grad,unit_frame_inverse_bound_in_floating_arithmetic=bool(grad<1.))
    def apply(self,Y,t,gain=1.):
        shift=gain*time_window(t,self.time,self.width)
        if not shift:return Y
        R=self.radius;K=self.k0;k=K+shift*(self.k1-K)
        keep=np.sum((Y[:,0]-self.center)**2,axis=1)<R*R
        if not np.any(keep):return Y
        A=Y[keep].copy();A[:,0]-=self.center;X=A@self.e;Z=A@self.n
        if K==0.:
            s=X;h=Z
        else:
            den=plus(-K*Z,1.);sx=K*X
            ratio=product(sx,power(den,-1.))
            s=scalar(ratio,np.arctan,lambda v:1./(1.+v*v),lambda v:-2.*v/(1.+v*v)**2)/K
            # h=(1-sqrt((1-Kz)^2+K²x²))/K is rationalized before differentiation.
            norm=power(product(den,den)+product(sx,sx),.5)
            h=product(2.*Z-K*(product(X,X)+product(Z,Z)),power(plus(norm,1.),-1.))
        if k==0.:
            new_x=s;new_z=h
        else:
            theta=k*s
            sine=scalar(theta,np.sin,np.cos,lambda v:-np.sin(v));cosine=scalar(theta,np.cos,lambda v:-np.sin(v),lambda v:-np.cos(v))
            half=scalar(.5*theta,np.sin,np.cos,lambda v:-np.sin(v))
            new_x=product(sine/k,plus(-k*h,1.))
            new_z=2.*product(half,half)/k+product(h,cosine)
        change=(new_x-X)[:,:,None]*self.e+(new_z-Z)[:,:,None]*self.n
        w=cutoff(dotjets(A,A)/(R*R));out=Y.copy();out[keep]+=times(w,change)
        return out


def install(y,t,D,relative_width,goal,fix_initial):
    n,ev,V=principal(y);j=int(np.argmax(abs(ev)));k=float(ev[j]);limit=goal/(.1*D)
    if abs(k)<=limit:return None
    R=min(relative_width*D,.65/abs(k));target=float(np.clip(k,-limit,limit))
    if fix_initial and t<=0.:return None
    width=min(.36,float(t)) if fix_initial else None
    return OsculatingCylinder(y[0],V[j],n,k,target,R,time=float(t),width=width)


def apply_sequence(Y,t,models,scale=1.):
    for z in models:Y=z.apply(Y,t,scale)
    return Y
