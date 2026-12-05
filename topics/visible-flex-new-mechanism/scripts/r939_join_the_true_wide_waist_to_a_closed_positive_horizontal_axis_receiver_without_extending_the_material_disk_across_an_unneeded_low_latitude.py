"""Compose positive horizontal sections between the native waist and a new globally rounded spindle receiver."""
import numpy as np
import r939_rebuild_convex_physical_height_sections_from_positive_certified_fourier_curvature_controls_and_enforce_the_initial_ball_and_slab_by_two_polar_gauges as parent
from r939_close_the_true_polar_material_disk_just_beyond_its_registered_latitude_by_a_positive_meridian_radius_and_recover_the_complete_horizontal_sections import Receiver

J=parent.J

def stopped(x,width):
    s=x.a[0]/width
    v,d,k=parent.slope_gate(np.clip(s,0.,1.))
    t=np.clip(s,0.,1.)
    f=width*(t-t**4*(2.5+t*(-3+t)))
    return parent.physical.unary(x,f,1-v,-d/width)

def cutoff(x):
    f,d,k=parent.slope_gate(x.a[0]);return parent.physical.unary(x,f,d,k)

class Rounded(parent.Section):
    def __init__(self,body,options,t,parameters):
        self.body=body;self.o=options;self.time=t;self.params=parameters
        self.receiver=Receiver(body.S,body.h,body.H,body.q,b=parameters['rolling'])
        # Both joins complete before the true hard material circles; their original labels are kept.
        self.lo=.110;self.hi=body.H-body.S*body.h*(1-np.cos(body.q/body.h))-.032
        self.left_width=parameters['shoulder_depth']
        self.right_width=min(parameters['cap_depth'],.85*(self.hi-self.receiver.O))
        if self.hi-self.right_width*.5<=self.lo+self.left_width*.5:raise ValueError('Stopped physical heights overlap')
    def section(self,z,t):
        z,t=np.broadcast_arrays(z,t);z=z.ravel();t=t.ravel();A=np.empty((6,len(z)))
        left=z<=self.lo;right=z>=self.hi;middle=~(left|right)
        if left.any():A[:,left]=self.body.wide.section(z[left],t[left])
        if right.any():A[:,right]=self.receiver.section(z[right],t[right])
        if middle.any():
            Z=J(z[middle],1.,0.);T=J(t[middle],0.,1.)
            L=self.lo+stopped(Z-self.lo,self.left_width)
            R=self.hi-stopped(self.hi-Z,self.right_width)
            x=(Z-L)/(R-L)
            # Both affine height interpolation and its monotone quintic ease have the same two collars.
            w=x+(cutoff(x)-x)*self.params['ease']
            A0=parent.physical.support(self.body.wide.section,L,T)
            A1=parent.physical.support(self.receiver.section,R,T)
            H=(1-w)*A0+w*A1
            A[:,middle]=parent.physical.traces(H)
        return A
