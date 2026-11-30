"""Directed fourteen-label all-O(3) registration after a full spacetime correction."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path

import numpy as np


def tensor_sha(values):
    return hashlib.sha256(values.tobytes()).hexdigest()


def archive_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def angle_coefficients(k):
    # 2 cos(k*pi/6) = a + b sqrt(3), with signed integer (a,b).
    return ((2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),
            (-2,0),(0,-1),(-1,0),(0,0),(1,0),(0,1))[k%12]


def correction_caps(values):
    flat=values.ravel()
    ratios=[float(x).as_integer_ratio() for x in flat]
    base=max(b for _,b in ratios)
    dyadic=np.array([a*(base//b) for a,b in ratios],dtype=object).reshape(values.shape)
    modes=(values.shape[2]-1)//2
    clock=np.arange(values.shape[0])
    # Six equator labels and four quadrant labels on each of two inner rings.
    phases=sorted({0,2,4,6,8,10,3,9})
    scale=10**28
    root=math.isqrt(3*scale**2)
    upper=[]
    for h in (0,1):
        signs=np.ones(len(clock),dtype=object) if h else np.where(clock%2,-1,1).astype(object)
        ends=np.einsum('i,irac->rac', signs,dyadic,dtype=object,optimize=True)
        peak=0
        for k in phases:
            harmonic=[(2,0)]+[angle_coefficients(k*m) for m in range(1,modes+1)]
            harmonic += [angle_coefficients(3-k*m) for m in range(1,modes+1)]
            active=np.array(harmonic,dtype=object)
            rational,radical=np.tensordot(active.T,ends,axes=([1],[1]))
            mid=rational*scale+radical*root
            absolute=np.maximum(np.abs(mid),np.abs(mid+radical))
            peak=max(peak,int(np.max(np.sum(absolute*absolute,axis=1))))
        upper.append(Q(math.isqrt(peak)+bool(math.isqrt(peak)**2<peak),2*base*scale))
    return upper


def main():
    parser=argparse.ArgumentParser()
    for name in ('field','parent','reference'):
        parser.add_argument(name,type=Path)
    o=parser.parse_args()
    with np.load(o.parent,allow_pickle=False) as p, np.load(o.reference,allow_pickle=False) as r, np.load(o.field,allow_pickle=False) as f:
        if str(f['parent_kind'])!='complete-angular-mean-Cartesian-tensor':
            raise ValueError('this result requires the actual rich waist parent')
        ids=dict(parent_archive=archive_sha(o.parent),metric_archive=archive_sha(o.reference),
                 parent_coefficients=tensor_sha(p['c']),metric=tensor_sha(r['c']))
        if any(str(f[k])!=v for k,v in ids.items()) or not all(np.array_equal(f['roots'],x['roots']) for x in (p,r)):
            raise ValueError('different physical parent, roots or fixed metric')
        c=f['c']
        if (not bool(f['periodic']) or float(f['phase_end'])!=np.pi/3 or c.dtype!=np.float64 or
            not np.isfinite(c).all() or c.shape!=(int(f['time_degree'])+1,int(f['spans']),2*int(f['modes'])+1,3)):
            raise ValueError('foreign periodic control space')
    path=Path(__file__).with_name('3f95_short_waist_material_rigid_witness.py')
    spec=importlib.util.spec_from_file_location('material',path)
    w=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    parent=w.compute(o.parent)
    if parent['archive']!=ids['parent_archive'] or not parent['exact_D3']:
        raise ValueError('original labelled radial graph')
    # Four quadrants at height +/-H, H>1, exclude every improper
    # registration with error below sqrt(2). The six original labels
    # provide the proper lower bound. One is enough for the former bound.
    base=min(Q(parent['orthogonal_lower']),Q(1))
    e0,e1=correction_caps(c)
    low=max(Q(0),base-e0-e1)
    print(json.dumps(dict(stage='directed-complete-rich-fourteen-label-material',
                     **ids,field=tensor_sha(c),archive=archive_sha(o.field),
                     source=archive_sha(Path(__file__)),parent_proper_or_all=str(base),
                     end_displacement_upper=[str(e0),str(e1)],
                     all_E3_material_lower=str(low),
                     decimal_lower=math.nextafter(float(low),-math.inf),
                     assumes_stationary_child_points=False)),flush=True)


if __name__=='__main__':
    main()
