"""Ordered cap protection for the full retained spindle movie and its two material derivatives."""
import json
import sys
import time
from pathlib import Path
from types import MethodType
from fractions import Fraction as Q
from itertools import product
import numpy as np
import r939_repair_the_new_true_early_curvature_peak_in_the_entire_spindle_motion_using_time_local_spatial_bends_on_three_unmoved_material_layouts as early
from r939_evaluate_the_closed_spectral_spindle_shape_layers_at_any_time_using_true_polar_clearances_and_both_material_derivatives import previous,source


def guarded(self,t):
    if self.cached_time==t:return self.cached_layers,self.cached_hard
    hard=previous.Movie.hard(self,t)
    X,N=hard
    first=192*29
    X=X.copy()
    initial_cap=X[first:].copy()
    delta=np.zeros(3)
    layers=[];comparisons=[]
    minimum_clearance=np.inf
    for number,(l,c,r,co,op,fields) in enumerate(self.closed_records):
        amp=previous.activation(t,l,c,r)
        if not amp:continue
        cap=initial_cap+delta
        cover=op['S']*op['cut']/(2*29)+op['S']*abs(np.sin(op['cut']))*np.pi/192
        for idx,(f,a) in enumerate(zip(fields,co)):
            if not a:continue
            base=source.upper_guard(f,cap,cover,op['pad'])
            if base==0:continue
            now=initial_cap+delta
            extra=source.upper_guard(f,now,cover,op['pad']/4)
            w=float(a)*amp*base*extra
            if extra<1:
                comparisons.append((number,idx,int(f.mode),float(base),float(extra),float(w)))
            if not w:continue
            if f.monotonicity_cost(w)>=.94:raise ArithmeticError('Directional scalar speed bound')
            if f.mode<=2:
                if f.C[2]-f.r<=.046:raise ArithmeticError('A localized field enters the lower open collar')
                margin=np.linalg.norm(now-f.C,axis=1).min()-cover-f.r
            else:
                if f.interval[0]<=.046:raise ArithmeticError('Height switch enters the lower open collar')
                margin=now[:,2].min()-cover-f.interval[1]
                if f.mode==3:
                    if f.e[2]!=0:raise ArithmeticError('Upper pose changes physical height')
                    delta+=w*f.e
                elif f.mode!=4:raise ValueError('Unexpected spatial basis')
            minimum_clearance=min(minimum_clearance,float(margin))
            if margin<=0:raise ArithmeticError('An active substep did not separate the entire cap')
            layers.append((f,w))
    X[first:]+=delta
    self.last_guard_report=dict(time=t,attenuated=comparisons,total_active=len(layers),
        minimum_sample_clearance_beyond_cover=None if not layers else minimum_clearance,
        total_upper_translation=delta.tolist())
    self.cached_time=t;self.cached_layers=layers;self.cached_hard=(X,N)
    return layers,self.cached_hard


class Movie(early.Movie):
    def __init__(self,cfg,folder):
        super().__init__(cfg,folder)
        physical=self.parent.parent
        physical.applied=MethodType(guarded,physical)
        physical.cached_time=None
        self.closed=physical


def permanent_padding(records):
    rows=[]
    for index,(left,center,right,co,op,fields) in enumerate(records):
        shifts=[];worry=[];pad=Q(float(op['pad']))
        for j,(f,a) in enumerate(zip(fields,co)):
            if a==0:continue
            if f.mode==3:
                shifts.append(tuple(Q(float(a))*Q(float(x)) for x in f.e))
            elif f.mode<=2 and shifts:
                if len(shifts)>10:raise ValueError('Too many independent polar pose controls')
                m=max(sum(sum((bits[i]*d[k] for i,d in enumerate(shifts)),Q(0))**2 for k in range(3))
                      for bits in product((0,1),repeat=len(shifts)))
                if m>=pad*pad:worry.append((j,str(m)))
        rows.append(dict(group=index,anchor=center,all_time_original_padding_suffices=not worry,
                         unresolved_after_a_translation=worry))
    return rows


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);started=time.perf_counter()
    movie=Movie(cfg,src);base=movie.closed
    book=[];count=0
    for t in cfg['ordered_guard_audit']['times']:
        base.cached_time=None
        new,b=base.applied(t);detail=dict(base.last_guard_report)
        base.cached_time=None
        old,a=type(base).applied(base,t)
        # A direction can drop out, so group signed coefficients by immutable field identity.
        oc={id(f):v for f,v in old};nc={id(f):v for f,v in new}
        diff=[abs(oc.get(i,0)-nc.get(i,0)) for i in oc.keys()|nc.keys()]
        detail.update(maximum_parameter_difference=max(diff,default=0.),old_active=len(old),
                      old_sample_position_difference=float(np.max(abs(a[0]-b[0]))),
                      old_sample_normal_difference=float(np.max(abs(a[1]-b[1]))))
        book.append(detail);base.cached_time=None
        print('REGISTERED_ORDERED_CAP_GUARD',json.dumps(detail),flush=True)
        count+=len(old)+len(new)
    result=dict(seconds=time.perf_counter()-started,audits=book,parameter_pairs=count,original_padding=permanent_padding(base.closed_records),
        scope='Ordered replay of the retained signed and closed spectral deformation groups; inherited earlier groups and the positive material pullbacks retain their own definitions.')
    (out/'summary.json').write_text(json.dumps(result,allow_nan=False))
if __name__=='__main__':main()
