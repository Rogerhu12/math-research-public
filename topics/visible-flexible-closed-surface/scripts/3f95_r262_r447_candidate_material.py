"""Exact six-label all-orthogonal material witness for a selected complete R447 field."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
import json
from pathlib import Path
import numpy as np


def module(name):
    spec=spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


W=module('3f95_short_waist_material_rigid_witness')
R=module('3f95_r262_frozen_waist_metric_rank')
Box=W.Box


def run(native,candidate,*,selected=None):
    F='8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a'
    nsha=sha256(native.read_bytes()).hexdigest()
    if nsha!='ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0':
        raise ValueError('not the R452 native archive')
    with np.load(native,allow_pickle=False) as z:
        c=z['c']
        if sha256(c.tobytes()).hexdigest()!=F:raise ValueError('foreign equator')
        n0=len(z['ks']);equator=W.half_controls(c.reshape(int(z['spans'])+1,1+2*n0,3),int(z['spans']),3)
    if selected is None:
        with np.load(candidate,allow_pickle=False) as z:
            c=z['c'];span=int(z['spans']);m=int(z['modes'])
            if (float(z['basis_rotation_rate'])!=1. or float(z['phase_end'])!=np.pi/3 or
                str(z['fixed_target_refinement'].item())!='false' or
                c.shape[1:]!=(span,2*m+1,3) or not np.isfinite(c).all()):
                raise ValueError('different registered correction field')
            child=sha256(np.ascontiguousarray(c,dtype='<f8').tobytes()).hexdigest()
            if 'parent_physical' not in z or str(z['parent_physical'].item())!='0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad':
                raise ValueError('different complete native geometry')
            exact=np.vectorize(lambda v:Q(float(v)),otypes=[object])(c)
    else:
        exact=selected.controls
        if selected.rate!=1 or exact.dtype!=object or any(not isinstance(v,Q) for v in exact.flat):
            raise ValueError('expected an exact prevalidated fixed family')
        m=(exact.shape[2]-1)//2
        child=selected.original.definition['full_c_sha256']
    # q=0 and q=1 are the same periodic material point. The six
    # canonical B5 weights there are the exact Eulerian numerators /120.
    radial=sum(w*exact[:,j] for j,w in enumerate([1,26,66,26,1,0]))/120
    rad=Box('1.4816970305','1.4816970308');high=Box('1.5858100','1.5858113');low=2*rad-high
    co=[Box(v)*Q(1,2) for v in (2,1,-1,-2,-1,1)]
    s3=W.sqrtbox(Box(3))*Q(1,2)
    si=[Box(0),s3,s3,Box(0),-s3,-s3]
    def points(phase):
        mod=sum((1 if phase else (-1)**l)*v for l,v in enumerate(radial))
        pts=[]
        # The canonical endpoint may be represented by the binary pi/3.
        # |phase_exact-phase_binary|<2^-50 for both the native rotation
        # and the correction. Bound derivatives directly on this field.
        def allowance(coeffs,kmax):
            return sum((2+k)*sum(abs(v) for v in coeffs[k])+
                       ((2+k)*sum(abs(v) for v in coeffs[k+kmax]) if k else 0)
                       for k in range(kmax+1))
        err=(Q(10)+allowance(equator,n0)+allowance(mod,m))/2**49 if phase else Q()
        for j in range(6):
            a=(j-phase)%6
            rr=high if a%2==0 else low
            xyz=[rr*co[j],rr*si[j],Box(0)]
            for cc,kmax in ((equator,n0),(mod,m)):
                trig=[Box(1)]+[co[(k*a)%6] for k in range(1,kmax+1)]+[si[(k*a)%6] for k in range(1,kmax+1)]
                px,py,pz=[sum(w*q for w,q in zip(trig,cc[:,d])) for d in range(3)]
                xyz=[xyz[0]+co[phase]*px-si[phase]*py,xyz[1]+si[phase]*px+co[phase]*py,xyz[2]+pz]
            pts.append([v+Box(-err,err) for v in xyz])
        return pts
    p,q=points(0),points(1)
    best=Q();labels=None
    for trip in combinations(range(6),3):
        a,b=[W.sqrtbox(W.variance([v[i] for i in trip])) for v in (p,q)]
        curr=max(a.l-b.h,b.l-a.h)
        if curr>best:best,labels=curr,trip
    return dict(field=child,candidate_archive=sha256(candidate.read_bytes()).hexdigest(),native=F,
        all_orthogonal=True,labels=list(labels or []),material_lower=str(best),material_decimal_down=R.decimal(best),
        source=sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--exterior',required=True,type=Path);p.add_argument('--candidate',required=True,type=Path)
    a=p.parse_args();print(json.dumps(run(a.exterior,a.candidate),sort_keys=True,allow_nan=False))
