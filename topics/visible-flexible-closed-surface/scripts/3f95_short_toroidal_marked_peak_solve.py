#!/usr/bin/env python3
"""Combine the true torus peak responses with marked-energy position derivatives."""
from pathlib import Path
import argparse
import importlib.util
import json
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
HERE=Path(__file__).resolve().parent
def load(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj);return obj
peak=load("3f95_short_toroidal_peak_stress")
source=load("3f95_short_toroidal_marked_positions")

def main():
    ap=argparse.ArgumentParser(add_help=False)
    ap.add_argument("--manifest",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    o,_=ap.parse_known_args()
    original=peak.stress.integral_directions;walls=peak.constraints
    cache={}
    def positions(p,shape,inv):
        out=original(p,shape,inv)
        marked=source.Marked(peak,p,shape,o.manifest)
        cache["input"]=marked
        return out+marked.directions()
    def constrained(grids,c,dirs,obs,base,inv,bounds):
        G,rhs=walls(grids,c,dirs,obs,base,inv,bounds)
        if os.environ.get("ASTRA_TORUS_MEASURE_POLICY")=="observe":return G,rhs
        m=cache["input"]
        # This is the actual Jacobian at the full archived parent. The next
        # outer physical stage replaces it. Every scaling below uses the
        # nonlinear metric of its own full candidate, including the new tensor.
        value=m.start+np.einsum("qrc,rc->q",m.jac,c,optimize=True)
        deriv=np.einsum("qrc,rck->qk",m.jac,dirs,optimize=True)
        added=np.column_stack((deriv/m.bound,-np.ones(len(value))))
        return np.vstack((G,added)),np.r_[rhs,-value/m.bound]
    peak.stress.integral_directions=positions;peak.constraints=constrained
    try:peak.main()
    finally:
        peak.stress.integral_directions=original;peak.constraints=walls
    m=cache["input"];candidate=o.out/"accepted.npz"
    if not candidate.exists():return
    with np.load(candidate) as z:
        c=z["c"].copy()
        if str(z["target"])!=m.p.frozen.identity or str(z["base"])!=m.p.result["selected_field"]:
            raise ValueError("The selected spectrum candidate has a different physical source")
    table={}
    for a in (0.,1.,.75,.5,.25,.125):
        if a:
            tests,actual=m.values(a*c)
        else:tests,actual=m.start,m.old
        table[str(a)]=dict(held_signed=tests.tolist(),full_matrix_obstruction=actual,
                           admissible=bool(a and actual<m.bound))
    result=dict(parent=m.p.result["selected_field"],target=m.p.frozen.identity,
                candidate=peak.A.sha(candidate),candidate_coefficient=peak.D.arrsha(c),
                source=peak.A.sha(Path(__file__)),column_source=peak.A.sha(Path(source.__file__)),
                energy_source=peak.A.sha(Path(source.cylinder.__file__)),resolution=m.resolution,
                modes=list(m.mesh.modes),physical_bound=m.bound,baseline=m.old,trials=table)
    file=o.out/"marked-factors.json";file.write_text(json.dumps(result,separators=(",",":"))+"\n")
    peak.emit("nonlinear_marked_position_factors",parent=result["parent"],target=result["target"],
              baseline=m.old,candidate=result["candidate"],resolution=m.resolution,
              full_matrix_by_factor={a:z["full_matrix_obstruction"] for a,z in table.items()},
              passing=[a for a,z in table.items() if z["admissible"]],receipt=peak.A.sha(file))
if __name__=="__main__":main()
