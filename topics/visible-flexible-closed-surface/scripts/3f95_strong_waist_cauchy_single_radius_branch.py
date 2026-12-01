"""Keep the seam-side component of the physical radial correction.

The real R395 meridian radius turns before the equator. The native cutoff
at v=3/5 lies in an open interval where the radial spline is identically zero.
"""
from importlib import import_module
import numpy as np
B=import_module('3f95_strong_waist_cauchy_across_flat_seams')
S=B.S


class Family(B.Family):
    def __init__(self,parent,archive):
        super().__init__(parent,archive)
        if not self.design.lo>1.013 or not self.design.hi<=1.60:raise ValueError('supports outside proved cutoff interval')
        # r(3/5)=28/25 + 3y/4 + beta*y^6 with y=3sqrt(41)/25.
        # The registered shooting root is bigger than -.39; y is in (.768,.769).
        # These rational bounds give r(3/5)>1.61.
        self.identity=dict(raw_controls=self.identity,branch='outer charts v<3/5, planar charts all',
                           source=S.P.C.D.C.sha(__file__))
        self.physical=S.P.C.D.S.identity(self.identity)

    def matrices(self,j,x,u):
        ops=self.design.matrices(j,x,u)
        if j in (0,5):
            mask=np.repeat((1-np.asarray(x) if j==0 else np.asarray(x))<3/5,len(u))[:,None]
            return [a.multiply(mask).tocsr() for a in ops]
        return ops

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        z=self.parent.six(j,x,u,h)
        if j not in (0,1,4,5):return z
        cs=S.Family.phase_c(self,self.cs[int(j>=4)](h),-h)
        z+=np.stack([(a@cs).reshape(len(x),len(u),3) for a in self.matrices(j,x,u)])
        return z


def load_family(field,exterior,tensor,refined,front,baseline,raw_controls):
    return Family(S.Family(B.R.build('reaction',[field,exterior,tensor,refined,front]),baseline),raw_controls)
