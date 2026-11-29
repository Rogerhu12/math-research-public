#!/usr/bin/env python3
"""Entire closed R822 middle, its genuine six-dimensional end error and physical terminal sewing."""
import numpy as np
from r742_tilted_disk_two_jets import J
from r808_balanced_two_caps_and_whole_graph import material
from r810_preloaded_central_and_full_sewing import initial_jets,guide_at
from r815_full_phase_finite_axis_and_density_center import clock,A
from r815_whole_width_rectifying_middle import Middle as Original
from r815_separate_two_boundary_stress_spaces import Boundary as Collar
from r822_bounded_multiaxis_frame_and_waist import Half

class ZeroView:
    def __init__(self,g):self.g=g;self.phase=1.
    def __getattr__(self,name):return getattr(self.g,name)

class Raw(Original):
    def __init__(self,g,grid,word,force=False):
        self.g=ZeroView(g) if force else g;self.o=g.order;self.pre=grid.pre;self.half=Half(g,grid,word)
    def corrected(self,s,y):
        f=super().field(s,y);H=self.half;P=4*H.Q;s=np.asarray(s,float);sv=np.mod(s,P)
        up=np.where(sv<=2*H.Q,sv,P-sv);right=up>=H.Q;side=np.where(sv<=2*H.Q,1.,-1.)
        dist=abs(up-H.Q);end=H.sb-H.Q;guard=.075*end
        v,d,dd=clock((dist-end+guard)/guard);sel=(dist<=end+3.e-13)&(v>0)
        # Inside the angular guard correct only the measured terminal rigid error.
        # A genuine zero endpoint defect leaves the entire free field unaltered.
        for left in (False,True):
            for lower in (False,True):
                ix=np.flatnonzero(sel&(right==(not left))&((side<0)==lower))
                if not len(ix):continue
                O=H.plane if left else np.eye(3);shift=H.d if left else np.zeros(3)
                if lower:O=np.diag([1.,1.,-1.])@O;shift=shift*np.array([1.,1.,-1.])
                R=O@H.corr@O.T;b=shift+O@H.trans-R@shift;dif=f[ix]@(R-np.eye(3)).T;dif[:,0]+=b
                dv=d[ix]*np.where(right[ix],1.,-1.)*side[ix]/guard;ddv=dd[ix]/guard**2
                add=dif*v[ix,None,None];add[:,1]+=dv[:,None]*dif[:,0]
                add[:,3]+=2*dv[:,None]*dif[:,1]+ddv[:,None]*dif[:,0];add[:,4]+=dv[:,None]*dif[:,2];f[ix]+=add
        return f

class Middle:
    def __init__(self,g,grid,word):
        self.g=g;self.o=g.order;self.pre=grid.pre;self.free=Raw(g,grid,word);self.half=self.free.half
        if not hasattr(grid,'zero_raw'):
            grid.zero_raw=Raw(guide_at(0.,self.o,grid.pre),grid,np.zeros_like(word),True);grid.zero_cache={}
        self.grid=grid
    def field(self,s,y):
        s,y=np.broadcast_arrays(np.asarray(s,float),np.asarray(y,float));shape=s.shape;s=s.ravel();y=y.ravel()
        if not self.g.phase:return initial_jets('center',s,y,self.o,self.pre).reshape(shape+(6,3))
        key=(s.tobytes(),y.tobytes());base=self.grid.zero_cache.get(key)
        if base is None:
            base=self.grid.zero_raw.corrected(s,y)-initial_jets('center',s,y,self.o,self.pre)
            if len(s)<=8000:
                if len(self.grid.zero_cache)>=16:self.grid.zero_cache.pop(next(iter(self.grid.zero_cache)))
                self.grid.zero_cache[key]=base
        return (self.free.corrected(s,y)-base).reshape(shape+(6,3))

class Boundary(Collar):
    def __init__(self,g,grid,word):
        self.g=g;self.o=g.order;self.pre=grid.pre;self.mid=Middle(g,grid,word)
