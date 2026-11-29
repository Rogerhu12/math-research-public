"""Exact optional transfer of R865's paired support lower bound to the received finite axis heights."""
from bisect import bisect_right
from fractions import Fraction as Q

from r860_whole_positive_outer_collar import RB,ZTOP,pack
from r862_raw_central_curvature_and_complete_gram_boxes import cut,polygon
from r865_complete_support_boxes_and_sphere_integral import TOP_RIM


def controls(axis,a,b):
    i=min(bisect_right(axis.edges,a)-1,len(axis.slope)-1)
    l,r=axis.edges[i:i+2]
    if not l<=a<b<=r:raise ArithmeticError('unsplit original height polynomial')
    h=[axis.prefix[i]]
    for z in axis.slope[i]:h.append(h[-1]+(r-l)*axis.D*z/5)
    return polygon(h,(a-l)/(r-l),(b-l)/(r-l))


def finite_order(atlas,depth):
    if not 0<=depth<=16:raise ValueError('invalid finite order refinement')
    plus,minus=atlas.seed.ax
    if plus.r0!=minus.r0 or plus.D!=minus.D:raise ValueError('physical axis radii differ')
    knots=sorted(set(plus.edges+minus.edges))
    positive=hidden=undecided=0
    floor=Q(0)
    limits={}
    upper_peak=max(plus.prefix)
    lower_z=upper_z=upper_peak
    low_axis_top=minus.prefix[0]
    failure=None
    # At the first bend's pi/2 point the stationary radius is >= TOP_RIM
    # and height <= ZTOP-.070. The fixed upper rim and the actual origin
    # span every point with R<=RB in this lower and upper slab.
    hidden_low=ZTOP-Q(1,20);hidden_high=ZTOP*RB/TOP_RIM
    for l,r in zip(knots,knots[1:]):
        hp=controls(plus,l,r);hm=controls(minus,l,r)
        lower_z=min(lower_z,min(hp),min(hm));upper_z=max(upper_z,max(hp),max(hm))
        low_axis_top=max(low_axis_top,max(hm))
        stack=[(hp,hm,depth,l,r)]
        while stack:
            hp,hm,k,l0,r0=stack.pop()
            signed=[a-b for a,b in zip(hp,hm,strict=True)]
            if min(signed)>=0:positive+=1;continue
            if min(min(hp),min(hm))>=hidden_low and max(max(hp),max(hm))<=hidden_high:
                hidden+=1;continue
            if k:
                p0,p1=cut(hp,Q(1,2));m0,m1=cut(hm,Q(1,2));mid=(l0+r0)/2
                stack.extend(((p0,m0,k-1,l0,mid),(p1,m1,k-1,mid,r0)))
                continue
            undecided+=1;floor=min(floor,min(signed))
            if failure is None:failure=dict(rho_fraction=[pack(l0),pack(r0)],minimum_Bernstein=pack(min(signed)))
    # Record the actual upper bound for a-3b and a-b on the horizontal annulus.
    # a-b increases to R_e by the registered R862 derivative certificate.
    y_bound=max(max(a-3*b for a,b in zip(c0,c3,strict=True)) for c0,c3 in atlas.patches)
    y_bound=max(y_bound,Q(3,4)+(Q(3,4))**3)
    limits.update(visible_ordered_cells=positive,convex_hull_hidden_cells=hidden,
                  unresolved_cells=undecided,first_unresolved=failure,order_defect=pack(-floor),
                  z_min=pack(lower_z),z_max=pack(upper_z),max_high_axis_witness=pack(upper_peak),
                  low_axis_upper=pack(low_axis_top),Y_over_abs_sin_phi_upper=pack(y_bound),
                  hidden_vertical_slab=[pack(hidden_low),pack(hidden_high)])
    gates=(upper_peak>Q(9,16) and upper_z<=Q(62,100) and low_axis_top<Q(-4,10) and
           lower_z>Q(-67,100) and y_bound<Q(164,100) and plus.r0==Q(39,64))
    # Replacing an inverted, nonhidden pair by its shared mean moves each
    # point at most -floor/2. The two endpoint images have the same perturbation
    # bound. Hidden replacements change neither convex hull nor the J_p.
    bound=max(Q(0),Q(38,10**9)+floor) if gates else Q(0)
    return dict(**limits,cone_height_and_projection_gates=gates,whole_E3_lower=pack(bound),
                whole_E3_over_D_lower=pack(bound/Q(28,10)),pointwise_metric_qualified=False,
                ordered_cut_hard_closure=True,ideal_estimate_automatically_transferred=False)
