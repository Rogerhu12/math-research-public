"""Construct a uniformly rolling continuum of physical movies and separate its members by true volume."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json
import numpy as np
import exact_physical_moments as inertia
import actual_harmonic_period_worlds as fit
import retained_period_ellipsoid_window as window
from exact_world_perturbation import full_bound,reference_lower,ceiling_sqrt
from recovered_geometric_volume import recover,separation

OUT='a_continuum_of_distinct_geometric_volumes_with_one_common_rolling_radius_and_a_frozen_registered_metric.json'
PAR='physical_interpolation_and_common_dilation_of_the_same_two_saved_rolling_tori.npz'


def lower_root(v):
    unit=1<<40
    return F(isqrt(v.numerator*unit**2//v.denominator),unit)


def derivative_norms(n,d):
    nx,ny,_=n.shape
    def differences(a,axis):
        return a-np.roll(a,1,axis=axis)
    def maxvec(a):
        return [max(abs(int(x)),abs(int(y))) for x,y in zip(a.min(axis=(0,1)),a.max(axis=(0,1)))]
    def norm(z):
        return F(ceiling_sqrt(sum(i*i for row in z for i in row)),d)
    x=differences(n,0);y=differences(n,1)
    xx=differences(x,0);xy=differences(x,1);yy=differences(y,1)
    return (norm([maxvec(n)]),norm([[nx*i for i in maxvec(x)],[ny*i for i in maxvec(y)]]),
        norm([[nx*nx*i for i in maxvec(xx)],[nx*ny*i for i in maxvec(xy)],
              [nx*ny*i for i in maxvec(xy)],[ny*ny*i for i in maxvec(yy)]]))


def sample_polynomial(base,other,d):
    xs=[F(0),F(1,3),F(2,3),F(1)]
    volumes=[];widths=[];mods=[]
    for x in xs:
        u,v=x.numerator,x.denominator
        net=(v-u)*base+u*other
        value,width,ledger=recover(net,v*d,embedded=False)
        volumes.append(value);widths.append(width);mods.append(ledger)
    coefficients=[F(0)]*4
    for j,x in enumerate(xs):
        poly=[F(1)]
        for i,y in enumerate(xs):
            if i==j:continue
            new=[F(0)]*(len(poly)+1)
            for k,b in enumerate(poly):
                new[k]-=y*b/(x-y);new[k+1]+=b/(x-y)
            poly=new
        for k,b in enumerate(poly):coefficients[k]+=volumes[j]*b
    if any(sum(c*x**k for k,c in enumerate(coefficients))!=y for x,y in zip(xs,volumes)):
        raise ArithmeticError('different enclosed volume polynomial')
    if not volumes[0] or abs(volumes[0])==abs(volumes[-1]):raise ValueError('actual endpoint volumes failed separation')
    return coefficients,widths,mods


def independent_shape_interval(base,other,den,poly,first,delta,radius,diameter,metric_error):
    """Give a full time interval on which arbitrary continuous shape choices stay distinguishable."""
    j=9
    v0=other[j]-base[j];v1=other[j+1]-base[j+1]
    load=max(derivative_norms(v,den)[0] for v in (v0,v1))
    load_time=derivative_norms(v1-v0,den)[0]
    frame=max(derivative_norms(v,den)[1] for v in (base[j],base[j+1],other[j],other[j+1]))
    frame_time=max(derivative_norms(x[j+1]-x[j],den)[1] for x in (base,other))
    mixed=load_time*frame*frame+2*load*frame*frame_time
    leading=first*abs(poly[first])-sum(i*abs(poly[i])*delta**(i-first) for i in range(first+1,4))
    margin=(delta/2)**(first-1)*leading
    if margin<=0:raise ArithmeticError('no uniform volume derivative on the positive shape interval')
    width=min(F(1),margin/(2*mixed)) if mixed else F(1)
    area=(diameter+2*radius)**3/(2*radius)*(1+metric_error)/(1-metric_error)
    # The global scale is at least one and is common to both shape choices at this time.
    gap=min(radius/delta,margin/(5*area))
    return dict(shape_interval=[str(delta/2),str(delta)],time_edge=[j,j+1],
                monotone_blend_interval=[str(0),str(width)],knot_derivative_lower=str(margin),
                mixed_derivative_upper=str(mixed),area_upper=str(area),
                unmarked_world_distance_per_unit_shape_difference=str(gap))

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    base,_,meta,ep,cap=fit.read_worlds(p)
    receipt=json.loads((p/fit.OUT).read_text())
    earlier=json.loads((p/window.OUT).read_text())
    with np.load(p/fit.PAR,allow_pickle=False) as z:
        Y=z['controls_before_time_scale'];sha=fit.hash_net(Y)
        if (receipt['selected']!=int(z['choice']) or int(z['choice'])!=0 or not receipt['finished']
            or sha!=str(z['unscaled_world_sha256'].item()) or fit.hash_net(base)!=receipt['source_hashes'][1]
            or not all(np.array_equal(z[k],v) for k,v in meta.items())
            or tuple(map(int,[z['initial_scale_units'],z['scale_denominator'],z['scale_ramp_end']]))!=(65376,65536,5)):
            raise ValueError('different physical geometry or registration')
    donor=receipt['trials'][0];tube=donor['tube']
    if set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0] or donor['exact_volume_comparison_with_parent']!=[9,65521,57006,63185]:
        raise ValueError('missing complete rolling geometry or known volume separation')
    original,_,oldmeta,source_sha,_=fit.anchor.source_meta(p)
    if (not earlier['finished'] or earlier['parent']!=fit.hash_net(base) or source_sha!='01cb66a0c6b868c39fed42021c4d93f32742414d58bd6245b61423211671fe77'
        or not all(np.array_equal(meta[k],oldmeta[k]) for k in meta)):raise ValueError('different initial reference')
    d=int(meta['spatial_denominator']);old=F(2743,8192)
    if max(int(np.abs(Y).max()),int(np.abs(base).max()))>=1<<57:raise OverflowError('insufficient signed integer headroom for differences')
    if not (np.array_equal(base[0],Y[0]) and np.array_equal(base[-1],Y[-1])):raise ValueError('the two protected endpoints changed')
    R=F(*ep['D_rational'])/10
    U=F(earlier['period_full_domain']['full_error'])
    if R!=cap*F(2043,2048)/10 or not 0<U<1:raise ValueError('incorrect reference geometry')
    m=F(min(reference_lower(original[0])),28800*d)*lower_root((1-U)/(1+old))
    if m<=0:raise ValueError('need a positive lower tangent bound on the true full family')
    fresh=full_bound(original,Y,F(2043,2048),F(1))
    if not fresh['certified']:raise ValueError('could not enclose changed base tangents')
    del original
    active=[k for k in range(436) if not np.array_equal(Y[k],base[k])]
    slabs={j for k in active for j in (k-1,k) if 0<=j<435}
    if 9 not in active or len(slabs)!=17:raise ValueError('changed physical support')
    # Raw scales are at most one; use full interpolation and the hat of active knots on each edge.
    bounds=[F(0)]*3
    for k in active:
        norms=derivative_norms(Y[k]-base[k],d)
        bounds=list(map(max,bounds,norms))
    M=max(derivative_norms(base[k],d)[2] for k in {k for j in slabs for k in (j,j+1)})
    v,a,b=bounds[0],bounds[1]/m,(bounds[2]+bounds[1]*M/m)/(m*m)
    inertia.validate()
    similarity=inertia.compare(base[9],Y[9],d,d)
    if [similarity[k][0] for k in ('first','second')]!=[57006,63185]:
        raise ArithmeticError('the degree-24 moment calculation changed the actual knot-nine volumes')
    print('whole-domain enclosed moments under arbitrary similarities',similarity,flush=True)
    poly,widths,mods=sample_polynomial(base[9],Y[9],d)
    first=next(i for i in range(1,4) if poly[i])
    delta=F(1)
    while True:
        if 2*delta*a<F(1,2) and delta*v/R<F(1,2):
            excess=max((1+4*delta*(R*b+a))/(1-2*delta*a)**2,1/(1-delta*v/R))-1
            graded=max(1-(1-U)*(1-delta*a)**2,(1+U)*((1+excess)*(1+delta*a))**2-1)
            if (excess<F(1,2048) and graded<F(431,1000) and sum(abs(poly[i])*delta**i for i in range(1,4))<abs(poly[0]) and
                    sum(i*abs(poly[i])*delta**(i-first) for i in range(first+1,4))<first*abs(poly[first])):
                break
        delta/=2
        if delta.denominator.bit_length()>150:raise ArithmeticError('unusable exact scalar movement')
    scale=1+excess
    end0=scale**3*poly[0];end1=scale**3*sum(c*delta**i for i,c in enumerate(poly))
    # The coordinate widths of a convex interpolation are bounded by the same interpolation of the two widths.
    bound1=[scale*(u*(1-delta)+v*delta) for u,v in zip(widths[0],widths[-1])]
    sep=separation(end0,end1,[scale*x for x in widths[0]],bound1,R)
    error=max(1-(1-U)*(1-delta*a)**2,(1+U)*(scale*(1+delta*a))**2-1)
    free=independent_shape_interval(base,Y,d,poly,first,delta,R,F(*ep['D_rational']),error)
    if not 0<F(sep['absolute_volume_difference']) or not 0<delta<=1 or error>=1:raise ValueError('continuum did not meet its verified windows')
    report=dict(finished=True,inputs=[fit.hash_net(base),sha],active=active,physical_radius=str(R),reference_error=str(U),
        matrix_transfer_full=fresh,common_full_metric_error=str(error),m=str(m),base_second=str(M),perturbation=[str(x) for x in (v,a,b)],
        lambda_max=str(delta),scale_excess=str(excess),sample_knot=9,cubic=[str(x) for x in poly],first_nonconstant=first,
        CRT=mods,similarity_invariant=similarity,extreme_separation=sep,endpoint=ep,independent_time_functions=free)
    (o/OUT).write_text(json.dumps(report))
    np.savez_compressed(o/PAR,material_clock=meta['clock'],world_hashes=np.array(report['inputs']),active_knots=active,
        max_parameter=str(delta),scale_excess=str(excess),site=9)
    print('independent continuous physical shape control on the true time interval',free,flush=True)
    print('full error of the transferred rolling torus',fresh['full_error'],flush=True)
    print('new rolling family with a common registered metric and strictly monotone true volume',
        delta,float(excess),float(error),first,float(F(sep['absolute_volume_difference'])),float(F(sep['unmarked_hausdorff_lower'])),flush=True)

if __name__=='__main__':main()
