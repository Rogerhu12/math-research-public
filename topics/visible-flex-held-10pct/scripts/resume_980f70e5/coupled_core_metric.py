"""Prove the material Gram bound on the lifted analytic equator of the finite coupled map."""
import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from angular_chart import inverse_chart_square
from cartesian_band_domain import sha, read
from coupled_prefix_metric import powers, upper
from geometry_f9f458c8_q20_metric_algebra import iv_column,numerators
from interval_prefix_metric import polynomial_l1_range,pmul
from interval_tail_metric import add
from tensor_interval_center import CoreLiftIntervals, lower, upper as ivupper


def certify_direction(tensor, trial, boxes):
    core=CoreLiftIntervals(tensor,boxes)
    iv=core.iv
    dc=[iv.mpf(float(x)) for x in trial['core_direction']]
    core.jets=[[mp.mpf(float(x)) for x in row] for row in trial['shoulder_jets'][:,:,0]]
    assert np.array_equal(trial['core0'],tensor['core_coefficients'])
    assert np.array_equal(trial['core_frequencies'],tensor['core_frequencies'])
    d=iv.mpf(45)/1000
    r=iv.mpf(1)/5
    cosh=lambda x:(iv.exp(x)+iv.exp(-x))/2
    velocity=1+abs(iv.mpf(core.E0))*cosh(2*d)
    rho=iv.mpf(1);min_complex=iv.mpf(1);m2=iv.mpf(0);hg=iv.mpf(0);tg=iv.mpf(0);ug=iv.mpf(0)
    for c,v,k in zip(core.coeff,dc,core.freq):
        c=abs(iv.mpf(c));v=abs(v);ch=cosh(k*r)
        rho-=(k*k-1)*c
        min_complex-=(k*k-1)*c*ch
        m2+=k*(k*k-1)*c*ch
        hg+=v*ch;tg+=v*ch/k;ug+=v*(k*k-1)*ch/k
    margin=rho*r-r*r*m2/2-velocity*d
    assert lower(margin)>0 and lower(min_complex)>0
    target=max(ivupper((hg+tg)*cosh(r)), ivupper(ug*velocity*cosh(r)/min_complex))
    modes=core.odd+core.odd+[0]+core.even
    size=target
    for row in core.jets:
        bound=sum((abs(iv.mpf(v))*(k+1)*cosh(k*d) for v,k in zip(row,modes)), iv.mpf(0))
        size=max(size,ivupper(iv.mpf(target)+bound))
    maxima=np.full((2,3,3),mp.mpf(0),dtype=object)
    for j in range(boxes):
        psi=iv.pi*(2*j+1)/(4*boxes)
        phi=core.phi_point(psi)
        er=[iv.cos(phi),iv.sin(phi),iv.mpf(0)]
        et=[-er[1],er[0],iv.mpf(0)]
        rho=iv.mpf(1);dh=iv.mpf(0);dt=iv.mpf(0);da=iv.mpf(0)
        for c,v,k in zip(core.coeff,dc,core.freq):
            co=iv.cos(k*phi);si=iv.sin(k*phi)
            rho+=iv.mpf(c)*(1-k*k)*co
            dh+=v*co;dt-=v*si/k;da+=v*(1-k*k)*si/k
        displacement=[dh*a+dt*b for a,b in zip(er,et)]
        derivative=[v*da*(1-iv.mpf(core.E0)*iv.cos(2*psi))/rho for v in er]
        for order,target in enumerate([displacement,derivative]):
            raw=core.tensor_start(psi,order)
            for b in range(3):
                for coordinate in range(3):
                    difference=(target[coordinate] if b==0 else 0)-raw[b][coordinate]
                    maxima[order,b,coordinate]=max(maxima[order,b,coordinate],ivupper(abs(difference)))
    count=4*boxes
    alias=4*iv.mpf(size)*iv.exp(-count*d/2)/(1-iv.exp(-d))
    lebesgue=2+sum(iv.mpf(1)/j for j in range(1,count//2+1))
    bounds=[]
    for order in maxima:
        row=[]
        for b in order:
            norm=iv.sqrt(sum((lebesgue*iv.mpf(x)+alias)**2 for x in b))
            row.append(math.nextafter(float(ivupper(norm)),math.inf))
        bounds.append(row)
    return dict(full_circle_norms=bounds,brackets=core.bracket_checks,
                inverse_margin_lower=math.nextafter(float(lower(margin)),-math.inf),
                complex_rho_lower=math.nextafter(float(lower(min_complex)),-math.inf),
                strip_upper=math.nextafter(float(size),math.inf),alias_upper=math.nextafter(float(ivupper(alias)),math.inf))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('trial','tensor','physical','original-core','out'):
        parser.add_argument('--'+arg,type=Path,required=True)
    parser.add_argument('--boxes',type=int,default=512)
    args=parser.parse_args()
    rec=read(args.trial.with_suffix('.json'))
    assert sha(args.trial)==rec['arrays'] and sha(args.tensor)==rec['original_shoulder']
    parent=read(args.original_core);transfer=read(args.physical)
    assert sha(args.original_core)=='31e0244973b4152de63255ddc44a3bd36169c7eef02776ada44a1a1d90365656'
    assert transfer['physical_metric_transfer_paid']
    with np.load(args.tensor) as z,np.load(args.trial) as t:
        assert np.array_equal(t['shoulder_s'],z['knots']) and np.array_equal(t['shoulder_odd'],z['odd']) and np.array_equal(t['shoulder_even'],z['even'])
        k=z['knots'];y=z['jets'];dy=t['shoulder_jets'];rad=z['radius_jets'];odd=z['odd'];even=z['even']
        e=F(z['chart_warp'].item());assert e==F(z['chart_E0'].item()) and z['chart_Epp']==0
        width=F(z['lift_width'].item());stop=int(np.searchsorted(k,float(width)))
        assert F(k[stop])==width and width<F(t['spline_knots'][0])
        correction=certify_direction(z,t,args.boxes)
    n0,n1=[[F(x)+F(y) for x,y in zip(o,d)] for o,d in zip(parent['full_circle_norms'],correction['full_circle_norms'])]
    ls=sum(x*y for x,y in zip([F(15,8)/width,F(2),width/4],n0))
    lt=sum(x*y for x,y in zip([F(1),F(2,5)*width,width**2/20],n1))
    inv,tail=inverse_chart_square(e,42)
    results=[];plain=[];lifts=[]
    for i in range(stop):
        sec=slice(i,i+2);knots=k[sec];h=F(knots[1])-F(knots[0])
        cart=add(powers(knots,y[...,sec]),powers(knots,dy[...,sec]));radius=powers(knots,rad[...,sec])
        lo,hi=(v.copy() for v in radius);lo[0,0]=hi[0,0]=0;rmin=F(rad[0,0,i])-F(polynomial_l1_range((lo,hi)))
        n=numerators(cart,iv_column([e]),radius,h,odd,even)[:3]
        def rows(t):
            a,b,c=(F(polynomial_l1_range(x)) for x in t)
            return max(a+b/rmin,b/rmin+c/rmin**2)
        unweighted=rows(n);raw=min(unweighted/(1-abs(e))**2,rows([pmul(v,inv) for v in n])+unweighted*tail)
        lift=ls+lt/(rmin*(1-abs(e)))
        v=raw+2*(1+raw)*lift+lift**2
        v=v*F(transfer['metric_transfer_norm_upper'])+F(transfer['diagonal_metric_difference_upper'])
        results.append(upper(v));plain.append(upper(raw));lifts.append(upper(lift))
    out=dict(source=sha(Path(__file__)),candidate=sha(args.trial),tensor=sha(args.tensor),fixed_metric=rec['same_global_metric'],
             original_core=sha(args.original_core),physical_transfer=sha(args.physical),variation=correction,
             material=[0,float(width)],spans=stop,raw_upper=max(plain),lift_first_derivative_upper=max(lifts),
             all_angle_physical_Gram_upper=max(results),worst=int(np.argmax(results)),within_threshold=max(results)<1e-6)
    args.out.write_text(json.dumps(out,indent=2)+'\n');print(out['all_angle_physical_Gram_upper'])


if __name__=='__main__':
    main()
