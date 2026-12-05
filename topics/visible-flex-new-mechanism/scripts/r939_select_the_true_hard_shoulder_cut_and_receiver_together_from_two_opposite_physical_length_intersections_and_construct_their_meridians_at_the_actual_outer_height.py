"""Change the retained physical shoulder and isometric cap together before building the complete free bridge."""
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BPoly
from numpy.polynomial.legendre import leggauss
import r939_close_the_actual_registered_outer_mirror_lengths_and_every_support_displacement_with_a_decreasing_tilt_between_two_admissible_normal_slope_envelopes as moment

sl=moment.sl;broad=sl.broad;cm=broad.cm;hard=broad.hard;PER=2*np.pi

class Shoulder(hard.NativeShoulder):
    def __init__(self,data):
        self.grid=np.r_[data['u'],data['u'][0]+PER];self.rad=data['s'];self.first=0
        self.polys=np.stack([hard.native.CubicPrimitive(data['u'],f,m).poly.c for f,m in zip(data['source'],data['means'])])
        u=np.linspace(0,PER,4097);H,a,_=hard.horizontal(self.raw(np.full_like(u,.22),u))
        self.angular=np.unwrap(a);self.labels=u
        if np.min(np.diff(self.angular))<=0:raise ArithmeticError('The early true shoulder fails the horizontal inverse seed')
    def section(self,z,phi):
        return super().section(z,phi)

class Pair(broad.Pair):
    def __init__(self,sh,t,cap,cut,r):
        S,alpha,h0,h1,H0,H1=cap;h=h0+t*(h1-h0);H=H0+t*(H1-H0)
        self.r=r;self.t=t;self.lower_material=cut
        self.raw=object.__new__(hard.Sections);self.raw.left=sh;self.raw.right=hard.Spindle(S,h,H,alpha)
        self.raw.S,self.raw.alpha,self.raw.tau=S,alpha,t
        self.left=cm.center.Lower(sh,r);self.right=broad.parent.PolarCenter(self.raw.right,r)
        u=PER*np.arange(1024)/1024
        zl=cm.center.inward(sh.raw(cut+0*u,u),r)[1][0]
        nextz=cm.center.inward(sh.raw(min(cut+.09,.485)+0*u,u),r)[1][0]
        zr=cm.center.inward(self.raw.right.intrinsic(0*u,u),r)[1][0]
        self.lo=zl.max()+.006;self.hi=zr.min()-.0048
        self.reserve=min(.013,.43*(nextz.min()-.001-self.lo))
        if self.reserve<=.003 or self.hi-self.lo<=.20:raise ArithmeticError('The new pair has no complete center-height collar')
        self.anchor=dict(lower_cut=self.lo,upper_cut=self.hi,smoothing_width=.00255,h=h,H=H,S=S,alpha=alpha,
                         shoulder=cut,lower_range=[zl.min(),zl.max()],upper_range=[zr.min(),zr.max()],reserve=self.reserve)
    def for_moments(self,d):
        return SimpleNamespace(lo=self.lo+d,hi=self.hi-d,r=self.r,left=self.left,right=self.right,raw=self.raw,lower_material=self.lower_material)

class Meridians:
    def __init__(self,p,frame,a,opt):
        self.p=p;self.smooth=np.array([.00047,.00255]);self.stops=np.asarray(opt['stops'])
        self.z=p.lo+(p.hi-p.lo)*self.stops;self.nseg=len(self.z)-1;self.width=opt['cut_padding']
        self.rk=np.r_[np.zeros(6),[.12,.3,.5,.7,.9],np.ones(6)]
        rule=frame[0];end=frame[1];v=rule.read(a);c=v['c'];self.info=dict(lo=rule.p.lo,hi=rule.p.hi,angular_intercept=c.tolist(),strength=a.tolist(),arc=(v['arc']+end).tolist())
        x=np.unique(np.clip(np.r_[np.linspace(0,1,opt['mirror_subintervals']+1),
             ((c[:,None]+np.array([-16.,-9.,-5.,-3.,-1.5,-.7,0,.7,1.5,3,5,9,16])[None,:])/np.maximum(1e-12,a[:,None])).ravel(),
             [.0001,.0004,.001,.003,.997,.999,.9996,.9999]],0,1))
        t,w=leggauss(12)
        def integrate(c):
            X=(x[:-1,None]+(1+t)*np.diff(x)[:,None]/2).ravel()
            lo,dq=rule.nodes(X);q=lo+dq*moment.expit(c-X[:,None]*a)
            weight=(np.diff(x)[:,None]*w/2).ravel()
            return q,weight,X,lo,dq
        # Match the same support displacement on the refined quadrature used in the saved radial primitive.
        for _ in range(4):
            q,ww,X,lo,dq=integrate(c);m=moment.expit(c-X[:,None]*a)
            err=ww@sl.speed(q)-rule.goal
            c-=err/(ww@((1-q*q)**(-1.5)*dq*m*(1-m)))
        q,ww,X,_,_=integrate(c);ss=sl.speed(q);g=1/np.sqrt(1-q*q)
        hs=rule.left[0]+np.r_[np.zeros((1,2)),np.cumsum((ss*ww[:,None]).reshape(-1,len(t),2).sum(axis=1),axis=0)*rule.L]
        self.info['refined_position_error']=abs(hs[-1]-rule.right[0]).max();hs[-1]=rule.right[0]
        self.info['refined_lengths']=(rule.L*(ww@g)-p.r*(np.arcsin(rule.hi[-1])-np.arcsin(rule.hi[0]))+end).tolist()
        pv,k=rule.traces(c,a,x);self.raw_breaks=rule.p.lo+rule.L*x
        self.poly=BPoly.from_derivatives(self.raw_breaks,list(np.stack((hs,pv,k),axis=1)))
    def support(self,z,u):
        z,u=np.broadcast_arrays(z,u)
        i=np.rint((u%np.pi)/(np.pi/2)).astype(int)%2
        if np.max(abs(np.sin(2*u)))>1e-10:raise ValueError('The reference meridian provider supplies only the two prescribed axes')
        H=np.zeros((6,len(z)));a=z<=self.raw_breaks[0];b=z>=self.raw_breaks[-1];mid=~(a|b)
        if a.any():H[:,a]=self.p.left.section(z[a],u[a])
        if b.any():H[:,b]=self.p.right.section(z[b],u[b])
        if mid.any():
            j=np.arange(mid.sum())
            for k in range(3):H[k,mid]=self.poly(z[mid],nu=k)[j,i[mid]]
        return H
