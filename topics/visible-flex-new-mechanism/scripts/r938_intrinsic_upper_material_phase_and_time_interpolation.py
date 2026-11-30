"""Intrinsic upper-disk phase, angularly localized Cartesian correction, and nodewise material continuation."""
import numpy as np
from scipy.interpolate import CubicSpline
from r938_material_connection_and_compact_spatial_patches_for_the_scale_four_return import ConnectionMesh
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import time_basis
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import layout,EXT,ORD,field

def instantaneous(parent,t,delta):
    # Use the parent's exact time field and a prescribed instantaneous spatial correction.
    if t==0.:
        if np.any(delta):raise ValueError('the initial complete metric must stay fixed')
        return parent
    q=parent.copy();q[0]+=delta/t
    return q

def time_interpolant(times,controls):
    a=np.asarray(times);x=np.asarray(controls)
    if a[0]!=0 or np.any(x[0]) or np.any(np.diff(a)<=0):raise ValueError('invalid material continuation nodes')
    return CubicSpline(a,x,axis=0,bc_type='natural')

def upper_isometry(s,p,delta):
    # The entire upper hard disk is re-registered by its intrinsic polar rotation,
    # and is given the counter-yaw in space. The open rigid-intrinsic Enneper collar
    # retains all three entries of its original fixed metric.
    c=np.cos(delta);a=np.sin(delta)
    R=np.array([[c,a,0.],[-a,c,0.],[0.,0.,1.]])
    z=field(s,p+delta,0.)@R.T-field(s,p,0.)
    k0=layout()[0];x=np.clip((s-EXT)/(k0-EXT),0.,1.)
    u=1-x**4*(35+x*(-84+x*(70-20*x)))
    up=-140*x**3*(1-x)**3/(k0-EXT);upp=-420*x*x*(1-x)**2*(1-2*x)/(k0-EXT)**2
    def w(v):return v[:,None,None]
    h,hx,hy,hxx,hxy,hyy=np.moveaxis(z,2,0)
    return np.stack([w(u)*h,w(up)*h+w(u)*hx,w(u)*hy,w(upp)*h+2*w(up)*hx+w(u)*hxx,
                     w(up)*hy+w(u)*hxy,w(u)*hyy],axis=2).reshape(-1,6,3)

class PhaseMesh(ConnectionMesh):
    def __init__(self,*args,**kw):
        super().__init__(*args,**kw);self.phase_cache={};self.phase_tokens={};self.phases={}
    def sample(self,q,t,tau=.28):
        delta=self.phases.get(t,0.)
        if t==0 and delta!=0:raise ValueError('initial upper material phase changed')
        tok=float(delta)
        if self.phase_tokens.get(t)!=tok:
            self.cached.pop(t,None);self.pose_signatures.pop(t,None);self.phase_tokens[t]=tok
        if not tok:return super().sample(q,t,tau)
        # The extra phase changes position only on the upper cap and top taper, where
        # the original lower bend is the identity for this scale-four reference.
        if tok not in self.phase_cache:self.phase_cache[tok]=upper_isometry(self.s,self.p,tok)
        base=self.reference(t);self.raw[t]=base+self.phase_cache[tok]
        try:return super().sample(q,t,tau)
        finally:self.raw[t]=base
