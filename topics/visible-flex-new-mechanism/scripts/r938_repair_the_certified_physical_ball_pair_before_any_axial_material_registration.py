"""Retain the paid supports and target the actual violated partner in the physical image before registration."""
from fractions import Fraction as F
import numpy as np
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import clock


def add_pair_supports(patches,labels):
    p=list(patches);base=tuple(map(F.from_float,(.10546875,.052734375,.0546875)))
    for label in labels:
        _,xyz,error=material_point(tuple(label))
        center=tuple(F.from_float(float(x)) for x in xyz)
        for scale in (F(1),F(3,4),F(1,2),F(1,4),F(1,8),F(1,16)):
            separated=True
            for old in p:
                c0=[F.from_float(float(x)) for x in old['center']]
                radii=[F.from_float(float(x)) for x in old['radii']]
                width=max(r/b for r,b in zip(radii,base,strict=True))
                if sum(((x-y)/b)**2 for x,y,b in zip(center,c0,base,strict=True))<=(scale+width)**2:
                    separated=False;break
            if separated:
                p.append(dict(label=tuple(label),center=list(map(float,center)),radii=[float(b*scale) for b in base],
                              ray_root_error=str(error),least_weighted_support_gap='1',
                              source='actual certified negative physical partner at geometric time .79'))
                break
    return p

def physical_pair(motion,gauge,physical,contraction,labels,time,need_rows):
    # The image before axial re-registration equals the registered image. Moving the
    # material clock alone cannot hide this physical pair from the repair objective.
    motion.select(np.zeros_like(gauge),physical,contraction)
    rows=[];pairs=[]
    try:
        for one,two in (labels,labels[::-1]):
            item=motion.pair(tuple(one),tuple(two),time,None,.080,8,True)
            if item is None:raise ArithmeticError('the tracked distinct physical pair disappeared')
            values,info=item
            pairs.append(dict(source=one,target=two,positive_and_negative=[float(v) for v,J in values],
                              physical_projection=info))
            if need_rows:
                for val,J in values:
                    rows.append((2,float(val),clock(time,3)[1:],np.zeros(gauge.shape[1]),J))
        maximum=max(abs(v) for row in pairs for v in row['positive_and_negative'])
        return float(maximum),pairs,rows
    finally:motion.select(gauge,physical,contraction)
