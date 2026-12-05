"""Evaluate all accepted physical layers in time order on the shared-jet spindle."""
import json
from pathlib import Path
import numpy as np
import r939_reseal_the_actual_initial_spindle_supports_and_native_shoulder_in_the_same_object_used_by_every_movie_time as shared
from r939_move_true_intermediate_spindle_frames_with_cap_fixed_tangential_stretch_fields_and_focal_corrections_that_vanish_at_both_endpoint_times import Strain,bend


def activation(t,left,center,right):
    if not left < center <= right:
        raise ValueError("The time support does not contain its physical anchor")
    if t == center:
        return 1.0
    if t <= left or t >= right:
        return 0.0
    u=(t-left)/(center-left) if t<center else (right-t)/(right-center)
    return u*u*u*(10+u*(-15+6*u))


def actions(records,t,cap):
    result=[]
    for z in records:
        w=activation(t,float(z["left"]),float(z["anchor"]),float(z["right"]))
        if not w:
            continue
        op=json.loads(str(z["op_json"].item()))
        bending=[bend.Local(c,n,v,r,cap,op) for c,n,v,r in zip(z["centers"],z["normals"],z["tangents"],z["radii"])]
        stretches=[Strain(c,e,r,cap,op) for c,e,r in zip(z["strain_center"],z["strain_axis"],z["strain_radius"])]
        for field,steps in zip(stretches,z["strain_steps"]):
            field.steps=int(steps)
        fields=bending+stretches
        if len(fields)!=len(z["coeff"]):
            raise ValueError("The physical coefficients do not match their saved directions")
        result.extend((f,np.array([amplitude*w])) for f,amplitude in zip(fields,z["coeff"]))
    return result


class Movie(shared.Movie):
    def __init__(self,cfg,folder):
        super().__init__(cfg,folder)
        self.records=[]
        for name in cfg["joined_shape_definitions"]:
            with np.load(Path(folder)/name) as f:
                self.records.append({k:f[k] for k in f.files})

    def physical_layers(self,t):
        return actions(self.records,t,self.cap(t))

    def eval(self,t,x,u,second=True):
        original=super().eval(t,x,u,True)
        layers=self.physical_layers(t)
        if layers:
            F=shared.physical.base.compose(original,layers)
            F.update(frame=F["T"],I=F["G"],q=original["q"],angle=original["angle"],J=original["J"])
        else:
            F=original
        if not second:
            F.pop("acc",None)
        return F

    def hard(self,t):
        X,N=super().hard(t)
        layers=self.physical_layers(t)
        if not layers:
            return X,N
        F=shared.physical.base.compose(shared.physical.base.prev.base.hard_frame(X,N),layers)
        return F["X"],F["N"]
