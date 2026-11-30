"""Exercise every signed guard on a true finite tensor position of a clamped circular cylinder."""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np


def fixture(solver):
    step=solver.prod.step
    br=solver.module("3f95_short_bridge")
    def baseline(t, u):
        v=np.zeros((len(t),3))
        w=np.zeros_like(v)
        v[:,2]=1.
        w[:,1]=1.
        return v,w

    class Replay:
        def __init__(self, br, ends, u):
            self.u=u

        def jets(self, seed, t, keys):
            out=[]
            for k in keys:
                a=np.zeros((len(t),len(self.u),3))
                if k==(1,0):
                    a[:,:,2]=1.
                elif k==(0,1):
                    a[:,:,1]=1.
                else:
                    raise AssertionError(k)
                out.append(a)
            return out

    field=SimpleNamespace(L=1.,nw=8,cap=.72,M=3,br=br,rp=SimpleNamespace(Replay=Replay),
                         ends=None,ref=None,seed=(1.,6),frozen=(1.,7),meta={"window":(0.,.72)})
    field.chart=SimpleNamespace(fixed_metric=lambda ref, frozen, t: np.ones((len(t),2)),
                                pair_jets=lambda br,ends,seed,t,u: baseline(t,u))
    field.desc=[(i,3*j) for j in range(4) for i in range(3) if j or i!=1]
    field.W=.0007*np.cos(.1+np.arange(7*len(field.desc)).reshape(7,-1)*.32)
    field.core=((.2,.72),2,.0003*np.sin(.3+np.arange(40).reshape(5,8)*.29))
    opt=SimpleNamespace(energy_modes=(3,6),radial_degree=4,energy_angles=51,
                        marker_angles=19,momenta=(0.,.22,-.22),minimum_violation=-1.,mark_limit=4)
    test=step.PhysicalTrials(field,opt)
    val,J=test.prepare(field.W)
    if J.shape!=(len(val),*field.W.shape) or len(test.boundaries)<2 or len(test.marked)!=4:
        raise ArithmeticError(("Incomplete actual trial fixture",val,J.shape))
    if np.max(abs(test.trial_values(field.W)-val))>2e-13:
        raise ArithmeticError("Changed fixed physical witness on an identical field")
    return dict(free_coefficients=field.W.size,shape=list(J.shape),
                marked_witnesses=len(test.marked),energy_probes=len(test.boundaries))


if __name__=="__main__":
    root=Path(__file__).resolve().parent
    spec=importlib.util.spec_from_file_location("sobolev_entry",root/"3f95_strong_99958_sobolev_continuation.py")
    solver=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(solver)
    print(json.dumps(fixture(solver)),flush=True)
