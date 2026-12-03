"""A single quintic radius in true meridian arclength, ending at the original three radial jets."""
import numpy as np
from numpy.polynomial import chebyshev as ch
from bbc97128_crossed_cap_body import Target as OldTarget
from bbc97128_fixed_clock import primitive
from bbc97128_free_polar_audit import Raw
from bbc97128_matched_waist_core import raw_constants

END=13/40
def meridian_speed_and_derivative(raw,t,u):
    # The complete inner band lies outside the endcap lifting. These are physical l derivatives.
    get=lambda i,j: Raw.at(raw,[t],u,i,j)[:,0]/raw.l**i
    S,V,SS,P,Q=get(1,0),get(0,1),get(2,0),get(1,1),get(2,1)
    dot=lambda a,b:np.sum(a*b,axis=0)
    w=np.sqrt(dot(V,V));wl=dot(V,P)/w;wll=(dot(P,P)+dot(V,Q)-wl**2)/w
    r=w.mean();q=wl.mean()/r;ql=wll.mean()/r-q*q
    h=(primitive(wl)-q*primitive(w))/w
    hl=(primitive(wll)-ql*primitive(w)-q*primitive(wl)-h*wl)/w
    T=S-h*V;e=dot(T,T);eb=(e*w).mean()/r;a=np.sqrt(eb)
    el=2*dot(T,SS-hl*V-h*P)
    return a,((el*w+e*wl).mean()/r-eb*q)/(2*a)
class Arc:
    def __init__(self,raw,u,degree):
        self.raw=raw;self.u=u;self.kn=np.unique(np.r_[np.arange(0,END,1/raw.j),END]);self.rows=[];self.starts=[0.]
        if raw.l*(1-END)<=raw.endcap.width:raise ValueError('inner band met the polar lifting')
        x=np.cos(np.arange(degree+1)*np.pi/degree);V=ch.chebvander(x,degree)
        for l,r in zip(self.kn[:-1],self.kn[1:]):
            t=(l+r)/2+(r-l)*x/2;vals=[meridian_speed_and_derivative(raw,q,u)[0] for q in t]
            co=ch.chebint(np.linalg.solve(V,vals))*(raw.l*(r-l)/2);co[0]-=ch.chebval(-1.,co)
            self.rows.append(co);self.starts.append(self.starts[-1]+ch.chebval(1.,co))
    def at(self,t):
        j=min(len(self.rows)-1,np.searchsorted(self.kn,t,side='right')-1)
        return self.starts[j]+ch.chebval(2*(t-self.kn[j])/(self.kn[j+1]-self.kn[j])-1,self.rows[j])
class Smooth(OldTarget):
    belt_t_end=.219
    _arcs={}
    def __init__(self,raw,nu,degree=14):
        super().__init__(raw,nu);key=(raw,nu,degree)
        if key not in self._arcs:self._arcs[key]=Arc(raw,self.u,degree)
        self.arc=self._arcs[key];self.S=self.arc.at(END)
        R,rl,rll,a=super().radial(END);_,al=meridian_speed_and_derivative(raw,END,self.u)
        r0,_,K0=raw_constants(raw,2048);K0*=.8**2
        right2=(rll-rl*al/a)/a**2
        d=-.5*K0*r0*self.S**2;b=(rl/a)*self.S-2*d;c=right2*self.S**2-2*d;v=R-r0-d
        self.coeff=np.array([r0,0.,d,10*v-4*b+c/2,-15*v+7*b-c,6*v-3*b+c/2])
        self.dc=np.arange(1,6)*self.coeff[1:]/self.S;self.dd=np.arange(1,5)*self.dc[1:]/self.S
        self.smooth_cache={}
    def radial(self,t):
        if t>=END:return super().radial(t)
        if t not in self.smooth_cache:
            a,al=meridian_speed_and_derivative(self.raw,t,self.u);q=self.arc.at(t)/self.S
            val=np.polynomial.polynomial.polyval;r=val(q,self.coeff);p=val(q,self.dc);pp=val(q,self.dd)
            self.smooth_cache[t]=(r,p*a,pp*a*a+p*al,a)
        return self.smooth_cache[t]
    def at(self,t):
        if t>=END:return super().at(t)
        r,_,_,a=self.radial(t);return a*a,r
    def intrinsic_report(self):
        ts=np.linspace(0.,END,61);q=np.array([self.arc.at(t)/self.S for t in ts]);val=np.polynomial.polynomial.polyval
        r=val(q,self.coeff);K=-val(q,self.dd)/r;old=OldTarget(self.raw,len(self.u))
        diff=max(abs(R-old.at(t)[1]) for t,R in zip(ts,r))
        coarse=Arc(self.raw,self.u,9);fine=Arc(self.raw,self.u,22)
        R,rl,rll,a=old.radial(END);_,al=meridian_speed_and_derivative(self.raw,END,self.u)
        mismatch=[val(1,self.coeff)-R,val(1,self.dc)-rl/a,val(1,self.dd)-(rll-rl*al/a)/a**2]
        return dict(end_t=END,end_arclength=self.S,matched_geodesic_twojet=list(map(float,mismatch)),
                    negative_K_min=float(K.min()),radius_change=float(diff),
                    arclength_difference_9_14_22=[max(abs(y.at(t)-self.arc.at(t)) for t in ts) for y in (coarse,fine)])
