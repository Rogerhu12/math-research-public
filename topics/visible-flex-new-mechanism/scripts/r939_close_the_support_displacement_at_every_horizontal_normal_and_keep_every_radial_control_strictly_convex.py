"""Bounded scalar support turns and positive angular radius measures over the actual fixed-height mouths."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline,make_interp_spline
from scipy.special import comb,logsumexp
import r939_recover_native_negative_shoulders_and_complete_spherical_spindles_on_true_horizontal_normal_angle_sections as hard

PER=2*np.pi

# The scalar endpoint solve also applies to fixed horizontal normal angle, where the dependent
# variable is the support rather than the polar radius at fixed bearing (c28c581e).
def bernstein(t,n):
    """Scalar values on the interval; exact endpoint values avoid divided differences."""
    k=np.arange(n+1)
    t=np.asarray(t)[...,None]
    return comb(n,k)*t**k*(1-t)**(n-k)


def envelope(z,r,p,k,n,cap,temperature):
    """Lay ordered Bernstein controls on the actual two rim velocities, with their signed curvatures."""
    span=z[1]-z[0];slope=(r[1]-r[0])/span
    v=p/np.sqrt(1+p*p);kp=k/(1+p*p)**1.5
    a=v[0]+span*kp[0]/n;b=v[1]-span*kp[1]/n
    limit=np.maximum(.995,np.maximum(abs(a),abs(b))+.00012)
    if np.max(limit)>=1.:return None
    j=np.arange(1,n-2)[:,None];step=cap*span/n
    def mx(a,b,c):
        return temperature*logsumexp(np.stack(np.broadcast_arrays(a/temperature,b/temperature,c/temperature)),axis=0)
    low=mx(-limit,a-j*step,b-(n-2-j)*step)
    high=-mx(-limit,-a-j*step,-b-(n-2-j)*step)
    A=np.vstack((v[0],a,low,b,v[1]));B=np.vstack((v[0],a,high,b,v[1]))
    if min(np.min(B[2:-2]-A[2:-2]),1.-max(abs(A).max(),abs(B).max()))<=0:return None
    y,w=leggauss(96);y=(1+y)/2;w=w/2;basis=bernstein(y,n)
    h=basis@A;g=basis@(B-A)
    def measured(c):
        t=h+c*g
        return w@(t/np.sqrt(1.-t*t))
    room=[float(np.min(slope-measured(0.))),float(np.min(measured(1.)-slope))]
    if min(room)<=0:return None
    lo=np.zeros_like(slope);hi=np.ones_like(slope)
    for _ in range(46):
        m=(lo+hi)/2;above=measured(m)>slope
        lo=np.where(above,lo,m);hi=np.where(above,m,hi)
    f=(lo+hi)/2;C=A+(B-A)*f
    residual=np.max(abs(measured(f)-slope))
    return C,dict(trial_cap=cap,degree=n,order_room=room,root_residual=float(residual),
                  measured_bernstein_curvature=float(np.max(abs(n*np.diff(C,axis=0)/span))),
                  maximum_tangent_sine=float(abs(C).max()),mixing_interval=[float(f.min()),float(f.max())])


def sinh_section(z,r,p,k,settings):
    """Solve one nonlinear moment between clamped hyperbolic slopes at every bearing."""
    start,end=np.arcsinh(p);delta=end-start
    span=z[1]-z[0];target=(r[1]-r[0])/span
    d0,d1=span*k/np.sqrt(1+p*p)-delta
    width=settings['turn_sinh_end_width']
    def at(t):
        t=np.asarray(t).reshape(-1,1)
        def window(s):
            v=np.minimum(s/width,1.)
            return s*(1-v)**3*(1+3*v)
        q=start+t*delta+window(t)*d0-window(1-t)*d1
        return q,16*t*t*(1-t)**2
    y,w=leggauss(128);q,b=at((1+y)/2);w=w/2
    def moment(c):return w@np.sinh(np.clip(q+c*b,-55.,55.))
    lo=np.full_like(target,-24.);hi=-lo
    if (moment(lo)>target).any() or (moment(hi)<target).any():
        raise ArithmeticError('The true physical displacement escaped the hyperbolic slope bracket')
    for _ in range(48):
        c=(lo+hi)/2;above=moment(c)>target;lo=np.where(above,lo,c);hi=np.where(above,c,hi)
    c=(lo+hi)/2
    def slope(t):
        v,b=at(t);return np.sinh(v+b*c)
    return slope,np.stack((start,end,d0,d1,c)),dict(method='clamped-hyperbolic-slope',
         root_residual=float(abs(moment(c)-target).max()),coefficient_range=[float(c.min()),float(c.max())])


def jackson(order):
    tri=1-np.abs(np.arange(-order+1,order))/order
    coeff=np.convolve(tri,tri);mid=len(coeff)//2
    return coeff[mid:]/coeff[mid]

def turn_data(SE,N):
    u=PER*np.arange(N)/N
    L=SE.left.section(SE.lo,u);R=SE.right.section(SE.hi,u)
    H,P,K=np.stack((L[:3],R[:3]),axis=1)
    raw=None
    for B in (2.76,3.15,3.9,5.2,7.):
        out=envelope([SE.lo,SE.hi],H,P,K,36,B,.012)
        if out is not None:
            C,raw=out
            def slope(x):
                v=bernstein(x,36)@C
                return v/np.sqrt(1-v*v)
            raw['method']='normal-angle bounded support turn'
            break
    if raw is None:slope,C,raw=sinh_section([SE.lo,SE.hi],H,P,K,dict(turn_sinh_end_width=.15))
    x=np.unique(np.r_[np.linspace(0,1,54),[.002,.006,.012,.982,.991,.996,.999]])
    h0=np.empty((len(x),N));h0[0]=H[0]
    t,w=leggauss(40)
    for j,(a,b) in enumerate(zip(x,x[1:])):
        h0[j+1]=h0[j]+(SE.hi-SE.lo)*(b-a)*(w@slope(a+(b-a)*(1+t)/2))/2
    raw['reintegrated_maximum_closure']=float(np.max(abs(h0[-1]-H[1])))
    h0[-1]=H[1]
    curve=make_interp_spline(SE.lo+x*(SE.hi-SE.lo),h0,k=5,
                             bc_type=([(1,P[0]),(2,K[0])],[(1,P[1]),(2,K[1])]))
    return curve,raw,C

class PositiveSections:
    def __init__(self,SE,curve,floor,order):
        self.old=SE;self.lo,self.hi,self.left,self.right,self.S,self.alpha,self.tau=SE.lo,SE.hi,SE.left,SE.right,SE.S,SE.alpha,SE.tau
        self.t=curve.t;self.rad=BSpline(self.t,np.eye(len(curve.c)),5,extrapolate=False)
        n=curve.c.shape[1];m=np.arange(n//2+1)
        # Project every radial coefficient onto the same two given physical mirror symmetries.
        source=(curve.c+np.roll(curve.c,n//2,axis=1))/2
        source=(source+source[:,(-np.arange(n))%n])/2
        w=jackson(order);g=np.zeros_like(m,dtype=float);g[:len(w)]=w
        # Pre-smoothing commutes with 1+d_angle^2 and limits the cusp of a nearly saturated slope envelope.
        pre=np.fft.irfft(np.fft.rfft(source,axis=1)*(1-m*m)*g,n,axis=1)
        width=.006
        samples=floor+.5*((pre-floor)+np.hypot(pre-floor,width))
        # Preserve the two exact physical mirrors in the finite positive angular quadrature.
        samples=(samples+np.roll(samples,n//2,axis=1))/2
        samples=(samples+samples[:,(-np.arange(n))%n])/2
        self.floor=float(samples.min())
        # The squared Fejer kernel is nonnegative. The evenly spaced translates sum to one.
        # Since all radial cardinal B-splines are nonnegative this is also a whole-domain rho bound.
        k=np.arange(0,len(w),2);self.m=k
        a=np.fft.rfft(samples,axis=1).real/n
        self.coeff=a[:,k]*w[k]/(1-k*k);self.coeff[:,1:]*=2.
        # A disk is a feasible support for every free control. Enforce the common origin ball
        # over each control's whole radial B-spline support and the physical initial slab.
        probe=PER*np.arange(2048)/2048;basis=np.cos(k[:,None]*probe)
        val=self.coeff@basis;pad=(np.abs(self.coeff)*k).sum(axis=1)*np.pi/2048
        top=val.max(axis=1)+pad;bottom=val.min(axis=1)-pad
        ymax=self.coeff@np.cos(k*np.pi/2)
        hi_z=self.t[6:6+len(top)]
        upper=np.sqrt(1.796**2-hi_z**2);disc=.42
        factor=np.minimum(1.,(upper-disc)/np.maximum(top-disc,1e-12))
        factor=np.minimum(factor,(disc-.367)/np.maximum(disc-bottom,1e-12))
        if SE.tau==0:factor=np.minimum(factor,(.555-disc)/np.maximum(ymax-disc,1e-12))
        if factor.min()<=0:raise ValueError('No strictly feasible central disk for a radial coefficient')
        self.coeff*=factor[:,None];self.coeff[:,0]+=(1-factor)*disc
        self.floor=min(self.floor,disc)
        self.report=dict(minimum_disk_mix=float(factor.min()),order=order,raw_radius_min=float(pre.min()),positive_control_min=self.floor,
                         original_minimum_h=float(source.min()),projected_radius_max=float(samples.max()))

    def chart(self,x,u):return self.old.chart(x,u)

    def poly(self,z,p):
        z=np.clip(z,self.lo,self.hi);ss=[self.rad(z,i)@self.coeff for i in range(3)]
        m=self.m;arg=p[:,None]*m;cs=np.cos(arg);sn=-np.sin(arg)*m
        return np.stack((hard.dot(ss[0],cs),hard.dot(ss[1],cs),hard.dot(ss[2],cs),
                         hard.dot(ss[0],sn),hard.dot(ss[1],sn),hard.dot(ss[0],cs*(1-m*m))))

    def base(self,z,p):
        H=self.poly(z,p);z=np.asarray(z)
        for sign,edge,width,obj in ((1.,self.lo,.021,self.left),(-1.,self.hi,.055,self.right)):
            s=sign*(z-edge)/width;keep=s<1.
            if not keep.any():continue
            y=s[keep];t=np.clip((y-.11)/.89,0,1);blend=hard.smooth(t)
            c=sign/(.89*width);v=30*t*t*(1-t)**2*c
            d=60*t*(1-t)*(1-2*t)*c*c
            A=obj.section(z[keep],p[keep]);B=H[:,keep].copy()
            D=(1-blend)*A+blend*B
            D[1]+=v*(B[0]-A[0]);D[2]+=2*v*(B[1]-A[1])+d*(B[0]-A[0]);D[4]+=v*(B[3]-A[3])
            H[:,keep]=D
        return H

def cone_residual(B,budget):
    """Exact two directional curvature determinants, plus a convex sufficient frozen slope minor."""
    h,p,hzz,hphi,pm,rho=B;a=np.hypot(1,p)
    # The upper and lower dimensions are in the original orthonormal tangent frame.
    first=(budget*rho-1/a)*(budget*a**3+hzz)-budget*pm*pm
    second=(budget*rho+1/a)*(budget*a**3-hzz)+budget*pm*pm
    return np.stack((budget*rho-1/a,first,second,budget*a**3-hzz))
