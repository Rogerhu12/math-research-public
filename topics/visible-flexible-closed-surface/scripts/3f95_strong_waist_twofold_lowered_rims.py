"""Release the common D2 shoulder separation and fit both entire return bands."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def mod(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q);return q


G=mod('3f95_strong_waist_twofold_free_contacts')
H=mod('3f95_strong_waist_twofold_meridian_steering')
W,B,M=G.W,G.B,G.M


def pair(directory):
    return [f if f.exists() else None for f in (directory/'outer.npz',directory/'inner.npz')]


class Field(H.HeightField):
    def __init__(self,shoulder,old,yaw,contact,halfchange):
        # The two original overlays were fitted before releasing the pose.
        H.W.Field.__init__(self,shoulder,*pair(old),overlays=[pair(yaw),pair(contact)])
        self.pose_height=halfchange
        self.descriptor=dict(parent=self.descriptor,parent_id=self.physical_id,half_height_change=halfchange,
            position='two-clamped-rims-rigidly-translated-before-complete-band-XYZ',meridian_smoothstep='6q^5-15q^4+10q^3',
            source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),pose_source=hashlib.sha256(Path(H.__file__).read_bytes()).hexdigest())
        self.bind()


def main():
    a=argparse.ArgumentParser()
    for key in ('shoulder','old','yaw','contact','out'):a.add_argument(key,type=Path)
    a.add_argument('--height',type=float,default=-.20);a.add_argument('--spans',type=int,default=40)
    a.add_argument('--modes',type=int,default=10);a.add_argument('--contacts',type=int,default=30)
    a.add_argument('--rad',type=int,default=43);a.add_argument('--angles',type=int,default=87)
    a.add_argument('--steps',type=int,default=16);a.add_argument('--iterations',type=int,default=160)
    a.add_argument('--curvature-target',type=float,default=2.63)
    o=a.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    f=Field(o.shoulder,o.old,o.yaw,o.contact,o.height)
    before=B.seams(f)
    if max(before)>6e-11:raise ArithmeticError('shifted rim jets')
    print(json.dumps(dict(stage='lowered-actual-parent',height=o.height,seams=before,**M.observe(f,43,89,4))),flush=True)
    for outer,name in ((True,'outer.npz'),(False,'inner.npz')):
        G.fit(f,outer,o,o.out/name)
    f.append(*pair(o.out))
    end=B.seams(f)
    if max(end)>6e-11:raise ArithmeticError('final shifted rim jets')
    print(json.dumps(dict(stage='complete-lowered-D2-contact',height=o.height,seams=end,
                          **M.observe(f,61,117,6))),flush=True)


if __name__=='__main__':main()
