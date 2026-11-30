"""Independent Cartesian perturbations of the R1151 material sphere.
Every scalar word uses the same (chart,x,q,phase) as the donor. A joint
cardinal has zero first/second material derivatives on both neighboring ends.
Interior words and the physical front packet have zero two-jet at each rim.
"""
from functools import lru_cache
from math import pi
import numpy as np
from r1151_thick_dwell_sphere import A,S,RC,ANGLE,FRONT_EDGE,ZETA,HALF_PI,AFFINE,World as Donor,clock,clock_d,clock_dd

FAMILIES = ("travelling-front","alternating-twist","distributed-corrugation")
FIXED_PHASES = (0., HALF_PI)
FINE_BANDS = {
    "travelling-front": (1,2,4,8,16),
    "alternating-twist": (1,2,5,11,23),
    "distributed-corrugation": (2,3,7,14,28),
}


def bell(y):
    h = np.maximum(1.-y*y, 0.)
    return h**3,-6.*y*h*h,np.where(h>0.,-6.*h*h+24.*y*y*h,0.)


def _phi(n, trig, q):
    if n == 0:
        return np.ones_like(q),np.zeros_like(q),np.zeros_like(q)
    if trig == 0:
        h = np.cos(n*q)
        return h,-n*np.sin(n*q),-n*n*h
    h = np.sin(n*q)
    return h,n*np.cos(n*q),-n*n*h


def _joint_value(k, form):
    if k in (1,4):
        return 0.
    v = (k-1.)/3.
    if form == 0:
        a = 1.
    elif form == 1:
        a = (-1.)**((k-1)//2)
    else:
        a = 2.*v-1.
    return np.sin(pi*v)**2*a


def _radial(spec, c, x, t):
    typ, arg, pattern = spec
    z = np.zeros_like(x)
    if c in (0,4):
        return z,z,z
    if typ == "joint":
        lo, hi = _joint_value(c,pattern), _joint_value(c+1,pattern)
        return lo+(hi-lo)*clock(x),(hi-lo)*clock_d(x),(hi-lo)*clock_dd(x)
    if typ == "turn":
        if c % 2: return z,z,z
        h,dh,ddh = bell((x-.5)*2.)
        weight = (1. if c%4==2 else (-1. if pattern==1 else 1.))
        return weight*h,2.*weight*dh,4.*weight*ddh
    if c % 2 == 0:
        return z,z,z
    direct = 1. if c%4 == 1 else -1.
    u = x if direct==1. else 1.-x
    j=(c-1)//2
    amp = (1. if pattern==0 else (direct if pattern==1 else (2.*j-1.)))
    if typ == "body":
        center, width = (.5,.5) if arg == 0 else ((.26,.26) if arg==1 else (.74,.26))
    else:
        pos = (S-FRONT_EDGE)-(S-2.*FRONT_EDGE)*(2.*t/pi) if typ=="moving" else S-FRONT_EDGE
        center = pos/S
        width = (RC*ANGLE/S)*(1.3 if arg==0 else (4. if arg==1 else 13.))
    y=(u-center)/width
    h,d,dd=bell(y)
    ux = direct/width
    if typ != "body":
        # Release a broad moving front without paying artificial two-jet seams.
        # The end taper has exactly zero first two derivatives at the true mouth.
        v = np.minimum(u,1.-u)*S/.05
        up = np.where(u<=.5,1.,-1.)*direct*S/.05
        taper,dt,ddt=clock(v),clock_d(v)*up,clock_dd(v)*up**2
        return amp*h*taper,amp*(d*ux*taper+h*dt),amp*(dd*ux**2*taper+2.*d*ux*dt+h*ddt)
    return amp*h,amp*d*ux,amp*dd*ux**2


def _time(k,t):
    return (np.sin(t),np.sin(2.*t),1.-np.cos(2.*t),np.sin(3.*t))[k]


class Plan:
    def __init__(self,family,level):
        if family not in FAMILIES: raise ValueError(family)
        self.family,self.level=family,int(level)
        modes = FINE_BANDS[family][:min(5,3+self.level)]
        self.words=[]
        self._add(("radial-drift",0,0),0,0,0,0,1.)
        for spec in [("body",0,0),("body",0,1),("moving",0,0),("moving",1,0),
                     ("moving",1,1),("moving",2,0),("original",0,0),("original",1,0),
                     ("original",2,0),("joint",0,0),("joint",0,1),("turn",0,0),
                     ("turn",0,1)]+([("body",1,0),("body",2,0),("joint",0,2),
                                       ("moving",2,2)] if self.level>0 else []):
            typ=spec[0]
            for direction in (0,1,2):
                amp=(.0025,.0035,.007)[direction]
                if typ=="joint": amp*=3.
                if typ in ("moving","original") and spec[1]==0: amp*=.4
                for k in ((0,1) if typ in ("body","joint") else (0,)):
                    self._add(spec,0,0,k,direction,amp)
                for im,n in enumerate(modes):
                    # Dense angular variation on fronts and longer spatial basis on
                    # the intervening channels. All three Cartesian directions released.
                    if im>=3 and typ in ("joint","turn"): continue
                    if im>=2 and spec[2]==2: continue
                    for tr in (0,1):
                        self._add(spec,n,tr,0,direction,amp)
                        if self.level>=2 and im<1 and typ in ("body","joint"):
                            self._add(spec,n,tr,1,direction,amp)
        self.names=tuple(self.words)
        self.n=len(self.words)

    def _add(self, spec,n,tr,k,direction,amp):
        self.words.append((spec,n,tr,k,direction,amp))

    def seed(self,index):
        z=np.zeros(self.n)
        if index == 0: return z
        # Distinct, deterministic off-axis words. The zero field always remains
        # available to a fair best-of-actual-geometry comparison.
        for i,(spec,n,tr,k,d,_) in enumerate(self.words):
            if n>0 and spec[0] in ("moving","body") and n in FINE_BANDS[self.family][-3:]:
                z[i]=(.18 if index==1 else .32)*np.sin((i+1)*(2.17+index*.29))/(1.+.035*n)
        return z

    def lift(self,previous,z):
        values=dict(zip(previous.names,np.asarray(z,float)))
        return np.array([values.get(k,0.) for k in self.names])


class World(Donor):
    def __init__(self,plan,z,order=32):
        super().__init__(order)
        self.plan=plan
        self.z=np.asarray(z,float).copy()
        if self.z.shape!=(plan.n,): raise ValueError("true controls/plan mismatch")
        self._groups={}
        for i,(s,n,tr,k,d,am) in enumerate(plan.words):
            self._groups.setdefault((s,d),[]).append((i,n,tr,k,am))

    def _drift(self,c,x,t):
        old=self.model(0.).radial(c,x)
        new=self.model(float(t)).radial(c,x)
        return tuple(old[...,j]-new[...,j] for j in (0,2,4))

    def _terms(self,c,x,q,t,columns,order):
        # Output either a summed correction or true independent physical control
        # columns, with at most the requested jet order retained.
        x,q=np.broadcast_arrays(np.asarray(x,float),np.asarray(q,float))
        xi,ix=np.unique(x.ravel(),return_inverse=True)
        qi,iq=np.unique(q.ravel(),return_inverse=True)
        er=np.stack((np.cos(qi),np.sin(qi),np.zeros_like(qi)),-1)*AFFINE
        ep=np.stack((-np.sin(qi),np.cos(qi),np.zeros_like(qi)),-1)*AFFINE
        ez=np.broadcast_to(np.array([0.,0.,1.]),er.shape)
        zero=0.*er
        units=((er,ep,-er),(ep,-er,-ep),(ez,zero,zero))
        nj=3 if order==1 else 6
        result=np.zeros((x.size,nj,3,self.plan.n) if columns else (x.size,nj,3))
        if c in (0,4) or t==0.:
            return result.reshape(x.shape+result.shape[1:])
        angles={}
        for (sp,direction), details in self._groups.items():
            if sp[0]=="radial-drift":
                r,rx,rxx=self._drift(c,xi,t)
            else:
                r,rx,rxx=_radial(sp,c,xi,t)
            if not (np.any(r) or np.any(rx) or (order==2 and np.any(rxx))): continue
            r,rx,rxx=r[ix,None],rx[ix,None],rxx[ix,None]
            U,Uq,Uqq=units[direction]
            if not columns:
                a=np.zeros_like(qi)
                aq=a.copy()
                aqq=a.copy()
            for i,n,tr,k,amp in details:
                scale=amp if sp[0]=="radial-drift" else amp*_time(k,t)
                if not columns: scale*=self.z[i]
                if scale==0.: continue
                if (n,tr) not in angles: angles[n,tr]=_phi(n,tr,qi)
                f,fq,fqq=angles[n,tr]
                if columns:
                    V=((scale*f)[:,None]*U)[iq]
                    Vq=(scale*(fq[:,None]*U+f[:,None]*Uq))[iq]
                    out=result[:,:,:,i]
                    out[:,0]=r*V
                    out[:,1]=rx*V
                    out[:,2]=r*Vq
                    if order==2:
                        Vqq=(scale*(fqq[:,None]*U+2.*fq[:,None]*Uq+f[:,None]*Uqq))[iq]
                        out[:,3],out[:,4],out[:,5]=rxx*V,rx*Vq,r*Vqq
                else:
                    a+=scale*f
                    aq+=scale*fq
                    if order==2: aqq+=scale*fqq
            if not columns:
                V=(a[:,None]*U)[iq]
                Vq=(aq[:,None]*U+a[:,None]*Uq)[iq]
                result[:,0]+=r*V
                result[:,1]+=rx*V
                result[:,2]+=r*Vq
                if order==2:
                    Vqq=(aqq[:,None]*U+2.*aq[:,None]*Uq+a[:,None]*Uqq)[iq]
                    result[:,3]+=rxx*V
                    result[:,4]+=rx*Vq
                    result[:,5]+=r*Vqq
        return result.reshape(x.shape+result.shape[1:])

    def read(self,c,x,q,alpha):
        return super().read(c,x,q,alpha)+self._terms(c,x,q,float(alpha),False,2)

    def tangents(self,c,x,q,alpha):
        return super().read(c,x,q,alpha)[...,:3,:]+self._terms(c,x,q,float(alpha),False,1)

    def columns(self,c,x,q,alpha):
        return self._terms(c,x,q,float(alpha),True,1)

    def chart_breaks(self,c,alpha):
        if c in (0,4):
            v=(.11 if c==4 else .075)/A
            b=np.array([0.,v,1.-.55/A,1.])
            return (1.-b[::-1] if c==4 else b).tolist()
        if c%2==0: return [0.,.125,.25,.375,.5-ZETA,.5,.5+ZETA,.625,.75,.875,1.]
        def mapped(model):
            u=np.asarray(model.lcuts)/S
            return u if c%4==1 else 1.-u
        return np.unique(np.r_[mapped(self.model(0.)),mapped(self.model(float(alpha))),
                               .05/S,1.-.05/S,.5]).tolist()

    def identity(self):
        v=super().identity()
        v.update({"family":self.plan.family,"level":self.plan.level,"true_control_count":self.plan.n})
        return v
