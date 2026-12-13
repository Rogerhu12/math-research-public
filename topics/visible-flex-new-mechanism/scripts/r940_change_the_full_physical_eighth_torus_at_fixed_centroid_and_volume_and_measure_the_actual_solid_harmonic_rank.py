"""Deform a certified physical torus at fixed enclosed volume and centroid for all choices of the anisotropy."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt,prod
import hashlib
import json
import numpy as np
import exact_physical_moments as inertia
import exact_quintic_volume as quadrature
from closed_eighth_halfdensity import OUT as FULL_REPORT
from old_eighth_halfdensity_window import PAR,OLD,DONOR,OUT as WINDOW_REPORT

OUT='independent_time_functions_at_fixed_physical_volume_and_centroid_of_the_certified_eighth_torus.json'

def exact_rank(net,den,count,prime=65521):
    """A nonzero exact determinant of solid harmonic evaluations on true material feet."""
    old=quadrature.PRIME;quadrature.PRIME=prime
    try:
        c=quadrature.basis(0,0)
        x=quadrature.combine(quadrature.combine(net%prime,c,0),c,1)
        x=(x*pow(den%prime,-1,prime))%prime
    finally:quadrature.PRIME=old
    basis=[];sites=[];pivots=[];det=1
    for material in np.ndindex(net.shape[:2]):
        a,b,c=map(int,x[material]);norm=(a*a+b*b+c*c)%prime
        row=[1,a,b,c,(a*a-c*c)%prime,(b*b-c*c)%prime,a*b%prime,a*c%prime,b*c%prime]
        last,here=1,c
        for k in range(1,2*count+2):
            nxt=((2*k+1)*c*here-k*norm*last)*pow(k+1,-1,prime)%prime
            if k+1>=4 and (k+1)%2==0:row.append(nxt)
            last,here=here,nxt
        for k,basisrow in zip(pivots,basis):
            q=row[k];row=[(h-q*z)%prime for h,z in zip(row,basisrow)]
        k=next((j for j,v in enumerate(row) if v),None)
        if k is None:continue
        pivot=row[k];pivots.append(k);det=det*pivot%prime
        basis.append([v*pow(pivot,-1,prime)%prime for v in row]);sites.append(list(material))
        if len(basis)==count+9:break
    if len(basis)!=count+9:raise ArithmeticError('the actual material nodes did not give a complete harmonic rank witness')
    inversions=sum(pivots[i]>pivots[j] for i in range(len(pivots)) for j in range(i+1,len(pivots)))
    return dict(prime=prime,rank=len(sites),cells=sites,pivot_columns=pivots,determinant=(-1 if inversions%2 else 1)*det%prime)

def safe_sqrt(x):
    n=10**12;v=isqrt(x.numerator*n*n//x.denominator)
    return F(v+(v*v*x.denominator<x.numerator*n*n),n)

def derivative_limits(first,second,den):
    both=(first,second)
    hi=[max(int(net[:,:,j].max()) for net in both) for j in range(3)]
    lo=[min(int(net[:,:,j].min()) for net in both) for j in range(3)]
    widths=[F(b-a,den) for a,b in zip(lo,hi)]
    b=max(F(max(abs(a),abs(z)),den) for a,z in zip(lo,hi))
    def magnitude(arrays):
        return safe_sqrt(sum(F(max(max(abs(int(a[:,:,j].min())),abs(int(a[:,:,j].max()))) for a in arrays),den)**2 for j in range(3)))
    velocity=magnitude([second-first])
    tangents=[first.shape[j]*magnitude([net-np.roll(net,1,axis=j) for net in both]) for j in (0,1)]
    bv=velocity*prod(tangents)
    return dict(diameter=sum(widths),volume=prod(widths),moment_derivative=4*b*b*prod(widths)*bv)

def price(raw,limits,axes,u,radius,base_error):
    i,j=axes;v=raw[0];diagonal=[v*raw[4+k]-raw[1+k]**2 for k in range(3)]
    a=(1+u/2)**4
    margin=a*diagonal[i]-diagonal[j]
    if min(diagonal)<=0 or margin<=0:raise ArithmeticError('no interval of distinct physical central moments')
    derivative=(1+a)*limits['moment_derivative']
    width=min(F(1),margin/(2*derivative)) if derivative else F(1)
    d=limits['diameter'];D=(1+u)**4*d
    # Dimensionless inertia is unchanged by the positive common dilation.
    slope=margin/((1+u)**3*d**8)
    h0=radius**2/(4*D);area=(D+2*radius)**3/(2*radius)
    Lipschitz=F(5,3)*(D+2*h0)**2*(2*area)*(D/radius**2)**5
    c=min(h0/u,slope/Lipschitz)
    error=(1+base_error)*(1+u)**8-1
    return dict(eps_upper=str(error),anisotropy_upper=str(u),anisotropy_floor_on_plateau=str(u/2),
                blend_width=str(width),sup_mixed_moment_derivative=str(derivative),
                source_positive_moment_margin=str(margin),normalized_second_moment_slope_lower=str(slope),
                similarity_distance_per_unit_parameter=str(c),two_shapes_midpoint_distance_lower=str(c*u/2))

def deformation(k,blend,description,changed):
    """Exact diagonal affine map about the true physical centroid at (k,blend)."""
    s=F(blend);u=F(description['anisotropy_upper']);w=F(description['blend_width'])
    h=s if k==8 else 1 if k==9 else 1-s if k==10 else 0
    alpha=u*h/2
    if changed and k==9 and 0<s<w:
        x=s/w;alpha+=32*u*x**3*(1-x)**3
    a=(1+u*h)**3
    return a*(1+alpha),a/(1+alpha),a

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    full=json.loads((p/FULL_REPORT).read_text());old=json.loads((p/OLD).read_text())
    prior=json.loads((p/WINDOW_REPORT).read_text());r=old['remaining']['8']
    if (not full['finished'] or full['choice']!=8 or full['previous_counts']!=[316697286,7,0,30]
        or not old['finished'] or old['selected']!=8 or not r['endpoint']['valid']
        or set(r['tube']['certified_slabs'])!=set(range(435)) or r['tube']['remaining_box_counts']!=[0,0]):
        raise ValueError('different original registered physical torus')
    test=full['tests'][0]
    if (test['tolerance'],test['previous_positive'],test['new_positive'],test['remaining'],test['points'])!=('337/1024',316697286,18866,0,[]):
        raise ValueError('different whole-domain metric certificate')
    with np.load(p/PAR,allow_pickle=False) as z,np.load(p/DONOR,allow_pickle=False) as donor:
        net=z['controls'];sha=hashlib.sha256(net.tobytes()).hexdigest()
        if (sha!=str(z['world_sha256'].item()) or sha!=full['sha256'] or sha!=prior['hashes'][1] or int(z['choice'])!=8
            or len(net)!=436 or any(not np.array_equal(z[k],donor[k]) for k in ('reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product','clock'))):
            raise ValueError('incompatible physical controls, time registration or reference metric')
        first=net[9].astype(np.int64);second=net[10].astype(np.int64);den=int(z['spatial_denominator'])
        clock=z['clock'][9:11].tolist()
    del net
    cap=F(*r['endpoint']['D_rational']);radius=cap/10;old_error=F(337,1024)
    inertia.validate()
    moments=inertia.moments(first,den,diagonal=True)
    raw,widths,mod=inertia.exact_enclosed_moments(first,den,moments,diagonal=True)
    if sum(raw[4:])*raw[0]-sum(v*v for v in raw[1:4])<=0:raise ArithmeticError('invalid enclosed inertia')
    covariance=[raw[0]*raw[4+k]-raw[1+k]**2 for k in range(3)]
    order=sorted(range(3),key=covariance.__getitem__);axes=[order[-1],order[0]]
    limits=derivative_limits(first,second,den)
    grades=[price(raw,limits,axes,u,radius,old_error) for u in [F(1,2**26),F(1,2**14)]]
    if F(grades[0]['eps_upper'])>=F(329102,10**6) or F(grades[1]['eps_upper'])>=F(33,100):raise ArithmeticError('wrong common metric window')
    rank=exact_rank(first,den,8)
    results=dict(finished=True,source_sha256=sha,source_radius=str(radius),unchanged_endpoint=r['endpoint'],
                 phase=9,neighboring_clock=clock,ordered_coordinate_axes=axes,exact_moments=list(map(str,raw)),
                 directional_centroid_numerators=list(map(str,covariance)),reconstruction=mod,
                 explicit_families=grades,seventeen_solid_harmonic_columns=rank,
                 supports=[8,9,10],unit_shape_law='z/u=h/2 or h/2+32*x^3*(1-x)^3 on edge 9 for x in [0,1]')
    (o/OUT).write_text(json.dumps(results))
    for g in grades:
        M=deformation(9,F(g['blend_width'])/2,g,True)
        if prod(M)!=(1+F(g['anisotropy_upper']))**9:raise ArithmeticError('volume drift at the named midpoint')
        print('whole centered volume-preserving shape choices',float(F(g['anisotropy_upper'])),float(F(g['eps_upper'])),
              float(F(g['blend_width'])),float(F(g['two_shapes_midpoint_distance_lower'])),flush=True)
    print('actual solid harmonic moment witness',rank,flush=True)

if __name__=='__main__':main()
