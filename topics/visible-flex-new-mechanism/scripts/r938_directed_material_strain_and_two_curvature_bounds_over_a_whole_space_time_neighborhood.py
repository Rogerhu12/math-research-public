"""Directed tests of an entire space-time neighborhood of an observed material point on the actual coherent sphere."""
from fractions import Fraction as Q
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,sm
from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import dyad
from r938_source_level_cofactor_strain_and_all_principal_directions_on_the_coherent_material import (
    hull,level_box,invariants)
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
from r938_complete_outward_spatial_two_jets_in_the_three_coherent_strip_coordinates import image,tensor

def piece(times,control,a,b):
    # Split at the original actual geometric time nodes. These are the current S5
    # node weights, independent of the additional even/odd compact time bubbles.
    knots=list(map(dyad,times));out=[]
    for k,(l,r) in enumerate(zip(knots[:-1],knots[1:])):
        if r<a or b<l:continue
        if l>=r:raise ValueError('geometric nodes are not strictly increasing')
        w=sm(hull((max(l,a)-l)/(r-l),(min(r,b)-l)/(r-l)))
        out.append(Box(control[k])+(Box(control[k+1])-Box(control[k]))*w)
    if not out:raise ValueError('time has left the loaded family')
    return Box(np.minimum.reduce([u.lo for u in out]),np.maximum.reduce([u.hi for u in out]))

def controls(times,windows,control,lo,hi):
    a,b=dyad(lo),dyad(hi)
    if len(control)!=len(times)+2*len(windows):raise ValueError('time node/bubble coefficient count differs')
    c=piece(times,control,a,b);n=len(times)
    for k,(z,hw) in enumerate(windows):
        z=dyad(z);hw=dyad(hw)
        x=hull((a-z)/hw,(b-z)/hw);p=(1.-x.sq()).clip(0.,1.);v=p.sq()*p
        c=c+v*Box(control[n+2*k])+x*v*Box(control[n+2*k+1])
    return c

def interval(z):
    l=float(z.lo);h=float(z.hi)
    if not np.isfinite([l,h]).all() or l>h:raise ArithmeticError('a physical enclosure is not finite and ordered')
    return [l,h]

def inspect(ambient,label,phase,times,windows,q,degree_error,space_radius,time_radius):
    _,p,ep=material_point(tuple(label))
    spatial=dyad(space_radius);temporal=dyad(time_radius);t=dyad(phase)
    # The selected center is a true labelled point. Also include every point of
    # the actual implicit material surface inside this rectangular neighborhood.
    raw=[hull(c-ep-spatial,c+ep+spatial) for c in p]
    bounds=[interval(z) for z in raw]
    tbox=hull(max(Q(0),t-temporal),min(Q(1),t+temporal))
    lo,hi=interval(tbox);qbox=controls(times,windows,q,lo,hi)
    world,ref=image(bounds,lo,hi,qbox,ambient.source,ambient.compact,ambient.origin,
                    ambient.additional_labels,ambient.radius,degree_error)
    J,H=tensor(world);J0,_=tensor(ref);n,A=level_box(bounds)
    # Use exact decimal target Gram and physical radius, rounded out once.
    rows=invariants(J,H,J0,n,A,hull(Q(41,500),Q(41,500)),
                    hull(Q(999999,1000000),Q(999999,1000000)),
                    hull(Q(1000001,1000000),Q(1000001,1000000)))
    ci=interval(rows['immersion_squared'])
    tests={name:[interval(pair[0]),interval(pair[1])] for name,pair in rows.items() if name!='immersion_squared'}
    status={name:('satisfied on the full box' if min(w[0] for w in pair)>=0 else
        'violated throughout the box' if min(w[1] for w in pair)<0 else 'undecided') for name,pair in tests.items()}
    return dict(actual_material_label=list(label),solver_geometric_time=float(phase),
        strip_coordinate_box=bounds,geometric_time_interval=[lo,hi],
        contains_a_true_labelled_level_point_at_the_requested_time=True,
        coherent_position=[interval(v.a) for v in world],
        cofactor_normal_square=ci,immersion_proved=ci[0]>0,
        material_plane_trace_and_minor=tests,conclusions_per_pair=status,
        meaning='A strict negative upper endpoint proves failure of that one source restriction on this occupied cell. '
        'The two strain rows use the stated relative-operator band. The curvature conclusions require immersion. '
        'An undecided enclosure or an unchecked material partner is not a positive geometric conclusion.',
        whole_surface_or_path_verified=False)

def ordered_partner(ambient,one,two,phase,times,windows,q,degree_error,time_radius,panels=4):
    from r938_source_level_cofactor_strain_and_all_principal_directions_on_the_coherent_material import (
        cofactor,mv,dot,transpose)
    from r938_enclose_the_complete_corrected_terminal_image_of_the_actual_47_change_state import root
    rays=[];P=[];mid=[]
    for label in (one,two):
        ray,p,ep=material_point(tuple(label));rays.append(ray);mid.append(p)
        P.append([hull(c-ep,c+ep) for c in p])
    u,v=rays
    if (all(u[i]*v[j]==u[j]*v[i] for i in range(3) for j in range(i)) and
        sum(x*y for x,y in zip(u,v))>0):
        return dict(same_exact_material_ray=True,labels=[list(one),list(two)],two_point_claim=False)
    a=max(abs(y-x) for x,y in zip(*mid,strict=True))
    if a<=0:raise ArithmeticError('distinct actual rays have unresolved separation')
    t=dyad(phase);padding=dyad(time_radius)
    lo,hi=interval(hull(max(Q(0),t-padding),min(Q(1),t+padding)))
    qbox=controls(times,windows,q,lo,hi)
    def fields(m):
        bounds=[interval(z) for z in m]
        vals,_=image(bounds,lo,hi,qbox,ambient.source,ambient.compact,ambient.origin,
            ambient.additional_labels,ambient.radius,degree_error)
        J,H=tensor(vals);return J,H,*level_box(bounds)
    normals=[];dets=[]
    for pp in P:
        jac,_,n,_=fields(pp);c=cofactor(jac)
        normal=mv(c,n);det=dot(transpose(jac)[0],transpose(c)[0])
        normals.append(normal);dets.append(det)
    e=[(y-x)/hull(a,a) for x,y in zip(*P,strict=True)]
    avg=[Box(0.)]*3;projections=[Box(0.),Box(0.)]
    for k in range(panels):
        first=Q(k,panels);last=Q(k+1,panels)
        # The true line is affine in its segment parameter. Enclose each endpoint
        # first, then its convex hull. This retains cancellation on a very short chord.
        def slab(x,y):
            def at(s):return x+(y-x)*hull(s,s)
            left=at(first);right=at(last)
            return Box(min(left.lo,right.lo),max(left.hi,right.hi))
        jac,hess,_,hf=fields([slab(x,y) for x,y in zip(*P,strict=True)])
        delta=last-first;ds=hull(delta,delta);midpoint=(first+last)/2
        avg=[x+y*ds for x,y in zip(avg,mv(jac,e),strict=True)]
        z=[dot(e,mv(mat,e)) for mat in hess];level_second=dot(e,mv(hf,e))
        for j,w in enumerate((1-midpoint,midpoint)):
            # Integral(1-s) or integral(s) on this cell is exact and nonnegative.
            projections[j]=projections[j]+(dot(normals[j],z)-dets[j]*level_second)*hull(delta*w,delta*w)
    usq=sum(v.sq() for v in avg);R=hull(Q(41,500),Q(41,500));reports=[]
    for j,(n,pr) in enumerate(zip(normals,projections,strict=True)):
        cn=root(sum(x.sq() for x in n).clip(0.,np.inf));r=[interval(cn*usq+sg*2*R*pr) for sg in (-1,1)]
        reports.append(dict(source=list((one,two)[j]),target=list((two,one)[j]),
            cofactor_normal_length=interval(cn),ratio_free_signed_ball_margins=r,
            signs_satisfied_over_the_time_interval=[b[0]>=0 and float(cn.lo)>0 for b in r],
            signs_violated_throughout_the_time_interval=[b[1]<0 and float(cn.lo)>0 for b in r]))
    return dict(labels=[list(one),list(two)],same_exact_material_ray=False,coordinate_scale=str(a),
        source_level_residual_at_both_true_rays='0',solver_geometric_time_interval=[lo,hi],
        physical_average_tangent_squared=interval(usq),segment_panels=panels,orders=reports,
        meaning='Every displayed interval uses the actual implicit roots and the full ambient space-time box. '
            'For either order each signed expression is |c| times the physical ball difference divided by the square of the fixed source-coordinate scale. '
            'It classifies only this labelled pair during this time interval.',whole_surface_or_path_verified=False)
