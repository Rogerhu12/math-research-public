"""Transport real fixed-metric nonlinear-disk shoulders to the R138 protected material core."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from types import CellType, FunctionType, MethodType, ModuleType, SimpleNamespace

import numpy as np

from regular_joint import solve_step
from solve import HERE, digest


SOURCE=HERE.parents[1]/"resume_transfer/material_flattened_support_core.py"
SOURCE_SHA="1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20"
def provider(lam,halfwidth=.70,transition=.25,curvature=.55):
    if digest(SOURCE)!=SOURCE_SHA:
        raise ValueError("Original R53 core source differs")
    text=SOURCE.read_text()
    gate="if self.base_mode < 3:"
    if text.count(gate)!=1:raise ValueError("Expected the original threefold-adapter lower-mode guard")
    mod=ModuleType("twofold_R53_core")
    exec(compile(text.replace(gate,"if self.base_mode < 2:"),str(SOURCE),"exec"),mod.__dict__)
    def install(obj):
        original=obj.initial.__func__
        index=original.__code__.co_freevars.index("PlanarSupportCore")
        cells=list(original.__closure__)
        reference=cells[index].cell_contents
        factory=mod.make_factory(reference,dict(homotopy=lam,halfwidth=halfwidth,transition=transition,
            target_curvature=curvature,curvature_blend=1.,arc_nodes=1024,quadrature_order=10,integration_cells=48,transition_cells=16))
        cells[index]=CellType(factory)
        bound=FunctionType(original.__code__,original.__globals__,original.__name__,original.__defaults__,tuple(cells))
        bound.__kwdefaults__=original.__kwdefaults__
        obj.initial=MethodType(bound,obj)
        def physical_statistics():
            c=obj._core
            edge=c.evaluate(np.array([0.,np.pi/2]))["F"]
            original=np.asarray(c.coefficients)
            stats=c.summary()
            ks=np.concatenate([c.evaluate(a)["kappa"] for a in np.array_split(np.linspace(0,2*np.pi,1024,endpoint=False),16)])
            test=c.evaluate(np.linspace(np.pi/2-halfwidth,np.pi/2+halfwidth,129))
            error=float(max(abs(test["kappa"]-curvature)))
            if lam==1 and error>1e-12:
                raise ValueError("Requested constant-curvature exact inlet lost in readback")
            return dict(core_kind="twofold-R53-material-protection",protection_homotopy=lam,material_halfwidth=halfwidth,
                transition_width=transition,target_curvature=curvature,core_arc_curvature_residual=error,
                actual_primary_role="primary coefficient of pre-flattening support used as Newton control",
                preflattening_support_parameters=original.tolist(),physical_core=stats,
                axis_support_gap=float(edge[0,0]-edge[1,1]),rho_sample=[float(1/ks.max()),float(1/ks.min())],
                core_source_sha256=SOURCE_SHA,core_adapter_sha256=digest(__file__),
                angular_inlet_projection={"position":obj._inlet_metrics["position"],"first":obj._inlet_metrics["first"],"second":obj._inlet_metrics["second"]})
        obj.physical_core_statistics=physical_statistics
    return install


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ["source","initial","out"]:p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--restart",type=Path);p.add_argument("--lambda-target",type=float)
    a=p.parse_args()
    meta=json.loads((a.initial/"summary.json").read_text())
    if meta["terminal_kind"]!="actual-nonlinear-regular-polar-disk":raise ValueError("Need an actual nonlinear fixed shoulder and disk")
    if a.lambda_target is not None:
        solve_step(SimpleNamespace(source=a.source,out=a.out,freeze=a.initial,restart=a.restart,modes=meta["modes"],
                    cap_modes=24,radial=12,tol=4e-6,max_nodes=3200),provider(a.lambda_target))
        return
    a.out.mkdir(parents=True,exist_ok=False)
    old=a.initial;last=0.;serial=0;budget=28
    queue=[.005,.02,.05,.10,.20,.35,.50,.70,.85,1.]
    while queue and budget:
        target=queue.pop(0);serial+=1;budget-=1
        dest=a.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--initial",a.initial,"--restart",old,
             "--out",dest,"--lambda-target",str(target)]
        result=subprocess.run(cmd)
        if result.returncode:
            if target-last<=.001:raise RuntimeError(f"No admissible protected-core joint return from {last} to {target}")
            queue[:0]=[(last+target)/2,target]
            continue
        row=json.loads((dest/"summary.json").read_text())
        if not row["solver_success"] or row["protection_homotopy"]!=target or row["peak"]!=meta["peak"]:
            raise ValueError("Accepted field lost its frozen physical metric or target core")
        old,last=dest,target
        print(json.dumps(dict(event="actual_protected_core",stage=serial,homotopy=last,
            q=row["actual_primary"],physical_gap=row["axis_support_gap"],curvature_error=row["core_arc_curvature_residual"],
            metric=row["audit"]["metric_l1"],state=row["raw_sha256"])),flush=True)
    if last!=1:raise RuntimeError("Protected core remained incomplete at "+str(last))


if __name__=="__main__":
    main()
