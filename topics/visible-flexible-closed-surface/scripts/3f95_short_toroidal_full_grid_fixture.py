"""Smoke-test the production full-grid position factors and coupled physical proposal before donor recovery."""
from pathlib import Path
from types import SimpleNamespace
import importlib.util
import json
import numpy as np

HERE=Path(__file__).resolve().parent

def module(name):
    s=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    x=importlib.util.module_from_spec(s);s.loader.exec_module(x);return x


def main():
    seven=module("3f95_short_toroidal_full_grid_exchange")
    peak=module("3f95_short_toroidal_peak_stress")
    sample=module("3f95_short_toroidal_marked_fixture")
    target=sample.FlatReference();target.port=SimpleNamespace(modal_cache={})
    p=SimpleNamespace(frozen=target,port=SimpleNamespace(length=1.47),
        result={"selected_field":"analytic-cylinder-fixture-position",
                "after":[{"peak":[t,u]} for t,u in ((.14,.9),(.16,1.),(.25,.3),(.3,5.3),(.18,1.6),(.22,.4))]})
    peak.X.field=sample.field
    t=np.linspace(0.,1.,31);u=2*np.pi*np.arange(73)/73
    shape=(175,278);grid=seven.physical_mesh(peak,p,t,u,shape,"nonaxisymmetric_full_circle")
    c=np.zeros(shape)
    c[89,9]=.00002;c[94,12]=-.000013
    raw=sample.field(p,t,u);extra=peak.X.eval_delta(c,p.port.length,t,u)
    vals=grid.vals(c,peak.A.K)
    error=max(float(abs(vals[k]-raw[j]-extra[k]).max()) for j,k in enumerate(peak.A.K))
    if error>2e-12 or max(grid.folded_angles)>np.pi/3+1e-14 or not np.array_equal(grid.u,u):
        raise ArithmeticError(("Full Cartesian tensor or original material angles differ",error))
    cols=seven.coupled(peak,p,shape)
    if not cols or any(q.shape!=shape or not np.isfinite(q).all() or np.max(abs(q))>2.0000001e-4 for q in cols):
        raise ArithmeticError("No finite clamped coupled displacement on the actual selected space")
    print(json.dumps(dict(stage="full_grid_and_coupled_torus_direction_fixture",original_points=[len(t),len(u)],
        shape=list(shape),two_jet_error=error,columns=len(cols),physical_coefficients=[peak.D.arrsha(a) for a in cols])),flush=True)


if __name__=="__main__":
    main()
