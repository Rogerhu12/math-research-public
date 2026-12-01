"""Enclose the actual first endpoint's diameter by subdividing only pairs of material cells that can attain it."""
from fractions import Fraction as Q
from functools import lru_cache
from heapq import heappop, heappush
from itertools import count
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    SCALE, ceiling_sqrt, midpoint_sin_cos)


def refine(body, nz, na, budget, pair=None):
    # The initial rectangles include both poles and the angular seam.
    @lru_cache(None)
    def radial(a,b):
        return body.radial(a,b)

    @lru_cache(None)
    def angular(a,b):
        return tuple(midpoint_sin_cos((a+b)/2,k,b-a) for k in range(body.maxk+1))

    @lru_cache(None)
    def ranges(cell):
        a,b,c,d=cell
        vals=body.position(radial(a,b),angular(c,d))
        return tuple((int((v.a*SCALE)//1),int(-((-v.b*SCALE)//1))) for v in vals)

    def upper(a,b):
        return sum(max(abs(l-y),abs(r-x))**2 for (l,r),(x,y) in zip(ranges(a),ranges(b)))

    def children(cell):
        a,b,c,d=cell
        if (b-a)*nz/2 >= (d-c)*na:
            m=(a+b)/2
            return (a,m,c,d),(m,b,c,d)
        m=(c+d)/2
        return (a,b,c,m),(a,b,m,d)

    lower=0
    if pair is not None:
        x,y=(body.point(*t) for t in pair)
        # Any two actual material points are within the initial body.
        bound=sum((u-v).sq().a for u,v in zip(x,y))
        lower=int((bound*SCALE*SCALE)//1)
    cells=[(Q(2*i,nz)-1,Q(2*(i+1),nz)-1,Q(j,na),Q(j+1,na))
           for i in range(nz) for j in range(na)]
    heap=[];serial=count()
    for i,a in enumerate(cells):
        for b in cells[:i+1]:
            v=upper(a,b)
            if v>lower:
                heappush(heap,(-v,next(serial),a,b))
    start=-heap[0][0] if heap else lower
    done=0
    while heap and done<budget:
        neg,_,a,b=heappop(heap)
        # A parent's established bound remains valid on each child.
        if a==b:
            l,r=children(a);pairs=((l,l),(l,r),(r,r))
        else:
            sa=sum((r-l)**2 for l,r in ranges(a));sb=sum((r-l)**2 for l,r in ranges(b))
            if sb>sa:a,b=b,a
            pairs=[(piece,b) for piece in children(a)]
        for c,d in pairs:
            v=min(-neg,upper(c,d))
            if v>lower:
                heappush(heap,(-v,next(serial),c,d))
        done+=1
    bound=-heap[0][0] if heap else lower
    active=[] if not heap else [[str(x) for x in z] for z in heap[0][2:]]
    return ceiling_sqrt(Q(bound,SCALE*SCALE)),dict(
        initial_upper=str(ceiling_sqrt(Q(start,SCALE*SCALE))),largest_remaining_pair=active,
        refinements=done,open_pairs=len(heap),material_cells=ranges.cache_info().misses,
        lower_squared=str(Q(lower,SCALE*SCALE)))


def signed_diameter_certificate(pair,body,c,cfg,previous_bound=None):
    from unittest.mock import patch
    import r940b_certify_two_separately_moving_projective_end_surfaces_and_their_true_chord as previous
    from scipy.spatial.distance import pdist
    from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
    X=pair[0].state(__import__('math').pi,c,False)
    ab=edges(pdist(X.X[:,0]).argmax(),len(X.X))
    labels=[previous.tag(X.labels[i]) for i in ab]
    def evaluate(initial,nz,na):
        D,rows=refine(initial,nz,na,cfg['refinements'],labels)
        if previous_bound is not None:
            rows['previous_upper_on_identical_endpoint']=str(previous_bound)
            D=min(D,previous_bound)
        return D,rows
    with patch.object(previous,'true_diameter',evaluate):
        return previous.certified(pair,body,c,cfg)
