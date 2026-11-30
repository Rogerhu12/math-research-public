"""Recover the actual mixed15 M64 post-Newton state after its 6002-point refinement request."""
from pathlib import Path

import numpy as np

from .restore import digest, option, read


def restore_mixed64(archive, repo, work, port, profile):
    archive=archive.resolve()
    inputs=archive/"accepted"
    stopped=archive/"last-full-Newton-input"
    old=archive/"last-unaccepted"
    receipt=archive/"receipt.json"
    pointer_path=stopped/"latest-unaccepted-newton-nodal.json"
    runfile=old/"run.json"
    if (digest(receipt)!="0b77dee5816961b726c9c55cca6787ec241d4f98ebdd8c55a06831296ac7a99c" or
            digest(runfile)!="f4f9755dc6700973531af3ebcdb3eb737f3dc894474249d7a36a72a445897475" or
            digest(pointer_path)!="7b32be13f962c1a4e87c43d3ab96640bef80f6b091c81d642a600f55214e42fd"):
        raise ValueError("Different source run or pending mixed15 Newton state")
    src=read(runfile)
    raw=src["raw_return"]
    pointer=read(pointer_path)
    field=stopped/pointer["file"]
    gauge=src["core_settings"]["gauge_design"]
    if (digest(field)!=pointer["sha256"] or gauge!=.007669671549324115 or raw["status"]!=1
            or src["solver_success"] or pointer["accepted_bvp"] is not False
            or pointer["original_Newton_step_accepted"] is not True or pointer["alpha"]!=1
            or src["gates"]["max_nodes"]!=6000 or src["gates"]["tol"]!=2e-7
            or read(stopped/"core.json")!=src["core_settings"] or src["physical_profile"]!=profile):
        raise ValueError("The interrupted Newton state or fixed radial profile changed")
    actual={"port":port, "chart":inputs/"chart.json", "profile":inputs/"gauge-profile.json",
            "core-config":stopped/"core.json", "core-module":repo/"topics/visible-flex-held-10pct/scripts/resume_f9f458c8_gauge/material_support_factory.py"}
    for key,p in actual.items():
        if digest(p)!=src["inputs"][str(option(src["command"],key))]:
            raise ValueError("Changed "+key)
    bounds=read(receipt)["accepted"][-1]
    prior=read(inputs/"run.json")
    if (digest(inputs/"run.json")!=bounds["run_sha256"] or not bounds["accepted"]
            or digest(inputs/prior["raw_return"]["file"])!=bounds["raw_sha256"]
            or digest(inputs/"physical.npz")!=prior["physical_sha256"]):
        raise ValueError("Changed original successful M24 anchor")
    old_source=option(src["command"],"source-topic").parent
    old_repo=Path("/home/runner/work/math-research-public/math-research-public")
    for path,expected in src["source_hashes"].items():
        pp=Path(path)
        active=repo/pp.relative_to(old_repo) if pp.is_relative_to(old_repo) else work/pp.relative_to(old_source)
        if digest(active)!=expected:
            raise ValueError("Different original source: "+path)
    if digest(old/raw["file"])!=raw["sha256"]:
        raise ValueError("Changed returned post-Newton spline")
    with np.load(field,allow_pickle=False) as checkpoint,np.load(old/raw["file"],allow_pickle=False) as z:
        if not all(np.array_equal(z[k],checkpoint[k]) for k in ("x","y","p","pscale")):
            raise ValueError("Returned post-Newton state differs from the checkpoint")
        if (z["y"].shape!=(193,2415) or z["p"].shape!=(64,) or z["pscale"].shape!=(63,)
                or not np.array_equal(z["p"],raw["parameters"]) or not np.array_equal(z["pscale"],src["parameter_scales"])):
            raise ValueError("Different complete M64 control coordinates")
        r=z["rms"]
        tol=src["gates"]["tol"]
        requested=len(z["x"])+int(np.sum((r>tol)&(r<100*tol)))+2*int(np.sum(r>=100*tol))
        if requested!=6002 or np.max(r)!=raw["rms"]:
            raise ValueError("Different original mesh request")
    proof=dict(archive=15338811444,strict_M24_anchor=bounds["gauge"],fixed_G=gauge,M=64,
               original_raw_sha256=raw["sha256"],original_post_newton_sha256=pointer["sha256"],
               source_rms=raw["rms"],source_nodes=2415,requested_nodes=requested,
               original_max_nodes=6000,continued_max_nodes=12000,accepted_at_target=False)
    return gauge,field,actual["chart"],proof
