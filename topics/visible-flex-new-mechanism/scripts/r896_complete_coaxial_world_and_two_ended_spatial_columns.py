"""R896 true two-end bridge, the complete stationary return and physical shape coefficients."""
from math import factorial
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,variable
from r888_displaced_oval_and_true_offset_cap import ellipse,named_angle,D0,SIX
from r896_complete_two_speed_clocks_and_cone_free_waist import TwoClocks,WIDTH

HALF=.365
OFFSET=.105
OUTER=.895
RIM=.30
TOP=1.12
TAU=.085
BUDGET=1.392
WINDOWS={'entire':(0.,1.),'inlet':(0.,.49),'outlet':(.49,1.),
         'waist':(.35,.78),'height_clock':(0.,1.)}

def label_set(radial,angular):
    return [(kind,i,j,k) for kind in WINDOWS for i in range(radial+1)
            for j in range(angular+1) for k in range(1 if j==0 else 2)]

def trig(x):return lift(x).sincos()
def choose(test,a,b):return lift(a).where(test,b)

def radial(kind,i,u):
    left,right=WINDOWS[kind];width=right-left
    x=choose((u.value>left)&(u.value<right),(u-left)/width,0.)
    g=x*(1-x);f=1024*g**5
    f1=5120*g**4*(1-2*x)/width
    h=2*x-1;v0=lift(1.);d0=lift(0.);v1=h;d1=lift(2./width)
    if i==0:return f,f1
    for j in range(1,i):
        v0,v1,d0,d1=v1,2*h*v1-v0,d1,4*v1/width+2*h*d1-d0
    return f*v1,f1*v1+f*d1

def clock_poly(z,der,data):
    d=z-z.value
    out=lift(data[...,der+2]/2)*d*d+data[...,der+1]*d+data[...,der]
    return out

def shape_jets(z):
    # z is the named material azimuth, with no implicit angular sampling.
    oval,ov1,s,c=ellipse(z)
    return c,s,oval,ov1

def material_angle_map(u,theta):
    k=np.asarray(theta,float);s=np.sin(k);c=np.cos(k);h=np.hypot(.36*c,.34*s)
    sr=(.36*.34)**2/h**3
    v=(sr-8*.006*np.cos(3*k)+OFFSET)/D0
    d=(-3*sr*(.34**2-.36**2)*s*c/h**2+24*.006*np.sin(3*k))/D0
    S=u**4*(35+u*(-84+u*(70-20*u)))
    return (1-S)*named_angle(k)+S*k,(1-S)*v+S,(1-S)*d

def measured_theta(u,phi):
    uu,pp=np.broadcast_arrays(u.value,phi.value)
    lo=pp-2*np.pi;hi=pp+2*np.pi
    for _ in range(54):
        mid=(lo+hi)/2
        cut=material_angle_map(uu,mid)[0]<pp
        lo=np.where(cut,mid,lo);hi=np.where(cut,hi,mid)
    k=np.where(uu==1,pp,(lo+hi)/2)
    val,first,second=material_angle_map(np.zeros_like(uu),k)
    S=u**4*(35+u*(-84+u*(70-20*u)))
    d=lift(np.zeros_like(uu))
    for _ in range(3):
        pos=(1-S)*(val+first*d+.5*second*d*d)+S*(k+d)
        slope=(1-S)*(first+second*d)+S
        trial=d-(pos-phi)/slope
        d=trial-trial.value
    error=float(np.max(abs(material_angle_map(uu,k)[0]-pp)))
    if error>5.e-13:raise ArithmeticError('entrance arclength mark unresolved')
    return k+d,error

class Bridge:
    def __init__(self,controls,clock=None):
        self.controls=tuple((tuple(k),float(v)) for k,v in controls if v)
        self.clock=TwoClocks() if clock is None else clock

    def warp_bound(self):
        return 1.-sum(.055*abs(v)*(20+2*i*i) for (kind,i,j,k),v in self.controls if kind=='height_clock')

    def warp_values(self,u,z):
        u,z=np.broadcast_arrays(u,z);x=u.copy();d=np.ones_like(u)
        for (kind,i,j,k),v in self.controls:
            if kind!='height_clock':continue
            t=2*u-1;p=np.polynomial.Chebyshev.basis(i)
            a=u*(1-u);w=1024*a**5;dw=5120*a**4*(1-2*u)
            vals=np.sin(j*z) if k else np.cos(j*z)
            amp=.055*v
            x+=amp*w*p(t)*vals;d+=amp*(dw*p(t)+2*w*p.deriv()(t))*vals
        return x,d

    def physical_cut_mesh(self,knots,phi):
        if self.warp_bound()<=0:raise ValueError('uniform monotonicity of the spatial height clock unresolved')
        theta=np.broadcast_to(phi,(len(knots),len(phi)));target=np.broadcast_to(knots[:,None],theta.shape)
        if not any(k[0]=='height_clock' for k,v in self.controls):return target
        lo=np.zeros_like(target);hi=np.ones_like(target)
        for _ in range(54):
            m=(lo+hi)*.5;tag=self.warp_values(m,theta)[0]<target
            lo=np.where(tag,m,lo);hi=np.where(tag,hi,m)
        x=np.where(target==0,0.,np.where(target==1,1.,.5*(lo+hi)))
        if np.max(abs(self.warp_values(x,theta)[0]-target))>1.e-12:raise ArithmeticError('true physical arc cut unresolved')
        return x

    def base(self,u,z):
        c,s,h,hp=shape_jets(z);zero=lift(0.)
        # u is the original physical base height divided by .64. The first
        # family moves a whole angular section in physical height. Its angular
        # and radial chain terms therefore enter the true resulting geometry.
        U=u;Uu=lift(1.);Ua=zero;Hq=zero;Hu=zero;Ha=zero
        for (kind,i,j,k),v in self.controls:
            a,b=radial(kind,i,u);sn,cs=trig(j*z)
            val,dang=(sn,j*cs) if k else (cs,-j*sn)
            if kind=='height_clock':
                amp=.055*v
                U=U+amp*a*val;Uu=Uu+amp*b*val;Ua=Ua+amp*a*dang
            elif kind in WINDOWS:
                amp=.08*v
                Hq=Hq+amp*a*val;Hu=Hu+amp*b*val;Ha=Ha+amp*a*dang
            else:raise ValueError('unknown physical coefficient')
        if (np.any(Uu.value<=0) or np.any(U.value<0) or np.any(U.value>1)):
            raise ValueError('nonpositive or out-of-range physical height assignment')
        tt=WIDTH*U;left,right=self.clock.row(tt.value)
        f,g=clock_poly(tt,0,left),clock_poly(tt,0,right)
        df,dg=clock_poly(tt,1,left),clock_poly(tt,1,right)
        w=.002+.21*c;wp=-.21*s
        ai=h-w;bi=.79-w
        H=w+ai*f+bi*g+Hq
        first=df*ai+dg*bi
        Htheta=wp+(hp-wp)*f-wp*g+first*(WIDTH*Ua)+Ha
        Ht=first*Uu+Hu/WIDTH
        return H,Htheta,Ht

    def raw(self,u,z):
        H,Hp,Ht=self.base(u,z);s,c=trig(z)
        den=(1+Ht**2).sqrt()
        radius=H+OFFSET/den
        return [radius*c-Hp*s,radius*s+Hp*c,HALF+WIDTH*u-OFFSET*Ht/den]

    def registered(self,u,phi):
        theta,err=measured_theta(u,phi)
        return self.raw(u,theta),err,theta

    def sample(self,u,phi,raw_angle=False):
        u,phi=np.broadcast_arrays(np.asarray(u,float),np.asarray(phi,float))
        x=variable(u,(1,0,0));z=variable(phi,(0,1,0))
        if raw_angle:
            Y=self.raw(x,z);err=0.;theta=z
        else:Y,err,theta=self.registered(x,z)
        six=np.stack([np.stack([lift(y).at(i,j)+np.zeros_like(u) for y in Y],axis=-1)
                      for i,j in SIX],axis=-2)
        n=np.cross(six[...,2,:],six[...,1,:])
        area=np.linalg.norm(n,axis=-1)
        projection=n[...,0]*np.cos(theta.value)+n[...,1]*np.sin(theta.value)
        if not np.all(np.isfinite(six)) or np.any(area<=0) or np.any(projection<=0):
            raise ValueError('numerical physical immersion failed')
        return dict(six=six,angular_inverse_error=err,area=area,outward_horizontal_projection=projection)

    def true_cuts(self):
        return np.unique(np.r_[self.clock.cuts()/WIDTH,[v for a in WINDOWS.values() for v in a],0.,1.])

def stationary_return(y,phi):
    # y decreases from 1 at the cut to 0 at the disk. At y=0 the first
    # horizontal derivative remains .49 and this is a regular physical graph.
    y,phi=np.broadcast_arrays(np.asarray(y,float),np.asarray(phi,float))
    q=variable(y,(1,0,0));z=variable(phi,(0,1,0))
    sn,cs=trig(z);x=1-q**3
    H=.79-.49*x**3*(1-q)
    Hy=.49*(9*x**2*q**2*(1-q)+x**3)
    t=.65-.01*q**3;ty=-.03*q**2
    speed=(Hy**2+ty**2).sqrt()
    r=H-OFFSET*ty/speed;height=HALF+t+OFFSET*Hy/speed
    Y=[r*cs,r*sn,height]
    six=np.stack([np.stack([lift(v).at(i,j)+np.zeros_like(y) for v in Y],axis=-1)
                  for i,j in SIX],axis=-2)
    # The canonical target on this whole physical band can equivalently be
    # frozen in the regular y coordinate. True partial derivatives are read
    # from the stationary return itself, independent of the changing bridge.
    g=np.stack((np.sum(six[...,1,:]**2,axis=-1),
                np.sum(six[...,1,:]*six[...,2,:],axis=-1),
                np.sum(six[...,2,:]**2,axis=-1)),axis=-1)
    return dict(six=six,g=g,radial_coordinate='y increasing from the disk toward the cut',
                canonical_radius=r.value,canonical_height=height.value)
