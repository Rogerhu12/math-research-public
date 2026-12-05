"""Positive-width genuine archived-waist cylinder with frozen physical cap and movable outer shoulders."""
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.fft import dct
from bbc97128_conformal_radial import Graph
from bbc97128_weak_cylindrical import SLOTS
from c9e73f4a_knot_release import Knots,radial_bump
import c9e73f4a_first_gram as fg


def cutoff(t,width):
    t=np.asarray(t);s=t/width;b=np.maximum(0.,1-s*s)
    return b**3,-6*s*b*b/width,np.where(s<1,(-6+36*s*s-30*s**4)/width**2,0.)


class TraceBasis:
    def __init__(self,base,width,latitude):
        self.base,self.width,self.latitude=base,width,latitude
        self.t,self.c=base.t,base.c
        self.trace=base(0.,1 if latitude else 0)

    def __call__(self,t,i=0):
        w,d,h=cutoff(t,self.width)
        f=(t*w,w+t*d,2*d+t*h) if self.latitude else (w,d,h)
        return self.base(t,i)-f[i][:,None]*self.trace


class TraceGuide:
    def __init__(self,guide,width):
        self.guide,self.t,self.width=guide,guide.t,width
        self.a=guide.spline(0,1)[0];self.b=guide.spline(0)[1]

    def fields(self,t,u):
        w,d,_=cutoff(t,self.width);k=self.guide.k
        co=np.cos(k[:,None]*u);si=np.sin(k[:,None]*u)
        a=self.a@co;au=-(self.a*k)@si;b=self.b@si;bu=(self.b*k)@co
        terms=((t*w,a),(w+t*d,a),(t*w,au),(w,b),(d,b),(w,bu))
        return self.guide.fields(t,u)-np.asarray([(v[:,None]*y).ravel() for v,y in terms])



class PhysicalCore:
    def __init__(self,donor,pieces):
        self.donor=donor
        for key in ('k','j','l','p','rho','endcap','lift'):
            if hasattr(donor,key):setattr(self,key,getattr(donor,key))
        self.blocks=[(float(lo),float(hi),np.asarray(c,dtype=float)) for lo,hi,c in pieces]
        self.ends=np.array([r for l,r,c in self.blocks])
        self.w,self.H=self.ends[0],self.ends[-1]
        self.release=Knots(donor)
        theta=np.linspace(0.,np.pi/2,257);self.release_k=2*np.arange(65)
        # The rounded coefficients define three fixed finite Fourier shapes.
        # No claim that a quotient of trigonometric polynomials is bandlimited.
        zz=np.array([dct(self.release.angular(theta,j)[0],type=1)/256 for j in range(3)])
        zz[:,[0,-1]]*=.5;self.release_coefficients=zz[:,:len(self.release_k)].copy()
        self.cuts=np.unique(np.r_[self.ends,donor.conformal_breaks,np.arange(donor.j+1)/donor.j])
        # Preserve the full fixed native cylinder through every shoulder step.
        self.pinned=self.w;self.vflat=4*self.w
        full=pieces[0][2]
        # x(t) is degree <=6 on this first piece. The Bernstein hull of x_t
        # gives a rigorous uniform upper estimate on v at the pinned edge.
        dx=[a*full[a,0,:]/Q(pieces[0][1]) for a in range(1,len(full))]
        n=len(dx)-1
        bound=max(sum(abs(v) for v in sum(Q(comb(i,j),comb(n,j))*dx[j] for j in range(i+1))) for i in range(n+1))
        L=Q.from_float(float(self.l))
        if bound*Q.from_float(self.pinned)>=L*Q.from_float(self.vflat):
            raise ValueError('the flat reference does not contain the pinned physical chart')

    def at(self,t,u,a=0,b=0):
        t,u=np.atleast_1d(t),np.atleast_1d(u);out=np.empty((3,len(t),len(u)))
        ids=np.searchsorted(self.ends,t,side='right')
        outer=ids==len(self.blocks)
        if any(outer):out[:,outer]=self.donor.at(t[outer],u,a,b)
        for i in np.unique(ids[~outer]):
            lo,hi,p=self.blocks[i];ix=ids==i;q=(t[ix]-lo)/(hi-lo)
            co=np.polynomial.polynomial.polyder(p,m=a,axis=0)/(hi-lo)**a
            block=np.polynomial.polynomial.polyval(q,co).transpose(0,2,1)
            k=np.arange(p.shape[-1]);z=k[:,None]*u+b*np.pi/2;pw=k[:,None]**b
            for j in range(3):out[j,ix]=block[j]@((np.sin(z) if j==1 else np.cos(z))*pw)
        return out


class Shoulder(Graph):
    def __init__(self,physical,modes,knots=None,z=None):
        self.base=physical;self.modes=modes;self.kk=2*np.arange(modes+1)
        self.k,self.j,self.l,self.rho,self.p,self.endcap=physical.k,physical.j,physical.l,physical.rho,physical.p,physical.endcap
        self.free_cardinal=False;self.pinned_waist=True;self.nb=0
        edge=physical.pinned
        if knots is None:
            knots=np.unique(np.r_[physical.ends,physical.donor.sp.t,np.linspace(0.,1.,23)])
        inner=np.asarray(knots);inner=inner[(inner>edge)&(inner<1.)];q=np.r_[[edge]*4,np.unique(inner),[1.]*4]
        n=len(q)-4;self.sp=BSpline(q,np.eye(n)[:,3:-3],3)
        width=(q[4:]-q[:-4])[3:-3]
        self.scale=np.minimum(1.,(width/.035)**2)
        self.na=self.sp.c.shape[1];self.ordinary=self.na*(modes+1);self.dim=self.ordinary+3
        self.release=physical.release
        self.z=np.zeros(self.dim) if z is None else np.asarray(z,dtype=float).copy()
        if self.z.shape!=(self.dim,):raise ValueError('wrong shoulder coefficient count')
        self.conformal_breaks=np.unique(np.r_[physical.cuts,inner,edge,self.release.breaks])
        self.conformal_breaks=self.conformal_breaks[(self.conformal_breaks>0)&(self.conformal_breaks<1)]

    def radial_bound(self):
        # B-splines are nonnegative with sum at most one. For the compact
        # cubic contacts bound each positive cube on its entire support.
        z=self.z[:self.ordinary].reshape(self.na,-1)
        budget=max(Q(sc)*sum(abs(Q(x)) for x in row) for sc,row in zip(self.scale,z))
        for i,amp in enumerate(self.z[-3:]):
            h=Q(self.release.h);H=Q(self.release.h*self.release.ratios[i])
            bump=(H+h)**3+H**3+(h/H)**2*((2*H)**3+H**3)
            budget+=abs(Q(amp))*bump*sum(abs(Q(x)) for x in self.base.release_coefficients[i])
        return budget

    def design(self,t,u,a,b):
        t,u=np.atleast_1d(t),np.atleast_1d(u);r=self.sp(np.clip(t,self.base.pinned,1.),a)*self.scale
        r[t<=self.base.pinned]=0.
        k=self.kk;ang=np.cos(u[:,None]*k+b*np.pi/2)*k**b
        basis=(r[:,None,:,None]*ang[None,:,None,:]).reshape(len(t),len(u),self.ordinary)
        patch=np.zeros((len(t),len(u),3))
        for i,center in enumerate(self.release.centers):
            H=self.release.ratios[i]*self.release.h
            mask=abs(t-center)<H
            if not any(mask):continue
            y=radial_bump(t[mask]-center,self.release.h,H,a)
            kk=self.base.release_k
            profile=(self.base.release_coefficients[i]*kk**b)@np.cos(kk[:,None]*u+b*np.pi/2)
            patch[mask,:,i]=y[:,None]*profile
        return np.concatenate((basis,patch),axis=2)


class FixedArc:
    def __init__(self,g,panels=32,order=12):
        # The complete physical waist and all its jet-zero shoulder controls
        # are fixed. Integrate its physical angular speed on every subarc.
        self.g=g;self.panels=panels;self.half=np.pi/2;self.ids=np.array([],dtype=int)
        self.edge=np.linspace(0.,self.half,panels+1);self.x,self.w=np.polynomial.legendre.leggauss(order)
        l,r=self.edge[:-1],self.edge[1:];mid=(l+r)/2
        first=self.integrate(l,r);fine=self.integrate(l,mid)+self.integrate(mid,r)
        self.original=np.vstack((np.zeros(1),np.cumsum(first,axis=0)));self.prefix=np.vstack((np.zeros(1),np.cumsum(fine,axis=0)))
        self.r=self.prefix[-1,0]/self.half;self.dr=np.zeros(g.dim);self.cache={}

    def density(self,u):
        return np.linalg.norm(self.g.base.at([0.],u,0,1)[:,0],axis=0)[:,None]


    def integrate(self,l,r):
        h=(r-l)/2;t=l[:,None]+h[:,None]*(1+self.x)
        y=self.density(t.ravel()).reshape(len(l),len(self.x),-1)
        return h[:,None]*np.einsum('q,iqk->ik',self.w,y)

    def values(self,q,shape):
        u,back=np.unique(np.asarray(q).ravel(),return_inverse=True)
        key=u.tobytes()
        if key not in self.cache:
            n=np.floor(u/self.half).astype(int);z=u-n*self.half
            odd=(n%2)!=0;y=np.where(odd,self.half-z,z)
            j=np.clip(np.searchsorted(self.edge,y,'right')-1,0,self.panels-1)
            arc0=self.original[j]+self.integrate(self.edge[j],y)
            mid=(self.edge[j]+y)/2
            arc=self.prefix[j]+self.integrate(self.edge[j],mid)+self.integrate(mid,y)
            rate=self.density(y);dr=self.dr[self.ids]
            def normalized(v):
                val=v[:,:1]/self.r
                return np.column_stack((val,(v[:,1:]-val*dr)/self.r))
            val,vel=normalized(arc),normalized(rate)
            val[odd]*=-1;val[:,0]+=(n+odd)*self.half
            if len(self.cache)>300:self.cache.clear()
            discrepancy=max(float(np.max(abs(self.prefix-self.original))),float(np.max(abs(arc-arc0))))
            self.cache[key]=val,vel,discrepancy
        val,vel,discrepancy=self.cache[key]
        return self.r,(self.dr if shape else None),val[back,:] if shape else val[back,:1],vel[back,:] if shape else vel[back,:1],self.ids,discrepancy



class GatedBasis:
    def __init__(self,base,lo,hi):
        self.base,self.t,self.c,self.lo,self.hi=base,base.t,base.c,lo,hi
    def __call__(self,t,i=0):
        w,d,dd=fg.cut(t,self.lo,self.hi);a=(1-w,-d,-dd)
        return sum(comb(i,j)*a[j][:,None]*self.base(t,i-j) for j in range(i+1))


class GatedGuide:
    def __init__(self,guide,lo,hi):
        self.guide,self.t,self.lo,self.hi=guide,guide.t,lo,hi
    def fields(self,t,u):
        w,d,_=fg.cut(t,self.lo,self.hi);w=np.repeat(1-w,len(u));d=np.repeat(-d,len(u))
        f=self.guide.fields(t,u);res=f*w
        res[1]+=d*f[0];res[4]+=d*f[3]
        return res


class CoreChart(fg.Chart):
    def __init__(self,g,guide,modes=6,radial=20,frozen=None):
        super().__init__(g,modes,radial,False,True)
        self.edge=g.base.pinned;self.hard=g.base.vflat;self.transition=.018
        self.guide=GatedGuide(TraceGuide(guide,.09),self.edge,4*self.edge)
        self.V=GatedBasis(TraceBasis(self.V,.09,True),self.edge,4*self.edge)
        self.Q=GatedBasis(TraceBasis(self.Q,.09,False),self.edge,4*self.edge)
        self.fixed_radius=FixedArc(g).r
        if frozen is not None:
            self.R,self.nr,self.area_integral,self.fixed_radius=frozen.R,frozen.nr,frozen.area_integral.copy(),frozen.fixed_radius
            self.n=self.nv+self.nq+2*self.nr

    def arc_data(self,g,q,jac):
        if not hasattr(g,'waist_arc'):g.waist_arc=FixedArc(g)
        return g.waist_arc.values(q,jac)

    def reference(self,v,rW,c,jac):
        R,Rv,A,Av,lift,sig,B=super().reference(v,self.fixed_radius,c,jac)
        w,d,_=fg.cut(v,self.hard,self.transition);r0=self.fixed_radius
        r=w*r0+(1-w)*R;rv=d*(r0-R)+(1-w)*Rv
        g=w*self.L+(1-w)*A;gv=(1-w)*Av+d*(self.L-A)
        hard=v<=self.hard
        r[hard]=r0;rv[hard]=0.;g[hard]=self.L;gv[hard]=0.
        if jac:B=fg.rowtimes(1-w,B);sig=fg.rowtimes(1-w,sig)
        return r,rv,g,gv,np.zeros_like(r),sig,B

    def length(self,c):
        # The flat reference shoulder gate changes actual meridian length.
        # Integrate A on each B-spline and gate piece; both are polynomials.
        t,w=np.polynomial.legendre.leggauss(5);ends=np.unique(np.r_[self.R.t,self.hard,self.transition])
        h=np.diff(ends)/2;v=(ends[:-1,None]+h[:,None]*(1+t)).ravel()
        shape=fg.meridian(self.R,v)@c[-self.nr:];blend=1-fg.cut(v,self.hard,self.transition)[0]
        return self.L+float(np.sum(h*((blend*shape).reshape(-1,5)@w)))
