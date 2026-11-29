"""R971. Rotate the whole physical path in its endpoint frame and pay the four anchor moments."""
import numpy as np

from continuous_dwell_cartesian_position import vec,norm
from continuous_dwell_material_jets import add,scale,sin,cos,sqrt,tanh
from continuous_dwell_positive_fibre import ANCHORS,four
from physical_domain_four_moment_fibre import Model as Fibre,extra as fibre_extra


def extra(sp):
    return fibre_extra(sp)+1


class Model(Fibre):
    def __init__(self,w,side,collar,q,raw,phase,*,column_base=None):
        super().__init__(w,side,collar,q,raw[:-1],phase,column_base=column_base)
        zero=0*self.theta
        old=[self.dwell[i] for i in ANCHORS]
        self.pre_roll_anchor=old
        # Four physical anchor counts are fixed at every representation level.
        dstar=sum(d**(-4) for d in old)**(-.25)
        self.original_goal=list(self.goal)
        gx,gy,gz=self.original_goal
        radius=sqrt(gy**2+gz**2+w.sp["roll_goal_norm_regularizer"]**2)
        fraction=w.sp["roll_anchor_spend_fraction"]
        envelope=2*fraction*sin(self.theta)*cos(self.theta)*dstar/radius
        self.roll=envelope*np.sin(.5*np.pi*phase)**2*tanh(raw[-1])
        c=cos(self.roll)
        s=sin(self.roll)
        dc=-2*sin(.5*self.roll)**2
        dy=dc*gy+s*gz
        dz=-s*gy+dc*gz
        self.roll_payments=four(self.theta,[zero,zero,dy,dz])
        self.roll_ratios=[]
        for i,d,change in zip(ANCHORS,old,self.roll_payments):
            self.dwell[i]=d+change
            self.roll_ratios.append(self.dwell[i]/d)
        for value in self.roll_ratios:
            if not all(np.all(np.isfinite(x)) for x in (value.v,value.d,value.dd)):
                raise ArithmeticError("nonfinite roll-compensated anchor or angular derivative")
            if column_base is None and np.any(value.v<=0):
                raise ArithmeticError("nonpositive real roll-compensated anchor")
        self.end_ratios=[self.end_ratios[j]*self.roll_ratios[j] for j in (0,1)]
        self.roll_envelope=envelope
        self.goal=[gx,gy+dy,gz+dz]
        self.original_axes=self.axes
        A,B,C=self.original_axes
        # The axes used by the inherited six-jet reader rotate positions, both
        # angular derivatives and accelerations, on every arc and straight piece.
        self.axes=[A,add(scale(c,B),scale(s,C)),add(scale(-s,B),scale(c,C))]
        start=zero
        x=[zero]*3
        self.segments=[]
        for i,(mass,v) in enumerate(zip(self.dwell,self.V)):
            self.segments.append((start,x,mass,None,v))
            start=start+mass
            x=add(x,scale(mass,v))
            if i<len(self.arcs):
                arc=self.arcs[i]
                length,displacement=arc.full(self.sc)
                self.segments.append((start,x,length,arc,None))
                start=start+length
                x=add(x,displacement)
        self.end_length=start
        self.end_position=x
        self.closure=np.maximum(abs(start.v.real-w.central),norm(vec(x)-vec(self.goal)))
        # Signed local errors in the fixed incoming frame include the actual roll.
        self.physical_position_error=[x[0]-gx,c*x[1]-s*x[2]-gy,s*x[1]+c*x[2]-gz]
        self._statistics={}

    def stats(self,count):
        result=super().stats(count)
        result.update(maximum_actual_absolute_common_roll=float(np.max(abs(self.roll.v))),
            maximum_actual_absolute_common_roll_angular_derivative=float(np.max(abs(self.roll.d))),
            maximum_actual_absolute_common_roll_second_derivative=float(np.max(abs(self.roll.dd))),
            maximum_roll_envelope=float(np.max(self.roll_envelope.v.real)),
            minimum_roll_anchor_retained_fraction=float(min(np.min(d.v.real) for d in self.roll_ratios)),
            maximum_roll_length_payment=float(max(np.max(abs(d.v)) for d in self.roll_payments)),
            maximum_actual_common_frame_endpoint_position_residual=float(np.max(norm(vec(self.physical_position_error)))),
            maximum_actual_common_frame_endpoint_angular_residual=float(np.max(norm(np.stack([d.d.real for d in self.physical_position_error],axis=-1)))),
            maximum_actual_common_frame_endpoint_second_residual=float(np.max(norm(np.stack([d.dd.real for d in self.physical_position_error],axis=-1)))))
        return result

    def fibre_at(self,index):
        out=super().fibre_at(index)
        def item(v):
            return [float(a[index].real) for a in (v.v,v.d,v.dd)]
        out["anchors_after_R950_before_roll"]=[item(d) for d in self.pre_roll_anchor]
        out["physical_roll_and_two_angular_derivatives"]=item(self.roll)
        out["R971_anchor_payments_with_two_angular_derivatives"]=[item(d) for d in self.roll_payments]
        out["actual_roll_retained_ratios"]=[item(d) for d in self.roll_ratios]
        return out

    def arclength_site_response(self,index,local):
        # These are free PHYSICAL optional lengths and the physical roll angle.
        # The coefficient-level map and its transpose are independently differentiated by Tile.
        out=super().arclength_site_response(index,local)
        j=self.read(np.array([local]),np.array([index])).real[0]
        axes=np.array([[d.v[index].real for d in a] for a in self.axes])
        point=j[0]-np.array([d.v[index].real for d in self.C])
        gy,gz=self.goal[1:]
        zero=0*self.theta
        rates=four(self.theta,[zero,zero,gz,-gy])
        b=(point@axes[1])*axes[2]-(point@axes[2])*axes[1]
        for i,slope in zip(ANCHORS,rates):
            if i<out["completed_straight_intervals"]:
                v=np.array([a.v[index].real for a in self.V[i]])@axes
                b+=slope.v[index].real*(v-j[1])
        old=out["physical_slope_response"]
        B=np.column_stack((old[0]["world_position_per_independent_length"],
                           old[1]["world_position_per_independent_length"],b))
        data=dict(physical_roll=float(self.roll.v[index].real),
                  roll_angular_first=float(self.roll.d[index].real),
                  roll_angular_second=float(self.roll.dd[index].real),
                  actual_physical_response_columns=B.T.tolist(),
                  actual_absolute_physical_three_column_determinant=float(abs(np.linalg.det(B))),
                  actual_physical_three_column_singular_values=np.linalg.svd(B,compute_uv=False).tolist(),
                  mixed_angular_gram_by_three_independent_physical_slopes=(np.stack((j[1],2*j[2]))@B).tolist())
        # Given two slopes, impose the initial mixed metric and evaluate the
        # least attainable squared angular norm separately in the metric reader.
        out["R971_common_rotation_and_two_physical_lengths"]=data
        return out
