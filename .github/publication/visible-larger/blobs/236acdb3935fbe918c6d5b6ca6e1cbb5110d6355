"""R971. The R950 four-moment fibre with separate real-domain and analytic-column checks."""
import numpy as np

from continuous_dwell_cartesian_position import norm,vec
from continuous_dwell_material_jets import add,scale,sqrt,tanh
from continuous_dwell_positive_fibre import ANCHORS,four
from symmetric_tail_dwell_position import Model as OriginalModel,extra as original_extra


def extra(sp):
    return original_extra(sp)+2


class Model(OriginalModel):
    def __init__(self,w,side,collar,q,raw,phase,*,column_base=None):
        super().__init__(w,side,collar,q,raw[:-2],phase)
        old=list(self.dwell)
        unit=1+0*self.theta
        self.anchor_columns=[four(self.theta,[unit,*self.V[j]]) for j in (1,4)]
        raw_length=[w.central*np.sin(.5*np.pi*phase)**2*tanh(z)**2 for z in raw[-2:]]
        fraction=w.sp["dwell_anchor_spend_fraction"]
        epsilon=w.sp["dwell_direction_smoothing"]
        price=[sum(sqrt(epsilon**2+a**2)/(fraction*old[i])
                   for i,a in zip(ANCHORS,column)) for column in self.anchor_columns]
        self.null_scale=1/(1+sum(c*x for c,x in zip(price,raw_length)))
        self.null_added=[self.null_scale*x for x in raw_length]
        for j,e in zip((1,4),self.null_added):
            self.dwell[j]=old[j]+e
        for k,i in enumerate(ANCHORS):
            self.dwell[i]=old[i]-sum(column[k]*e for column,e in zip(self.anchor_columns,self.null_added))
        self.anchor_ratios=[self.dwell[i]/old[i] for i in ANCHORS]
        for v in self.anchor_ratios+self.null_added:
            if not all(np.all(np.isfinite(component)) for component in (v.v,v.d,v.dd)):
                raise ArithmeticError("nonfinite optional interval or anchor value or angular jet")
        if column_base is None:
            if any(np.iscomplexobj(v.v) for v in raw):
                raise ValueError("a complex word column requires its evaluated physical base")
            if any(np.any(v.v<=0) for v in self.anchor_ratios):
                raise ArithmeticError("nonpositive actual compensated anchor dwell")
            if any(np.any(v.v<0) for v in self.null_added):
                raise ArithmeticError("negative actual optional straight interval")
            self.real_lengths_verified=True
        elif not getattr(column_base,"real_lengths_verified",False):
            raise ValueError("missing real-domain check at the original physical field")
        else:
            self.real_lengths_verified=False
        self.end_ratios=[self.end_ratios[0]*self.anchor_ratios[0],
                         self.end_ratios[1]*self.anchor_ratios[1]]
        self.old_optional=[old[j] for j in (1,4)]
        self.old_anchor=tuple(old[i] for i in ANCHORS)
        zero=0*self.theta
        start=zero
        position=[zero]*3
        self.segments=[]
        for i,(length,direction) in enumerate(zip(self.dwell,self.V)):
            self.segments.append((start,position,length,None,direction))
            start=start+length
            position=add(position,scale(length,direction))
            if i<len(self.arcs):
                arc=self.arcs[i]
                length,displacement=arc.full(self.sc)
                self.segments.append((start,position,length,arc,None))
                start=start+length
                position=add(position,displacement)
        self.end_length=start
        self.end_position=position
        self.closure=np.maximum(abs(start.v.real-w.central),norm(vec(position)-vec(self.goal)))
        self._statistics={}

    def stats(self,count):
        result=super().stats(count)
        result.update(minimum_R950_same_angle_anchor_ratio=float(min(np.min(x.v.real) for x in self.anchor_ratios)),
                      minimum_R950_same_angle_normalization=float(np.min(self.null_scale.v.real)),
                      maximum_R950_optional_one_added=float(np.max(self.null_added[0].v.real)),
                      maximum_R950_optional_four_added=float(np.max(self.null_added[1].v.real)),
                      maximum_R950_optional_one_angular_derivative=float(np.max(abs(self.null_added[0].d.real))),
                      maximum_R950_optional_four_angular_derivative=float(np.max(abs(self.null_added[1].d.real))),
                      maximum_R950_a04_at_actual_longitudes=float(np.max(self.anchor_columns[1][0].v.real)))
        return result

    def fibre_at(self,index):
        def item(z):
            return dict(length=float(z.v[index].real),angular_first=float(z.d[index].real),
                        angular_second=float(z.dd[index].real))
        return dict(optional_before=[item(z) for z in self.old_optional],
                    optional_additions=[item(z) for z in self.null_added],
                    anchors_before=[item(z) for z in self.old_anchor],
                    anchors_after=[item(self.dwell[i]) for i in ANCHORS],
                    anchor_indices=list(ANCHORS),
                    compensation_columns=[[item(a) for a in col] for col in self.anchor_columns],
                    scale=float(self.null_scale.v[index].real))

    def arclength_site_response(self,index,local):
        site=np.array([index])
        jet=self.read(np.array([local]),site).real[0]
        tangent=jet[1]
        angular=jet[2]
        segment=next((k for k,(s,_,m,_,_) in enumerate(self.segments)
                      if local<float((s.v+m.v)[index].real)),10)
        count=(segment+1)//2
        axes=np.array([[x.v[index].real for x in axis] for axis in self.axes])
        result=[]
        for optional,column in zip((1,4),self.anchor_columns):
            rate={i:-a.v[index].real for i,a in zip(ANCHORS,column)}
            rate[optional]=1.
            response=np.zeros(3)
            for i in range(count):
                direction=np.array([z.v[index].real for z in self.V[i]])@axes
                response+=rate.get(i,0.)*(direction-tangent)
            result.append(dict(optional_waypoint=optional,world_position_per_independent_length=response.tolist(),
                               mixed_per_independent_angular_slope=float(tangent@response),
                               angular_per_independent_angular_slope=float(2*angular@response)))
        return dict(segment=segment,completed_straight_intervals=count,physical_slope_response=result)
