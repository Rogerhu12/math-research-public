"""Directed marked-period lower bounds under the actual post-affine and two coordinate changes."""
from fractions import Fraction as Q
from pathlib import Path
import bisect,json
import numpy as np
from flint import arb


def interpolate(t,nodes,data,den=1):
    u=Q(float(t)) if not isinstance(t,Q) else t;n=[Q(float(v)) for v in nodes]
    k=min(len(n)-2,max(0,bisect.bisect_right(n,u)-1))
    s=(u-n[k])/(n[k+1]-n[k])
    return ((1-s)*data[k].astype(object)+s*data[k+1].astype(object))/den


def arbq(v):
    return arb(v.numerator)/v.denominator


def axis(z,t):
    c=interpolate(t,z['knots'],z['coefficients'],int(z['denominator']))
    lo=1+arbq(min(Q(0),min(c.flat)))
    hi=1+arbq(max(Q(0),max(c.flat)))
    if not lo>0:raise ArithmeticError('invalid true coordinate slope')
    return (hi/lo).sqrt().upper()


def amount(z,t):
    P=matrix(z);A=interpolate(t,z['knots'],P,16*int(z['denominator']))
    D=np.array([[arbq(x)-int(i==j) for j,x in enumerate(row)] for i,row in enumerate(A)],object)
    # Symmetric row sums give a uniform absolute spectral bound by Gershgorin.
    mag=max(sum((abs(x) for x in row),arb(0)).upper() for row in D)
    if not mag<1:raise ArithmeticError('affine condition bound')
    return ((1+mag)/(1-mag)).sqrt().upper()


def matrix(z):
    den=int(z['denominator'])
    return np.einsum('ta,aij->tij',z['coefficients'],z['atom_deltas_times_sixteen'])+16*den*np.eye(3,dtype=np.int64)


def ratios(old,dist,indices):
    rows=[]
    for i,j,lo,hi in old:
        p=int(i);q=int(j);r=(arb(lo)/(dist[p]*dist[q])).lower()
        rows.append(dict(phase=[indices[p],indices[q]],energy=str(r),epsilon=str(((r-1)/(r+1)).lower())))
    return max(rows,key=lambda x:float(arb(x['epsilon']).mid())),rows


def report_actual(p,o,ts,prior,src):
    raw=prior['common_marked']['pair_eigenvalue_ratios'];indices=[0,164,315,327,332]
    A='dyadic_positive_physical_axis_profiles_of_the_jointly_selected_initial_and_later_tori.npz'
    Z='second_rotated_physical_profiles_of_the_registered_torus.npz'
    alt='alternate_rotated_coordinate_controls_for_the_other_static_target.npz'
    D='retained_signed_fractional_affinity_on_the_actual_combined_quarter_torus.npz'
    result={}
    with np.load(p/A) as a, np.load(p/Z) as b, np.load(p/alt) as c, np.load(p/D) as d:
        for obj in (a,b,c,d):
            if str(obj['source'])!=src['world']:raise ArithmeticError('different response world')
        for name,fx in [('one_coordinate_layer',lambda t:axis(a,t)),
                        ('rotated_fixed_target',lambda t:axis(a,t)*axis(b,t)),
                        ('rotated_initial_target',lambda t:axis(a,t)*axis(c,t)),
                        ('area_normalized_affine',lambda t:amount(d,t))]:
            di=[fx(ts[i]).upper() for i in indices];best,allrows=ratios(raw,di,indices)
            result[name]=dict(condition_upper=list(map(str,di)),best=best,pairs=allrows)
    with open(o/'certified_marked_energy_bounds_for_four_actual_postchanges.json','w') as f:json.dump(result,f)
    print('marked lower bounds for the four genuinely changed torus movies', {k:v['best'] for k,v in result.items()},flush=True)
    return result
