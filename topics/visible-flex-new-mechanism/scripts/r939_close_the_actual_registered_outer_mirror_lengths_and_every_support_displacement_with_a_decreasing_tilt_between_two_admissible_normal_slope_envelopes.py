"""Tune actual outer meridian lengths without changing any prescribed support displacement."""
import numpy as np
from scipy.interpolate import BPoly,make_interp_spline
from scipy.optimize import brentq
from scipy.special import expit
from numpy.polynomial.legendre import leggauss
import r939_repair_horizontal_convexity_and_upper_rolling_center_turns_on_the_actual_integrated_slope_surface_with_clamped_global_spatial_controls as spatial
sl=spatial.slope
PER=2*np.pi

class Rule:
    def __init__(self,p,u,op):
        self.p=p;self.L=p.hi-p.lo;self.u=np.asarray(u)
        n=op['degree'];self.n=n
        self.left,self.right,self.lo,self.hi=sl.controls(p,self.u,n,op['B'],op['C'],op['limit'],op['temperature'])
        if (self.hi-self.lo).min() < -2e-13:raise ArithmeticError('The two Bernstein envelopes cross')
        self.bound=max(np.diff(self.lo,axis=0).max(),np.diff(self.hi,axis=0).max())*n/self.L
        self.x,self.w=sl.gauss(op['cells'],op['order'])
        self.ql,self.dq=self.nodes(self.x)
        self.goal=(self.right[0]-self.left[0])/self.L
        self.room=self.L*np.minimum(self.goal-self.w@sl.speed(self.ql),self.w@sl.speed(self.ql+self.dq)-self.goal)
        if self.room.min()<=0:raise ArithmeticError('The selected real support displacement is outside its two envelopes')
    def nodes(self,x):
        basis=sl.bern(self.n,x);return basis@self.lo,basis@(self.hi-self.lo)
    def read(self,a):
        a=np.broadcast_to(a,self.goal.shape)
        l=np.zeros_like(a)-45;h=a+45
        pos=self.x[:,None]*a
        for _ in range(49):
            c=(l+h)/2;lam=expit(c-pos);q=self.ql+self.dq*lam
            need=self.w@sl.speed(q)<self.goal
            l=np.where(need,c,l);h=np.where(need,h,c)
        c=(l+h)/2;lam=expit(c-pos);q=self.ql+self.dq*lam
        g=1/np.sqrt(1-q*q);mass=g**3*self.dq*lam*(1-lam)
        M=self.w@mass;mx=(self.w*self.x)@mass
        derivative=-self.L*((self.w*self.x)@(mass*q)-mx*(self.w@(mass*q))/np.maximum(M,1e-30))
        correction=self.p.r*(np.arcsin(self.hi[-1])-np.arcsin(self.hi[0]))
        return dict(c=c,arc=self.L*(self.w@g)-correction,response=derivative,
                    residual=self.L*(self.w@(q*g)-self.goal),p=q*g)
    def traces(self,c,a,x):
        B=sl.bern(self.n,x);dB=sl.bern(self.n-1,x)
        li=B@self.lo;dif=B@(self.hi-self.lo);m=expit(c-x[:,None]*a);q=li+dif*m
        dl=dB@np.diff(self.lo,axis=0);dg=dB@np.diff(self.hi-self.lo,axis=0)
        qz=(self.n*(dl+m*dg)-a*m*(1-m)*dif)/self.L
        p=sl.speed(q)
        return p,qz/(1-q*q)**1.5

def hard_arcs(p,order):
    u=np.array([0.,np.pi/2]);L=p.raw.left.raw(0*u+p.lower_material,u);R=p.raw.right.intrinsic(0*u,u)
    zl=sl.broad.cm.center.inward(L,p.r)[1][0];zu=sl.broad.cm.center.inward(R,p.r)[1][0]
    x,w=leggauss(order);ret=[]
    for j,phi in enumerate(u):
        length=0.
        for lo,hi,donor in ((zl[j],p.lo,p.left),(p.hi,zu[j],p.right)):
            if hi<=lo:raise ArithmeticError('Constant center cuts leave the prescribed physical hard endpoints')
            z=lo+(hi-lo)*(1+x)/2;H=donor.section(z,np.full_like(z,phi))
            a=np.hypot(1,H[1]);E=1-p.r*H[2]/a**3
            if E.min()<=0:raise ArithmeticError('Hard outer mirror has nonpositive orientation')
            length+=(hi-lo)/2*(w@(a*E))
        ret.append(length)
    return np.array(ret)

def axis_window(p,op):
    rule=Rule(p,np.array([0.,np.pi/2]),op);ends=hard_arcs(p,24)
    table=[rule.read(k) for k in op['strengths']]
    lengths=np.array([v['arc']+ends for v in table])
    return rule,ends,lengths,dict(lengths=lengths.tolist(),responses=[v['response'].tolist() for v in table],
              max_position_residual=max(abs(v['residual']).max() for v in table),hard_arcs=ends.tolist(),
              control_upper=rule.bound,minimum_support_room=rule.room.min())

def targets(frames):
    lows=np.stack([v[2].min(axis=0) for v in frames]);his=np.stack([v[2].max(axis=0) for v in frames])
    endpoints=np.zeros((2,2));gaps=[]
    for j in (0,1):
        a=max(lows[0,j],lows[-1,1-j]);b=min(his[0,j],his[-1,1-j]);gaps.append(b-a)
        if a<=b:
            endpoints[0,j]=endpoints[1,1-j]=a+.28*(b-a)
        else:
            c=(a+b)/2;endpoints[0,j]=np.clip(c,lows[0,j],his[0,j]);endpoints[1,1-j]=np.clip(c,lows[-1,1-j],his[-1,1-j])
    t=np.linspace(0,1,len(frames))[:,None];tar=(1-t)*endpoints[0]+t*endpoints[1]
    return np.clip(tar,lows,his),gaps

def solve_axes(frame,target,op):
    rule,hard,table,_=frame
    out=[];reads=[]
    for j,d in enumerate(target):
        f=table[:,j]-d
        ix=np.where(f[:-1]*f[1:]<=0)[0]
        if not len(ix):
            i=abs(f).argmin();a=op['strengths'][i]
            if abs(f[i])>2e-10:raise ArithmeticError('Actual target outside every sampled strength bracket')
        else:
            i=int(ix[0]);a=brentq(lambda t:rule.read(t)['arc'][j]+hard[j]-d,op['strengths'][i],op['strengths'][i+1],xtol=1e-10)
        v=rule.read(a);out.append(a);reads.append([a,v['arc'][j]+hard[j],v['response'][j],v['residual'][j]])
    return np.array(out),reads

class World(spatial.Corrected):
    def variation(self,z,u):
        L=self.p.hi-self.p.lo;x=np.clip((z-self.p.lo)/L,0,1)
        R=[self.rad(x,nu=j)[:,3:-3]/L**j for j in range(3)]
        m=self.ac;C=np.cos(u[:,None]*m);S=np.sin(u[:,None]*m)
        w=np.sin(2*u)[:,None]**2;wp=2*np.sin(4*u)[:,None];wpp=8*np.cos(4*u)[:,None]
        C0=w*C;C1=wp*C-w*m*S;CR=(w*(1-m*m)+wpp)*C-2*wp*m*S
        return [(R[j][:,:,None]*A[:,None,:]).reshape(len(z),-1) for j,A in ((0,C0),(1,C0),(2,C0),(0,C1),(1,C1),(0,CR))]
    def integrate(self,op,theta):
        p=self.p;u=PER*np.arange(op['angular'])/op['angular']
        strength=(np.hypot(op['aspect']*np.cos(u),np.sin(u))-op['aspect'])/(1-op['aspect'])
        strength=theta[0]+(theta[1]-theta[0])*strength
        raw=[];C=[];low=[];high=[];err=0.;bound=0.;room=10.
        for ids in np.array_split(np.arange(len(u)),12):
            rule=Rule(p,u[ids],op);v=rule.read(strength[ids])
            step=rule.w[:,None]*v['p'];heights=rule.left[0]+np.r_[np.zeros((1,len(ids))),np.cumsum(step.reshape(op['cells'],op['order'],len(ids)).sum(axis=1),axis=0)*rule.L]
            err=max(err,abs(heights[-1]-rule.right[0]).max());heights[-1]=rule.right[0]
            d,k=rule.traces(v['c'],strength[ids],np.linspace(0,1,op['cells']+1))
            raw.append(np.stack((heights,d,k),axis=1));C.append(v['c']);low.append(rule.lo);high.append(rule.hi)
            room=min(room,rule.room.min());bound=max(bound,rule.bound)
        v=np.concatenate(raw,axis=2)
        self.nz=op['cells'];self.raw_breaks=np.linspace(p.lo,p.hi,self.nz+1);B=BPoly.from_derivatives(self.raw_breaks,list(v))
        coef=B.c.transpose(2,0,1);s=make_interp_spline(np.r_[u,PER],np.r_[coef,coef[:1]],k=5,bc_type='periodic')
        self.coeff=s.c;self.angular_knots=s.t;self.ready()
        self.normal_controls=np.stack((np.concatenate(low,axis=1),np.concatenate(high,axis=1)))
        self.mix=np.stack((np.hstack(C),strength))
        return dict(max_raw_displacement_error=err,bounded_slope_certificate_from_control_differences=bound,minimum_room=room,
                    concentrations=[strength.min(),strength.max()],support_control_shape=list(self.coeff.shape))
