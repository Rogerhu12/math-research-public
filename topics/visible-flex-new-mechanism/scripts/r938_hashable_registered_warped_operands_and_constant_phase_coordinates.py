"""Cache the original warped field at numeric labels and observe its prescribed constant-amplitude extension."""
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r938_one_warped_projection_across_both_complete_physical_shoulders import (
    Candidate as Original,Registered,VERSION,key,evaluate,NCTRL,EXTENSION,RING_END,L1,L2)
from r938_common_descent_for_both_complete_registered_meshes import real_array as phys


class Candidate(Original):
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
                Y,J,_=evaluate(arm,ss,yy,self.polar[arm],old[:,ix,:,2],
                               None if dold is None else dold[:,ix,:,2],cone,jac)
                out[:,ix]=phys(Y,4,'warped Cartesian six')
                if der is not None:
                    if jac:der[:,ix,:,:,arm*NCTRL:(arm+1)*NCTRL]=phys(J,5,'warped shape columns')
                    else:der[:,ix]=phys(J,4,'warped original variation')
        return out,der

    def operands(self,t,p,a,values,jac):
        return self.frozen(key(t),key(p),float(a),key(values),key(self.c),str(self.port_id),key(self.polar),jac)

    def meridians(self,t,p,a,values,parameter=None,certification=None):
        if float(a)!=.08:raise ValueError('registered physical family has prescribed gamma=.08')
        nominal_amplitude=isinstance(parameter,str) and parameter=='amplitude'
        old=Registered.meridians(self,t,p,a,values,None if nominal_amplitude else parameter,certification)
        if parameter is None or nominal_amplitude:
            if certification is None:y,_=self.operands(t,p,a,values,False)
            else:y,_=self.compute(t,p,a,values,old['six'])
            # The observer requests a column for the two nominal endpoint-amplitude
            # coordinates. Both are held constant. This is the exact zero column
            # of the constant extension in those coordinates, not a variable-gamma derivative.
            return dict(old,six=y,column=np.zeros_like(y),nominal_endpoint_amplitude_held=nominal_amplitude)
        if 'column' not in old:raise ValueError('missing original marked parameter column')
        y,col=self.compute(t,p,a,values,old['six'],old['column'])
        return dict(old,six=y,column=col)

    def shape_jac(self,t,p,a,values):
        return self.operands(t,p,a,values,True)[1]
