"""New real rim separation on the same complete R395 metric, with both form bands free."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


spec=importlib.util.spec_from_file_location('two_form_solver',Path(__file__).with_name('3f95_strong_waist_twofold_two_form_projection.py'))
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
H=S.H


def mount(shoulder,original,yaw,contacts,lowered,overlays,height,yaw_change):
    p=H.Field(shoulder,original,yaw,contacts,-.20)
    for folder in [lowered]+list(overlays):
        if not folder.is_dir():raise FileNotFoundError(folder)
        p.append(*H.pair(folder))
    if not (-.70<height<.05) or abs(yaw_change)>np.pi:
        raise ValueError('requested rim pose is outside this solver range')
    parent=p.physical_id
    p.pose_height=height
    p.rim_yaw+=yaw_change
    p.descriptor=dict(parent=p.descriptor,parent_id=parent,half_separation_shift=height,
        lower_yaw=p.rim_yaw,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        metric='R395-original-angular-mean',attachment='unchanged-original-four-analytic-normal-marks')
    p.bind()
    return p


def main():
    a=argparse.ArgumentParser()
    a.add_argument('paths',type=Path,nargs='+')
    a.add_argument('--height',type=float,default=-.30)
    a.add_argument('--yaw-change',type=float,default=0)
    a.add_argument('--spans',type=int,default=54);a.add_argument('--modes',type=int,default=14)
    a.add_argument('--rad',type=int,default=51);a.add_argument('--angles',type=int,default=107)
    a.add_argument('--steps',type=int,default=16);a.add_argument('--contacts',type=int,default=36)
    o=a.parse_args()
    if len(o.paths)<6:a.error('shoulder, original, yaw, contacts, lowered, any extra overlays, output')
    shoulder,original,yaw,contacts,lowered,*rest=o.paths
    p=mount(shoulder,original,yaw,contacts,lowered,rest[:-1],o.height,o.yaw_change)
    parent_jets=H.B.seams(p)
    if max(parent_jets)>5e-11:raise ArithmeticError('new rim jets')
    print(json.dumps(dict(stage='relocated-twofold-two-form-parent',seams=parent_jets,
                     **H.M.observe(p,43,97,3))),flush=True)
    out=rest[-1];out.mkdir(parents=True,exist_ok=True)
    for outer,name in ((True,'outer.npz'),(False,'inner.npz')):S.run(p,outer,o,out/name)
    p.append(*H.pair(out));seams=H.B.seams(p)
    if max(seams)>5e-11:raise ArithmeticError('terminal jets')
    print(json.dumps(dict(stage='relocated-twofold-two-form-terminal',seams=seams,
                     **H.M.observe(p,69,149,7))),flush=True)


if __name__=='__main__':main()
