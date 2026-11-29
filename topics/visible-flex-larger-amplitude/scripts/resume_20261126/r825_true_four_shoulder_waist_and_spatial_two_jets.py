#!/usr/bin/env python3
"""R825 physical closed waist section, original metric, finite smooth curvature clock and all spatial Cauchy two-jets."""
from functools import lru_cache
import numpy as np
from r742_tilted_disk_two_jets import J
from r808_balanced_two_caps_and_whole_graph import material
import r813_signed_band_metric_and_material_frames as geo

L=np.pi/2
def norm(x):return np.linalg.norm(x,axis=-1)

class Orbit:
    def __init__(self,g,pre):
        self.g=g;self.o=g.order;self.pre=pre;self.u=np.array([np.cos(g.phi),-np.sin(g.phi),0.])
        self.n=np.array([np.sin(g.phi),np.cos(g.phi),0.]);s=np.zeros(1)
        p=g.field('cap-+',s,s)[0,0];m=g.field('cap--',s,s)[0,0];self.mean=(p+m)/2
        Y,self.dt=material.end(self.o);self.d=(p-m)@self.n/2-material.B;d0=Y-material.B
        self.reverse=self.d>d0
        self.nodes,self.wt=material.rule(max(48,self.o))
        C,S=self.moments(np.array([L]))[0];self.a=(self.d-d0)/C if g.phase else 0.
        self.V=self.dt+self.a*S;self.zc=.70+self.a*S
    def W(self,x):
        t=x/L
        return 33*(1-t if self.reverse else t)**32-1
    def intW(self,x):
        t=x/L
        return (L*(1-(1-t)**33) if self.reverse else L*t**33)-x
    def moments(self,x):
        q=x[:,None]*(1+self.nodes)/2;scale=x[:,None]*self.wt[None,:]*self.W(q)/2
        return np.column_stack((np.sum(scale*np.cos(q),axis=1),np.sum(scale*np.sin(q),axis=1)))
    def turn(self,u):
        uu=np.asarray(u);target=np.clip(uu,0.,material.L0);lo=np.zeros_like(uu);hi=lo+material.L0
        for _ in range(55):
            v=(lo+hi)/2;A=material.alpha(v)[0];smaller=(v+self.a*self.intW(A))<target
            lo=np.where(smaller,v,lo);hi=np.where(smaller,hi,v)
        v=(lo+hi)/2;v=np.where(target==0,0.,np.where(target==material.L0,material.L0,v))
        A,k0,_=material.alpha(v);kap=k0/(1+self.a*self.W(A)*k0)
        p,d=material.mer(J(v),self.o);val=np.stack((p.v,d.v),axis=-1)+self.a*self.moments(A)
        val[:,1]+=np.maximum(0,uu-material.L0)
        return val,A,kap
    def jets(self,h,sg,u):
        u=np.asarray(u,float);Q=material.quarter(self.o);s=np.full_like(u,Q if h>0 else 3*Q)
        w=sg*(material.B+u);R=geo.full_jets(s,w,self.o,self.pre);ab,bb,cc,U=geo.frame(R)
        first=R[:,1:3];I=geo.second(R);K=I[:,0]*I[:,2]-I[:,1]**2
        C=(R[:,3:]@first.swapaxes(-1,-2))@np.linalg.inv(first@first.swapaxes(-1,-2))
        v,A,k=self.turn(u);P=self.mean+sg*(material.B+v[:,0,None])*self.n;P[:,2]=h*(self.zc-v[:,1])
        N=sg*np.sin(A)[:,None]*self.n;N[:,2]=h*np.cos(A)
        fs=h*ab[:,None]*self.u;fw=np.cos(A)[:,None]*self.n;fw[:,2]=-sg*h*np.sin(A)
        Ls=I[:,0].copy();np.divide(-K,k,out=Ls,where=k>1e-18);Ls[u>=material.L0]=0.
        coord=geo.coordinate(np.stack((Ls,0*Ls,-k),axis=-1),ab,bb,cc)
        F=np.stack((fs,fw),axis=1);sec=C@F+coord[:,:,None]*N[:,None,:]
        return np.concatenate((P[:,None,:],F,sec),axis=1)

@lru_cache(maxsize=192)
def orbit(g,pre):return Orbit(g,pre)

class Trace:
    def __init__(self,g,pre,ts):
        self.orbit=orbit(g,pre);self.rows=[];self.o=g.order
        Q=material.quarter(self.o)
        for j,(sg,t) in enumerate(zip((-1,1),ts)):
            u=np.unique(np.r_[sg*t.w-material.B,np.asarray(material.MC),material.L0+.003])
            for h in (1,-1):
                s=np.full_like(u,Q if h>0 else 3*Q);w=sg*(material.B+u)
                self.rows.append((j,sg,h,s,w,self.orbit.jets(h,sg,u)))
    def measures(self,ob,obs,detail=False):
        out=[];reports={}
        for j,sg,h,s,w,goal in self.rows:
            sf=obs[1][j];F=ob.signed(s,w);ii=np.flatnonzero((abs(w)>material.B)&(abs(w)<geo.R))
            if len(ii):F[ii]+=sf.delta(s[ii],w[ii])
            diff=F-goal;scales=np.array([6.,2.,2.,.35,.4,.6])
            out.append((np.arcsinh(diff)*scales[None,:,None]).ravel()/np.sqrt(len(s)))
            if detail:
                n=np.cross(F[:,1],F[:,2]);n/=np.maximum(norm(n),1e-25)[:,None]
                v=np.cross(goal[:,1],goal[:,2]);v/=np.maximum(norm(v),1e-25)[:,None]
                reports[('upper' if h>0 else 'lower')+('_plus' if sg>0 else '_minus')]={
                    'max_pos':float(np.max(norm(diff[:,0]))),'max_tangent':float(np.max(norm(diff[:,1:3]))),
                    'max_second':float(np.max(norm(diff[:,3:]))),'max_normal':float(np.max(norm(n-v))),
                    'max_ww':float(np.max(norm(diff[:,5]))),'point_count':len(s)}
        if detail:
            g=self.orbit
            return {'height':g.zc,'horizontal_displacement':g.d,'vertical_drop':g.V,'clock_amplitude':g.a,
                'clock_increases_horizontal':bool(g.reverse),'rows':reports}
        return np.concatenate(out)
