"""Evaluate the full physical movie with cover-gated local fields and rigid upper-cap translations."""
import json
from pathlib import Path
import numpy as np
import r939_develop_the_three_new_local_curvature_and_stretch_repairs_on_the_shared_spindle_initial_surface_at_arbitrary_material_points_and_times as previous
import r939_move_true_spindle_sections_and_the_entire_upper_disk_with_spatial_fields_selected_from_the_unmarked_closed_spectral_loads as source


def move_normals(X,N,f,c):
    v,g,_=f.read(X,1)
    y=X+(c*v)[:,None]*f.e
    n=N-((c*(N@f.e))/(1+c*(g@f.e)))[:,None]*g
    return y,n/np.linalg.norm(n,axis=1)[:,None]


class Movie(previous.Movie):
    def __init__(self,cfg,folder):
        super().__init__(cfg,folder)
        self.closed_records=[]
        for name in cfg["closed_shape_definitions"]:
            with np.load(Path(folder)/name) as z:
                op=json.loads(str(z["op"].item()))
                fields=[source.Field(k,p,e,v,r,limits) for k,p,e,v,r,limits in
                        zip(z["kind"],z["center"],z["axis"],z["tangent"],z["radius"],z["interval"])]
                self.closed_records.append((float(z["left"]),float(z["anchor"]),float(z["right"]),z["coeff"].copy(),op,fields))
        self.cached_time=None

    def applied(self,t):
        if t==self.cached_time:return self.cached_layers,self.cached_hard
        hard=super().hard(t);layers=[]
        for left,center,right,coeff,op,fields in self.closed_records:
            scale=previous.activation(t,left,center,right)
            if scale==0:continue
            cap,cover=source.lower_cap_clearance(hard,op["S"],op["cut"],192,29)
            batch=[]
            for f,c in zip(fields,coeff):
                weight=source.upper_guard(f,cap,cover,op["pad"])
                w=scale*c*weight
                if w:
                    if f.monotonicity_cost(w)>=.94:
                        raise ArithmeticError("Open line-map speed guard failed")
                    batch.append((f,w))
            # Local windows are physically disjoint from the true polar disk and all shifts follow them in saved order.
            for f,c in batch:
                hard=move_normals(*hard,f,c)
            layers.extend(batch)
        self.cached_time=t;self.cached_layers=layers;self.cached_hard=hard
        return layers,hard

    def eval(self,t,x,u,second=True):
        F=super().eval(t,x,u,True)
        for f,c in self.applied(t)[0]:F=f.apply(F,c)
        if not second:F.pop("acc",None)
        return F

    def hard(self,t):
        return self.applied(t)[1]
