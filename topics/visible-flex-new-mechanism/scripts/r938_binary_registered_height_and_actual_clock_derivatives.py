"""Retain the original vertical world and convert its material clock to its physical binary field."""
from fractions import Fraction
from numbers import Real
import numpy as np
from r859_material_two_jets_with_variations import variable
from r938_invertible_polar_first_bridge_on_both_open_Enneper_collars import Candidate as Polar
from r938_finite_vertical_height_steps_for_all_section_curvatures_and_ordered_balls import Candidate as Vertical
from r938_postregistered_cartesian_fields_on_both_complete_bridges import basis,limits,SIX
from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END


def physical_values(values,label):
    a=np.asarray(values)
    if a.dtype.kind=='O' and any(isinstance(v,(bool,np.bool_)) or not isinstance(v,(Real,Fraction)) for v in a.flat):
        raise TypeError('nonnumeric material '+label)
    if a.dtype.kind not in 'fiuO':raise TypeError('nonreal material '+label)
    x=np.asarray(a,dtype=np.float64)
    if not np.isfinite(x).all():raise ArithmeticError('nonfinite material '+label)
    return x


class Candidate(Vertical):
    def meridians(self,t,p,a,values,parameter=None,certification=None):
        old=Polar.meridians(self,t,p,a,values,parameter,certification)
        if not self.height.any():return old
        t=physical_values(t,'registered radial labels');p=physical_values(p,'registered angular labels')
        if t.ndim!=1 or p.ndim!=1:raise ValueError('material axes must be one dimensional')
        clock=self.clock.at(variable(t[:,None],(1,0,0)))
        s=physical_values(clock.value,'arclength')[:,0]
        speed=np.broadcast_to(physical_values(clock.at(1,0),'radial speed'),(len(t),1))[:,0]
        accel=np.broadcast_to(physical_values(clock.at(2,0),'radial acceleration'),(len(t),1))[:,0]
        if np.any(speed<=0.):raise ValueError('nonpositive actual radial clock')
        Y=old['six'].copy()
        if Y.shape!=(6,len(t),len(p),3) or Y.dtype.kind!='f':
            raise ValueError('unexpected shape or representation of the original Cartesian six jets')
        for arm,origin in enumerate((EXTENSION,RING_END)):
            x=s-float(origin);lo,hi=limits(arm);i=np.flatnonzero((x>lo)&(x<hi))
            if not i.size:continue
            m=speed[i,None];mt=accel[i,None]
            h=[basis(x[i],p,arm,*power)@self.height[arm] for power in SIX]
            for k,term in enumerate((h[0],m*h[1],h[2],m*m*h[3]+mt*h[1],m*h[4],h[5])):
                if term.dtype!=np.float64 or term.shape!=(len(i),len(p)) or not np.isfinite(term).all():
                    raise ArithmeticError('invalid binary height derivative '+str((arm,k)))
                Y[k,i,:,2]+=term
        if not np.isfinite(Y).all():raise ArithmeticError('nonfinite retained spatial field')
        return dict(old,six=Y,registered_vertical_coefficients=self.port_id[-1])
