"""Certify reflected-column reach budgets and C3 first-cycle pair widths."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json

from mpmath import iv

import geometry_f9f458c8_circle_chord as chord
from geometry_f9f458c8_time_chord import safe_decimal, sqrt_enclosure

TOPIC = Path(__file__).resolve().parents[1]
PROFILE = TOPIC/'scripts/resume_20261128/design/single_gentle_k050_profile_initial.json'
SEED = TOPIC/'scripts/geometry_f9f458c8_short_endpoint_seed.json'
OLD = TOPIC/'notes/2026-11-28-tail-actual-marked-column-closed-geometry.json'


def primitive(t):
    eta=Q(1,20)
    if t < eta:
        return (t**4/(4*eta**2)-t**5/(10*eta**3))/(1-eta)
    if t <= 1-eta:
        return (3*eta**2/20-eta*t/2+t*t/2)/(1-eta)
    return t-Q(1,2)+primitive(1-t)


def ceil_scaled(x,scale):
    return -((-x*scale).__floor__())


def first_cycle_boxes(profile, cells):
    """Lift rational source widths to integer outward bounds at 1e-9."""
    scale=10**9
    data=json.loads(profile.read_bytes())['multistage_flat']
    assert data['reference_delta']=='3/50' and data['eta']=='1/20'
    r=Q(23,20)
    s=Q(0)
    radius=Q(1)
    boxes=[]
    # c>K=2*pi/3, C3>2*pi/(3*sqrt(3)), by pi<355/113, sqrt(3)>265/153.
    c=Q(710,339)
    C3=c*Q(153,265)
    for v0,v1,L0 in data['up']+data['down']:
        v0,v1,L0=map(Q,(v0,v1,L0))
        L=r*L0
        for i in range(cells):
            l,t=Q(i,cells),Q(i+1,cells)
            low,high=s+L*l,s+L*t
            rad=max(radius+L*(v0*u+(v1-v0)*primitive(u)) for u in (l,t))
            boxes.append((int((low*scale).__floor__()),ceil_scaled(high,scale),
                          ceil_scaled(rad*c,scale),ceil_scaled(rad*C3,scale)))
        radius+=L*(v0+v1)/2
        s+=L
    assert radius==1
    return boxes


def first_cycle_diameter(boxes, column):
    """Integer upper enclosure of every pair, including reflected partners."""
    scale=10**9
    L=ceil_scaled(column,scale)
    # sqrt(1+1e-6) <= 1+5e-7 <= 1.000001.  This also dominates the unit-speed case.
    q=Q(1000001,1000000)
    q_up=lambda j:(q.numerator*j+q.denominator-1)//q.denominator
    worst=0
    at=None
    for j,(sj0,sj1,wj,rj) in enumerate(boxes):
        for i,(si0,si1,wi,ri) in enumerate(boxes[:j+1]):
            ds=q_up(max(sj1-si0,si1-sj0))
            hh=min(q_up(ri+rj),q_up(min(wi,wj))+ds)
            dz=q_up(si1+sj1)+L
            square=hh*hh+dz*dz
            # Compare in full R^3 after moving a point to the opposite
            # endpoint latitude at the same angle, with cost at most ds.
            for s1,wi1 in ((si1,wi),(sj1,wj)):
                eq_square=q_up(wi1)**2+(2*q_up(s1)+L)**2
                root=isqrt(eq_square)
                square=min(square,(ds+root+(root**2!=eq_square))**2)
            if square>worst:
                worst=square
                at=[i,j]
    return {'diameter_upper':safe_decimal(sqrt_enclosure(Q(worst,scale**2))[1],True,9),
            'maximizing_bound_cell_pair':at}



def width_directions(n):
    if n < 1:
        raise ValueError('Direction grid resolution must be positive')
    for axis in range(3):
        for a in range(-n,n+1):
            for b in range(-n,n+1):
                v=[a,b]
                v.insert(axis,n)
                yield tuple(v)


def directional_diameter(n, width, column):
    """Widths are unnormalized upper bounds for integer vectors, in grid order."""
    probes=list(width_directions(n))
    if len(probes)!=len(width) or column<0:
        raise ValueError('Complete directional cover and nonnegative length required')
    cosine=1-Q(1,2*n*n)
    largest=Q(0)
    for v,w in zip(probes,width):
        if w<0:
            raise ValueError('Negative directional width')
        squared=sum(a*a for a in v)
        largest=max(largest,(w+column*abs(v[2]))**2/squared)
    return sqrt_enclosure(largest)[1]/cosine


def design(material,S0,b0,omega0,width0,length0,D0):
    from geometry_f9f458c8_circle_chord import box, join, outward, step_primitive
    L,k=iv.pi/3,box(Q(1,2))
    S,b,omega,w,ell,D=map(box,(S0,b0,omega0,width0,length0,D0))
    m=S+b/2
    c=(iv.sin(L-k*S)/k-(L-S))/iv.sin(L)
    held=iv.sqrt(3)*c*iv.sin(k*omega/2)
    diagonal=iv.sqrt((2*iv.sin(k*w/2)/k)**2+ell**2)
    ws=[step_primitive(u,S,b)[0] for u in material]
    dx=L/(len(material)-1)
    beta=(L-join(dx*sum(ws[:-1],box(0)),dx*sum(ws[1:],box(0)))-k*m)/(L-m)
    if not ((S-(w+omega)/2).a>0 and (S+b).b<L.a and held.a>D.b/10
            and diagonal.a>D.b/5 and beta.a>0):
        raise ArithmeticError('Scalar design gates failed')
    return {name:outward(x) for name,x in {
        'sweep_margin':S-(w+omega)/2,'diagonal':diagonal,'H_over_D':diagonal/D,
        'uniform_center_lower_expression':c,'uniform_held_lower_expression':held,
        'uniform_held_over_D_expression':held/D,'universal_beta_upper_expression':(L-k*m)/(L-m),
        'actual_complete_seed_beta':beta}.items()}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cells',type=int,default=48)
    ap.add_argument('--core-nodes',type=int,default=1024)
    ap.add_argument('--widths',type=Path,help='JSON with grid_order n and unnormalized certified rational upper widths; see R111')
    ap.add_argument('--column',type=Q,default=Q(0),help='Additional axial length for --widths')
    args=ap.parse_args()
    if args.widths:
        data=json.loads(args.widths.read_bytes(),parse_float=Q)
        upper=directional_diameter(data['grid_order'],list(map(Q,data['width_upper'])),args.column)
        print(json.dumps(dict(diameter_upper=safe_decimal(upper,True),input_widths_user_supplied=True)))
        return
    if args.cells<1 or args.core_nodes<16:
        raise ValueError('positive spatial boxes and at least 16 core boxes needed')
    for path,sha in ((PROFILE,'e86bbebe8ae2c5842541772f8418c791b9ab622ab7ba25abcd9ec3feff2b2dff'),
                     (SEED,'bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7'),
                     (OLD,'d966ce31e136a7c74dddad64e549d02cee5392016f8350d9b75960cc786d635e')):
        if sha256(path.read_bytes()).hexdigest()!=sha:
            raise ValueError(f'Unexpected source at {path}')
    iv.dps=50
    seed=json.loads(SEED.read_bytes())
    coeff=list(map(Q.from_float,seed['seed_normal_support_coefficients']))
    mat=chord.normal_grid(coeff,args.core_nodes)
    designD=Q(67251,25000)
    rows=[]
    for label,S,omega,w,ell in [('moderate',.535,Q(61,100),Q(45,100),Q(3,10)),
                                ('intermediate',.48,Q(5,8),Q(13,40),Q(43,100)),
                                ('long',.37,Q(67,100),Q(6,100),Q(54,100))]:
        row=design(mat,Q.from_float(S),Q.from_float(.3),omega,w,ell,designD)
        rows.append(dict(label=label,S_binary=str(Q.from_float(S)),omega=str(omega),
                         held_width=str(w),total_new_column=str(ell),**row))
    boxes=first_cycle_boxes(PROFILE,args.cells)
    geom_grid=12
    equator=[Q(710,339)*sqrt_enclosure(Q(v[0]**2+v[1]**2))[1] for v in width_directions(geom_grid)]
    cyl=directional_diameter(geom_grid,equator,Q(43,100))
    historical=json.loads(OLD.read_bytes())
    bound=Q.from_float(historical['whole_diameter_upper'])+Q(3,10)
    reach=Q(10,123)
    print(json.dumps(dict(core_nodes=args.core_nodes,source_run_sha256=seed['source_run_sha256'],
        frozen_first_cycle_r_upper='23/20',boxes_per_profile_segment=args.cells,
        total_radial_boxes=len(boxes),unordered_pair_boxes=len(boxes)*(len(boxes)+1)//2,
        first_cycle={str(ell):first_cycle_diameter(boxes,ell)
                     for ell in (Q(0),Q(3,10),Q(43,100),Q(54,100))},
        target_D=str(designD),designs=rows,
        R107_seed_cylinder_width_grid_order=geom_grid, R107_seed_cylinder_width_probe_count=len(equator),
        R107_seed_cylinder_length='43/100',R107_seed_cylinder_grid_diameter_upper=safe_decimal(cyl,True),
        R82_exact_extra_column='3/10',R82_extended_D_upper=safe_decimal(bound,True),
        R82_all_time_reach_lower=str(reach),R82_extended_reach_over_D=safe_decimal(reach/bound,False),
        new_closed_lambda1_BVP=False,bridge_tail_diameter_paid_for_new_design=False),indent=2))


if __name__=='__main__':
    main()

