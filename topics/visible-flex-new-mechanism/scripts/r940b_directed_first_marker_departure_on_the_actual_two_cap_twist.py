"""First nonzero physical time coefficient at the genuine singular circles of the returned B11 cap packets."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial
import numpy as np
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,DEN,ONE,ZERO
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import trig,cmul
from r940b_directed_material_displacement_upper_over_the_entire_positive_frame_trajectory import exp_neg,sqrt_bounds
from r940b_directed_marked_tetrahedron_velocity_on_the_true_first_arc import area
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import LENGTH
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import CAP,R,MARKS
from r912_displaced_circular_meridian_and_folded_sheet import TOP
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def dy(x):return F.from_float(float(x))


def ratbox(lo,hi):return Box.bounds(F(lo),F(hi))


def expo(x):
    def bounds(p):
        if p<=0:return exp_neg(-p)
        a,b=exp_neg(p)
        return 1/b,1/a
    l=F(x.a,DEN);r=F(x.b,DEN)
    return ratbox(bounds(l)[0],bounds(r)[1])


def norm_constant(l,m):
    a=F((2*l+1)*factorial(l-m),factorial(l+m));lo,hi=sqrt_bounds(a)
    native=dy(np.sqrt((2*l+1)*factorial(l-m)/factorial(l+m)))
    return ratbox(min(lo,native),max(hi,native))


def radial_values(degree,z):
    # Ordinary power coefficients of the true Legendre polynomials, in ascending order.
    L=[[F(1)],[F(0),F(1)]]
    for l in range(1,degree):
        a=[F(0)]+[(2*l+1)*c for c in L[l]]
        for i,c in enumerate(L[l-1]):a[i]-=l*c
        L.append([c/(l+1) for c in a])
    out={}
    for l in range(degree+1):
        row=L[l]
        for m in range(l+1):
            x=ZERO
            for c in row[::-1]:x=x*z+c
            out[l,m]=x
            row=[i*c for i,c in enumerate(row)][1:]
    return out


def sphere_point(x,y):
    r=Box.exact(x*x+y*y).sqrt()
    if not r.a:raise ValueError('use a nonpolar physical marker label')
    # 3.14159265358979323846264338327950288 < pi < ...289.
    lower=F(314159265358979323846264338327950288,10**35);upper=lower+F(1,10**35)
    P=ratbox(min(dy(np.pi),lower),max(dy(np.pi),upper))
    co,si=trig(r*P/dy(LENGTH))
    return si*x/r,si*y/r,-co


def shell_modes(p,centres,width,degree):
    x,y,z=p;der=radial_values(degree,z);powers=[(ONE,ZERO)]
    for _ in range(degree):powers.append(cmul(powers[-1],(x,y)))
    basis=[]
    for l in range(degree+1):
        for m in range(l+1):
            norm=norm_constant(l,m);fac=der[l,m]*norm
            basis.append(fac*powers[m][0])
            if m:basis.append(fac*powers[m][1])
    out=basis[1:]
    for c in centres:
        q=sum((v*dy(w) for v,w in zip(p,c,strict=True)),ZERO)
        # The source computes width*width before applying it to the jet.
        w=dy(width);den=ratbox(min(w*w,dy(width*width)),max(w*w,dy(width*width)))
        out.append(expo((q-1)/den))
    return out


def physical_profile(op,z):
    u=(z-dy(op.profile.lo))/dy(op.profile.width)
    if u.b<=0:return ZERO
    if u.a>=DEN:return Box.exact(dy(op.co[0]))
    u=Box(max(0,u.a),min(DEN,u.b))
    val=dy(op.co[0])*u*u*u*(10-15*u+6*u*u)
    knots=list(map(dy,op.profile.spline.t))
    B=[]
    for a,b in zip(knots[:-1],knots[1:],strict=True):
        B.append(ONE if F(u.a,DEN)>=a and F(u.b,DEN)<b else
                 ZERO if F(u.b,DEN)<a or F(u.a,DEN)>=b or a==b else Box.bounds(0,1))
    for k in (1,2,3):
        B=[(ZERO if knots[i+k]==knots[i] else (u-knots[i])*B[i]/(knots[i+k]-knots[i]))+
           (ZERO if knots[i+k+1]==knots[i+1] else (knots[i+k+1]-u)*B[i+1]/(knots[i+k+1]-knots[i+1]))
           for i in range(len(B)-1)]
    for basis,c in zip(B[3:-3],op.co[1:],strict=True):val=val+basis*dy(c)
    return val


@measured('B1_exact_first_cap_tetrahedron_coefficient_for_the_true_height_twist_and_all_cartesian_updates')
def certify(op,spatial):
    # The original body uses its own flat-ended first clock at tau=S5(t/.8).
    # It has no order-S5(t) motion. The sweep of the world center begins only after .8.
    hold=dy(.8);rad=dy(.002)
    z0=dy(TOP)+dy(CAP+R-TOP);z1=dy(TOP+(CAP+R-TOP));z=ratbox(min(z0,z1),max(z0,z1))
    directions=((F(1),F(0)),(F(0),F(1)),(-F(1),F(0)),(F(0),-F(1)),(F(3,5),F(4,5)),(-F(4,5),F(3,5)))
    pxy=[];rates=[]
    for cx,cy,k in MARKS:
        if k==4:continue
        for a,b in directions:
            x,y=dy(cx)+rad*a,dy(cy)+rad*b
            pxy.append((x,y));v=ZERO
            if op is not None:
                q=[Box.exact(x)-dy(op.origin[0]),Box.exact(y)-dy(op.origin[1]),z-dy(op.origin[2])]
                axis=list(map(dy,op.axis));h=sum((vi*ai for vi,ai in zip(q,axis,strict=True)),ZERO)
                omega_z=axis[0]*q[1]-axis[1]*q[0]
                v=v+omega_z*physical_profile(op,h)/hold**3
            n=sphere_point(x,y)
            for centres,w,d,co,gain in spatial:
                modes=shell_modes(n,centres,w,d);nn=len(modes)
                if co.shape!=(2*nn,3):raise ValueError('actual spatial coefficient count differs from the represented sphere basis')
                v=v+dy(gain)*sum((h*(dy(co[i,2])+4*dy(co[nn+i,2])) for i,h in enumerate(modes)),ZERO)
            rates.append(v)
    best=None
    for ids in combinations(range(len(pxy)),4):
        q=[pxy[i] for i in ids];c=[(-1)**j*area(*[v for l,v in enumerate(q) if j!=l]) for j in range(4)]
        total=sum((w*rates[i] for w,i in zip(c,ids,strict=True)),ZERO)
        margin=max(total.a,-total.b)
        if margin>0 and (best is None or margin>best[0]):best=(margin,ids,c,total)
    doc=dict(strict_tetrahedron_departure=best is not None,geometric_time='S5(t)',material_labels_tested=len(pxy),
             requires_true_embedded_global_images=True,global_embedding_verified_here=False,
             positive_directed_first_coefficient_does_not_bound_the_required_macro_displacement=True)
    if best is not None:
        _,ids,co,total=best;doc.update(marked_xy=[[str(p) for p in pxy[i]] for i in ids],
            cofactors=list(map(str,co)),first_determinant_interval=total.serialized())
    return doc
