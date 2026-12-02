"""Bound cap position/support from a rim, an intrinsic distance bound and a principal-curvature bound."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1]
if (SCRIPTS/'tensor_interval_geometry.py').is_file():
    sys.path.insert(0,str(SCRIPTS))


def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as fp:
        for chunk in iter(lambda:fp.read(1<<20),b''):
            h.update(chunk)
    return h.hexdigest()


def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')


def budget(rim, length, curvature):
    iv=mp.iv
    iv.dps=60
    number=lambda v:iv.mpf(v)
    K=number(curvature); L=number(length)
    r,h,m,a,b=[number(rim[k]) for k in ('horizontal_radius_upper','absolute_z_upper',
                                           'vertical_tangent_upper','support_lower','tangential_position_upper')]
    assert 0<K and 0<L and 0<=r and 0<=h and 0<=m and m<1 and 0<=a and 0<=b
    angle=K*L
    if not angle<=iv.pi/2:
        raise ValueError('The normal and velocity estimates here require K L <= pi/2')
    sine,cosine=iv.sin(angle),iv.cos(angle)
    horizontal=iv.sqrt(1-m*m)
    if not horizontal*cosine>=m*sine:
        raise ValueError('The vertical velocity estimate needs asin(m)+K L <= pi/2')
    Z=(horizontal*(1-cosine)+m*sine)/K
    assert 0<=Z and Z<=L
    sideways=iv.sqrt(L*L-Z*Z)
    monotone=bool(h*sideways>=r*Z)
    if monotone:
        radius=iv.sqrt((r+sideways)**2+(h+Z)**2)
    else:
        # The unrestricted maximum on [0,L] is attained by displacement parallel to (r,h).
        radius=iv.sqrt(r*r+h*h)+L
    support=a*cosine-b*sine-(1-cosine)/K
    up=lambda value:math.nextafter(float(value.b),math.inf)
    down=lambda value:math.nextafter(float(value.a),-math.inf)
    return dict(cap_intrinsic_rim_distance_upper=length,cap_principal_curvature_bound=curvature,
                angle_upper=up(angle),relative_height_upper=up(Z),monotone_up_to_height_bound=monotone,
                radius_upper=up(radius),support_lower=down(support),reach_support_threshold_upper=up(1/K),
                support_test=bool(support>1/K),
                hypotheses='Cap own rim or same-position/same-normal registered rim, curvature and shortest induced-metric distance bounds on the entire cap.')


def tensor_rim(path, count, sign):
    import tensor_interval_geometry as iv
    with np.load(path) as t:
        jets=t['jets'][:,:,-1]
        odd,even=t['odd'],t['even']
        assert t['knots'][-1]>t['lift_width'] and t['knots'][-1]==t['physical_end']
    n=len(odd)
    assert jets.shape==(3,2*n+1+len(even))
    co,si=iv.trig_intervals(odd,count)
    ce,se=iv.trig_intervals(even,count)
    def coordinate(radial,angular):
        bx,by,bz=(co,si,ce) if not angular else (iv.scale(iv.neg(si),odd[:,None]),
                                                  iv.scale(co,odd[:,None]),iv.scale(iv.neg(se),even[:,None]))
        cc=jets[radial]
        xyz=[iv.linear_field(iv.exact(c[:,None]),basis) for c,basis in
             ((cc[:n],bx),(cc[n:2*n],by),(cc[2*n+1:],bz))]
        if not angular:
            xyz[2]=iv.add(xyz[2],iv.exact(cc[2*n]))
        return iv.stack(xyz,-1)
    X=coordinate(0,False); Xs=coordinate(1,False); Xtheta=coordinate(0,True)
    cross=iv.scale(iv.cross(Xtheta,Xs),sign)
    area=iv.sqrt(iv.norm2(cross))
    assert np.min(area[0])>0
    normal=iv.div(cross,(area[0][:,:,None],area[1][:,:,None]))
    def horizontal(V):
        sq=iv.add(iv.square((V[0][...,0],V[1][...,0])),iv.square((V[0][...,1],V[1][...,1])))
        return float(np.max(iv.sqrt((np.maximum(sq[0],0),sq[1]))[1]))
    z=max(float(np.max(abs(X[0][...,2]))),float(np.max(abs(X[1][...,2]))))
    a=float(np.min(iv.dot(X,normal)[0]))
    b=float(np.max(iv.sqrt(iv.norm2(iv.cross(X,normal)))[1]))
    return dict(tensor=sha(path),angular_quadrant_boxes=count,normal_sign=sign,
                horizontal_radius_upper=horizontal(X),absolute_z_upper=z,
                vertical_tangent_upper=horizontal(normal),support_lower=a,tangential_position_upper=b,
                scope='Full final rim of the supplied finite shared-jet tensor in its own frame.')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    modes=p.add_subparsers(dest='mode',required=True)
    rim=modes.add_parser('tensor-rim')
    rim.add_argument('--tensor',type=Path,required=True)
    rim.add_argument('--angular',type=int,default=1024)
    rim.add_argument('--normal-sign',type=int,choices=(-1,1),default=1)
    rim.add_argument('--out',required=True,type=Path)
    cap=modes.add_parser('cap')
    cap.add_argument('--rim',required=True,type=Path)
    cap.add_argument('--length',required=True)
    cap.add_argument('--curvature',required=True)
    cap.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    if args.mode=='tensor-rim':
        assert args.angular>=128
        out=tensor_rim(args.tensor,args.angular,args.normal_sign)
    else:
        r=json.loads(args.rim.read_text())
        out=budget(r,args.length,args.curvature)
        out['rim_sha256']=sha(args.rim)
        out['type']='conditional cap budget'
    write(args.out,out)
    print(json.dumps(out,allow_nan=False))


if __name__=='__main__':
    main()
