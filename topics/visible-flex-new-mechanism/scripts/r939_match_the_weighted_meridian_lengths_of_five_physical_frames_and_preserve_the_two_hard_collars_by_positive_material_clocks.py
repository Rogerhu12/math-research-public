"""Joint length closure by convex spatial chords of two rotations, and one positive material clock per phase."""
import numpy as np
from scipy.interpolate import BSpline,make_interp_spline
from scipy.special import logsumexp
import r939_join_the_quarter_shifted_wide_waists_to_counterrotated_nonround_ruled_caps_by_closed_physical_turns_at_each_world_bearing as fields
g=fields.g


def turning(s,L,amplitude,harmonic,collar):
    x=g.Jet((s/L-collar)/(1-2*collar),1/(L*(1-2*collar)))
    b=(4*x*(1-x)).power(3);b.a[:,(x.a[0]<=0)|(x.a[0]>=1)]=0.
    return amplitude*b if harmonic==0 else amplitude*b*(2*np.pi*harmonic*x).sin()


def delta(W,s,L,amplitude,harmonic,collar):
    theta=turning(s,L,amplitude,harmonic,collar);a=theta.cos()-1;b=theta.sin()
    X,Y=[g.Jet.array(W[...,j]) for j in range(2)]
    return np.stack(((a*X-b*Y).a,(b*X+a*Y).a,W[...,2]*0),axis=-1)


class PositiveBasis:
    def __init__(self,L,n,collar):
        self.L=L;self.interval=(collar*L,(1-collar)*L)
        a,b=self.interval;edges=np.linspace(a,b,n+1)
        self.knots=np.r_[np.full(5,a),edges,np.full(5,b)];nc=len(self.knots)-6
        self.ids=np.arange(3,nc-3);full=BSpline(self.knots,np.eye(nc),5,extrapolate=False)
        self.B=BSpline(self.knots,full.c[:,self.ids],5,extrapolate=False);self.I=self.B.antiderivative()
        self.mass=(self.knots[self.ids+6]-self.knots[self.ids])/6
        self.sites=np.asarray([self.knots[j+1:j+6].mean() for j in self.ids])
    def read(self,s):
        t=np.clip(s,*self.interval)
        I=self.I(t)-self.I(self.interval[0])
        return I,np.nan_to_num(self.B(s)),np.nan_to_num(self.B(s,1))


def cardinal(values,u,der=0):
    # Positive centered cubic cardinal density and its first two periodic derivatives.
    m=len(values);theta=(u%(2*np.pi))*m/(2*np.pi);j=np.floor(theta).astype(int);r=theta-j
    if der==0:w=np.stack(((1-r)**3,4-6*r*r+3*r**3,1+3*r+3*r*r-3*r**3,r**3),axis=-1)/6
    elif der==1:w=np.stack((-(1-r)**2,-4*r+3*r*r,1+2*r-3*r*r,r*r),axis=-1)/2*(m/(2*np.pi))
    else:w=np.stack((1-r,-2+3*r,1-3*r,r),axis=-1)*(m/(2*np.pi))**2
    return np.einsum('...i,...ij->...j',w,values[(j[...,None]+np.arange(-1,3))%m])


class Clock:
    def __init__(self,B,phi,c,speed,style):
        self.B=B;self.style=style
        self.a=make_interp_spline(np.r_[phi,2*np.pi],np.r_[c,c[0]],k=5,bc_type='periodic')
        self.speed=speed.T.copy();self.trim=min(.035,.45*float(min(c.min(),1-c.max())))
        if self.trim<=0:raise ValueError('The stored spatial interpolation has no open amplitude margin')
    def read(self,s,u,prepared=None,full=True):
        P=self.B;I,B,D=P.read(s);v,vu,vuu=self.angle(u) if prepared is None else prepared
        contract=lambda a,b:np.einsum('...i,...i->...',a,b)
        F=s+contract(I,v-1);Fs=1+contract(B,v-1)
        if not full:return F,Fs
        return F,Fs,contract(I,vu),contract(D,v-1),contract(B,vu),contract(I,vuu)
    def angle(self,u):
        a,b,c=(cardinal(self.speed,u,j) for j in range(3));mass=self.B.mass
        den=a@mass;d=b@mass;dd=c@mass;total=mass.sum()
        w=total/den;u1=-w*d/den;u2=w*(2*(d/den)**2-dd/den)
        column=lambda x:x[...,None]
        return column(w)*a,column(w)*b+column(u1)*a,column(w)*c+2*column(u1)*b+column(u2)*a
    def inverse(self,x,u):
        x=x.ravel();u=u.ravel();v=self.angle(u);lo=np.zeros_like(x);hi=lo+self.B.L;s=x.copy()
        for _ in range(25):
            F,d=self.read(s,u,v,False);err=F-x
            if abs(err).max()<5e-13:break
            hi=np.where(err>0,s,hi);lo=np.where(err<=0,s,lo)
            trial=s-err/d;s=np.where((trial>=lo)&(trial<=hi),trial,(lo+hi)/2)
        F,fs,fu,fss,fsu,fuu=self.read(s,u,v)
        if np.max(abs(F-x))>2e-10 or fs.min()<=0:raise ArithmeticError('The positive material clock failed to invert')
        a=1/fs;b=-fu/fs
        return g.Jet(s,a,b,-fss*a*a/fs,-a*(fss*b+fsu)/fs,-(fss*b*b+2*fsu*b+fuu)/fs)
    def deform(self,W,s,u):
        v=self.a(u);c=g.Jet(v,0.,self.a(u,1),0.,0.,self.a(u,2))
        for reverse in (False,True):
            h=1-c if reverse else c;y=np.clip(h.a[0]/self.trim,0.,1.)
            sw=fields.smooth(y);ds=30*y*y*(1-y)**2/self.trim;dds=60*y*(1-y)*(1-2*y)/self.trim**2
            h=h*h.chain(sw,ds,dds);c=1-h if reverse else h
        D=delta(W,s,self.B.L,*self.style)
        return W+np.stack([(g.Jet.array(D[...,k])*c).a for k in range(3)],axis=-1)
    def material(self,reader,x,u):
        shape=x.shape;u=u.ravel();s=self.inverse(x,u);raw=reader(s.a[0],u);Y=self.deform(raw,s.a[0],u)
        d,a,b,aa,ab,bb=s.a
        X,T,U,A,M,K=Y
        f=lambda p:p[:,None]
        W=np.stack((X,T*f(a),U+T*f(b),A*f(a*a)+T*f(aa),
                    M*f(a)+A*f(a*b)+T*f(ab),K+2*M*f(b)+A*f(b*b)+T*f(bb)))
        return W.reshape((6,)+shape+(3,))


def fit(bank,B,phi,styles,slack):
    s,u=np.meshgrid(B.sites,phi,indexing='ij');mass=B.mass
    rows=[]
    for reader in bank:
        raw=reader(s.ravel(),u.ravel()).reshape((6,)+s.shape+(3,));rows.append(raw)
    init=np.stack([mass@np.linalg.norm(W[1],axis=-1) for W in rows])
    # One common smooth sampled target. Independent new angular and radial nodes check its physical accuracy.
    target=slack*logsumexp(init/slack,axis=0)+slack
    reports=[]
    for style in styles:
        v=[delta(W,s,B.L,*style)[1] for W in rows]
        last=np.stack([mass@np.linalg.norm(W[1]+q,axis=-1) for W,q in zip(rows,v)])
        room=float(np.min(last-target));reports.append(dict(style=style,room=room))
        if room<=1e-6:continue
        clocks=[];detail=[]
        for W,q in zip(rows,v):
            a=np.zeros(len(phi));b=np.ones_like(a)
            for _ in range(45):
                c=(a+b)/2;speed=np.linalg.norm(W[1]+q*c[None,:,None],axis=-1)
                high=mass@speed>target;b=np.where(high,c,b);a=np.where(high,a,c)
            c=(a+b)/2;T=W[1]+q*c[None,:,None];speed=np.linalg.norm(T,axis=-1)
            rate=mass@((T*q).sum(axis=-1)/speed)
            if speed.min()<1e-8 or rate.min()<=0:raise ValueError('The increasing physical length branch loses transversality')
            cl=Clock(B,phi,c,speed,style);clocks.append(cl)
            detail.append(dict(amplitude=[float(c.min()),float(c.max())],slope=float(rate.min()),
                residual=float(np.max(abs(mass@speed-target))),minimum_speed=float(speed.min())))
        return clocks,target,reports,detail
    return None,target,reports,[]
