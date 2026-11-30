"""Compact Cartesian fields added at the original material angle on the two R938 hard-end bridges."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import Jet,variable
from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END
from r938_hard_end_cartesian_fields_with_one_positive_clock import Candidate as Base,limits

NR=8
MODES=4
NA=1+2*MODES
M=NR*NA
SIZE=2*M*3
WORLD='R938-postregistered-Cartesian-two-braces-432-v1'
SIX=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
ELEMENT=BSpline.basis_element(np.arange(5,dtype=float),extrapolate=False)


def radial_supports(arm):
    from r938_two_buffered_spaces_without_the_retired_R924_reference import L1,L2
    l,r=limits(arm);wide=(r-l)/7;h=1/128;end=float((L1,L2)[arm])
    start=np.r_[l+wide*np.arange(4),h,3*h,end-7*h,end-5*h]
    steps=np.r_[np.full(4,wide),np.full(4,h)]
    return start,steps


def radial(local,arm,order):
    start,step=radial_supports(arm)
    x=(np.asarray(local)[:,None]-start[None,:])/step[None,:]
    active=(x>0.)&(x<4.)
    v=np.zeros_like(x)
    v[active]=ELEMENT(x[active],nu=order)
    v/=step[None,:]**order
    return v


def angular(p,order):
    p=np.asarray(p)
    cols=[np.full(len(p),float(order==0))]
    for n in range(1,MODES+1):
        cols.extend([n**order*np.cos(n*p+order*np.pi/2),n**order*np.sin(n*p+order*np.pi/2)])
    return np.column_stack(cols)


def basis(local,p,arm,ir,ip):
    r=radial(local,arm,ir);a=angular(p,ip)
    return (r[:,None,:,None]*a[None,:,None,:]).reshape(len(local),len(p),M)


class Candidate(Base):
    def set_correction(self,c):
        c=np.asarray(c,dtype=float).reshape(2,M,3)
        if not np.isfinite(c).all():raise ValueError('nonfinite registered spatial coefficients')
        if not hasattr(self,'uncorrected_port_id'):
            self.uncorrected_port_id=self.port_id
            self.raw_candidate=Base.__new__(Base)
            self.raw_candidate.__dict__.update(vars(self))
        self.c=c.copy()
        self.port_id=[WORLD,self.uncorrected_port_id,aid(c)]

    @lru_cache(maxsize=16)
    def reference(self,tb,pb,a,vb,h):
        t=np.frombuffer(tb,'<f8');p=np.frombuffer(pb,'<f8');v=np.frombuffer(vb,'<f8')
        return self.raw_candidate.meridians(t,p,a,v,h)

    def meridians(self,t,p,a,values,parameter=None,certification=None):
        def key(x):return np.ascontiguousarray(x,dtype='<f8').tobytes()
        base=(self.reference(key(t),key(p),float(a),key(values),parameter) if certification is None
              else self.raw_candidate.meridians(t,p,a,values,parameter,certification))
        if not np.any(self.c):return base
        s=self.clock.at(variable(np.asarray(t,float)[:,None],(1,0,0)))
        arc=np.asarray(s.value)[:,0];speed=np.broadcast_to(s.at(1,0),s.value.shape)[:,0]
        accel=np.broadcast_to(s.at(2,0),s.value.shape)[:,0];out=base['six'].copy()
        for arm,origin in enumerate((EXTENSION,RING_END)):
            x=arc-float(origin);l,r=limits(arm);sel=np.flatnonzero((x>l)&(x<r))
            if not len(sel):continue
            z=x[sel];m=speed[sel,None,None];mt=accel[sel,None,None]
            # Evaluate t and phi jets of the same compact polynomial field.
            dp={k:basis(z,p,arm,*k)@self.c[arm] for k in SIX}
            channels=(dp[0,0],m*dp[1,0],dp[0,1],m*m*dp[2,0]+mt*dp[1,0],
                      m*dp[1,1],dp[0,2])
            for k,w in enumerate(channels):out[k,sel]+=w
        return dict(base,six=out,postregistered_shape_controls=aid(self.c))

    def exact_known_pairs(self,q,insertion):
        return dict(family=WORLD,fixed_material=True,full_insertion=insertion==1.,
                    correction=aid(self.c),continuous_qualification=False)
