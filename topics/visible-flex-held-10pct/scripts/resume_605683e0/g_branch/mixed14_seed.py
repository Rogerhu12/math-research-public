"""Generate the original 73-state projected cubic candidate for the independent c=7/50 radial profile."""
import argparse
import inspect
import json
from pathlib import Path
import sys

import numpy as np

from frequency_fixed import HERE, REPO, SCRIPTS, digest, load, write

PROFILE_SHA = "143664c58cec621f0d85495e6a15075a25d60ba828b9903a1c1d382935108ddd"
SOURCE_SHA = "fb9ab72ae93a13c4d0d226c9eef99083c39e74d86e0e9010220925e5b4f3610c"


def physical_seed():
    sys.path[:0] = [str(SCRIPTS),str(SCRIPTS/"resume_m3")]
    import geometry_f9f458c8_mixed15_third_seed as original
    if digest(original.__file__) != SOURCE_SHA or digest(HERE/"mixed14-profile.json") != PROFILE_SHA:
        raise ValueError("The verified physical solver or rational shape changed")
    old=inspect.getsource(original.mixed15_third_seed)
    first=old.index('    u="15565223149039/45400000000000"')
    end=old.index("    expected_down=",first)
    up=load(HERE/"mixed14-profile.json")["multistage_flat"]["up"]
    definition=old[:first]+"    expected_up="+repr(up)+"\n"+old[end:]
    for prior,replacement in (
        ("fraction9=.15","fraction9=.14"),("fraction9 != .15","fraction9 != .14"),
        (".07297631341 - .04519621*G**2",".07295596444 - .03732849*G**2"),
        ("fixed_profile_mixed15_physical_seed","fixed_profile_mixed14_physical_seed"),
    ):
        if definition.count(prior) != 1:
            raise ValueError("The original physical substitution changed at "+prior)
        definition=definition.replace(prior,replacement)
    namespace=dict(vars(original))
    exec(compile(definition,str(HERE/"mixed14_seed.py")+" [c=7/50 physical input]","exec"),namespace)
    return namespace["mixed15_third_seed"]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("archive","work","outdir"):
        parser.add_argument("--"+key,type=Path,required=True)
    args=parser.parse_args()
    archive,work,out=[p.resolve() for p in (args.archive,args.work,args.outdir)]
    if out.is_relative_to(REPO) or out.exists():
        raise ValueError("Use an unused output directory outside the checkout")
    bindings={
        "command.json":"29f49d304aae044fb5af85779a65deb853fff0dcff872b2cf032923e5cd4719a",
        "m24-linear-port.json":"55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2",
        "resonant-reference-chart.json":"dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93",
    }
    if any(digest(archive/name)!=w for name,w in bindings.items()):
        raise ValueError("Use the original G005 options, chart and complete M24 port")
    seed=physical_seed()
    from resume_f9f458c8_newton import make_model
    out.mkdir(parents=True)
    core=out/"core.json"
    write(core,dict(homotopy=0.,gauge_design=.0002,q_scale=.012))
    options=load(archive/"command.json")["command"]
    for key,path in {
        "source-topic":work/"multistage-source",
        "short-bridge":work/"runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
        "profile":HERE/"mixed14-profile.json","chart":archive/"resonant-reference-chart.json",
        "port":archive/"m24-linear-port.json","core-module":SCRIPTS/"resume_f9f458c8_gauge/material_support_factory.py",
        "core-config":core,
    }.items():
        options[options.index("--"+key)+1]=str(path)
    model=make_model(options)
    x,y,p,scale,report=seed(model,nodes=401,fraction9=.14,radial_rms_target=1.85e-7,max_nodes=1800)
    if (report["physical_G"]!=.0002 or report["accepted_original_bvp"] is not False
            or report["radial_refinement"]["remaining_above_target"]!=0
            or max(map(abs,report["physical_terminal_rows"]))>2.e-9):
        raise ValueError("The full seed failed its physical grid or boundary checks")
    raw=out/"initial.npz"
    np.savez_compressed(raw,x=x,y=y,p=p,pscale=scale)
    write(out/"command.json",dict(kind="new_plain_gauge_scientific_options",command=options,raw_sha256=digest(raw)))
    write(out/"mixed14-seed.json",dict(profile_sha256=PROFILE_SHA,original_source_sha256=SOURCE_SHA,
        original_port_sha256=bindings["m24-linear-port.json"],raw_sha256=digest(raw),original_bvp_accepted=False,report=report))
    print(json.dumps(dict(raw_sha256=digest(raw),nodes=len(x),rms=report["radial_refinement"]["final_max_rms"],
                          original_bvp_accepted=False)),flush=True)


if __name__=="__main__":
    main()
