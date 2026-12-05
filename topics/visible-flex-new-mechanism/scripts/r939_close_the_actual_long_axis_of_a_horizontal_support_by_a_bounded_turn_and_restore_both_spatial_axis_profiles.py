"""Change the physical strong-axis meridian while retaining the original narrow-axis curve and the real donor collars."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline, make_interp_spline
import r939_preserve_the_rim_support_modes_and_control_the_true_narrow_axis_by_a_bounded_terminal_circle as restored

def _pos(t,w):
    s=np.clip(t/w,-1.,1.)
    return np.where(t<=-w,0.,np.where(t>=w,t,w*(1+s)**3*(3-s)/16))

def make_long_axis(section,budget):
    lo,hi=section.lo,section.hi
    z=np.unique(np.r_[np.linspace(lo,hi,261),lo+np.linspace(0,.022,26),hi-np.linspace(0,.022,26)])
    d=hi-lo; collar=.012; corner=.014
    jets=[side.section(edge,np.zeros(1))[:3,0] for side,edge in ((section.left,lo),(section.right,hi))]
    (h0,p0,k0),(h1,p1,k1)=jets
    v0=p0/np.hypot(1,p0);v1=p1/np.hypot(1,p1)
    a0=k0/np.hypot(1,p0)**3;a1=k1/np.hypot(1,p1)**3
    def primitive(t):
        w=np.clip(t/collar,0,1)
        return collar*(w-w**4*(2.5+w*(-3+w)))
    def maximum(a,b):return b+_pos(a-b,corner)
    def minimum(a,b):return a-_pos(a-b,corner)
    def profile(s,c):
        t=d-s
        left_lo=v0-budget*s+(a0+budget)*primitive(s)
        left_hi=v0+budget*s+(a0-budget)*primitive(s)
        right_lo=v1-budget*t+(budget-a1)*primitive(t)
        right_hi=v1+budget*t+(-a1-budget)*primitive(t)
        low=maximum(left_lo,right_lo);high=minimum(left_hi,right_hi)
        # Regularize the two clips separately. An endpoint taper shrinks the smoothing width
        # to zero where the two reachable bounds coincide.
        width=np.minimum(corner,np.maximum(high-low,0.)*.2)
        safe=np.maximum(width,1.e-14)
        y=low+_pos(c-low,safe)
        return y-_pos(y-high,safe)
    xi,wi=leggauss(12);width=np.diff(z)/2
    q=(z[:-1,None]+z[1:,None])/2+width[:,None]*xi-lo
    def integrate(c):
        v=profile(q,c)
        if abs(v).max()>=1:raise ValueError('An axial heading leaves the open vertical graph')
        return width*((v/np.sqrt(1-v*v))@wi)
    l,r=-.988,.988
    lower=integrate(l).sum();upper=integrate(r).sum();target=h1-h0
    if not lower<=target<=upper:
        raise ValueError(f'Axis displacement {target} does not lie in [{lower},{upper}] at B={budget}')
    for _ in range(54):
        m=(l+r)/2
        if integrate(m).sum()<target:l=m
        else:r=m
    c=(l+r)/2
    values=np.r_[h0,h0+np.cumsum(integrate(c))];error=abs(values[-1]-h1);values[-1]=h1
    axis=make_interp_spline(z,values,k=5,bc_type=([(1,p0),(2,k0)],[(1,p1),(2,k1)]))
    zz=np.linspace(lo,hi,3201);p=axis(zz,1)
    return axis,dict(control=c,source_jets=np.asarray(jets),endpoint_position_error=error,
                     peak_arc_curvature=np.max(abs(axis(zz,2))/np.hypot(1,p)**3),radius=np.hypot(axis(zz),zz).max())

class StrongAxis(restored.ExactModes):
    def set_axis(self,axis,fraction):
        self.axis_x=axis;self.fraction=fraction
        base=self.coeff.sum(axis=1)
        oldmin=base.min()*(1-self.squeeze);oldmax=base.max()
        if min(oldmin,axis.c.min())<=0:raise ValueError('Nonpositive strong-axis control')
        low=1+fraction*(axis.c.min()/oldmax-1);high=1+fraction*(axis.c.max()/oldmin-1)
        self.axis_scale_bound=[float(low),float(high)]
        # diag(g,1) acts on rho by g^2/|diag(g,1)n|^3.
        self.floor=self.inherited_floor*min(1.,low**2,1./high)

    def poly(self,z,p):
        if getattr(self,'axis_x',None) is None:return super().poly(z,p)
        zz=np.clip(z,self.lo,self.hi)
        coeff=self.coeff.sum(axis=1)
        a,b,c=[self.rad(zz,i)@coeff for i in range(3)]
        span=self.hi-self.lo;x=(zz-self.lo)/span;t=x*(1-x)
        s=1-64*self.squeeze*t**3
        ds=-192*self.squeeze*t*t*(1-2*x)/span
        dds=-192*self.squeeze*(2*t*(1-2*x)**2-2*t*t)/span**2
        h=s*a;hz=ds*a+s*b;hzz=dds*a+2*ds*b+s*c
        g=self.axis_x(zz)/h
        dg=(self.axis_x(zz,1)-g*hz)/h
        ddg=(self.axis_x(zz,2)-2*dg*hz-g*hzz)/h
        g=1+self.fraction*(g-1);dg*=self.fraction;ddg*=self.fraction
        cp,sp=np.cos(p),np.sin(p)
        q=np.hypot(g*cp,sp);ang=np.arctan2(sp,g*cp)
        qz=g*dg*cp**2/q;qp=(1-g*g)*sp*cp/q
        qzz=((dg*dg+g*ddg)*cp**2-qz*qz)/q
        qzp=(-2*g*dg*cp*sp-qz*qp)/q
        az=-dg*cp*sp/q**2;ap=g/q**2
        azz=-ddg*cp*sp/q**2-2*az*qz/q
        azp=-dg*(cp*cp-sp*sp)/q**2-2*az*qp/q
        H,Hz,Hzz,Ha,Hza,rho=super().poly(zz,ang);Haa=rho-H
        Fz=Hz+Ha*az
        return np.stack((q*H,qz*H+q*Fz,qzz*H+2*qz*Fz+q*(Hzz+2*Hza*az+Haa*az*az+Ha*azz),
            qp*H+q*Ha*ap,qzp*H+qp*Fz+qz*Ha*ap+q*((Hza+Haa*az)*ap+Ha*azp),g*g*rho/q**3))
