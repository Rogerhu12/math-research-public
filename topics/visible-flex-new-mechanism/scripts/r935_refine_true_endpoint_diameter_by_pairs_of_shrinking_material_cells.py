"""Tighten an existing exact diameter enclosure by refining pairs of true endpoint material cells."""
from fractions import Fraction as Q
from functools import lru_cache
from heapq import heappush,heappop
from itertools import count
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import midpoint_sin_cos,ceiling_sqrt,SCALE
from r935_independent_octic_endpoint_bounds_after_paired_open_reference_patches import tag
from r935_directed_endpoints_of_the_two_affine_reproducing_spherical_paths import chord_length


def improve(body,cert,labels,cfg):
    prev=Q(cert['diameter_upper']);material=Q(cert['lower_ratio'])*prev
    points=[body.point(*tag(n)) for n in labels]
    lo=chord_length(*points)[0];ticks=count();heap=[]
    @lru_cache(maxsize=None)
    def cart(cell):
        z,Z,p,P=cell;rad=body.radial(z,Z)
        trig=[midpoint_sin_cos((p+P)/2,k,P-p) for k in range(body.maxk+1)]
        out=body.position(rad,trig)
        return tuple((int(u.a*SCALE),int(u.b*SCALE)) for u in out)
    def upper(x,y):
        return sum(max(abs(a-d),abs(b-c))**2 for (a,b),(c,d) in zip(x,y))
    def span(x):return sum((b-a)**2 for a,b in x)
    def put(a,b,cap=None):
        h=upper(cart(a),cart(b));h=h if cap is None else min(h,cap)
        if h>lo**2*SCALE**2:heappush(heap,(-h,next(ticks),a,b))
    nz,ng=cfg['diameter_cover']
    cells=[(Q(2*i,nz)-1,Q(2*i+2,nz)-1,Q(j,ng),Q(j+1,ng)) for i in range(nz) for j in range(ng)]
    for i,a in enumerate(cells):
        for b in cells[:i+1]:put(a,b)
    used=0
    while heap and used<cfg['diameter_refinements']:
        value,_,a,b=heappop(heap)
        if -value<=lo**2*SCALE**2:continue
        if span(cart(a))<span(cart(b)):a,b=b,a
        z,Z,p,P=a
        if (Z-z)*nz>=(P-p)*2*ng:
            mid=(z+Z)/2;parts=[(z,mid,p,P),(mid,Z,p,P)]
        else:
            mid=(p+P)/2;parts=[(z,Z,p,mid),(z,Z,mid,P)]
        for child in parts:put(child,b,-value)
        used+=1
    D=min(prev,max(lo,ceiling_sqrt(Q(-heap[0][0],SCALE*SCALE))) if heap else lo)
    assert D>=lo and (D>0)
    return dict(cert,diameter_before_pair_refinement=str(prev),diameter_upper=str(D),diameter_material_lower=str(lo),
        diameter_pair_refinements=used,distinct_cells=cart.cache_info().currsize,
        remaining_pairs=len(heap),lower_ratio=str(material/D),
        image_gap=str(max(Q(0),(Q(cert['terminal_chord_lower'])-D)/2)))
