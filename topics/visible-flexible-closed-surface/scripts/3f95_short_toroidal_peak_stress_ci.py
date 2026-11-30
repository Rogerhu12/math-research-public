#!/usr/bin/env python3
"""Resume the two measured torus stress stages and retain the exact composite for its own proof."""
import argparse
import hashlib
import json
import os
import importlib.util
from pathlib import Path
import subprocess
import sys
import numpy as np
HERE=Path(__file__).resolve().parent
HISTORICAL=("37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b",
 "6774fd6c6cfe8ecbc3a7f119e9b232620b6c25a552a0b6e17ad1240e1c2d7b3c",
 "f37ccca61e714fa2b295cd23a8996ac2cfa0d67ebb78d7b44bc3331acbae6a29")

def sha(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for piece in iter(lambda:f.read(1<<20),b""):h.update(piece)
    return h.hexdigest()
def read(p):return json.loads(Path(p).read_bytes())
def emit(stage,**items):print(json.dumps(dict(stage=stage,**items),separators=(",",":")),flush=True)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("chart-work","from-stress","data","manifest","out"):
        ap.add_argument("--"+name,type=Path,required=True)
    ap.add_argument("--levels",type=int,default=2)
    ap.add_argument("--steps",type=int,default=12)
    ap.add_argument("--sites",type=int,default=112)
    ap.add_argument("--marked-energies",action="store_true")
    ap.add_argument("--full-matched-grids",action="store_true")
    ap.add_argument("--coupled-strain",action="store_true")
    ap.add_argument("--common-inward",action="store_true")
    ap.add_argument("--full-metric-lsmr",action="store_true")
    ap.add_argument("--inlet-minimax",action="store_true")
    ap.add_argument("--measure-diagnostics",action="store_true")
    ap.add_argument("--expected-origin",nargs=3,metavar=("TARGET","FIELD","COEFFICIENT"))
    ap.add_argument("--allow-new-ancestry",action="store_true")
    o=ap.parse_args()
    if o.inlet_minimax and not o.full_metric_lsmr:ap.error("Inlet minimax requires the full physical metric solver")
    if o.measure_diagnostics and not (o.full_matched_grids and o.common_inward and o.marked_energies):
        ap.error("Diagnostic-only measures require all seven real grids and the actual marked audit")
    os.environ["ASTRA_TORUS_INLET_MINIMAX"]="1" if o.inlet_minimax else "0"
    os.environ["ASTRA_TORUS_MEASURE_POLICY"]="observe" if o.measure_diagnostics else "strict"
    if not 1<=o.levels<=8:ap.error("Request one to eight real successive positions")
    if (o.common_inward or o.full_metric_lsmr) and not o.full_matched_grids:ap.error("These position solves require all seven physical grids")
    if o.coupled_strain and not o.full_matched_grids:ap.error("Coupled strain columns are available on the full matched grids")
    chart=read(o.chart_work/"complete-chart-continuation.json");base=o.chart_work/"archive"
    start=o.from_stress/"complete-stress-continuation.json";prev=read(start)
    target=prev["target"];fields=list(prev["fields"]);reference=prev["reference"];chain=[]
    if (sha(base/"base-pairs/complete-frozen-metric.npz")!=reference or chart["reference"]!=reference or
        chart["target"]!=target or fields[:4]!=chart["fields"] or len(prev["ancestors"])!=len(fields)-1 or len(fields)<5 or
        sha(base/"local72/local-spectral-selected.npz")!=fields[0]):
        raise ValueError("Incomplete or different original chart reference or true position ancestry")
    donor=read(o.manifest)
    if (sha(o.manifest)!="7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e" or
        sha(o.manifest.parent/donor["payload_file"])!="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90" or
        sha(o.data)!="359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0"):
        raise ValueError("Different actual frozen moving donor")
    sp=importlib.util.spec_from_file_location("torus_field_digest",HERE/"3f95_short_toroidal_chart_strain.py")
    physical=importlib.util.module_from_spec(sp);sp.loader.exec_module(physical)
    for j,(rp,fp) in enumerate(prev["ancestors"]):
        home=(o.chart_work/("stage-%d-audit"%(j+1))) if j<3 else (o.from_stress/("level-%d"%(j-2))/"audit")
        if (home/"selected.npz").is_file():rp,fp=home/"result.json",home/"selected.npz"
        r=read(rp)
        if r["target"]!=target or r["parent"]!=fields[j] or r["field"]!=fields[j+1] or sha(fp)!=r["field"] or not r["unchanged_six_grids_decrease"]:
            raise ValueError("Incomplete original six-grid position record")
        with np.load(fp) as z:
            c=np.ascontiguousarray(z["c"],dtype="<f8")
            if (str(z["target"])!=target or str(z["parent"])!=r["parent"] or str(z["coef"])!=r["coefficient"] or
                physical.D.arrsha(c)!=r["coefficient"]):
                raise ValueError("Physical coefficient bytes differ")
        chain.append([str(Path(rp).resolve()),str(Path(fp).resolve())])
    measured_parent=(o.measure_diagnostics and r.get("measure_policy")=="observe" and np.all(np.isfinite(r["final_integrals"]["selected"])))
    if (not r["final_integrals"]["strict_with_floor"] and not measured_parent) or r["final_integrals"]["checked_position_coefficient"]!=r["coefficient"]:
        raise ValueError("Initial physical integral audit differs")
    origin=(target,fields[-1],r["coefficient"])
    expected=tuple(o.expected_origin) if o.expected_origin else HISTORICAL
    if origin!=expected and not o.allow_new_ancestry:raise ValueError(("Different actual terminal position",origin,expected))
    o.out.mkdir(parents=True,exist_ok=False)
    emit("actual_peak_stress_start",target=target,field=fields[-1],coefficient=r["coefficient"],
         previous_receipt=sha(start),matches_46324920130=origin==HISTORICAL,matches_expected=origin==expected,expected=expected,integrals=r["final_integrals"]["selected"])
    args=["--archive",base,"--manifest",o.manifest,"--data",o.data]
    def run(name,*words):
        cmd=[sys.executable,"-u",str(HERE/("3f95_short_toroidal_"+name+".py")),*map(str,words)]
        emit("physical_peak_stress_command",command=cmd);subprocess.run(cmd,check=True)
    accepted=[]
    for it in range(o.levels):
        num=len(fields)-3
        root=o.out/("level-%d"%num);root.mkdir()
        prior=root/"ancestry.json";prior.write_text(json.dumps(chain)+"\n")
        mix=root/"search";audit=root/"audit"
        name="full_grid_exchange" if o.full_matched_grids else ("marked_peak_solve" if o.marked_energies else "peak_stress")
        knobs=["--with-marked-energies"] if o.full_matched_grids and o.marked_energies else []
        if o.coupled_strain:knobs.append("--coupled-strain")
        if o.common_inward:knobs.append("--common-inward")
        if o.full_metric_lsmr:knobs.append("--full-metric-lsmr")
        run(name,*knobs,*args,"--chain",prior,"--out",mix,"--steps",o.steps,"--sites",o.sites)
        if not (mix/"accepted.npz").is_file():
            emit("no_sampled_peak_stress_successor",level=num,target=target,field=fields[-1],search=sha(mix/"result.json"))
            break
        run("chart_clock_continue","six",prior,"chain",*args,"--out",audit,
            "--position",mix/"accepted.npz","--searched",mix/"result.json",
            *(["--signed-energy-audit",mix/"marked-factors.json"] if o.marked_energies else []),
            *(["--with-final-staggered"] if o.common_inward or o.full_metric_lsmr else []))
        r=read(audit/"result.json");pos=audit/"selected.npz"
        if r["target"]!=target or r["parent"]!=fields[-1] or r["field"]!=sha(pos):
            raise ValueError("Final selected physical position changed")
        if not r["unchanged_six_grids_decrease"]:
            emit("no_six_grid_peak_stress_successor",level=num,parent=r["parent"],audit=sha(audit/"result.json"))
            break
        v=r["final_integrals"]
        diagnostic_ok=o.measure_diagnostics and r.get("measure_policy")=="observe" and np.all(np.isfinite(v["selected"]))
        if (not v["strict_with_floor"] and not diagnostic_ok) or v["checked_position_coefficient"]!=r["coefficient"]:
            raise ArithmeticError("Final nonlinear integral selection is missing")
        row=dict(level=num,parent=r["parent"],field=r["field"],coefficient=r["coefficient"],target=target,
                 factor=r["factor"],peaks=[z["gram"] for z in r["after"]],sampled_K=max(z["K"] for z in r["after"]),
                 sampled_W=min(z["W"] for z in r["after"]),integrals=v["selected"],receipt=sha(audit/"result.json"))
        if o.common_inward or o.full_metric_lsmr:
            final=r["final_staggered"]
            if not final["passed"] or final["checked_position_coefficient"]!=r["coefficient"] or len(r["after"])!=6:
                raise ArithmeticError("The final seventh actual grid did not select this coefficient")
            row["seventh_grid"]=final["selected"]
        if o.marked_energies:
            marked=r["final_marked_energies"]
            if (not marked["passed"] and not (diagnostic_ok and np.isfinite(marked["selected"]))) or marked["checked_position_coefficient"]!=r["coefficient"]:
                raise ArithmeticError("The final true two-rim energy gate did not select this coefficient")
            row["marked_energies"]=marked
        if o.measure_diagnostics:
            row["measure_policy"]="observe"
            row["original_integral_gate_passed"]=v["strict_with_floor"]
        fields.append(r["field"]);chain.append([str((audit/"result.json").resolve()),str(pos.resolve())])
        accepted.append(row);emit("selected_true_peak_stress_successor",**row)
    report=dict(target=target,reference=reference,fields=fields,ancestors=chain,starting=list(origin),
                source=sha(Path(__file__)),matches_46324920130=origin==HISTORICAL,expected=list(expected),matches_expected=origin==expected,
                marked_energies=o.marked_energies,full_matched_grids=o.full_matched_grids,coupled_strain=o.coupled_strain,common_inward=o.common_inward,full_metric_lsmr=o.full_metric_lsmr,accepted=accepted)
    if o.inlet_minimax or o.measure_diagnostics:
        report.update(inlet_minimax=o.inlet_minimax,measure_policy=os.environ["ASTRA_TORUS_MEASURE_POLICY"])
    out=o.out/"complete-stress-continuation.json";out.write_text(json.dumps(report,separators=(",",":"))+"\n")
    emit("complete_actual_position_for_composite",target=target,last=fields[-1],accepted=len(accepted),receipt=sha(out),
         interval_consumer_stress_work=str(o.out.resolve()))
if __name__=="__main__":main()
