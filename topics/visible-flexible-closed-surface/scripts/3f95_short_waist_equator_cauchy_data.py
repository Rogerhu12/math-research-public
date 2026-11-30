"""True equator data for the noncharacteristic Cauchy problem at the visible R395 waist."""
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("parallel_bounds", Path(__file__).with_name("3f95_short_waist_parallel_metric_cover.py"))
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
S, I, rat = P.S, P.I, P.rat


def interval(v):
    return [float(np.min(v.l)), float(np.max(v.h))]


def main():
    v, raw = P.flat_or_wall(S.F.Bound(),[(Q(1),Q(1))],"outer")
    r0,z0,B0,C0 = [raw[i:i+3] for i in (0,3,6,9)]
    # r'=C=B'=C'=0 follow exactly from y'(1)=P(1)=0 and the shooting identities.
    r, b = r0[0], rat(S.eps)*B0[0]
    e = z0[1].square()
    g = r.square()+32*b.square()
    # If b_h denotes epsilon times B, B'(1)=0. The full contribution of
    # C to g'' is zero, since C(1)=C'(1)=0.
    gvv = 2*r*r0[2]+64*b*rat(S.eps)*B0[2]
    kg = -gvv/(2*e*g)
    m = 64*b.square()/r.square()
    mean,_ = P.mean_jet([m,I(0),I(0)])
    scale = g.sqrt()/(r*mean[0])
    co,si = [S.D.trig_table(512,3,cosine) for cosine in (True,False)]
    speed2 = r.square()+64*b.square()*si.square()
    numerator = r.square()-24*r*b*co+64*b.square()*si.square()
    curvature = numerator/(scale*speed2*speed2.sqrt())
    transverse = kg/curvature
    r_even, r_odd = scale*(r-3*b), scale*(r+3*b)
    out = dict(K_intrinsic=interval(kg),scale=interval(scale),k_parallel=interval(curvature),
               k_meridian=interval(transverse),radius_even=interval(r_even),radius_odd=interval(r_odd),
               material_radius_difference=interval(r_even-r_odd),surface_speed=interval(e.sqrt()))
    if curvature.l.min()<=0 or kg.h.max()>=0 or max(curvature.h.max(), -transverse.l.min())>=2.695:
        raise ArithmeticError(out)
    print(json.dumps(out))


if __name__=="__main__":
    main()
