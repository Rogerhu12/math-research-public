"""Cache the original warped field at numeric labels and observe its prescribed constant-amplitude extension."""
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r938_one_warped_projection_across_both_complete_physical_shoulders import (
    Candidate as Original,Registered,VERSION,key,evaluate,NCTRL,EXTENSION,RING_END,L1,L2)
from r938_common_descent_for_both_complete_registered_meshes import real_array as phys
from r938_hashable_registered_warped_operands_and_constant_phase_coordinates import Candidate as Typed


class Candidate(Typed):
    def compute(self,t,p,a,values,old,dold=None,jac=False):
        t=phys(np.asarray(t),1,'warped radial axis');p=phys(np.asarray(p),1,'warped azimuth axis')
        raw=self.clock.at(variable(t[:,None],(1,0,0)))
        # Convert only the coefficients actually supplied by the positive material
        # clock into the registered binary Cartesian world.
        shape=(len(t),1)
        clock={k:phys(np.broadcast_to(v,shape),2,'physical clock coefficient '+str(k)) for k,v in raw.c.items()}
        z=clock[(0,0,0)][:,0];out=phys(old,4,'parent physical six').copy()
        der=np.zeros((*out.shape,2*NCTRL)) if jac else (None if dold is None else phys(dold,4,'parent variation').copy())
        cone=self.conic(float(a))
        for arm,origin,L in ((0,float(EXTENSION),float(L1)),(1,float(RING_END),float(L2))):
            active=np.flatnonzero((z>=origin)&(z<=origin+L))
            for start in range(0,len(active),4):
                ix=active[start:start+4]
                ss=Jet(coefficients={k:v[ix,:,None] for k,v in clock.items()})
                yy=variable(p[None,:,None],(0,1,0))
                base=np.take(old[...,2],ix,axis=1)
                dc=None if dold is None else np.take(dold[...,2],ix,axis=1)
                expected=(6,len(ix),len(p))
                if base.shape!=expected or (dc is not None and dc.shape!=expected):
                    raise ValueError('wrong material six/radial/azimuth axes '+str((base.shape,expected)))
                Y,J,_=evaluate(arm,ss,yy,self.polar[arm],base,dc,cone,jac)
                out[:,ix]=phys(Y,4,'warped Cartesian six')
                if der is not None:
                    if jac:der[:,ix,:,:,arm*NCTRL:(arm+1)*NCTRL]=phys(J,5,'warped shape columns')
                    else:der[:,ix]=phys(J,4,'warped original variation')
        return out,der

