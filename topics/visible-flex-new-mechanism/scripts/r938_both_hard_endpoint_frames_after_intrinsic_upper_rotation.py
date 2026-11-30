"""Compare the same material upper point after its intrinsic rotation, in true upper and lower endpoint frames."""
import numpy as np
from r938_registered_short_paths_between_both_physical_hard_caps import Paths
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import field,EXT
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import norm

class PhasePaths(Paths):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw);self.phases={};self.frames={}
    def read(self,t,q,tau):
        delta=float(self.phases.get(t,0.))
        if delta==0:return super().read(t,q,tau)
        key=(t,delta)
        if key not in self.frames:
            c=np.cos(delta);d=np.sin(delta);rot=np.array([[c,d,0],[-d,c,0],[0,0,1.]])
            Y=field(np.array([EXT]),self.p+delta,t)[0]@rot.T
            B=field(np.array([self.s[-1]]),self.p,t)[0]
            x=np.stack((Y,B));v=np.cross(x[:,:,1],x[:,:,2])
            if len(self.frames)>=14:self.frames.pop(next(iter(self.frames)))
            self.frames[key]=(x[:,:,0],v/norm(v)[:,:,None])
        orig=self.hard.get(t)
        self.hard[t]=self.frames[key]
        try:return super().read(t,q,tau)
        finally:
            if orig is None:self.hard.pop(t,None)
            else:self.hard[t]=orig
