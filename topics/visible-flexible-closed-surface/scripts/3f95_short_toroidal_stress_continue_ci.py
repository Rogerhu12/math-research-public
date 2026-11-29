#!/usr/bin/env python3
"""Continue the physically selected three-stage pairs torus on its own frozen goal."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
HERE=Path(__file__).resolve().parent
HISTORICAL=('62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5',
 '7c7a907bc3642c84e068869517d03c0c87a128c18bc606deb4921ccc88d539d9','9c28943ce9b990c72607bfac91a53f9616787fc696b7ea1821874d175a766d0f')
def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""):h.update(b)
    return h.hexdigest()
def read(path):return json.loads(Path(path).read_bytes())
def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw),separators=(",",":")),flush=True)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("from-work","manifest","data","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--levels",type=int,default=2);p.add_argument("--steps",type=int,default=12)
    p.add_argument("--allow-new-ancestry",action="store_true")
    o=p.parse_args()
    if not 1<=o.levels<=4 or o.steps<1:p.error("Positive actual search with one to four separate relinearizations")
    start=o.from_work/"complete-chart-continuation.json";old=read(start);bundle=o.from_work/"archive"
    target=old["target"];fields=list(old["fields"]);recorded=old["ancestors"];chain=[]
    if len(fields)!=4 or len(recorded)!=3 or sha(bundle/"base-pairs/complete-frozen-metric.npz")!=old["reference"]:
        raise ValueError("The complete physical archive and frozen reference are required")
    if sha(bundle/"local72/local-spectral-selected.npz")!=fields[0]:
        raise ValueError("Physical starting local torus changed")
    for j,(r,a) in enumerate(recorded):
        local=o.from_work/("stage-%d-audit"%(j+1))
        if (local/"result.json").is_file() and (local/"selected.npz").is_file():
            r,a=local/"result.json",local/"selected.npz"
        z=read(r)
        if (not z["unchanged_six_grids_decrease"] or z["target"]!=target or z["parent"]!=fields[j] or
            z["field"]!=fields[j+1] or sha(a)!=z["field"]):raise ValueError("Inconsistent actual physical ancestry")
        chain.append([str(Path(r).resolve()),str(Path(a).resolve())])
    if not z["final_integrals"]["strict_with_floor"] or z["final_integrals"]["checked_position_coefficient"]!=z["coefficient"]:
        raise ValueError("Initial three-integral check is missing")
    origin=(target,z["field"],z["coefficient"]);historical=origin==HISTORICAL
    if not historical and not o.allow_new_ancestry:raise ValueError(("Different starting goal or position",origin))
    if sha(o.manifest)!="7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e" or sha(o.manifest.parent/read(o.manifest)["payload_file"])!="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90" or sha(o.data)!="359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0":
        raise ValueError("Underlying moving donor changed")
    o.out.mkdir(parents=True,exist_ok=False)
    emit("actual_measured_ancestor",target=target,field=z["field"],coefficient=z["coefficient"],
         same_46322137247_ancestor=historical,from_receipt=sha(start),starting_integrals=z["final_integrals"]["selected"])
    base=["--archive",bundle,"--manifest",o.manifest,"--data",o.data]
    def run(script,*args):
        cmd=[sys.executable,"-u",str(HERE/("3f95_short_toroidal_"+script+".py")),*map(str,args)]
        emit("physical_stress_command",command=cmd);subprocess.run(cmd,check=True)
    found=[]
    for lev in range(1,o.levels+1):
        prior=o.out/("ancestry-%d.json"%lev);prior.write_text(json.dumps(chain)+"\n")
        root=o.out/("level-%d"%lev);root.mkdir()
        fa,fb,mix,aud=[root/k for k in ("clock","standard","mixture","audit")]
        def wrap(phase,*args):run("chart_clock_continue",phase,prior,"chain",*base,*args)
        wrap("clock","--out",fa,"--iterations",760,"--power",12,"--ridge",".16","--radial",min(80,64+4*(lev-1)),"--modes",min(60,48+2*(lev-1)))
        wrap("fit","--out",fb,"--iterations",680,"--power",2,"--ridge",".20","--radial",min(80,60+4*(lev-1)),"--modes",min(60,48+2*(lev-1)))
        run("stress_solve",*base,"--chain",prior,"--out",mix,"--positions",fa/"position.npz",fb/"position.npz","--steps",o.steps)
        if not (mix/"accepted.npz").is_file():
            emit("no_new_physical_stress_step",level=lev,target=target,parent=fields[-1],trial=sha(mix/"result.json"));break
        wrap("six","--out",aud,"--position",mix/"accepted.npz","--searched",mix/"result.json")
        z=read(aud/"result.json")
        if z["parent"]!=fields[-1] or z["target"]!=target or sha(aud/"selected.npz")!=z["field"]:raise ValueError("Incorrect final archive")
        im=z["final_integrals"]
        if not z["unchanged_six_grids_decrease"]:
            emit("no_six_grid_and_integral_successor",level=lev,parent=fields[-1],trial=sha(aud/"result.json"));break
        if not im["strict_with_floor"] or im["checked_position_coefficient"]!=z["coefficient"]:
            raise ArithmeticError("The selected true physical coefficient failed its own integral test")
        fields.append(z["field"]);chain.append([str((aud/"result.json").resolve()),str((aud/"selected.npz").resolve())])
        row=dict(level=lev,parent=z["parent"],field=z["field"],coefficient=z["coefficient"],target=target,
                 receipt=sha(aud/"result.json"),factor=z["factor"],grids=[q["gram"] for q in z["after"]],
                 support=min(q["W"] for q in z["after"]),curvature=max(q["K"] for q in z["after"]),integrals=im["selected"])
        found.append(row);emit("genuine_stress_integral_successor",**row)
    summary=dict(target=target,source=sha(Path(__file__)),reference=old["reference"],starting=list(origin),
       matches_original_terminal=historical,ancestors=chain,fields=fields,accepted=found)
    out=o.out/"complete-stress-continuation.json";out.write_text(json.dumps(summary,separators=(",",":"))+"\n")
    emit("physical_stress_continuation_complete",target=target,last=fields[-1],accepted=len(found),receipt=sha(out))
    if not found:raise SystemExit(1)
if __name__=="__main__":main()
