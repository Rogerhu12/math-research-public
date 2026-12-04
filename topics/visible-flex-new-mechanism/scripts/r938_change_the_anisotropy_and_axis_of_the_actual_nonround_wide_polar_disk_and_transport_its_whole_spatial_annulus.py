"""Change the actual analytic spindle, including its azimuth, through a common physical normal-coordinate chart."""
import numpy as np
from scipy.special import ellipeinc
import r938_replace_a_true_round_polar_donor_by_an_explicit_nonround_isometric_spindle_on_the_same_complete_wide_assembly as old
from r938_bend_the_actual_horizontal_wide_sections_to_raise_short_registered_distances_under_physical_curvature_and_ball_constraints import geometry

S=old.source
mix=old.mix
jet=old.jet


def elliptic(y,h):
    v=y.val();c=np.sqrt(1-v*v);b=np.sqrt(1-h*h*v*v)
    return S.compose_scalar(y,ellipeinc(np.arcsin(v),h*h),b/c,(1-h*h)*v/(b*c**3))


class Shape:
    def __init__(self,s,height,old_h,h,axis,span):
        self.s=s;self.H=height;self.a=old_h;self.h=h;self.axis=axis;self.span=span
        self.maximum_foot_residual=0.
        self.minimum_foot_derivative=np.inf
        if not (0<h<=1 and 0<old_h<1 and axis in (0,1) and .34<span<1.20):
            raise ValueError('Invalid continuous spindle parameters')
    def foot(self,R,Y):
        s=self.s;a=self.a;r=R.val();t=Y.val()
        def fun(v):
            b=np.sqrt(1-a*a*v*v);c=np.sqrt(1-v*v)
            return s*ellipeinc(np.arcsin(v),a*a)+(r-s*a*c)*a*v/b-t
        top=1-2**-44
        if np.any(fun(-top)>=0) or np.any(fun(top)<=0):raise ArithmeticError('Normal coordinate does not bracket the point')
        lo=np.full(len(t),-top);hi=-lo
        for _ in range(51):
            mid=(lo+hi)/2;above=fun(mid)>0
            hi=np.where(above,mid,hi);lo=np.where(above,lo,mid)
        v=(lo+hi)/2
        self.maximum_foot_residual=max(self.maximum_foot_residual,float(max(abs(fun(v)))))
        y=S.S.Jet.scalar(v)
        for _ in range(2):
            c=(1-y*y)**.5;b=(1-a*a*y*y)**.5
            res=s*elliptic(y,a)+(R-s*a*c)*a*y*(b**-1)-Y
            der=(s*(1-a*a)*(c**-1)+a*R)*(b**-3)
            self.minimum_foot_derivative=min(self.minimum_foot_derivative,float(min(der.val())))
            y=y-res*(der**-1)
        return y
    def map(self,f):
        s=self.s;H=self.H;a=self.a;h=self.h;center=H-s*a
        pos=f[0];z=pos[:,2]-center;norm=np.linalg.norm(pos-np.array([0.,0.,center]),axis=1)
        good=(pos[:,2]>.34)&(z>.14*norm)&(norm>.36*s)
        out=f.copy()
        if not np.any(good):return out
        X,Y,Z=jet.vector_jet(f[:,good]);dz=Z-center
        W=(X*X+Y*Y+dz*dz)**.5;R=(X*X+dz*dz)**.5
        raised=old.smooth(Z,.34,self.span)*old.smooth(W,.36*s,.78*s)*old.smooth(dz*(W**-1),.14,.76)
        y=self.foot(R,Y)
        d=(1-y*y)**.5;b=(1-a*a*y*y)**.5
        off=(R-s*a*d)*(b**-1)
        w=a*mix.atan(X*(dz**-1))
        material=[d*mix.trig(w,True),y,d*mix.trig(w)]
        A,B,C=material if self.axis==0 else (material[1],-material[0],material[2])
        p=mix.atan(A*(C**-1))*(1/h);dd=(1-B*B)**.5;bb=(1-h*h*B*B)**.5
        sn=mix.trig(p,True);cs=mix.trig(p)
        r=s*h*dd+off*bb
        x=r*sn;yy=s*elliptic(B,h)+off*h*B;zz=H-s*h+r*cs
        tx,ty=(x,yy) if self.axis==0 else (-yy,x)
        out[:,good]=jet.arr([X+raised*(tx-X),Y+raised*(ty-Y),Z+raised*(zz-Z)])
        return out
    def points(self,P,N=None):
        if N is None:
            zeros=np.zeros_like(P)
            return self.map(np.stack([P,zeros,zeros,zeros,zeros,zeros]))[0]
        ax=np.zeros_like(P);ax[np.arange(len(P)),np.argmin(abs(N),axis=1)]=1.
        t=np.cross(ax,N);t/=np.linalg.norm(t,axis=1)[:,None];u=np.cross(t,N);z=np.zeros_like(t)
        f=self.map(np.stack((P,t,u,z,z,z)));g=np.cross(f[2],f[1]);g/=np.linalg.norm(g,axis=1)[:,None]
        return f[0],g


def actual_disk(s,H,h,axis,theta,phi):
    """Use the analytic cap on material labels directly, independently of the inverse transport."""
    a=np.sin(theta)*np.cos(phi);b=np.sin(theta)*np.sin(phi);c=np.cos(theta)
    if axis:a,b=b,-a
    w=np.arctan2(a,c)/h;dd=np.sqrt(1-b*b);bb=np.sqrt(1-h*h*b*b)
    x=s*h*dd*np.sin(w);y=s*ellipeinc(np.arcsin(b),h*h);z=H-s*h+s*h*dd*np.cos(w)
    nx,ny,nz=bb*np.sin(w),h*b,bb*np.cos(w)
    if axis:x,y,nx,ny=-y,x,-ny,nx
    return np.stack((x,y,z),axis=-1),np.stack((nx,ny,nz),axis=-1)
