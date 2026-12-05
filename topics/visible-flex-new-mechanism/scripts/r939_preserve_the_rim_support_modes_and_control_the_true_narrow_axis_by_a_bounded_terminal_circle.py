"""Reconstruct the previously paid angular turns, retain the hard support jets and control the actual narrow-axis profile."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import make_interp_spline,BSpline
import r939_close_the_support_displacement_at_every_horizontal_normal_and_keep_every_radial_control_strictly_convex as pos
hard=pos.hard
PER=2*np.pi

def primitive_turn(se,turns):
    n,N=turns.shape;n-=1;u=PER*np.arange(N)/N
    L=se.left.section(se.lo,u);R=se.right.section(se.hi,u);s=se.hi-se.lo
    # The archived turning polynomial already contains the independently solved nonlinear displacement.
    x=np.unique(np.r_[0.,.0002,.0007,.002,.005,.011,np.linspace(.018,.982,73),.989,.995,.998,.9993,.9998,1.])
    t,w=leggauss(28);values=np.empty((len(x),N));values[0]=L[0]
    for j,(a,b) in enumerate(zip(x,x[1:])):
        v=pos.bernstein(a+(b-a)*(1+t)/2,n)@turns
        values[j+1]=values[j]+s*(b-a)*(w@(v/np.sqrt(1-v*v)))/2
    close=float(abs(values[-1]-R[0]).max());values[-1]=R[0]
    spline=make_interp_spline(se.lo+s*x,values,k=5,bc_type=([(1,L[1]),(2,L[2])],[(1,R[1]),(2,R[2])]))
    return spline,L,R,close

def positive_min(co,m):
    # Every quantity represented here is a finite cosine polynomial. The derivative bound
    # covers all gaps of the reciprocal power-of-two angular mesh.
    N=8192;spec=np.zeros((len(co),N//2+1),complex)
    spec[:,m]=co;spec[:,m[1:]]*=.5
    measured=np.fft.irfft(N*spec,n=N,axis=1)
    return measured.min(axis=1)-np.sum(abs(co)*m,axis=1)*np.pi/N

def smoothstep(v):
    return hard.smooth(v)

def axis_curve(sec,L,R,B,margin=.0018):
    """Give the actual positive-y support a late spherical turn, preserving both end jets."""
    j=L.shape[1]//4;s=sec.hi-sec.lo
    h0,p0,k0=L[:3,j];h1,p1,k1=R[:3,j]
    vR=p1/np.hypot(1,p1);vL=p0/np.hypot(1,p0)
    vLp=k0/np.hypot(1,p0)**3;vRp=k1/np.hypot(1,p1)**3
    if vR>=-.04:raise ValueError('The selected late-turn direction does not face inwards')
    def tail(t):
        # Integrate the actual terminal curvature, rapidly joining the chosen interior radius.
        mc=np.clip(t/margin,0.,1.);integ=margin*(mc-mc**4*(2.5+mc*(-3+mc)))
        v=vR+B*t+(-vRp-B)*integ
        # Smooth capping of v at zero matches a flat plateau on an open interval.
        eps=.0047
        x=-v/eps
        res=np.where(x>=1.,-eps*x,np.where(x<=-1.,0.,-eps*(1+np.clip(x,-1,1))**3*(3-np.clip(x,-1,1))/16))
        return res
    D=-vR/B+.015+2*margin;hi=s-D
    if hi<=.08:raise ValueError('The terminal circular turn consumes the complete support segment')
    q,w=leggauss(96);q=(1+q)/2;w=w/2
    def forward(v):return v/np.sqrt(1-v*v)
    plateau=h1-D*(w@forward(tail(D*q)))
    def front(t,a):
        # A short endpoint term restores v and v_z. The nonnegative scalar hump supplies the exact displacement.
        t=np.asarray(t);b=np.clip(t/.38,0,1);cut=1-smoothstep(b)
        return (vL+vLp*hi*t)*cut+a*16*t*t*(1-t)**2
    a,b=-.83,.83
    adj=lambda c:h0+hi*(w@forward(front(q,c)))-plateau
    if adj(a)>0 or adj(b)<0:raise ValueError('The real early support cannot close to the required plateau')
    for _ in range(51):
        c=(a+b)/2
        if adj(c)>0:b=c
        else:a=c
    weight=(a+b)/2
    def values(z):
        z=np.asarray(z);t=np.clip(z-sec.lo,0,s);first=t<=hi
        scaled=np.minimum(t,hi)
        out=h0+scaled*(forward(front(scaled[:,None]*q[None,:]/hi,weight))@w)
        end=s-t
        endv=h1-end*(forward(tail(end[:,None]*q[None,:]))@w)
        return np.where(first,out,endv)
    # Interpolate the smooth physical profile and clamp the exact hard slopes and their first derivatives.
    pts=np.unique(np.r_[np.linspace(0,s,129),hi,np.linspace(0,.025,11),s-np.linspace(0,.025,31),hi+np.linspace(-.011,.011,17)])
    pts=pts[(pts>=0)&(pts<=s)];z=sec.lo+pts;H=values(z);H[[0,-1]]=[h0,h1]
    s1=make_interp_spline(z,H,k=5,bc_type=([(1,p0),(2,k0)],[(1,p1),(2,k1)]))
    test=np.linspace(sec.lo,sec.hi,2001);d=s1(test,1)
    return s1,dict(height=float(plateau),end_radius=1/B,early_weight=float(weight),
                   observed_peak=float(s1(test).max()),bend=float(np.max(abs(s1(test,2))/(1+d*d)**1.5)))

class ExactModes(pos.PositiveSections):
    def __init__(self,sec,curve,L,R,degree,tail,axis_budget):
        self.old=sec;self.lo,self.hi,self.left,self.right,self.S,self.alpha,self.tau=sec.lo,sec.hi,sec.left,sec.right,sec.S,sec.alpha,sec.tau
        self.t=curve.t;self.rad=BSpline(self.t,np.eye(len(curve.c)),5,extrapolate=False)
        self.m=np.arange(0,degree+1,2);m=self.m
        weights=1-hard.smooth((m-tail)/max(1,degree-tail));C=np.fft.rfft(curve.c,axis=1).real[:,m]/curve.c.shape[1]
        C[:,1:]*=2.;C*=weights
        # Restore the exact finite lower modes of h, hz, hzz at each original physical cut.
        for side,D in ((0,L),(1,R)):
            n=D.shape[1]
            A=np.fft.rfft(D,axis=1)/n
            H=A[5,m].real/(1-m*m)
            Hz=A[1,m].real.copy();Hz[1:]=(A[4,m[1:]]/(1j*m[1:])).real
            targets=np.stack((H,Hz,A[2,m].real))*weights;targets[:,1:]*=2
            z=self.lo if side==0 else self.hi
            ii=np.arange(3) if side==0 else np.arange(len(C)-3,len(C))
            mat=np.stack([self.rad(z,k)[ii] for k in (0,1,2)])
            C[ii]=np.linalg.solve(mat,targets)
        lower=positive_min(C*(1-m*m),m)
        if np.min(lower)<=.012:
            raise ArithmeticError(f'Unfiltered radial support control fails the global angular lower certificate {np.min(lower)}')
        self.coeff=C;self.floor=float(lower.min())
        self.ax=None;self.ax_data=None;self.squeeze=0.
        if axis_budget is not None:self.ax,self.ax_data=axis_curve(sec,L,R,axis_budget)
        if self.ax is not None:
            hy=self.coeff@np.cos(self.m*np.pi/2)
            blo=self.ax.c.min()/hy.max();bhi=self.ax.c.max()/hy.min()
            if min(hy.min(),self.ax.c.min())<=0:raise ArithmeticError('A true axial spline control does not stay positive')
            # Reserve the admissible x compression through eight percent as well.
            self.floor*=.92**2*blo**2/max(1.,bhi)**3
            self.ax_data.update(whole_scale_interval=[float(blo),float(bhi)],maximum_width_control=float(self.ax.c.max()))
        self.report=dict(degree=degree,exact_through=tail,global_radius_control_bound=self.floor,axis=self.ax_data)
    def poly(self,z,p):
        if self.ax is None:return super().poly(z,p)
        z=np.clip(z,self.lo,self.hi)
        coeff=np.cos(self.m*np.pi/2)
        base=[self.rad(z,k)@self.coeff@coeff for k in range(3)]
        h=[self.ax(z,k) for k in range(3)]
        b=h[0]/base[0];bz=(h[1]-b*base[1])/base[0]
        bzz=(h[2]-b*base[2]-2*bz*base[1])/base[0]
        x=(z-self.lo)/(self.hi-self.lo);p0=x*(1-x);rate=1/(self.hi-self.lo)
        sx=1-self.squeeze*64*p0**3
        sx1=-self.squeeze*192*p0**2*(1-2*x)*rate
        sx2=-self.squeeze*192*(2*p0*(1-2*x)**2-2*p0**2)*rate**2
        b=b/sx;bz=(bz-b*sx1)/sx;bzz=(bzz-b*sx2-2*bz*sx1)/sx
        if b.min()<.6 or b.max()>1.8:raise ArithmeticError('The physical axis scaling leaves its positive interval')
        c=np.cos(p);s=np.sin(p)
        # Homogeneous support action, n -> diag(1,b)^T n.
        t=np.hypot(c,b*s);a=np.arctan2(b*s,c)
        N=np.stack((c,b*s),axis=1);Z=np.stack((0*c,bz*s),axis=1);P=np.stack((-s,b*c),axis=1)
        Z2=np.stack((0*c,bzz*s),axis=1);ZP=np.stack((0*c,bz*c),axis=1)
        def cross(x,y):return x[:,0]*y[:,1]-x[:,1]*y[:,0]
        def dot(x,y):return np.sum(x*y,axis=1)
        tz=dot(N,Z)/t;tp=dot(N,P)/t;az=cross(N,Z)/t**2;ap=b/t**2
        tzz=(dot(Z,Z)+dot(N,Z2)-tz*tz)/t;tzp=(dot(P,Z)+dot(N,ZP)-tz*tp)/t
        azz=cross(N,Z2)/t**2-2*az*tz/t
        azp=(cross(P,Z)+cross(N,ZP))/t**2-2*az*tp/t
        H,Hz,Hzz,Hp,Hzp,rho=super().poly(z,a);Hpp=rho-H
        V=Hz+Hp*az
        out=np.stack((t*H,tz*H+t*V,tzz*H+2*tz*V+t*(Hzz+2*Hzp*az+Hpp*az*az+Hp*azz),
                         tp*H+t*Hp*ap,tzp*H+tz*Hp*ap+tp*V+t*((Hzp+Hpp*az)*ap+Hp*azp),rho*b*b/t**3))
        final=sx*out;final[1]+=sx1*out[0];final[2]+=2*sx1*out[1]+sx2*out[0];final[4]+=sx1*out[3]
        return final
