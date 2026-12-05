"""Directed short chains before any nonexpansive ambient map fixing both registered hard rims."""
from fractions import Fraction as F
import numpy as np
from flint import arb
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as donor
import r938_vary_a_positive_tensor_partition_of_ball_valued_cartesian_targets_on_the_two_complete_bounded_wide_annuli as spatial


def radial_lower(L,knots,sigma,nu):
    # In the selected x coordinate the meridian lapse is L exp(sigma+nu).
    k=list(map(lambda v:F(float(v)),[0.]*4+list(knots)+[1.]*4))
    controls=[F(0)]*4+[F(float(s))+F(float(n)) for s,n in zip(sigma,nu)]+[F(0)]*4
    if len(k)!=len(controls)+4:raise ValueError('Mismatched frozen reference')
    mean=sum((k[i+4]-k[i])*v/4 for i,v in enumerate(controls))
    return (donor.a(float(L))*donor.a(mean).exp()).lower()


def distance(x,y):
    return sum((v-w)**2 for v,w in zip(x,y)).sqrt()


def audit(W,cp,lower,r,lower_length):
    count=256
    pole=donor.Exact(cp)
    upper=[pole.point(donor.a(float(cp.cut)),2*arb.pi()*j/count) for j in range(count)]
    def nearest(v,points):
        arr=np.asarray([[float(z.mid()) for z in point] for point in points])
        return int(np.linalg.norm(arr-v,axis=1).argmin())
    target=((1-arb(1)/1000000).sqrt()*lower_length).lower()
    rr=donor.a(float(r));flat=W[0].reshape(-1,3)
    rows=[]
    for ids,_,_ in sorted(spatial.routes(W,r,12),key=lambda p:p[2])[:5]:
        xx=flat[ids];i=nearest(xx[0],lower);j=nearest(xx[-1],upper)
        points=[lower[i]]+[[donor.a(float(z)) for z in v] for v in xx[1:-1]]+[upper[j]]
        edges=[distance(p,q).upper() for p,q in zip(points,points[1:])]
        def total(delta):
            ans=arb(0)
            for k,d in enumerate(edges):
                bound=d+donor.a(delta)*(int(k>0)+int(k+1<len(edges)))
                if not bound<2*rr:return None
                ans+=2*rr*(bound/(2*rr)).asin()
            return ans.upper()
        U=total(F(0))
        lo,hi=F(0),F(1,4)
        if U is not None and U<target:
            for _ in range(36):
                mid=(lo+hi)/2
                um=total(mid)
                if um is not None and um<target:lo=mid
                else:hi=mid
        else:continue
        rows.append(dict(pinned_material_indices=ids.tolist(),interior_dyadic_positions=xx[1:-1].tolist(),
                         lower_rim_index=i,lower_rim_count=len(lower),upper_rim_index=j,upper_rim_count=count,
                         maximum_edge=str(max(edges)),chain_upper=str(U),one_ppm_lower=str(target),
                         shortfall=str((target-U).lower()),allowed_independent_displacement=str(lo),
                         tolerant_chain_upper=str(total(lo)),strict=True))
    return dict(length_lower=str(lower_length),radius_lower=str(rr),
                any_nonexpansive_hard_fixing_map=bool(rows),witnesses=rows)
