"""Refine a true closed finite-wing family on its complementary return bands."""
import argparse
from pathlib import Path
from importlib import import_module
import json

F=import_module('3f95_strong_waist_finite_wing_closed_return')
D=import_module('3f95_strong_waist_constrained_return_direct')


def run(o):
    family=F.Family(o.world,o.foot,o.exterior,.82,1.)
    for previous in o.previous:
        family=D.Family(family,previous)
    result=D.solve(family,o.out,o.kind,o.spans,o.modes,o.phases,o.steps,o.reg)
    print(json.dumps(dict(stage='closed-finite-wing-return-child',parent=family.physical,field=result.physical,
        archive=D.C.sha(o.out),g=result.original.metric_id,kind=o.kind,
        material=D.W.material(*D.W.witnesses(result)))),flush=True)
    D.C.complete(result,*o.grid)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for a in ('world','foot','out'):p.add_argument(a,type=Path)
    p.add_argument('--exterior',type=Path)
    p.add_argument('--previous',type=Path,nargs='*',default=[])
    p.add_argument('--kind',choices=['outer','center'],default='outer')
    p.add_argument('--spans',type=int,default=14)
    p.add_argument('--modes',type=int,default=5)
    p.add_argument('--phases',type=int,default=5)
    p.add_argument('--steps',type=int,default=5)
    p.add_argument('--reg',type=float,default=2e-7)
    p.add_argument('--grid',type=int,nargs=3,default=[53,103,13])
    run(p.parse_args())
