"""Replace a complete marked spherical-metric spindle cap, preserving its cells and its pole.

The old and new metric radius S and intrinsic cut alpha agree.
The first vertical operation and both subsequent horizontal operations are monotone on all of space.
"""
import numpy as np
from scipy.special import ellipeinc,ellipkinc,elliprf,elliprd
from r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder import Jet,cap_six


def saturate(x,flat,maximum):
    """An odd C3 saturation with derivative in [0,1], the identity through flat and range +/-maximum."""
    y=x.a[0];r=np.abs(y)
    L=2*(maximum-flat)
    if L<=0:raise ValueError('No open saturation margin')
    t=np.clip((r-flat)/L,0.,1.)
    u=t+t**4*(-2.5+t*(3-t))
    value=np.where(r<=flat,r,flat+L*u)
    first=1-t**3*(10+t*(-15+6*t))
    second=-np.sign(y)*30*t*t*(1-t)**2/L
    return x.chain(np.sign(y)*value,first,second)


def gate(z,lo,hi):
    t=np.clip((z.a[0]-lo)/(hi-lo),0.,1.);w=hi-lo
    value=t**4*(35+t*(-84+t*(70-20*t)))
    slope=140*t**3*(1-t)**3/w
    second=420*t**2*(1-t)**2*(1-2*t)/w**2
    third=840*t*(1-t)*((1-2*t)**2-t*(1-t))/w**3
    return z.chain(value,slope,second),z.chain(slope,second,third)


def integrals(t,h):
    # Carlson symmetric integrals stay real on this local disk on both sides of the round value h=1.
    if h<=1:
        return ellipeinc(t,h*h),ellipkinc(t,h*h)
    a=np.sin(t);x=np.cos(t)**2;y=1-(h*a)**2
    if np.min(y)<=0:raise ValueError('Spindle ellipse leaves the chosen real branch')
    F=a*elliprf(x,y,np.ones_like(y))
    E=F-(h*h/3)*a**3*elliprd(x,y,np.ones_like(y))
    return E,F


def elliptical(eta,h,parameter=False):
    t=eta.a[0];s=np.sin(t);c=np.cos(t);d=np.sqrt(1-h*h*s*s)
    value,F=integrals(t,h)
    if not parameter:
        return eta.chain(value,d,-h*h*s*c/d)
    derivative=(value-F)/h
    return eta.chain(derivative,-h*s*s/d,-2*h*s*c/d-h**3*s**3*c/d**3)


def inverse_elliptical(x,S,h,vmax):
    y=x.a[0]/S;lo=np.full_like(y,-vmax);hi=np.full_like(y,vmax)
    t=np.clip(y,lo,hi)
    for i in range(28):
        error=ellipeinc(t,h*h)-y
        if np.max(abs(error))<8e-15:break
        lo=np.where(error<0,t,lo);hi=np.where(error>=0,t,hi)
        proposal=t-error/np.sqrt(1-h*h*np.sin(t)**2)
        t=np.where((proposal>=lo)&(proposal<=hi),proposal,.5*(lo+hi))
    if np.max(abs(ellipeinc(t,h*h)-y))>2e-13:raise ArithmeticError('Saturated spindle longitude failed to invert')
    s,c=np.sin(t),np.cos(t);d=np.sqrt(1-h*h*s*s)
    return x.chain(t,1/(S*d),h*h*s*c/(S**2*d**4))


def coordinates(F):
    X,T,A=F['X'],F['T'],F['acc']
    return [Jet(X[:,i],T[:,0,i],T[:,1,i],A[:,0,0,i],A[:,0,1,i],A[:,1,1,i]) for i in range(3)]


def unpack(coords):
    row=np.stack([x.a for x in coords],axis=-1)
    T=row[[1,2]].transpose(1,0,2)
    A=row[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)
    return dict(X=row[0],T=T,acc=A)


def form(Y,F):
    n=np.cross(Y['T'][:,0],Y['T'][:,1])
    sign=np.sign(np.einsum('ni,ni->n',np.cross(F['T'][:,0],F['T'][:,1]),F['N']))
    n*=sign[:,None]/np.linalg.norm(n,axis=1)[:,None]
    T=Y['T'];I=T@T.transpose(0,2,1)
    II=-np.einsum('nijk,nk->nij',Y['acc'],n)
    L=np.linalg.inv(np.linalg.cholesky(I))
    Y.update(N=n,I=I,II=II,K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1)))
    return Y


class Replacement:
    def __init__(self,S,h0,alpha,H,yaw,h_range,window,open_pad=.009):
        self.S,self.h0,self.alpha,self.H,self.yaw=S,h0,alpha,H,yaw
        self.low,self.high=h_range;self.lo,self.hi=window
        if not 0<self.low<=h0<=self.high or h0>1 or self.hi<=self.lo:
            raise ValueError('No positive parameter or height interval')
        self.open=alpha+open_pad
        max_theta=min(np.pi/2,np.pi*self.low/(2*h0))
        theta0=self.open/h0
        if theta0>=max_theta:
            raise ValueError('Marked disk leaves the common sine branch')
        v_limit=np.pi/2 if self.high<=1 else np.arcsin(1/self.high)
        if self.open>=v_limit:raise ValueError('The full cap cannot reach the enlarged branch')
        self.vmax=(self.open+v_limit)/2
        self.xflat=S*ellipeinc(self.open,h0*h0)
        self.xmax=S*ellipeinc(self.vmax,h0*h0)
        self.yflat=np.sin(theta0)
        self.ymax=np.sin((theta0+max_theta)/2)
        # On the unit sphere (v,w)->(v,w/h) has tangent operator norm at most 1/h.
        # Its image of the intrinsic disk of radius open lies in the disk of radius open/h.
        # For 0<t<pi/2, 1-cos(t)-t*sin(t)<0, so h*(1-cos(open/h)) decreases with h.
        cap_floor=H-S*max(self.low*(1-np.cos(self.open/self.low)),self.high*(1-np.cos(self.open)))
        if cap_floor<=self.hi:raise ValueError(f'Both height cutoffs must be one on both open disks: {cap_floor}')
        self.cap_floor=cap_floor

    def lower_jacobian(self,h):
        if not self.low<=h<=self.high:raise ValueError('Shape parameter leaves its fixed saturation domain')
        return 1-35*self.S*abs(h-self.h0)/(16*(self.hi-self.lo))

    def bind(self,F):
        return Chart(self,F)


class Chart:
    def __init__(self,model,F):
        self.model=model;self.F=F
        x,y,z=coordinates(F);a,b=np.cos(model.yaw),np.sin(model.yaw)
        self.x=a*x+b*y;self.y=-b*x+a*y;self.z=z
        self.eta=inverse_elliptical(saturate(self.x,model.xflat,model.xmax),model.S,model.h0,model.vmax)
        self.c=self.eta.cos()
        self.theta=saturate(self.y/(model.S*model.h0*self.c),model.yflat,model.ymax).asin()
        self.first=gate(self.z,model.lo,model.hi)[0]
        self.original=elliptical(self.eta,model.h0)

    def read(self,h,parameters=False):
        m=self.model
        if m.lower_jacobian(h)<=0:raise ValueError('The global vertical monotonicity bound is exceeded')
        a,b=np.cos(m.yaw),np.sin(m.yaw)
        theta=self.theta*(m.h0/h)
        st,ct=theta.sin(),theta.cos()
        dx=m.S*(elliptical(self.eta,h)-self.original)
        dy=m.S*self.c*(h*st-m.h0*self.theta.sin())
        dz=m.S*(self.c*(h*ct-m.h0*self.theta.cos())-(h-m.h0))
        Z=self.z+self.first*dz
        lift,prime=gate(Z,m.lo,m.hi)
        X=self.x+lift*dx;Y=self.y+lift*dy
        out=form(unpack((a*X-b*Y,b*X+a*Y,Z)),self.F)
        if not parameters:return out
        dZ=self.first*m.S*(self.c*(ct+theta*st)-1)
        dX=lift*m.S*elliptical(self.eta,h,True)+prime*dZ*dx
        dY=lift*m.S*self.c*(st-theta*ct)+prime*dZ*dy
        return out,unpack((a*dX-b*dY,b*dX+a*dY,dZ))


def on_hard(model,h):
    """Compare the complete mapped cap six-jet to the independent original analytic cap_six function."""
    s,u=np.meshgrid(np.linspace(.001,model.open,11),np.arange(91)*2*np.pi/91,indexing='ij')
    s,u=s.ravel(),u.ravel()
    def actual(t):
        if t<=1:
            Y=cap_six(model.S,t,model.H,s,u)
        else:
            r=Jet(s,-1/model.S);angle=Jet(u,0.,1.)
            v=(r.sin()*angle.cos()).asin();longitude=(r.sin()*angle.sin()/r.cos()).atan()
            Y=np.stack([(model.S*elliptical(v,t)).a,
                        (model.S*t*v.cos()*(longitude/t).sin()).a,
                        (model.H-model.S*t+model.S*t*v.cos()*(longitude/t).cos()).a],axis=-1)
        a,b=np.cos(model.yaw),np.sin(model.yaw)
        Y=Y@np.array([[a,b,0.],[-b,a,0.],[0.,0.,1.]])
        X=Y[0];T=Y[1:3].transpose(1,0,2);A=Y[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)
        n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        return dict(X=X,T=T,acc=A,N=n)
    left,right=actual(model.h0),actual(h)
    R=model.bind(left).read(h)
    gaps={k:float(abs(R[k]-right[k]).max()) for k in ('X','T','acc','N')}
    gaps['Gram_continuous_identity']=float(abs(R['I']-left['T']@left['T'].transpose(0,2,1)).max())
    if max(gaps.values())>4e-8:raise ArithmeticError(f'Changed material cap does not match its analytic six-jet: {gaps}')
    return gaps
