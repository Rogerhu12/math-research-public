"""A free cut and a nearly constant true planar turning rate on the nonround outer annulus."""
import numpy as np
from r938_construct_a_round_southern_marking_cap_with_an_exact_nonrotational_developable_outer_rim import Receiver
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic

class ReleasedReceiver(Receiver):
    def __init__(self,cut,bend,pole,azimuth=0.,start=.20,edge=.075):
        super().__init__(cut,bend,pole,azimuth,start)
        self.inner=.30*start;self.flat=.90*start;self.edge=edge
        self.plate=self.pole+self.dome_height(np.array(self.flat))
    def amplitude(self,t):
        t=np.asarray(t);d=self.edge;a=np.minimum(t,1-t)
        q=np.clip(a/d,0,1)
        # Integral of the quintic step, then a constant turning rate, then its reflection.
        I=np.where(a<d,d*q**4*(2.5-3*q+q*q),a-d/2)/(1-d)
        val=np.where(t<=.5,I,1-I);der=quintic(q)[0]/(1-d)
        return val,der
    def rolled(self,x):
        ax=np.abs(x);l=self.cut-self.start;v=np.clip((ax-self.start)/l,0.,1.)
        S=np.zeros_like(v);C=np.zeros_like(v)
        for lo,hi in ((0.,self.edge),(self.edge,1-self.edge),(1-self.edge,1.)):
            h=np.clip(v-lo,0.,hi-lo);t=lo+h[...,None]*self.pts
            b=self.bend*self.amplitude(t)[0]
            S+=l*h*np.sum(self.ws*np.sin(b),axis=-1);C+=l*h*np.sum(self.ws*np.cos(b),axis=-1)
        more=np.maximum(ax-self.cut,0.);w,wp=self.amplitude(v)
        return np.sign(x)*(np.minimum(ax,self.start)+C+more*np.cos(self.bend)),S+more*np.sin(self.bend),np.sign(x)*self.bend*w,wp*self.bend/l
    def bounds(self,r):
        d=super().bounds(r);S=np.sqrt(4-self.flat**2)
        dome=4/S**3+1.875*self.flat/(S*(self.flat-self.inner))
        cyl=abs(self.bend)/((self.cut-self.start)*(1-self.edge))
        d['global_graph_hessian']=max(dome,cyl/np.cos(self.bend)**3)
        d['global_principal_curvature_bound']=max(dome,cyl)
        return d
