"""All-orthogonal material lower bound using the actual six equatorial labels of a two-band field."""
import argparse
import hashlib
import importlib.util
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    val=importlib.util.module_from_spec(spec);spec.loader.exec_module(val);return val


W=module('3f95_short_waist_material_rigid_witness')


def verify(path):
    with np.load(path,allow_pickle=False) as f:
        assert str(f['physics'])=='8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42'
        assert str(f['target'])=='R395-original-angular-mean-and-original-inner-marks' and str(f['radial'])=='clamped-two-bands'
        c=f['c'];n=int(f['spans']);ks=f['ks'];m=len(ks)
        assert n%2==0 and int(f['equator_multiplicity'])==3 and np.array_equal(ks,np.arange(1,m+1))
        ctrl=c.reshape(2,n+1,2*m+1,3);assert np.isfinite(ctrl).all()
        a=W.half_controls(ctrl[0],n,3)
    # The outer equator has exact material arclength fraction 1/2 by upper/lower reflection.
    # It lies beyond r=1.44, so its rolled correction is identically zero.
    hi=W.Box('1.5858100','1.5858113');lo=2*W.Box('1.4816970305','1.4816970308')-hi
    cs=[W.Box(i)*Q(1,2) for i in (2,1,-1,-2,-1,1)]
    d=W.sqrtbox(W.Box(3))*Q(1,2);ss=[W.Box(0),d,d,W.Box(0),-d,-d];sets=[]
    for h in (0,1):
        pts=[]
        for i in range(6):
            t=(i-h)%6;r=hi if t%2==0 else lo
            phi=[W.Box(1)]+[cs[int(k)*t%6] for k in ks]+[ss[int(k)*t%6] for k in ks]
            x,y,z=[sum(b*v for b,v in zip(phi,a[:,j],strict=True)) for j in range(3)]
            pts.append([r*cs[i]+cs[h]*x-ss[h]*y,r*ss[i]+ss[h]*x+cs[h]*y,z])
        sets.append(pts)
    lower=Q(0)
    for ids in itertools.combinations(range(6),3):
        x,y=[W.sqrtbox(W.variance([pts[i] for i in ids])) for pts in sets]
        lower=max(lower,x.l-y.h,y.l-x.h)
    return dict(archive=hashlib.sha256(path.read_bytes()).hexdigest(),field=hashlib.sha256(c.tobytes()).hexdigest(),
                triangle_lower=str(lower),rounded_lower=np.nextafter(float(lower),-np.inf))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);q=p.parse_args()
    print(json.dumps(verify(q.field)))
