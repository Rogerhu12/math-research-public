"""Regenerate and check one initial complete finite-clock state, without optimization.

All fitted modal arrays are produced at runtime from the public explicit
contact input and normal-profile return solve. This also supplies an honest
cold input for global metric certificates before nonlinear iterations.
"""
import argparse, hashlib, importlib.util, json
from pathlib import Path
import numpy as np
import larger_torus_finite_clock as clock
from larger_clock_normal_input import NormalClock, normal_seed


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input')
    p.add_argument('--kind',choices=['normal','jet','symmetric'],default='normal')
    p.add_argument('--ns',type=int,default=96)
    p.add_argument('--nq',type=int,default=4)
    p.add_argument('--nt',type=int,default=1)
    p.add_argument('--amplitude',type=float,default=.01)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    if a.kind=='symmetric':
        from larger_clock_symmetric_jet import SymmetricJetClock, projection_check
        projection_check()
        cls=SymmetricJetClock
    elif a.kind=='jet':
        from larger_clock_material_jet import JetClock, projection_check
        projection_check()
        cls=JetClock
    else:cls=NormalClock
    spec=importlib.util.spec_from_file_location('initial_clock_input',a.input)
    inp=importlib.util.module_from_spec(spec);spec.loader.exec_module(inp)
    g=cls(a.ns,a.nq,a.nt)
    x,identity=normal_seed(inp.model(),g,a.amplitude)
    g.pin_initial_metric(x);g.choose_mark(x);g.targets(x)
    aa,b,c,d=g.markrows()@x
    g.mark_floor=.98*np.hypot(abs(aa)-abs(b),abs(c)-abs(d))
    g.last=None
    screen=g.exchange(x)
    clock.check(g,x,x.copy(),0.)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    clock.save(a.out,g,x,a.amplitude)
    print(json.dumps(dict(kind=a.kind,input=identity,initial=g.assess(x),
                          pairScreen=screen,
                          stateSHA256=hashlib.sha256(a.out.read_bytes()).hexdigest())),flush=True)


if __name__=='__main__':main()
