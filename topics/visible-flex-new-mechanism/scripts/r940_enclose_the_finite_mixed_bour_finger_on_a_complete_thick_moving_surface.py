"""Enclose the actual mixed Bour strip, its physical cutback and the closed normal tube."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb, ctx

from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import Directed, ar
from r940_evaluate_a_genuinely_nonround_moving_material_rim_and_its_common_straight_side import Boundary, BourStrip, prove


def exact_rectangle(w, pg):
    d = Directed(w)
    P = [[ar(v) for v in x] for x in pg['material_vertices_ccw']]
    e = [q-p for p, q in zip(P[12], P[13])]
    length = sum(v*v for v in e).sqrt()
    ex, ey = [v/length for v in e]
    loi,hii=pg.get('mixed_cylinder_band',[7,16]);mid=ar(pg.get('mixed_midpoint','.712'))
    low = -d.l+loi*d.w+ar(w['half_smoothing'])
    high = -d.l+hii*d.w-ar(w['half_smoothing'])
    O = list(map(ar, pg['core_ball_center_left_frame']))
    S = ar(pg['core_ball_radius'])
    widest = ar(0)
    for frac in [mid-ar('.006'),mid+ar('.006')]:
        for sigma in [ar('-.01'), ar('.16')]:
            X = P[12][0]+frac*e[0]+ey*sigma
            Y = P[12][1]+frac*e[1]-ex*sigma
            for j in range(1024):
                ph = d.ph*(arb(2*j+1)/2048+arb(0, ar(1)/2048))
                x = X*ph.cos()-Y*ph.sin()
                assert x>low and x<high
                assert abs(ex*ph.cos()-ey*ph.sin())>ar('.90')
    # Midpoint enclosure with the metric contraction of the physical inner center.
    # The normal angular error of the exact smoothed directrix is included separately.
    for ix in range(8):
        frac = mid-ar('.006')+ar('.012')*(2*ix+1)/16
        for it in range(8):
            sigma = ar('-.01')+ar('.17')*(2*it+1)/16
            X = P[12][0]+frac*e[0]+ey*sigma
            Y = P[12][1]+frac*e[1]-ex*sigma
            sz = ar('.012')*length/16+ar('.17')/16
            for j in range(64):
                ph = d.ph*(2*j+1)/128
                x = X*ph.cos()-Y*ph.sin()
                y = X*ph.sin()+Y*ph.cos()
                G,t = d.at(x)
                t += arb(0, 2*ar(w['half_smoothing']))
                C = [G[0]-d.r*t.sin()-O[0], y-O[1], G[1]+d.r*t.cos()-O[2]]
                bound = sum(v*v for v in C).sqrt()+sz+d.ph*((X*X+Y*Y).sqrt()+sz)/128
                assert bound<S-ar('.05')
                widest=max(widest,bound.upper())
    return length, widest


def transfer(length, rho, old_radius='.97', goal='.873',coupling='.002'):
    K=ar('.9995'); L=ar(coupling); A=ar('.9'); B=(1-A*A).sqrt()
    R=1/K; om=K*A
    # Maxima by endpoints and roots of derivatives of s^3(1-20s/3) on [0,.13].
    f=ar('.00036'); fp=ar('.008'); fpp=ar('.573')
    j=1-L*f; rad=R*(1-(1-j*j)/A**2).sqrt()
    d=R*2*f/(A**2*(1+rad/R))
    dp=fp/(om**2*rad)
    dpp=((L*fp**2+fpp)/om**2+L*dp**2)/rad
    z=(B**2*2*f/j**2+L*dp**2)/((1-B**2/j**2).sqrt()*(1-L**2*dp**2).sqrt()+A)
    b=B/(om*rad**2)*(z+2*d/R)
    zz=dp/rad+fp/j+L*dp*dpp/(1-L**2*dp**2)
    bb=B/(om*rad**2)*(zz+2*dp/rad)
    b0=K*B; bt=b0+L*b
    ang=ar('.13')*b
    e=d+R*ang
    F=(e**2+(ar('.13')*z)**2).sqrt()
    s=dp+d*bt+R*(b+b0*ang)+z
    es=dp+d*bt+R*(b+b0*ang)
    ss=dpp+d*bt**2+R*b*(2*b0+L*b)+R*b0**2*ang+2*dp*bt+R*bb+zz
    tail=ar('1.875')/ar('.02')
    # Rotate the clipped strip to the physical cylinder at the true original s.
    gs=s+b0*F; ges=es+b0*e
    gss=ss+tail*s+(b0**2+b0*tail)*F+2*b0*s
    we=ar('.002')*length; ws=ar('.02')
    ce=ar('1.875')/we; cs=ar('1.875')/ws
    he=e+2*ce*e+6/we**2*F
    hs=gss+2*cs*gs+6/ws**2*F
    hx=ges+ce*gs+cs*e+ce*cs*F
    grad=L*((e+ce*F)**2+(gs+cs*F)**2).sqrt()
    hess=L*(he+hs+((he-hs)**2+4*hx**2).sqrt())/2
    assert grad<ar('.00019') and hess<ar('.046') and L*F<ar('.0000011')
    target=ar(goal); old=ar(old_radius); c=2*(target+L*F)
    chain=2*old*(c/(2*old)).asin()/c
    assert chain<ar('1.30') and grad*chain<1
    curv=((1+grad)/old+(hess+grad/old)*chain**2)/(1-chain*grad)**2
    assert curv<1/target and 2*(rho+old)<10*target
    return dict(displacement=str((L*F).upper()),grad=str(grad.upper()),
                hessian=str(hess.upper()),chord_factor=str(chain.upper()),
                close_tangent_ball_inverse=str(curv.upper()),reach_lower=goal)


def main():
    ctx.prec=160
    waists=json.loads(Path(sys.argv[1]).read_text())['waists']
    pg=json.loads(Path(sys.argv[2]).read_text())['polygons']['wider_tube']
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    assert ar(pg['mixed_lambda'])==ar('.002') or abs(ar(pg['mixed_lambda'])-ar('.002'))<ar('1e-40')
    one=dict(pg);del one['bour_side_index']
    report=prove(waists[pg['waist']],one)
    ctx.prec=160
    c=Boundary(waists[pg['waist']],pg)
    length,largest=exact_rectangle(c.waist,pg)
    report['larger_cutback_core_radius']=str(largest)
    report['closed_mixed_finger']=transfer(length,ar(pg['core_ball_radius']))
    report['mixed_terminal_K']=str((-ar('.002')*ar('.12')*(ar(12)*ar('.8')-6))/(1-ar('.002')*ar('.12')**3*ar('.2')))
    print(json.dumps(report),flush=True)
    for i,t in enumerate([0., c.phase/2, c.phase]):
        v=np.arange(8192)/8192
        rim=BourStrip(c,pg,mixed=True).rim(v,t)
        np.savez_compressed(out/('wider_tube-mixed-finger-rim-phase-%d.npz'%i),**rim)
    (out/'wider-tube-mixed-finger-bounds.json').write_text(json.dumps(report))


if __name__=='__main__':
    main()
