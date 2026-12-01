"""Position oscillations on both real endpoints and an exact witness-displacement bound on the retained lock rays."""
from fractions import Fraction as F
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
from r938_independent_temporal_bands_for_the_physical_extrema_of_the_selected_sphere import whole_end


def lock_bounds(sites,labels):
    result=[]
    for label in sorted(labels):
        _,p,error=material_point(tuple(label),120)
        row=[]
        for site in sites:
            lo=[];hi=[]
            for mid,c,r in zip(p,site['center'],site['radii'],strict=True):
                r=F(float(r));d=abs(mid-F(float(c)))
                lo.append(max(0,d-error)/r);hi.append(min(F(1),(d+error)/r))
            b=max(F(0),1-sum(v*v for v in lo))**4
            row.extend([b,*[b*v for v in hi],*[b*hi[i]*hi[j] for i in range(3) for j in range(i,3)]])
        result.append(row)
    if not result:raise ValueError('missing retained material amplitude supports')
    return result


def endpoint_delta(before,after):
    # Subtraction is exact for the two saved binary coefficients, including the last bit.
    return [[F(float(y))-F(float(x)) for x,y in zip(a,b,strict=True)] for a,b in zip(before,after,strict=True)]


def movement(delta,groups,weights):
    coeff=[sum(map(abs,row)) for row in delta]
    w=[F(1),*[F(4096,19683)]*3,F(256,3125),F(128,3125),F(128,3125),F(256,3125),F(128,3125),F(256,3125)]
    costs=[sum(a*b for a,b in zip(coeff[k:k+10],w,strict=True)) for k in range(0,len(coeff),10)]
    total=max((sum(costs[i] for i in overlap) for overlap in groups),default=F(0))
    marked=max(sum(a*b for a,b in zip(coeff,row,strict=True)) for row in weights)
    return total,min(total,marked)


def two_endpoints(receipt,saved,reference,candidate,groups,locks):
    e0,m0=movement(endpoint_delta(reference[-1],candidate[-1]),groups,locks)
    e1,m1=movement(endpoint_delta(reference[0],candidate[0]),groups,locks)
    compact=whole_end(receipt,candidate[-1],groups)
    D=min(F(saved['diameter_upper'])+2*e0,F(compact['diameter_upper']))
    # Every registered material support stays fixed under all new angular maps. The
    # unlabelled image sees the whole physical displacement, in both directions.
    mat=max(F(saved['material_lower'])-m0-m1,F(compact['material_lower'])-m1)
    image=max(F(saved['image_lower'])-e0-e1,F(compact['image_lower'])-e1)
    return dict(diameter_upper=str(D),material_lower=str(mat),image_lower=str(image),
        compact_full_displacement=str(e0),wide_full_displacement=str(e1),
        compact_marked_displacement=str(m0),wide_marked_displacement=str(m1),
        qualified=bool(D<=F(41,50) and mat>=3*D/10 and image>0))
