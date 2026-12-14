"""R971. The R950 four-moment fibre with separate real-domain and analytic-column checks."""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_resume_20261129_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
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
        return _material_formulas_v2.fibre_at(ANCHORS, self, index)

    def arclength_site_response(self,index,local):
        return _material_formulas_v2.physical_domain_four_moment_fibre_arclength_site_response(ANCHORS, np, self, index, local)
