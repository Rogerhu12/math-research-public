"""Enclose four actual tangent directions of the coherent family at one material label."""
from fractions import Fraction
from math import comb
import numpy as np
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import SCALE
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
from r938_source_level_cofactor_strain_and_all_principal_directions_on_the_coherent_material import hull,level_box,dot,mv
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box
from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import dyad
from r938_complete_outward_spatial_two_jets_in_the_three_coherent_strip_coordinates import (
    Jet,variable,image,combination,tensor)
from r938_directed_material_strain_and_two_curvature_bounds_over_a_whole_space_time_neighborhood import (
    controls,interval)
from r938_four_direction_two_time_and_alternating_material_stresses import verified_ratio


def ray_frame(label):
    """Differentiate the same cubed-sphere position used by chart(labels)."""
    axis,sign,*_=label
    ray,mid,error=material_point(tuple(label))
    bounds=[interval(hull(x-error,x+error)) for x in mid]
    grad,_=level_box(bounds)
    v=[hull(x,x) for x in ray]
    den=dot(grad,v)
    if not float(den.lo)>0:raise ArithmeticError('positive radial level derivative not separated')
    radius=Box(*bounds[axis])/v[axis]
    result=[]
    for j in range(3):
        if j==axis:continue
        m=hull(dyad(SCALE[j]),dyad(SCALE[j]))
        r_derivative=-(radius*m*grad[j])/den
        result.append([r_derivative*v[i]+(radius*m if i==j else Box(0.)) for i in range(3)])
    return bounds,result


def powers(x,n):
    vals=[Jet(1.)]
    for _ in range(n):vals.append(vals[-1]*x)
    return vals


def added_basis(bounds,quadratic_centers,linear_centers=(),linear_radius=None):
    """Exact same positions as the cubic tensor, the material quadratic cores and optional first-jet cores."""
    points=[variable(Box(*v),j) for j,v in enumerate(bounds)]
    axes=[]
    for u in points:
        x=(u+1.)*.5
        p=powers(x,3);q=powers(1.-x,3)
        axes.append([comb(3,j)*p[j]*q[3-j] for j in range(4)])
    result=[a*b*c for a in axes[0] for b in axes[1] for c in axes[2]]
    pairs=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
    def patch(center,radius):
        if not radius>0:raise ValueError('a positive physical support radius is required')
        d=[(p-float(v))/float(radius) for p,v in zip(points,center,strict=True)]
        w=(1.-sum(s.sq() for s in d)).quartic()
        return d,w
    for c in quadratic_centers:
        d,w=patch(c,1./64)
        result.extend(w*d[i]*d[j] for i,j in pairs)
    if len(linear_centers):
        for c in linear_centers:
            d,w=patch(c,linear_radius)
            result.extend(w*v for v in d)
    return result


def cubic_controls(coeff,tlo,thi):
    if len(coeff)!=4:raise ValueError('expected four geometric-time coefficients')
    a,b=dyad(tlo),dyad(thi)
    if not 0<=a<=b<=1:raise ValueError('time interval outside the complete family')
    weights=[]
    for k in range(4):
        lower=comb(3,k)*a**k*(1-b)**(3-k)
        upper=comb(3,k)*b**k*(1-a)**(3-k)
        weights.append(hull(lower,upper))
    return sum((Box(np.asarray(row,dtype=float))*h for row,h in zip(coeff,weights,strict=True)),Box(0.))


def true_world(bounds,tlo,thi,source,compact,origin,times,windows,inherited,degree_error,
               additional_labels,additional_radius,design,quadratic_centers,contraction,
               linear_centers,linear_radius):
    q=controls(times,windows,inherited,tlo,thi)
    world,_=image(bounds,tlo,thi,q,source,compact,origin,additional_labels,additional_radius,degree_error)
    if design is None:
        if len(quadratic_centers) or len(linear_centers) or contraction:
            raise ValueError('unbound physical corrections to the inherited position')
        return world
    extra=added_basis(bounds,quadratic_centers,linear_centers,linear_radius)
    value=combination(extra,cubic_controls(design,tlo,thi))
    a,b=dyad(tlo),dyad(thi)
    d=Fraction(contraction)
    scale=hull(min(1-d*a**3,1-d*b**3),max(1-d*a**3,1-d*b**3))
    return [u*scale+f for u,f in zip(world,value,strict=True)]


def certify(witness,source,compact,origin,times,windows,inherited,degree_error,*,additional_labels=(),
            additional_radius=.106,design=None,quadratic_centers=(),contraction=Fraction(0),
            linear_centers=(),linear_radius=None):
    """Source data and two jets use one coherent polynomial-integral position at all four times.

    The label and the tangent coordinate frame are frozen, while each of its four atoms
    keeps its own geometric time. A rational positive lower bound applies to every
    positive definite material tensor at this label. A zero lower bound is inconclusive.
    """
    label=tuple(witness['label'])
    bounds,material=ray_frame(label)
    atoms=witness['positive']+witness['negative']
    used=sorted({float(a['time']) for a in atoms})
    enclosed={}
    for t in used:
        world=true_world(bounds,t,t,source,compact,origin,times,windows,inherited,degree_error,
            additional_labels,additional_radius,design,quadratic_centers,contraction,linear_centers,linear_radius)
        J,_=tensor(world)
        enclosed[t]=[[interval(v) for v in mv(J,d)] for d in material]
    test=verified_ratio(witness,enclosed)
    return dict(material_label=list(label),material_strip_coordinate_box=bounds,
        geometric_times=used,physical_times=[1-t for t in used],source_frame=witness['source_frame'],
        positive=witness['positive'],negative=witness['negative'],
        true_tangent_enclosures=[dict(geometric_time=t,physical_time=1-t,tangent=enclosed[t]) for t in used],
        common_metric_lower=test,strictly_exceeds_entire_goal=(Fraction(test['ratio_lower'])>Fraction(1,1000000)),
        applies_to='This same complete position and any material tensor at the named label. '
                   'A change in any selected time field requires new true derivative enclosures.',
        qualifies_reach=False,whole_path_upper_bound=False)

def ordered_tube(one,two,t,halfwidth,source,compact,origin,times,windows,inherited,degree_error,*,
                 radius,additional_labels=(),additional_radius=.106,design=None,quadratic_centers=(),
                 contraction=Fraction(0),linear_centers=(),linear_radius=None,panels=4):
    """Integrate signed normal-ball differences without subtracting rounded neighboring positions."""
    from r938_source_level_cofactor_strain_and_all_principal_directions_on_the_coherent_material import (
        cofactor,transpose)
    from r938_enclose_the_complete_corrected_terminal_image_of_the_actual_47_change_state import root
    if not isinstance(panels,int) or panels<1:raise ValueError('at least one Taylor integration panel required')
    def locate(label,bits):return material_point(tuple(label),bits)
    r,p,ep=locate(one,256);s,q,eq=locate(two,256)
    if all(r[i]*s[j]==r[j]*s[i] for i in range(3) for j in range(i)) and dot(r,s)>0:
        return dict(same_exact_material_label=True,source=list(one),target=list(two))
    for bits in (256,512,1024,2304):
        if bits!=256:
            _,p,ep=locate(one,bits);_,q,eq=locate(two,bits)
        delta=[y-x for x,y in zip(p,q,strict=True)];scale=max(map(abs,delta))
        if 1000000*(ep+eq)<scale:break
    else:raise ArithmeticError('distinct material rays lacked a certified relative separation')
    # Divide the exact rational directional enclosure BEFORE any floating conversion.
    e=[hull((v-ep-eq)/scale,(v+ep+eq)/scale) for v in delta]
    def segment(a,b):
        boxes=[]
        for x,y in zip(p,q,strict=True):
            def at(z):
                v=(1-z)*x+z*y;err=(1-z)*ep+z*eq
                return v-err,v+err
            l0,h0=at(a);l1,h1=at(b);boxes.append(interval(hull(min(l0,l1),max(h0,h1))))
        return boxes
    phase=dyad(t);hw=dyad(halfwidth)
    if hw<0 or not 0<=phase<=1:raise ValueError('invalid requested time window')
    tlo,thi=interval(hull(max(Fraction(0),phase-hw),min(Fraction(1),phase+hw)))
    def jets(b):
        world=true_world(b,tlo,thi,source,compact,origin,times,windows,inherited,degree_error,
            additional_labels,additional_radius,design,quadratic_centers,contraction,linear_centers,linear_radius)
        J,H=tensor(world);nu,A=level_box(b)
        return J,H,nu,A
    normal=[];det=[]
    for z in (Fraction(0),Fraction(1)):
        J,_,nu,_=jets(segment(z,z));cof=cofactor(J)
        normal.append(mv(cof,nu));det.append(dot(transpose(J)[0],transpose(cof)[0]))
    U=[Box(0.) for _ in range(3)];rhs=[Box(0.),Box(0.)]
    for k in range(panels):
        a=Fraction(k,panels);b=Fraction(k+1,panels);w=b-a
        J,H,_,A=jets(segment(a,b));mid=(a+b)/2
        U=[x+hull(w,w)*v for x,v in zip(U,mv(J,e),strict=True)]
        hv=[dot(e,mv(M,e)) for M in H];level=dot(e,mv(A,e))
        for j,weight in enumerate((1-mid,mid)):
            rhs[j]=rhs[j]+(dot(normal[j],hv)-det[j]*level)*hull(w*weight,w*weight)
    u2=sum(v.sq() for v in U);rad=Fraction(radius)
    if rad<=0:raise ValueError('positive physical radius required')
    rows=[]
    for j,n in enumerate(normal):
        length=root(sum(v.sq() for v in n).clip(0.,np.inf))
        raw=[length*u2+sign*hull(2*rad,2*rad)*rhs[j] for sign in (-1,1)]
        rows.append(dict(source=list((one,two)[j]),target=list((two,one)[j]),cofactor=interval(length),
            margins=[interval(v) for v in raw],signs_satisfied=[bool(v.lo>=0 and length.lo>0) for v in raw],
            signs_violated=[bool(v.hi<0 and length.lo>0) for v in raw]))
    return dict(same_exact_material_label=False,geometric_time_interval=[tlo,thi],requested_geometric_time=t,
        rational_material_scale=str(scale),root_precision_bits=bits,normalized_material_direction=[interval(v) for v in e],
        normalized_chord_squared=interval(u2),panels=panels,actual_orders=rows,absolute_radius=str(rad),
        scope='Only this pair and time interval of the stored complete continuous position and its true derivatives.')


def endpoint_chord(one,two,t,source,compact,origin,times,windows,inherited,degree_error,*,
                   additional_labels=(),additional_radius=.106,design=None,quadratic_centers=(),
                   contraction=Fraction(0),linear_centers=(),linear_radius=None):
    from r938_enclose_the_complete_corrected_terminal_image_of_the_actual_47_change_state import root
    pts=[]
    for label in (one,two):
        bounds,_=ray_frame(tuple(label))
        world=true_world(bounds,t,t,source,compact,origin,times,windows,inherited,degree_error,
            additional_labels,additional_radius,design,quadratic_centers,contraction,linear_centers,linear_radius)
        pts.append([u.a for u in world])
    sq=sum((x-y).sq() for x,y in zip(*pts,strict=True))
    return dict(material_labels=[list(one),list(two)],geometric_time=t,physical_time=1-t,
        physical_distance=interval(root(sq.clip(0.,np.inf))))
