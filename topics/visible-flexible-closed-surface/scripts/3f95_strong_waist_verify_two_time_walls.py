"""Apply true joint-time corrections to both walls of a single registered 3-D return family."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


Y=load('3f95_strong_waist_joint_time_return')
D,C,W=Y.D,Y.C,Y.W


def physical(exterior,opening,donor,first,profile=1,turn=.65,lateral=0.,center=None,outer=None):
    raw=D.N.load_family(exterior,opening,donor,profile,turn,lateral,True)
    parent=D.Family(raw,first)
    if parent.kind!='outer':raise ValueError('expected a full spatial exterior correction')
    if center:
        parent=Y.Family(parent,center)
        if parent.kind!='center':raise ValueError('expected a joint-time inner return')
    if outer:
        parent=Y.Family(parent,outer)
        if parent.kind!='outer':raise ValueError('expected a joint-time outer return')
    return parent


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('exterior','opening','donor','first','out'):p.add_argument(k,type=Path)
    p.add_argument('--center',type=Path)
    p.add_argument('--kind',choices=('center','outer'),required=True)
    p.add_argument('--turn',type=float,default=.65);p.add_argument('--profile',type=int,default=1)
    p.add_argument('--lateral',type=float,default=0.)
    p.add_argument('--spans',type=int,default=18);p.add_argument('--modes',type=int,default=6)
    p.add_argument('--time-controls',type=int,default=5);p.add_argument('--steps',type=int,default=3)
    p.add_argument('--cg',type=int,default=130)
    o=p.parse_args()
    parent=physical(o.exterior,o.opening,o.donor,o.first,o.profile,o.turn,o.lateral,o.center)
    f=Y.solve(parent,o.out,o.kind,o.spans,o.modes,o.time_controls,o.steps,o.cg,2e-7)
    seams=C.H.H.checks(f)
    D.report('joint-time-return-complete-readback',physical=f.physical,archive=C.sha(o.out),
             parent=parent.physical,g=f.original.metric_id,material=W.material(*W.witnesses(f)),
             kind=o.kind,seams=seams,identity=f.identity)
    if seams['adjacent_position']>2e-9 or seams['arclength_first_and_all_seconds']>5e-8:
        raise ArithmeticError(('spatial seam mismatch',seams))
    C.complete(f,93,181,27 if o.kind=='center' else 31)
