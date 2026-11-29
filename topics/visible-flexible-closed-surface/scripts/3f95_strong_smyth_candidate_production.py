"""One authorized runner fixes and consumes its own complete R350-type Smyth input."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback

for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"

ROOT=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("work",type=Path)
    ap.add_argument("--darboux",action="store_true",help="Also solve with nonlinear radius-Dirichlet controls")
    a=ap.parse_args()
    work=a.work.resolve();work.mkdir(parents=True,exist_ok=True)
    P=module("3f95_strong_r346_fields")
    S=module("3f95_strong_smyth_search")
    flags=[]

    def stage(label,func):
        try:
            result=func()
            print(json.dumps(dict(stage=label,status="completed")),flush=True)
            return result
        except Exception as e:
            traceback.print_exc()
            flags.append((label,repr(e)))
            print(json.dumps(dict(stage=label,status="failed",error=repr(e))),flush=True)
            return None

    print(json.dumps(dict(stage="identity-policy",policy="register-and-prove-current-physical-field",
                          originalIdentityChecksInHistoricalCLI=True)),flush=True)
    src=P.generate(work,3072,256,12)
    _,ends,_=S.donor.fields(work,reuse=True,new_candidate=True)
    if ends.source_pair!=(src["quarticSHA"],src["coastSHA"]):raise ArithmeticError("Changed generated input")
    print(json.dumps(dict(stage="current-endpoints",quartic=src["quarticSHA"],coast=src["coastSHA"],
                          historicalPair=ends.source_pair==(S.donor.QUARTIC,S.donor.COAST),
                          cut=ends.state_sha,numericRim=ends.port_sha)),flush=True)

    def cmd(stem,*argv):
        subprocess.run([sys.executable,"-u",str(ROOT/(stem+".py")),*map(str,argv)],check=True)

    # Independent scientific stages. A failed interval consumer does not
    # suppress the actual position solve, and a stalled fit does not suppress
    # the continuous measurements of the registered input.
    stage("current-analytic-rim",lambda:cmd("3f95_strong_smyth_rim_certificate","--expect-pva-sha",ends.port_sha))
    selected=stage("current-design-and-freeze",lambda:(S.run(work,reuse=True,new_candidate=True),True)[1])
    if selected:
        stage("current-joint-closed-BVP",lambda:cmd("3f95_strong_smyth_joint_search",work,
                                                   "--reuse","--new-physical-input"))
        if a.darboux:
            stage("current-nonlinear-Darboux-closed-BVP",lambda:cmd("3f95_strong_smyth_darboux_closed_search",work,
                                                               "--reuse","--new-physical-input","--certify-finite-cap"))
    def sleeves():
        tangent=work/"actual-tangent.json";position=work/"actual-position.json"
        subprocess.run(["node",str(ROOT/"3f95_r327_tangent_enclosure.cjs"),"--nodes","16384",
                        "--panels","4096","--out",str(tangent)],check=True)
        subprocess.run(["node",str(ROOT/"3f95_r327_position_enclosure.cjs"),"--nodes","16384",
                        "--grid","circle","--panels","8192","--out",str(position)],check=True)
        rows=module("3f95_strong_r346_sleeve_certificate").prove(work,tangent,position)
        if tuple(r["fieldSHA"] for r in rows)!=ends.source_pair:
            raise ValueError("The continuous observers consumed another field")
        if any(r["unresolved"] or r["relativeGram"]>1e-6 for r in rows):
            raise ArithmeticError("Current sleeve failed a whole-circle shape or Gram budget")
        return rows
    stage("current-two-sleeves-directed",sleeves)
    print(json.dumps(dict(stage="actual-run-summary",quartic=src["quarticSHA"],coast=src["coastSHA"],
                          cutSHA=ends.state_sha,rimSHA=ends.port_sha,failed=flags,
                          frozenSHA=P.digest(work/"smyth-target.npz") if selected else None,
                          strongClosedComplete=False)),flush=True)
    if flags:raise RuntimeError(flags)


if __name__=="__main__":main()
