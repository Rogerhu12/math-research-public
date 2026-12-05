"""Change the intrinsic center of a full spindle disk using a tilted, horizontally localized space diffeomorphism."""
import numpy as np
import r939_change_the_complete_marked_spindle_cap_anisotropy_by_a_globally_invertible_triangular_map_of_space_and_differentiate_its_full_two_jet as original

Jet=original.Jet


def compact(x,inner,outer):
    value=x.a[0];ab=np.abs(value)
    t=np.clip((ab-inner)/(outer-inner),0.,1.)
    q=1-t**4*(35+t*(-84+t*(70-20*t)))
    q1=-140*t**3*(1-t)**3*np.sign(value)/(outer-inner)
    q2=-420*t**2*(1-t)**2*(1-2*t)/(outer-inner)**2
    return x.chain(q,q1,q2)


class Tilted:
    def __init__(self,S,H,alpha,yaw,cap_range,angle_range,window,cut,open_pad):
        self.S,self.H,self.alpha,self.yaw=S,H,alpha,yaw
        self.max_angle=angle_range
        self.inner,self.outer=cut
        if not 0<angle_range<np.pi/2 or not 0<self.inner<self.outer:raise ValueError('Invalid tilt and lateral cutoffs')
        self.model=original.Replacement(S,1.,alpha+angle_range,H,0.,cap_range,window,open_pad)
        self.floor=(H-S)*(1-np.cos(angle_range))+window[0]*np.cos(angle_range)-self.outer*np.sin(angle_range)
        # The minimum of C(1-cos(t))+lo cos(t)-outer sin(t) on this interval lies at its last endpoint.
        if not window[0]>=H-S:raise ValueError('Unsupported cutoff height relative to the source round sphere center')
        v=self.model.vmax
        d=np.sqrt(1-self.model.high**2*np.sin(v)**2)
        if d<=0:raise ValueError('The complete enlarged disk leaves the real elliptic branch')
        self.fx_min=min(1.,d/np.cos(v))
        self.dx_per_h=S*self.model.high*(v/2-np.sin(2*v)/4)/d
        self.cap_x_bound=S*max(np.sin(self.model.open),float(original.integrals(self.model.open,self.model.low)[0]))
        if self.cap_x_bound>=self.inner:raise ValueError('One cap leaves the identity part of the lateral cutoff')
        if min(self.budgets(h)['x_jacobian'] for h in cap_range)<=0:raise ValueError('Lateral monotonicity fails')
        if min(self.budgets(h)['z_jacobian'] for h in cap_range)<=0:raise ValueError('Vertical monotonicity fails')

    def budgets(self,h):
        return dict(z_jacobian=self.model.lower_jacobian(h),
                    x_jacobian=self.fx_min-(35/16)*abs(h-1.)*self.dx_per_h/(self.outer-self.inner),
                    fixed_lower_half_height=self.floor,cap_x=self.cap_x_bound)

    def bind(self,F,angle):
        if abs(angle)>self.max_angle+2e-14:raise ValueError('Tilt outside the allowed physical interval')
        return Chart(self,F,angle)


class Chart:
    def __init__(self,model,F,angle):
        self.m,self.F=model,F
        x,y,z=original.coordinates(F)
        ca,sa=np.cos(model.yaw),np.sin(model.yaw)
        self.ca,self.sa=ca,sa
        self.c,self.s=np.cos(angle),np.sin(angle)
        X=ca*x+sa*y;self.y=-sa*x+ca*y
        self.cz=model.H-model.S
        self.x=self.c*X+self.s*(z-self.cz)
        self.z=self.cz-self.s*X+self.c*(z-self.cz)
        m=model.model
        self.eta=original.inverse_elliptical(original.saturate(self.x,m.xflat,m.xmax),m.S,1.,m.vmax)
        self.cos_eta=self.eta.cos()
        self.theta=original.saturate(self.y/(m.S*self.cos_eta),m.yflat,m.ymax).asin()
        self.g=original.gate(self.z,m.lo,m.hi)[0]
        self.cut=compact(self.x,model.inner,model.outer)
        self.e0=original.elliptical(self.eta,1.)

    def read(self,h,parameters=False):
        m=self.m.model
        if m.lower_jacobian(h)<=0:raise ValueError('The whole vertical map would lose its certified orientation')
        t=self.theta*(1./h)
        st,ct=t.sin(),t.cos()
        dx=m.S*(original.elliptical(self.eta,h)-self.e0)
        dy=m.S*self.cos_eta*(h*st-self.theta.sin())
        dz=m.S*(self.cos_eta*(h*ct-self.theta.cos())-(h-1))
        Z=self.z+self.g*self.cut*dz
        g,gp=original.gate(Z,m.lo,m.hi)
        X=self.x+g*self.cut*dx
        yy=compact(X,self.m.inner,self.m.outer)
        Y=self.y+g*yy*dy
        def reverse(x,y,z,diff=False):
            c=0. if diff else self.cz
            v=self.c*x-self.s*(z-c)
            hgt=c+self.s*x+self.c*(z-c)
            return (self.ca*v-self.sa*y,self.sa*v+self.ca*y,hgt)
        R=original.form(original.unpack(reverse(X,Y,Z)),self.F)
        if not parameters:return R
        Zp=self.g*self.cut*m.S*(self.cos_eta*(ct+t*st)-1)
        Xp=(g*m.S*original.elliptical(self.eta,h,True)+gp*Zp*dx)*self.cut
        # Smooth lateral factor, differentiated as a two-jet without borrowing a third surface derivative.
        x0=X.a[0];sg=np.sign(x0);ab=np.abs(x0)
        width=self.m.outer-self.m.inner
        a=np.clip((ab-self.m.inner)/width,0,1)
        bp=-sg*140*a**3*(1-a)**3/width
        bpp=-420*a**2*(1-a)**2*(1-2*a)/width**2
        bppp=-sg*840*a*(1-a)*((1-2*a)**2-a*(1-a))/width**3
        bppp=np.where((a>0)&(a<1),bppp,0.)
        yp=X.chain(bp,bpp,bppp)
        Yp=(g*m.S*self.cos_eta*(st-t*ct)+gp*Zp*dy)*yy +g*dy*yp*Xp
        return R,original.unpack(reverse(Xp,Yp,Zp,True))


def marked_pole(model,h,tilt,lift=0.):
    c,s=np.cos(tilt),np.sin(tilt)
    y=model.S*original.integrals(tilt,h)[0]
    z=model.S*(1-h+h*c)
    x=c*y-s*z
    zz=model.H-model.S+s*y+c*z+lift
    d=np.sqrt(1-h*h*s*s)
    k=h*c/(model.S*d)
    return dict(X=[float(np.cos(model.yaw)*x),float(np.sin(model.yaw)*x),float(zz)],
                principal=[float(k),float(1/(model.S**2*k))])
