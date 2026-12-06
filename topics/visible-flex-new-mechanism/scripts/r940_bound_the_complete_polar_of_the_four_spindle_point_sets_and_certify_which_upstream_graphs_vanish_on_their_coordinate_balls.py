"""Exact normal polars and support culling at the retained finite coordinate witnesses."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, lcm
from functools import reduce
from pathlib import Path
import json
import sys
import time
import numpy as np


def dot(x,y):
    return x[0]*y[0]+x[1]*y[1]+x[2]*y[2]


def cross(x,y):
    return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])


def sub(x,y):
    return tuple(a-b for a,b in zip(x,y,strict=True))


def rational(x):
    return tuple(Q(float(v)) for v in x)


def sqrt_up(x):
    q=1<<96
    a=x.numerator*q*q;b=x.denominator
    n=isqrt(a//b)
    return Q(n+(n*n*b<a),q)


def integer_band(v,b):
    vv=(*v,b);d=lcm(*(u.denominator for u in vv))
    ints=[u.numerator*(d//u.denominator) for u in vv]
    f=reduce(gcd,ints)
    return tuple(u//f for u in ints[:3]),ints[3]//f


def polar(d,lengths,r,delta,common):
    # The center's one unknown normal component enters every band with the
    # same sign. Eliminating it gives exactly the pairwise interval intersections.
    b=[(length+2*delta)**2/(2*r)+delta for length in lengths]
    rows=[integer_band(v,z+delta) for v,z in zip(d,b,strict=True)]
    if common:
        rows.extend(integer_band(sub(d[i],d[j]),b[i]+b[j]) for i,j in combinations(range(len(d)),2))
    best=Q();witness=None;feasible=0;full_rank=False
    for a,b,c in combinations(range(len(rows)),3):
        va,ba=rows[a];vb,bb=rows[b];vc,bc=rows[c]
        x=cross(vb,vc);y=cross(vc,va);z=cross(va,vb);det=dot(va,x)
        if not det:continue
        full_rank=True
        # Antipodal vertices have the same squared norm.
        for s,t in product((-1,1),repeat=2):
            n=tuple(ba*x[i]+s*bb*y[i]+t*bc*z[i] for i in range(3))
            if any(abs(dot(vi,n))>bi*abs(det) for vi,bi in rows):continue
            feasible+=1
            n2=dot(n,n)
            if n2*best.denominator>best.numerator*det**2:
                best=Q(n2,det**2)
                witness=dict(rows=[a,b,c],signs=[1,s,t],normal=[str(Q(k,det)) for k in n])
    if not full_rank or not feasible:raise ArithmeticError('The bounded normal polyhedron has no recovered vertex')
    return best,dict(farthest_squared=str(best),farthest_rounded=float(best),feasible_vertex_triples=feasible,
                     bands=len(rows),farthest=witness)


def allowance(d,lengths,r,seed,common,bisect):
    lo=seed
    ratio,base=polar(d,lengths,r,lo,common)
    if ratio>=1:raise ArithmeticError('The original matrix certificate must exclude all unit vectors in its polar')
    hi=max(2*lo,Q(1,10**7))
    while True:
        val,_=polar(d,lengths,r,hi,common)
        if val>=1:break
        lo=hi;hi*=2
    for _ in range(bisect):
        mid=(lo+hi)/2
        val,_=polar(d,lengths,r,mid,common)
        if val<1:lo=mid
        else:hi=mid
    _,last=polar(d,lengths,r,lo,common);_,other=polar(d,lengths,r,hi,common)
    return lo,dict(original=base,certified=str(lo),certified_float=float(lo),endpoint=last,
                   first_non_excluding=str(hi),non_excluding_endpoint=other)


def orthogonal(v,a):
    # This rational vector has exactly the direction of the normalized projection.
    t=dot(a,a);p=dot(a,v)
    return tuple(t*x-p*y for x,y in zip(v,a,strict=True))


def box_misses(v,a,h,delta):
    # Compare distances to both supporting planes without normalizing their normal.
    return dot(v,a)**2 > dot(a,a)*(h+delta)**2


def support_test(P,delta,cfg,src,j):
    z=P[2];groups=[]
    values=cfg['geometric_groups']
    for key in ('horizontal','tilted','depth','contact'):
        for name in values[key]:
            with np.load(src/name) as f:
                if int(f['index'])!=j:continue
                flags=[];bounds=[]
                if key=='contact':
                    for k,(center,raw,w,co) in enumerate(zip(f['center'],f['rotation'],f['widths'],f['coefficient'],strict=True)):
                        if float(co)==0:continue
                        c=rational(center);v=sub(P,c);d=rational(w)
                        a=rational(raw[0]);b=orthogonal(rational(raw[1]),a);e=cross(a,b)
                        axes=(a,b,e)
                        if any(dot(aa,aa)==0 for aa in axes):raise ArithmeticError('Singular stored support frame')
                        radial=sum(dot(v,aa)**2/(dot(aa,aa)*ww**2) for aa,ww in zip(axes,d,strict=True))
                        apart=radial>(1+delta/min(d))**2 or any(box_misses(v,aa,ww,delta) for aa,ww in zip(axes,d,strict=True))
                        flags.append((k,apart))
                else:
                    if not np.any(f['coefficient']):continue
                    c=rational(f['center']);v=sub(P,c)
                    if key=='horizontal':
                        a=tuple([*rational(f['normal'])[:2],Q()]);b=(-a[1],a[0],Q())
                        limits=[[Q(float(q)) for q in row] for row in f['domains']]
                        apart=(z+delta<limits[0][0] or z-delta>limits[0][1] or
                               box_misses(v,a,Q(float(f['depth'])),delta) or
                               box_misses(v,b,max(abs(q) for q in limits[1]),delta))
                    else:
                        a=rational(f['axis']);e=orthogonal(rational(f['slope']),a);b=cross(e,a)
                        apart=any(box_misses(v,aa,Q(float(f[kk])),delta) for aa,kk in
                                  ((a,'depth'),(b,'width'),(e,'height')))
                    flags.append((0,apart))
                # The axial profile and its primitive vanish identically at z<.25.
                # Above that height an unknown gate remains a real dependency.
                moves=[int(k) for k,apart in flags if not apart]
                can_height=bool(float(f['extra_height'])) and z+delta>=Q(1,4)
                groups.append(dict(kind=key,name=name,total=len(flags),possible_spatial_moves=moves,
                                   possible_axial_move=can_height))
    return groups


def fixture():
    # A cube of half side 1/2 has farthest squared norm 3/4.
    row=[(Q(1),Q(0),Q(0)),(Q(0),Q(1),Q(0)),(Q(0),Q(0),Q(1))]
    m,_=polar(row,[Q(1)]*3,Q(1),Q(0),False)
    if m!=Q(3,4):raise ArithmeticError(('Exact vertex fixture',m))
    m2,_=polar(row,[Q(1)]*3,Q(1),Q(0),True)
    if m2!=m:raise ArithmeticError('At delta=0 common-source rows must be redundant')


def main(cfg,src,out):
    tic=time.perf_counter();fixture();results=[]
    for index in cfg['anchors']:
        path=src/f'rational-position-only-rolling-obstructions-on-the-complete-spindle-area-grid-{index}.json'
        items=json.loads(path.read_text());group_results=[]
        for item in items:
            points=[item['source_definition'],*[c['target_definition'] for c in item['chords']]]
            # Upper-parent support files represent the upper shape. A reflected
            # point is returned to that exact parent before any support comparison.
            pos=[tuple(Q(float.fromhex(x)) for x in p['position']) for p in points]
            dirs=[sub(p,pos[0]) for p in pos[1:]];lengths=[sqrt_up(dot(d,d)) for d in dirs]
            r=Q(item['radius']);seed=Q(item['point_uncertainty'])
            lo,ordinary=allowance(dirs,lengths,r,seed,False,cfg['bisections'])
            bigger,improved=allowance(dirs,lengths,r,lo,True,cfg['bisections'])
            traces=[]
            for p,row in zip(pos,points,strict=True):
                if row['reflected']:p=(p[0],p[1],-p[2])
                traces.append(support_test(p,bigger,cfg,src,index))
            counts=[sum(len(g['possible_spatial_moves'])+g['possible_axial_move'] for g in line) for line in traces]
            result=dict(source=item['source'],source_and_targets=points,ordinary=ordinary,shared_source=improved,
                        original_point_error=str(seed),possible_later_maps_per_point=counts,support_traces=traces)
            group_results.append(result)
            print('REGISTERED_RATIONAL_NORMAL_POLAR',json.dumps(dict(index=index,source=item['source'],points=len(points),
                  original=float(seed),ordinary=float(lo),shared_source=float(bigger),ratio_at_original=ordinary['original']['farthest_rounded'],
                  competing_suffix_maps=counts)),flush=True)
        (out/f'exact-normal-polars-and-rigorous-suffix-support-identities-{index}.json').write_text(json.dumps(group_results,allow_nan=False))
        results.append(dict(index=index,positions=sum(len(row['source_and_targets']) for row in group_results),
                            max_coordinate_error=max(row['shared_source']['certified_float'] for row in group_results)))
    (out/'summary.json').write_text(json.dumps(dict(cases=results,elapsed_seconds=time.perf_counter()-tic),allow_nan=False))

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
