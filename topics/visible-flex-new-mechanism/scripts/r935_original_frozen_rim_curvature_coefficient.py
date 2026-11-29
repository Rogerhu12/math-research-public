"""Read the actual first frozen R933/R935 common Hermite data and evaluate their rim curvature coefficient."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import interval
from r933_direct_public_whole_annulus_search import PublicRun
from r933_directed_shared_hermite_and_fourier_density import cubert2,hard
from r933_whole_area_world_and_shared_frozen_metric import World,source_descriptor,controls


def coefficient(cfg,other):
    keys=('harmonics','angle_count','angle_offset','delta','radial_order','edge_exponents','target_angles','degrees')
    rule=cfg['levels'][0]['fit_rule']
    if (cfg['initial'] is not None or other['initial'] is not None or
        any(rule[k]!=other['levels'][0]['fit_rule'][k] for k in keys) or
        rule['target_angles']<=2*rule['harmonics']):
        raise ValueError('different initial material or angular quadrature')
    # At zero shape the R935 physical root is exactly zero and its calibration window vanishes to order three.
    desc=source_descriptor([],[],np.zeros(len(controls(rule['degrees']))),rule)
    W=World(PublicRun(600,300),desc);data=W.density_data()
    jets=data['receipt']['common_square_root_jets'];n=rule['harmonics']
    if jets[-1,2,n].imag!=0:raise ValueError('nonreal mean Fourier coefficient')
    actual=Q(float(jets[-1,2,n].real));df=Q(float(rule['delta']))
    h,hx=hard(df)[1];m2=2*(hx.sq()+actual*h)
    k=cubert2();R=Q(4,5)
    # rho(delta)=R+r1 delta+r2 delta^2+r3 delta^3+O(delta^4), delta=1-y.
    # 1-w(2-w)^(1/3)=1-k*w+k*w²/6+k*w³/36+O(w⁴).
    r1=39*k/50;r2=39**2*(-k/300+interval(Q(63,200))/k)
    r3=39**3*(Q(3,25)-k/1800-interval(Q(21,200))/k)
    euclidean=6*r1*r2+6*R*r3
    value=(m2-euclidean)/(R*r1).sq()
    packet=lambda v:[str(v.lo),str(v.hi)]
    return dict(zero_shape=True, frozen_hxx0=str(actual),harmonics=n,target_angles=rule['target_angles'],
        edge_density_second=packet(m2),euclidean_polar_area_second=packet(euclidean),
        coefficient_K_per_inward_material_distance=packet(value),
        strictly_positive=value.lo>0,strictly_negative=value.hi<0,
        positive_linear_K_obstructs_exact_C2_hard_planar_arc=value.lo>0,
        quantitative_nonzero_Gram_floor_established=False)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('r933',type=Path);p.add_argument('r935',type=Path);a=p.parse_args()
    print(json.dumps(coefficient(json.loads(a.r933.read_bytes()),json.loads(a.r935.read_bytes())),sort_keys=True))
