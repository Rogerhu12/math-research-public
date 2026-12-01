"""Directed endpoint amplitude, diameter and width on the two actual rational material surfaces."""
from fractions import Fraction as Q
from itertools import combinations,product
import numpy as np
from scipy.spatial import ConvexHull
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import squared_lower,ceiling_sqrt
from r940b_initial_diameter_from_a_closed_vertex_cycle_and_normal_ball_winding import sqrt_bracket
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940b_two_complete_positive_rational_endpoint_surfaces_and_their_native_material_jets import rational_sites


GRID=1<<36


def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def sub(a,b):return tuple(x-y for x,y in zip(a,b,strict=True))


def lower_root(x):return sqrt_bracket(x)[0]


def exact_end(model,p,sites):
    centers=[tuple(Q.from_float(float(x)) for x in c) for c in model.centres]
    widths=[Q.from_float(float(h)) for h in model.widths]
    controls=[tuple(Q.from_float(float(x)) for x in v) for v in p]
    pp=[tuple(round(GRID*x) for x in v) for v in controls]
    ext=max(max(x[i] for x in controls)-min(x[i] for x in controls) for i in range(3))
    points=[];err=Q(0)
    for s in sites:
        raw=[(1<<40)//(d+sum((a-b)**2 for a,b in zip(s,c,strict=True)))**3
             for d,c in zip(widths,centers,strict=True)]
        mass=sum(raw)
        if not mass:raise ArithmeticError('no positive lower mass for the exact endpoint packet')
        value=tuple(round(Q(sum(w*y[k] for w,y in zip(raw,pp,strict=True)),mass)) for k in range(3))
        points.append(value)
        # Missing nonnegative raw mass is less than the number of centres.
        # Its contribution to any coordinate is at most this fraction times the control range.
        err=max(err,Q(1,GRID)+len(pp)*ext/mass)
    return controls,points,ceiling_sqrt(3*err*err)


def diameter_bounds(controls,points,error):
    ds=max(dot(u,u) for a,b in combinations(controls,2) for u in (sub(a,b),))
    maximum,i,j=max((dot(v,v),i,j) for i,a in enumerate(points) for j,b in enumerate(points[:i])
                    for v in (sub(a,b),))
    return ceiling_sqrt(ds),max(Q(0),lower_root(Q(maximum,GRID*GRID))-2*error),(i,j)


def narrow_direction(x):
    X=np.asarray(x,float);h=ConvexHull(X);axes=list(h.equations[:,:3])
    axes.extend(np.linalg.eigh(np.cov(X.T))[1].T)
    return min(axes,key=lambda a:np.ptp(X@a)/np.linalg.norm(a))


def widths(controls,points,error):
    # The outer width uses one real, rationally specified direction. The inner width
    # uses a centrally symmetric hull of true material chords and its exact polar vertices.
    a=tuple(int(round(t*(1<<29))) for t in narrow_direction(controls))
    if not dot(a,a):a=(0,0,1)
    outer_direction=list(a)
    supports=[dot(a,v) for v in controls]
    upper=ceiling_sqrt((max(supports)-min(supports))**2/dot(a,a))
    P=np.asarray(points,float);directions=np.asarray(rational_sites(2),float)
    chords=set()
    for axis in directions:
        proj=P@axis;i,j=np.argmax(proj),np.argmin(proj)
        if i!=j:chords.add(tuple(sorted((int(i),int(j)))))
    v=[sub(points[i],points[j]) for i,j in sorted(chords)]
    worst=Q(0);full=False
    for a,b,c in combinations(v,3):
        bc,ca,ab=cross(b,c),cross(c,a),cross(a,b)
        det=dot(a,bc)
        if not det:continue
        full=True
        # Central symmetry allows the first sign to be +1.
        for t,s in product((-1,1),repeat=2):
            n=tuple(x+t*y+s*z for x,y,z in zip(bc,ca,ab,strict=True))
            if all(abs(dot(w,n))<=abs(det) for w in v):
                worst=max(worst,Q(dot(n,n),det*det))
    lower=max(Q(0),lower_root(1/(GRID*GRID*worst))-2*error) if full and worst else Q(0)
    return lower,upper,dict(inner_material_pairs=sorted(chords),polar_maximum_squared=str(worst),
                             outer_support_direction=outer_direction)


def certificate(model,p):
    sites=rational_sites(4)
    data=[exact_end(model,p[k],sites) for k in (0,3)]
    ds=[diameter_bounds(*a) for a in data]
    ws=[widths(*a) for a in data]
    er=sum(a[2] for a in data)
    X,Y=[np.asarray(a[1],float)/GRID for a in data]
    reg=registration(X,Y,24);parities=[]
    for z in reg['components']:
        ids=[int(v) for v in z['indices']]
        w=[Q.from_float(float(v)) for v in z['weights']];w=[v/sum(w) for v in w]
        A,B=[[[Q(v,GRID) for v in a[1][i]] for i in ids] for a in data]
        lb=max(Q(0),lower_root(squared_lower(A,B,w,z['parity']))-er)
        parities.append(dict(parity=z['parity'],lower=str(lb),site_indices=ids,
                             weights=[str(t) for t in w]))
    # Both the minimum width and diameter are 2-Lipschitz under the unregistered
    # Hausdorff distance of two compact images, even after any improper rigid motion.
    diam_gap=max(Q(0),ds[0][1]-ds[1][0],ds[1][1]-ds[0][0])/2
    width_gap=max(Q(0),ws[0][0]-ws[1][1],ws[1][0]-ws[0][1])/2
    image=max(diam_gap,width_gap)
    mat=max(image,min(Q(k['lower']) for k in parities))
    return dict(material_sphere_stereographic_level=4,rational_sites=[[str(t) for t in s] for s in sites],
        endpoint_position_errors=[str(a[2]) for a in data],initial_diameter_upper=str(ds[0][0]),
        endpoint_diameters=[dict(upper=str(u),lower=str(l),material_pair=list(pair)) for u,l,pair in ds],
        endpoint_widths=[dict(lower=str(l),upper=str(u),**info) for l,u,info in ws],
        proper_and_improper=parities,diameter_gap_lower=str(diam_gap),width_gap_lower=str(width_gap),
        material_over_whole_D_lower=str(mat/ds[0][0]),image_over_whole_D_lower=str(image/ds[0][0]),
        image_gap_is_strict=image>0,material_threshold_proved=mat>=Q(3,10)*ds[0][0])
