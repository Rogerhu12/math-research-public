"""Uniform intrinsic bounds for a genuine open set of marked comparison tensors, including the initial diameter variation."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from entire_intrinsic_density import (FourierTorus,TAU,PI,add,mul,divide,enclose,exp_bound,up,down,sum_interval)


def price_window(data,da,db,dl,dr):
    h=data['H'];a0,b0=h[0];base_a=float(data['area']);r0=float(data['r'])
    k=data['frequencies'];c,s=np.split(data['coefficients'],2)
    m=FourierTorus(k,c,s,(a0,b0),base_a)
    ha=add(enclose(float(a0)),(-da,da));hb=add(enclose(float(b0)),(-db,db))
    if ha[0]<=0 or hb[0]*hb[1]<=0:raise ValueError('this signed square proof requires the known negative off-diagonal window')
    hc=divide(add(enclose(1.),mul(hb,hb)),ha)
    A=mul(enclose(base_a),exp_bound((-dl,dl)));m.A=float(A[0])
    r=mul(enclose(up(r0)),add(enclose(1.),enclose(dr)))[1]
    t2=mul(TAU,TAU);f2=[]
    for i,(a,b) in enumerate(k):
        inner=add(add(mul(enclose(float(a*a)),ha),mul(enclose(float(2*a*b)),hb)),mul(enclose(float(b*b)),hc))
        w=mul(t2,inner)
        if w[0]<=0:raise ValueError('unsafe frequency enclosure')
        m.weight[i]=w
        f2.append(up(m.lim[i][0]*w[1]))
    m.hess[1]=sum_interval(enclose(f2))[1]
    # u stays fixed throughout this common H/A window.
    Z=m.normalizer()
    positive=m.positive_mass(40,data['signs'],Fraction(1,2),Fraction(1,2))
    val=m.curvature(r,Z,start=32,last=512)
    passed=(val['unresolved']==0 and positive[0]>mul(enclose(4.),PI)[1])
    return dict(half_H00=da,half_H01=db,half_log_area=dl,cap_relative_upper=dr,
                H00=ha,H01=hb,H11=hc,area=A,r_upper=float(r),scaled_curvature=val,
                positive_mass=float(positive[0]),Z=Z,all_pass=bool(passed))


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    d=np.load(p/'fixed-harmonic-class-complete-fourier-torus-log-density.npz')
    rows=[]
    for da,db,dl in [(1/512,1/512,1/256),(1/1024,1/1024,1/512),(1/2048,1/2048,1/1024),(1/4096,1/4096,1/2048)]:
        v=price_window(d,da,db,dl,1/256);rows.append(v)
        print('entire intrinsic torus with common moving periods, scale and diameter budget',
              da,db,dl,v['r_upper'],v['positive_mass'],v['scaled_curvature']['unresolved'],v['scaled_curvature']['accepted_max'],flush=True)
        if v['all_pass']:break
    (out/'uniform-open-three-common-invariant-window-and-free-initial-diameter.json').write_text(json.dumps(dict(rows=rows),indent=2)+'\n')


if __name__=='__main__':main()
