"""Restore the six-field b02 branch or bind the actual available branch, then advance a shortened strong surface."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace as NS

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

HERE=Path(__file__).resolve().parent
B02="b02ccbaa1406977ae113346c0a226e5ff16d886ec9f94032d44182392866a0d4"
P97="97d2d135fcd4318f8d0cdaa267ccd8e274b5d06d258370eaee653b74947eb6ad"
SIX=("collar","port","frozen","seed","core","overlay")


def digest(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


def marked_guards(S):
    old=S.actual_field
    def actual(args):
        F=old(args)
        before=F.grids
        def grids():
            g=before()
            sites=[.005741772151898734,.006519587628865979,.025806652806652806,.026041666666666664,
                   .02683298969072165,194373092034995150426603182777959/2596148429267413814265248164610048,
                   .9821476091476091,.8805547460595446]
            t=np.unique(np.r_[sites,.18*(np.arange(417)+.513)/417,
                              np.clip(np.array(sites)[:,None]+np.arange(-6,7)*.000073,0,1).ravel()])
            u=np.unique(np.r_[(np.arange(389)+.123)*np.pi/(3*389),(2*np.array([98,559])+1)*np.pi/(6*1024),
                               .2488202595290513,.41118274931924237,.4616501,np.pi/3,0.])
            y,b=np.meshgrid(t,u,indexing="ij");g.insert(-1,(y.ravel(),b.ravel()))
            return g
        F.grids=grids
        return F
    S.actual_field=actual


def fallback(S,history,options,args,ids,T,reason):
    phase=options.work/"actual-alternative";phase.mkdir(exist_ok=False)
    old=S.read.only(S.read.log_rows(options.receipt),"physical-backend-branch")["identities"]
    recovered=False
    if ids==old:
        hist=NS(**dict(vars(args),work=phase/"canonical-four",receipt=options.receipt,expect=P97,live=None))
        try:
            with module("3f95_strong_99958_d1_controls").attach(S,None):
                result=S.read.restore(hist)
            physical=Path(result["files"]["physical"]);chart=Path(result["files"]["chart"]);recovered=True
        except (ArithmeticError,ValueError) as exc:
            expected=("Actual selected joint identities differ","Literal replay changed position",
                      "Literal stored physical score differs","Actual canonical predecessor mismatch",
                      "The exact starting position or material chart could not be reproduced")
            if not any(v in str(exc) for v in expected):raise
            S.emit("unrecovered-canonical-four-start",reason=str(exc),physical_sources=ids)
    if not recovered:
        physical=S.prod.nested(args.overlay,phase)
        chart=phase/"actual-identity-chart.npz"
        with chart.open("xb") as f:
            np.savez_compressed(f,C=np.zeros((11,13)),cap=.72,L=1.23,spans=12,modes=6,
                                physicalSHA=digest(physical),frozenSHA=ids[2],sourceSHA=digest(S.__file__))
    first=phase/"full-zero-W96.npz";last=phase/"full-zero-W192.npz"
    S.full.create(physical,chart,first);S.nest.create(first,chart,1.23,last)
    inp=NS(**{k:getattr(args,k) for k in SIX[:5]},physical=last,background=physical,chart=chart,
           work=phase,nest_parent=first,rational_bounds=S.nest.validate(last,first,1.23))
    paths={k:Path(getattr(inp,k)) for k in (*SIX[:5],"physical","chart","background")}
    base=module("3f95_strong_actual_short_arm_model")
    R=base.module("3f95_strong_reduced_arm_geometry",base.BASE)
    partial={"exact_nest_parent_sha256":digest(first)}
    spec,checks,_,_=base.physical_binding(R,S,partial,paths,phase,None)
    base.mount(R,spec,checks);proof=phase/"starting-own-complete-geometry.json"
    if not R.certify(S,inp,last,proof):raise ArithmeticError("Actual alternate field failed its own shortened geometry")
    D=S.prod.independent_observer(S.actual_field(inp))
    q=S.legacy.components(D.V,D.U);peaks,sites=D.scores(q)
    comparison=dict(physical=first,chart=chart,background=physical,nest_parent=None)
    res=dict(parent=digest(first),position=str(last.resolve()),physical_sha=digest(last),
             frozen=ids[2],chart_sha=digest(chart),files={k:str(v.resolve()) for k,v in paths.items()},
             sha256={k:digest(v) for k,v in paths.items()},terminal_common_grid_peak=peaks[0],terminal_accepted_count=0,
             accepted_total=0,exact_nest_parent=str(first.resolve()),exact_nest_parent_sha256=digest(first),
             comparison_parent={k:str(v.resolve()) if v else None for k,v in comparison.items()},
             comparison_parent_sha256={k:digest(v) if v else None for k,v in comparison.items()},
             terminal_geometry_path=str(proof.resolve()),terminal_whole_geometry=digest(proof),
             complete_fixed_metric=spec["complete_metric_SHA256"],complete_family=R.family_id(S,inp,last))
    module("3f95_strong_99958_whole_manifest").checked(res)
    options.manifest.write_text(json.dumps(res,indent=2,allow_nan=False)+"\n")
    S.emit("alternative-actual-full-position-start",reason=reason,own_six=ids,
           registered_97d_parent=recovered,compact_parent=digest(physical),chart=digest(chart),complete_metric=res["complete_fixed_metric"],
           field=digest(last),own_whole_geometry=digest(proof),peaks=peaks,sites=sites)


def restore(o):
    S=module("3f95_strong_99958_sobolev_continuation")
    history=module("3f95_strong_99958_whole_history")
    T=history.trace(o.log,B02)
    if T.distinct is None or len(T.sections)!=2 or [len(z["rows"]) for z in T.sections]!=[2,4] or T.seen[-1]!=B02:
        raise ValueError("The complete genuine six-step b02 reconstruction record is missing")
    o.work.mkdir(parents=True,exist_ok=False)
    o.expect_field=B02;o.inspect=False;o.continuation_steps=0
    canon=S.prod.canon;original=canon.production
    load_history=history.load
    def dispatch(args):
        ids=[digest(getattr(args,k)) for k in SIX]
        if ids!=T.distinct["identities"]:
            S.emit("strict-b02-physical-sources-mismatch",required=T.distinct["identities"],actual=ids)
            return fallback(S,history,o,args,ids,T,"Different six regenerated physical fields")
        # Reuse the six actual source files which were just created. The
        # historical replay receives them through its normal physical entry.
        history.load=lambda name:S if name=="3f95_strong_99958_sobolev_continuation" else load_history(name)
        canon.production=lambda ignored:canon.main(NS(**vars(args)))
        try:
            history.produce(o)
        except (ArithmeticError,ValueError) as exc:
            # Malformed histories, digest guards on source and unresolved
            # geometry are not backend evidence for creating another record.
            labels=("The real starting position, marking or global metric differs","The zero position or exact nesting differs",
                    "Reconstructed W96 does not give the recorded refinement ancestor","The restored whole common-grid peak differs",
                    "Stored physical position does not reproduce all original material grid observers",
                    "The recovered physical direction differs byte-for-byte",
                    "The reconstructed physical child is different")
            if not any(x in str(exc) for x in labels):raise
            S.emit("strict-b02-replay-backend-mismatch",reason=str(exc),six=ids)
            fallback(S,history,o,args,ids,T,str(exc))
        finally:
            history.load=load_history;canon.production=original
    before=canon.main;canon.main=dispatch
    try:original(o)
    finally:canon.main=before;canon.production=original


def search(o):
    S=module("3f95_strong_99958_sobolev_continuation");marked_guards(S)
    mount=module("3f95_strong_actual_short_arm_model")
    physical=module("3f95_strong_terminal_horizontal_positions")
    marked=module("3f95_strong_actual_full_cartesian_metric")
    load_mount=mount.module
    def assemble(name,sha):
        part=load_mount(name,sha)
        if name!="3f95_strong_reduced_arm_geometry":return part
        orig=part.module
        def bind(stem):
            if stem=="3f95_strong_99958_sobolev_continuation":return S
            block=orig(stem)
            if stem=="3f95_strong_99958_outer_position":physical.install(block)
            if stem=="3f95_strong_99958_marked_coupled_strain":marked.install(S,block)
            return block
        part.module=bind
        return part
    mount.module=assemble
    mount.main(NS(manifest=o.manifest,work=o.work,collar_proof=None,strategy="outer-coupled",steps=o.steps,meshes=False))
    paths=[o.work/"position"/suffix for suffix in ("parent-with-short-arms.json","outer/actual-short-arm-winner.json","coupled/actual-short-arm-winner.json")]
    selected=next(p for p in reversed(paths) if p.exists())
    m=json.loads(selected.read_text())
    module("3f95_strong_99958_whole_manifest").checked(m)
    o.output.write_text(json.dumps(m,indent=2,allow_nan=False)+"\n")
    if o.github_output:
        with o.github_output.open("a") as f:
            for key,val in (("field",m["physical_sha"]),("peak",m["terminal_common_grid_peak"]),("metric",m["complete_fixed_metric"])):
                print(key+"="+str(val),file=f)
    S.emit("selected-for-current-whole-Gram",field=m["physical_sha"],chart=m["chart_sha"],
           fixed_annulus=m["frozen"],complete_metric=m["complete_fixed_metric"],manifest=digest(o.output))
    if not o.defer_meshes:
        meshes(NS(manifest=o.output,work=o.work/"physical-mesh"))


def meshes(o):
    S=module("3f95_strong_99958_sobolev_continuation")
    mount=module("3f95_strong_actual_short_arm_model")
    meta=json.loads(o.manifest.read_text())
    files={k:Path(v) for k,v in module("3f95_strong_99958_whole_manifest").checked(meta).items()}
    R=mount.module("3f95_strong_reduced_arm_geometry",mount.BASE)
    o.work.mkdir(parents=True,exist_ok=False)
    spec,checks,grid,coef=mount.physical_binding(R,S,meta,files,o.work,None)
    mount.render(S,spec,checks,o.manifest,grid,coef,o.work/"actual-three-frames")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);subs=p.add_subparsers(dest="mode",required=True)
    a=subs.add_parser("restore")
    for name in ("log","receipt","frame-source","legacy-source","work","manifest"):
        a.add_argument("--"+name,type=Path,required=True)
    b=subs.add_parser("search")
    for name in ("manifest","work","output"):b.add_argument("--"+name,type=Path,required=True)
    b.add_argument("--steps",type=int,default=3);b.add_argument("--github-output",type=Path)
    b.add_argument("--defer-meshes",action="store_true",help="Retain this same-runner manifest for a separate three-mesh step")
    m=subs.add_parser("meshes")
    m.add_argument("--manifest",type=Path,required=True);m.add_argument("--work",type=Path,required=True)
    o=p.parse_args();{"restore":restore,"search":search,"meshes":meshes}[o.mode](o)
