"""A C1 embedding certificate for actual complete R452 discovery descendants."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from importlib.util import module_from_spec,spec_from_file_location


def local(name):
    sp=spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=module_from_spec(sp);sp.loader.exec_module(m)
    return m


D=local('3f95_r262_r447_candidate_diameter')
time=local('3f95_r262_frozen_waist_all_phase_comparison')
rank=D.rank


def certify(factory,exterior,reference,candidate,angles=256,time_panels=4):
    f=D.load_field(factory,exterior,reference,candidate)
    controls=f.controls
    d=controls.shape[0]-1
    exact=np.vectorize(lambda v:Q(float(v)),otypes=[object])(controls)
    c0=Q()
    for panel in range(time_panels):
        for w in time.bernstein_weights(d,panel,time_panels):
            current=sum(a*b for a,b in zip(w,exact) if a)
            c0=max(c0,rank.tight_supremum(current,0,angles,D.M))
    b=time.all_time_budget(controls,time_panels,angles,D.M)[0]
    e=Q('0.005541727645');rho=Q('0.4304575');support=Q('0.37999085865');major=Q(69,80)
    sigma=rank.sqrt_bounds(1-e)[0]
    if b>=sigma or c0>=min(rho,support):raise ArithmeticError('C1 rank or degree homotopy unresolved')
    sine=b/sigma
    cosine=rank.sqrt_bounds(1-sine*sine)[0]
    normal=rank.sqrt_bounds(2*(1-cosine))[1]
    dw=max(Q(1),major/(rho-c0)-1)
    wmax=rank.sqrt_bounds(Q('3.399321721177')+major**2-2*major*rho)[1]
    current_support=support-dw*c0-wmax*normal
    return dict(complete_embedded_family=current_support>0,all_time=True,all_material=True,
       field=f.original.definition['full_c_sha256'],archive=rank.file_sha(candidate),native=D.BASE,
       physical=f.physical,metric=f.original.metric_id,source=rank.file_sha(__file__),
       C0_upper=rank.decimal(c0,True),C1_old_units_upper=rank.decimal(b,True),
       native_singular_lower=rank.decimal(sigma),oriented_normal_change_upper=rank.decimal(normal,True),
       W_change_Lipschitz_upper=rank.decimal(dw,True),native_W_norm_upper=rank.decimal(wmax,True),
       perturbed_support_lower=rank.decimal(current_support),homotopy_axis_margin=rank.decimal(rho-c0),
       homotopy_core_margin=rank.decimal(support-c0))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('factory','exterior','reference','candidate'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--angles',type=int,default=256);p.add_argument('--time-panels',type=int,default=4)
    o=certify(**vars(p.parse_args()));print(json.dumps(o,allow_nan=False,sort_keys=True))
    if not o['complete_embedded_family']:raise SystemExit(1)
