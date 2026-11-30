#!/usr/bin/env python3
"""Exercise torus full-field energy projection, transfer and nonlinear value checks before physical recovery."""
from pathlib import Path
from types import SimpleNamespace
import importlib.util
import json
import os
import tempfile
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np
HERE=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj);return obj
main=module("3f95_short_toroidal_peak_stress")
marked=module("3f95_short_toroidal_marked_positions")

class FlatReference:
    identity="analytic-cylinder-fixture-reference"
    def __call__(self,t):return np.ones((len(t),2))

def field(p,t,u):
    t=t[:,None];u=u[None,:];L=p.port.length
    h=np.sin(np.pi*t)**2
    hs=np.pi*np.sin(2*np.pi*t)/L
    hss=2*np.pi**2*np.cos(2*np.pi*t)/L**2
    r=.016*np.cos(6*u);ru=-.096*np.sin(6*u);ruu=-.576*np.cos(6*u)
    z=.011*np.cos(3*u);zu=-.033*np.sin(3*u);zuu=-.099*np.cos(3*u)
    R=1+h*r;Rs=hs*r;Z=L*t+h*z;zero=np.zeros_like(R)
    pack=lambda a,b,c:np.stack(np.broadcast_arrays(a,b,c),axis=-1)
    return [pack(R,zero,Z),pack(Rs,zero,1+hs*z),pack(h*ru,R,h*zu),pack(hss*r,zero,hss*z),
            pack(hs*ru,Rs,hs*zu),pack(h*ruu-R,2*h*ru,h*zuu)]

def run():
    test=SimpleNamespace(D=main.D,X=SimpleNamespace(field=field),green=main.green,emit=main.emit)
    p=SimpleNamespace(frozen=FlatReference(),port=SimpleNamespace(length=1.47),
                      result={"selected_field":"analytic-cylinder-fixture-position"})
    with tempfile.TemporaryDirectory() as d:
        manifest=Path(d)/"fixture.json"
        manifest.write_text(json.dumps({"s":[.7292,.75,.82,.91,1.0442]}))
        m=marked.Marked(test,p,(175,278),manifest,order=2,angles=97)
        columns=m.directions()
        if not columns or m.old<=1e-8:raise ArithmeticError("A nontrivial full-position functional was required")
        c=.075*columns[0]
        actual,signal=m.values(c)
        if not np.isfinite(signal) or np.max(abs(actual-m.start))<1e-11:
            raise ArithmeticError("The genuine displaced fixture did not change marked energy")
        print(json.dumps(dict(stage="analytic_torus_marked_physical_fixture",columns=len(columns),
            parent_signal=m.old,displaced_signal=signal,quadrature=m.resolution,
            physical_coefficient=main.D.arrsha(c))),flush=True)
if __name__=="__main__":run()
