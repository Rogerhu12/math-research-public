"""Enclose all phases of one R447 discovery field against its actual frozen initial metric."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO
import json
from math import comb
from pathlib import Path

import numpy as np


def local(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


rank=local('3f95_r262_frozen_waist_metric_rank')


def bernstein_weights(degree,index,panels):
    """Exact Legendre(2*t-1) to common-degree Bernstein on one time panel."""
    lo,width=Q(index,panels),Q(1,panels)
    out=[]
    for i in range(degree+1):
        row=[]
        for ell in range(degree+1):
            weight=Q()
            for p in range(ell+1):
                power=(-1)**(ell-p)*comb(ell,p)*comb(ell+p,p)
                weight+=power*sum((Q(comb(p,k)*comb(i,k),comb(degree,k))*
                                   lo**(p-k)*width**k for k in range(min(p,i)+1)),Q())
            row.append(weight)
        out.append(row)
    return out


def all_time_budget(c,time_panels,angles,M):
    if not 1<=time_panels<=256:
        raise ValueError('choose a positive finite number of time panels')
    if c.ndim!=4 or c.shape[-1]!=3 or c.shape[2]%2!=1 or not np.isfinite(c).all():
        raise ValueError('invalid finite Cartesian control archive')
    d,n=len(c)-1,c.shape[1]
    exact=np.vectorize(lambda v:Q(float(v)),otypes=[object])(c)
    r,gmark,length=rank.geometry_constants()
    knots=[Q(float(i)) for i in np.arange(-5,n+6,dtype=float)/n]
    multiplier=max([Q(n)]+[5/(knots[j+6]-knots[j+1]) for j in range(len(knots)-6)])
    worst=Q()
    peak_s,peak_u=Q(),Q()
    for panel in range(time_panels):
        weights=bernstein_weights(d,panel,time_panels)
        # An entire time value and its spatial derivative share the same
        # nonnegative Bernstein weights on these spatial control rows.
        time_controls=np.stack([
            sum((w*layer for w,layer in zip(row,exact) if w),np.zeros(c.shape[1:],dtype=object))
            for row in weights])
        delta=np.roll(time_controls,-1,axis=1)-time_controls
        ds=rank.tight_supremum(delta.reshape(-1,*c.shape[2:]),0,angles,M)*multiplier/length
        du=rank.tight_supremum(time_controls.reshape(-1,*c.shape[2:]),1,angles,M)
        b=rank.sqrt_bounds(ds*ds+(du/r)**2)[1]/gmark
        worst=max(worst,b)
        peak_s,peak_u=max(peak_s,ds),max(peak_u,du)
    return worst,peak_s,peak_u


def prove(factory,exterior,reference,candidate,rad,angles,arc,norm_angles,time_panels):
    actual=rank.prove(factory,exterior,reference,candidate,rad,angles,arc,norm_angles)
    literal=candidate.read_bytes()
    if sha256(literal).hexdigest()!=actual['discovery_archive']:
        raise ValueError('archive changed after freezing its first form')
    with np.load(BytesIO(literal),allow_pickle=False) as saved:
        c=saved['c']
    if sha256(np.ascontiguousarray(c,dtype='<f8').tobytes()).hexdigest()!=actual['field']:
        raise ValueError('different physical coefficients')
    M=local('3f95_short_waist_cooriented_correlated').M
    b,ds,du=all_time_budget(c,time_panels,norm_angles,M)
    e=Q(actual['native_whole_error_upper'])
    a0,b0=Q(actual['lower_factor']),Q(actual['upper_factor'])
    s0,s1=rank.sqrt_bounds(1-e)[0],rank.sqrt_bounds(1+e)[1]
    physical_low=max(Q(),s0-b)**2
    physical_high=(s1+b)**2
    low,high=physical_low/b0,physical_high/a0
    error=max(1-low,high-1)
    # A second bound uses polarization around the two actual native
    # phases and converts from the common old units just once.
    init_derivative=Q(actual['correction']['old_metric_operator_upper'])
    perturb=2*e+2*s1*(b+init_derivative)+b*b+init_derivative**2
    error=min(error,perturb/a0)
    return dict(rank=actual,source=sha256(Path(__file__).read_bytes()).hexdigest(),
        all_time=True,all_spatial_material=True,first_form_frozen_from_actual_zero=True,
        time_degree=len(c)-1,time_panels=time_panels,phase_interval='complete native interval',
        derivative_arclength_upper=rank.decimal(ds,True),
        derivative_angle_upper=rank.decimal(du,True),old_units_C1_upper=rank.decimal(b,True),
        native_all_phase_old_metric_error_upper=rank.decimal(e,True),
        later_first_form_old_lower=rank.decimal(physical_low),
        later_first_form_old_upper=rank.decimal(physical_high,True),
        all_phase_fixed_relative_lower=rank.decimal(low),all_phase_fixed_relative_upper=rank.decimal(high,True),
        fixed_target_error_upper=rank.decimal(error,True),
        positive_at_all_phases=bool(physical_low>0),optimized_steps_claimed=False)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('factory','exterior','reference','candidate'):
        p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--rad',type=int,default=256)
    p.add_argument('--angles',type=int,default=192)
    p.add_argument('--arc',type=int,default=4096)
    p.add_argument('--norm-angles',type=int,default=256)
    p.add_argument('--time-panels',type=int,default=4)
    print(json.dumps(prove(**vars(p.parse_args())),allow_nan=False,sort_keys=True),flush=True)
