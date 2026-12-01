"""Six equator labels at the two ends of the actual f105/7ea family.

Every Frenet return perturbation and vertical trace translation vanishes on the
equator. The fitted through-return overlays use their literal Cartesian endpoint
controls at the middle arclength. Rigid translations and both determinants cancel
from the three-point RMS radii used below.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib import import_module
from itertools import combinations
import json
from pathlib import Path

import numpy as np

W=import_module('3f95_short_waist_material_rigid_witness')
BASE='3f5b5e6cfbdac65ed436ddfb9581def18f80f36e547a15555e5b03e73b435dc9'
IDS=[
 ('2aed1dff85d9da763a44014b8fea83eb51f9a47490e83ed357c912c25713e47d',
  'bacd02cec08ed643d86539ab4618815d8121513c1470a9bf68645c9a8b6f50d3',
  '2319d2edac01e53db64da2144f04ce3288e03b3bfaf46f67ba240c08ae4a521d'),
 ('2319d2edac01e53db64da2144f04ce3288e03b3bfaf46f67ba240c08ae4a521d',
  'c188ef501ec05c2aad71abe26bd3622699b921b06b83ac3678bc10db37bff602',
  '17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472')]
G='b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db'


def compute(exterior, overlays):
    if sha256(exterior.read_bytes()).hexdigest()!=BASE or len(overlays)>len(IDS):
        raise ValueError('material exterior or overlay identity')
    B=W.Box
    with np.load(exterior,allow_pickle=False) as e:
        n=int(e['spans']);m=len(e['ks']);mult=int(e['equator_multiplicity'])
        if not np.array_equal(e['ks'],np.arange(1,m+1)) or mult!=3:
            raise ValueError('foreign exterior Fourier basis')
        exterior_mid=W.half_controls(e['c'].reshape(n+mult-2,1+2*m,3),n,mult)
    controls=[]
    for file,(parent,archive,_) in zip(overlays,IDS):
        if sha256(file.read_bytes()).hexdigest()!=archive:
            raise ValueError('different position archive')
        with np.load(file,allow_pickle=False) as z:
            n=int(z['spans']);m=int(z['modes'])
            if str(z['parent'])!=parent or str(z['kind'])!='outer' or str(z['g'])!=G:
                raise ValueError('different return or metric')
            c=z['c'].reshape(-1,n-1,2*m+1,3)
            controls.append([W.half_controls(c[i],n,1) for i in (0,-1)])
    rad=B('1.4816970305','1.4816970308')
    high=B('1.5858100','1.5858113');low=2*rad-high
    cs=[B(i)*Q(1,2) for i in (2,1,-1,-2,-1,1)]
    s=W.sqrtbox(B(3))*Q(1,2);sn=[B(0),s,s,B(0),-s,-s]
    def evaluation(mid,k):
        modes=(len(mid)-1)//2
        trig=[B(1)]+[cs[(j*k)%6] for j in range(1,modes+1)]+[sn[(j*k)%6] for j in range(1,modes+1)]
        return [sum(t*v for t,v in zip(trig,mid[:,a],strict=True)) for a in range(3)]
    phases=[]
    for t in (0,1):
        points=[]
        for k in range(6):
            ell=(k-t)%6
            r=high if ell%2==0 else low
            x,y,z=evaluation(exterior_mid,ell)
            out=[r*cs[k]+cs[t]*x-sn[t]*y,r*sn[k]+sn[t]*x+cs[t]*y,z]
            for pair in controls:
                out=[a+b for a,b in zip(out,evaluation(pair[t],k),strict=True)]
            points.append(out)
        phases.append(points)
    best=Q(0);selected=None
    for ids in combinations(range(6),3):
        a,b=[W.sqrtbox(W.variance([pts[i] for i in ids])) for pts in phases]
        gap=max(a.l-b.h,b.l-a.h)
        if gap>best:
            best,selected=gap,ids
    return dict(stage='actual-closed-return-three-label-rms',target=G,
                physical=IDS[len(overlays)-1][2] if overlays else IDS[0][0],
                three=selected,proper_and_improper_lower=str(best),
                lower_times_1e15=int(best*10**15))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('exterior',type=Path);p.add_argument('overlays',type=Path,nargs='*')
    o=p.parse_args()
    print(json.dumps(compute(o.exterior,o.overlays)))
