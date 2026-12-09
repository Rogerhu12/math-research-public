"""Integrate every stored endpoint section once and enclose the complete
positive rational interpolation area between every neighboring pair.
Bounds use directed spline mass convolutions and the material weight,
in the same moving coordinates as the curvature calculation."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,factorial
import json
import numpy as np
from flint import arb,ctx
from forward_bounds import I,stack,isum,normlast,differences
from certify_complete_areas_and_material_motion import fr,ai,moments,gauss10,sum_axis
from rational_area_and_registered_endpoint_proof import rotation

def mean(X):
    return sum_axis(sum_axis(X,0),0)/(X.l.shape[0]*X.l.shape[1])
def hull_norm(C):
    return float(normlast(C).h.max())
def mass(d,k):
    x=d+1+k
    return F(sum((-1)**j*comb(2*d+2,j)*max(x-j,0)**(2*d+1) for j in range(2*d+3)),factorial(2*d+1))
def l2(C,ax=-1):
    D=C if ax<0 else differences(C,ax);z=D
    for j in range(2):
        deg=4 if j==ax else 5
        z=isum(z.roll(k,j)*ai(fr(mass(deg,k))) for k in range(-deg,deg+1))
    vals=isum(D[...,i]*z[...,i] for i in range(3))
    s=mean(vals);return I(np.nextafter(np.sqrt(max(0,float(s.h))),np.inf))
def aligned(c,shift,q,den):
    T=I(np.roll(c,tuple(-shift),axis=(0,1)).astype(float))/den
    ctr=stack([mean(T[...,i]) for i in range(3)]);T=T-ctr
    R=rotation(q)
    return stack([isum(T[...,i]*ai(fr(R[i,j])) for i in range(3)) for j in range(3)])
def low(x):return str(x.lower())
def high(x):return str(x.upper())
def main():
    ctx.prec=160;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    w=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    f=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
    old=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())['all_records'][-1]['areas']
    better=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
    H={0:tuple(map(arb,better['initial_area'])),len(w['controls'])-1:tuple(map(arb,old[-1]))}
    for b in better['physical_foot_results'].values():H[int(b['index'])]=tuple(map(arb,b['raw_area']))
    c=w['controls'];den=int(w['denominator']);eta=w['material_weight_controls'].astype(float)/(32*2**20)
    m=I(float(eta.min()));mx=I(float(eta.max()));M=I(float(abs(eta).max()));dmin=1+m
    ew=[I(float(differences(I(eta),i).mag().max())) for i in range(2)]
    f1=(1+mx)/dmin.sq();g10=gauss10();branches=[]
    for i in range(len(c)):
        if i not in H:H[i]=moments(I(c[i].astype(float))/den,g10,1)
    for j in range(len(w['time'])-1):
        A=[aligned(v,s,q,den) for v,s,q in zip(c[4*j:4*j+5],f['shift'][j],f['quaternion'][j])]
        sizes=[[l2(z,0),l2(z,1)] for z in A]
        for k in range(4):
            D=A[k+1]-A[k];d=l2(D);dx=l2(D,0);dy=l2(D,1)
            ax,ay=sizes[k];bx,by=sizes[k+1]
            # L1 bounds on the two normal differences and on the three
            # warp terms. Minima are used only between rigorous uppers.
            nd=I(min(float((dx*ay+bx*dy).h),float((dx*by+ax*dy).h)))
            sy=I(min(float(ay.h),float(by.h)))+dy;sx=I(min(float(ax.h),float(bx.h)))+dx
            S=M/dmin*nd+f1*dx*dy+(ew[0]*sy+ew[1]*sx)*d/dmin.sq()
            Slo=S+2*f1*nd
            l0,u0=H[j*4+k];l1,u1=H[j*4+k+1]
            branches.append(dict(index=4*j+k,area0=[low(l0),high(u0)],area1=[low(l1),high(u1)],upper_time_quadratic_coefficient=high(fr(F(float(S.h)))),lower_time_quadratic_coefficient=high(fr(F(float(Slo.h))))))
    # Global ranges follow from t(1-t)<=1/4. Each recorded pair retains
    # the sharper vanishing-error formulas at both endpoints.
    AL=min(min(arb(z['area0'][0]),arb(z['area1'][0]))-arb(z['lower_time_quadratic_coefficient'])/4 for z in branches)
    AU=max(max(arb(z['area0'][1]),arb(z['area1'][1]))+arb(z['upper_time_quadratic_coefficient'])/4 for z in branches)
    rr=dict(knots=len(H),new_integrals=len(c)-len(set([0,len(c)-1]+[int(v['index']) for v in better['physical_foot_results'].values()])),pairs=len(branches),
        raw_area_range=[low(AL),high(AU)],source_regularity='All subintervals in moving material and proper ambient coordinates, unbowed positive pairs only.',
        formula='For u from zero to one: interpolate the two upper endpoints and add u*(1-u)*S_upper. Interpolate the two lower endpoints and subtract u*(1-u)*S_lower.',time_bounds=branches)
    (out/'all_true_raw_area_bounds_on_the_208_unbowed_material_rational_pairs.json').write_text(json.dumps(rr,indent=2))
    print('complete-rational-area-scale-coverage',{k:v for k,v in rr.items() if k!='time_bounds'},flush=True)
if __name__=='__main__':main()
