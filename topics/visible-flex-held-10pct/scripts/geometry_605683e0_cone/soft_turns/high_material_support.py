"""Rebuild the genuine high-protection native field with material phase supported outside the exact window."""
import argparse
from functools import partial
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

import broad_protected as broad
import broad_transport as warm
from broad_complement_basis import reference,install as material_chart
from free_gap_protection import read
from frozen_physical_gap import more_modes
from plateau_profile import PlateauTurns
from solve import digest,write
from steep_joint import step


def old_reference(a):
    from metric_ring_test import geometry
    r,obj,flow,_,_=geometry(a.source,a.seed);u=2*np.pi*np.arange(4096)/4096
    cur=obj._core.evaluate(u);np.savez_compressed(a.ref,source=r["raw_sha256"],u=u,**{k:cur[k] for k in ("F","Ft","Ftt")})


def anchor(a):
    r,x,y,p,sc,s,_=warm.read(a.seed);g=r["frozen_core_gap"];l=r["protection_homotopy"]
    if "complement_core_anchor" in r or not r["fixed"] or not r["solver_success"] or r["true_inlet_lift"]!=1.:
        raise ValueError("Require the unaltered native low support on an accepted physical rim")
    with np.load(a.ref,allow_pickle=False) as z:
        if z["source"].item()!=r["raw_sha256"]:raise ValueError("Original 4096-angle reference belongs to another native input")
        u=z["u"].copy();expected={k:z[k].copy() for k in ("F","Ft","Ftt")}
    chart=reference(r,p,sc)
    broad.GROWTH=r["support_gap_lambda_derivative"];broad.TRANSITION=r["broad_outer_transition"]
    broad.HALFWIDTH=r["material_halfwidth"];broad.K=r["target_curvature"]
    material_chart(chart)
    class Actual(PlateauTurns):intermediate_angle=r["intermediate_cone_angle"]
    import solve
    def start(cls,port,obj,prior):
        if not np.array_equal(sc,obj.pscale):raise ValueError("Material chart starts at different physical parameter scales")
        obj.initial(p);cur=obj._core.evaluate(u)
        dif={k:float(np.max(np.linalg.norm(cur[k]-expected[k],axis=1))) for k in expected}
        if max(dif.values())>2e-10:raise ValueError("The whole planar data changed before the new shooting chart: "+repr(dif))
        ss=obj.chart(x,p[0])[0]
        if abs(ss-s).max()>3e-12:raise ValueError("The fixed physical meridian nodes changed")
        write(a.out/"warm-readback.json",dict(seed=r["raw_sha256"],points=4096,original_core_difference=dif,
              original_grid_error=float(abs(ss-s).max()),physical_gap=g,exact_old_chart=chart))
        return x,y,p
    solve.warm=start
    def attach(t,mu,controls):
        f=broad.install(t,mu,controls,fixed_gap=g)
        def add(obj):
            obj.pscale=sc.copy();obj._core_key=None;f(obj)
        return add
    def goal(q,t):return g
    a.freeze=a.seed;a.restart=a.seed;a.lam=l;a.q=r["requested_q"];a.modes=r["modes"];a.variant="r052";a.previous=None
    step(a,disk=broad.DISK,port_provider=partial(more_modes,a.modes),profile=Actual,control=tuple(r["turn_caps"]),
         profile_source=broad.PROFILE,core_builder=attach,gap_target=goal,keep_reference=True)
    out=read(a.out)
    if (out["peak"]!=r["peak"] or out["frozen_core_gap"]!=g or out["protection_homotopy"]!=l
        or out["complement_core_anchor"]!=chart):raise ValueError("Material-chart native field failed its physical readback")
    out.update(whole_old_chart_source=r["raw_sha256"],local_chart_restart_source_sha256=digest(__file__),
               parameter_normalization="physical-curvature",full_protection_refinement=False)
    write(a.out/"summary.json",out);(a.out/"controlled-ready").write_text(out["raw_sha256"]+"\n")


def work(a):
    a.out.mkdir(parents=True,exist_ok=False);seed=a.out/"anchor";ref=a.out/"old-actual-core.npz"
    base=[sys.executable,"-u",__file__,"--seed",a.seed,"--source",a.source,"--ref",ref,"--out",seed]
    subprocess.run(base+["--reference"],check=True);subprocess.run(base+["--anchor"],check=True)
    import free_gap_protection
    subprocess.run([sys.executable,"-u",free_gap_protection.__file__,"--source",a.source,"--initial",seed,
                    "--out",a.out/"branch"],check=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--ref",type=Path);p.add_argument("--reference",action="store_true");p.add_argument("--anchor",action="store_true")
    p.add_argument("--tol",type=float,default=4e-6);a=p.parse_args()
    if a.reference:old_reference(a)
    elif a.anchor:anchor(a)
    else:work(a)
