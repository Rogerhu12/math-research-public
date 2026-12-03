"""Read the returned broadened-waist potentials as signed physical positions and enclose their Gram."""

import argparse
import io
import json
from pathlib import Path
import time
import traceback
import numpy as np
import r938_recover_the_six_signed_Cartesian_jets_of_a_frozen_Codazzi_potential as signed
import r938_enclose_the_continuous_curvature_budget_of_one_frozen_Codazzi_potential as bounds

info=signed.bal.metadata


def write_npz(path,data):
    tmp=path.with_suffix(".tmp.npz");np.savez_compressed(tmp,**data);tmp.replace(path)
    return info(path)


def compact(rows):
    i=max(range(len(rows)),key=lambda k:rows[k]["relative_operator"])
    j=max(range(len(rows)),key=lambda k:rows[k].get("actual_principal_max",0.))
    return dict(worst_true_Gram_t=rows[i]["t"],worst_sampled_relative_operator=rows[i]["relative_operator"],
                actual_principal_max=rows[j].get("actual_principal_max"),curvature_peak_t=rows[j]["t"],
                largest_nodal_unsigned_budget=max(r["sampled_Gram_budget"] for r in rows),
                maximum_independent_Xu_check=max(r["independent_Xu_minus_signed_Xu"] for r in rows),
                maximum_independent_Xuu_check=max(r["independent_Xuu_minus_signed_Xuu"] for r in rows),
                terminal=rows[-1])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("config","parents","out"):ap.add_argument("--"+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();record=dict(status="entered",levels=[],old_PDE_repetitions=0,
        closed_far_cap=False,whole_surface_reach=False,source_sha256=info(Path(__file__))["sha256"])
    def save():
        record["science_ns"]=time.perf_counter_ns()-start;tmp=out/"summary.tmp"
        tmp.write_text(json.dumps(record,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save();tables=[]
    try:
        par=cfg["parents"][0];base=a.parents/"0";sf=base/"summary.json"
        if sf.stat().st_size!=par["summary_bytes"] or info(sf)["sha256"]!=par["summary_sha256"]:
            raise ValueError("Different signed broadened-waist summary")
        parent=json.loads(sf.read_bytes())
        if parent["source_sha256"]!=par["source_sha256"] or parent["external_waist"]!=[.31,.21,.15,.01]:
            raise ValueError("A different physical waist or potential operator was returned")
        for lev,old in enumerate(parent["levels"]):
            if old["checkpoint"]!=par["files"][lev] or old["genuine_requested_outlet"]!=par["complete"][lev]:
                raise ValueError("The signed full/partial physical boundary differs")
            row=dict(level=lev,native_complete_outlet=old["genuine_requested_outlet"],readings=[],whole_enclosures=[])
            record["levels"].append(row);save()
            d=signed.freeze(base,old);n=int(d["native_angles"])
            dest=out/f"frozen-physical-F-{lev}.npz";row["definition"]=write_npz(dest,d)
            # Reread the same persisted coefficient bytes for every mode below.
            with np.load(dest,allow_pickle=False) as doc:d={k:doc[k] for k in doc.files}
            native=len(d["t"]);size0=cfg["comparison_angles"];rows_t=[]
            row["completed_physical_rings"]=native;row["last_true_material_t"]=float(d["t"][-1])
            row["maximum_freezing_F_Q_errors"]=np.max(d["coefficient_freezing_error"],axis=0).tolist()
            for j,spec in enumerate(cfg["readings"]):
                size=n*spec["angle_multiplier"]
                if size%size0:raise ValueError("Common arclength labels missing")
                ids=np.arange(0,size,size//size0)
                rows=[];sample=[];shapes=[];last={};saved_targets=[]
                def capture(i,fields,diag):
                    rows.append(diag);sample.append(fields["jets"][:,ids].copy())
                    shapes.append(fields["shape"][ids].copy())
                    if j==len(cfg["readings"])-1 and (i in cfg["physical_outlets_to_keep"] or i==native-1):
                        output=out/f"signed-full-material-ring-{lev}-{i}.npz"
                        saved_targets.append(dict(index=i,physical_readout=diag,field=write_npz(output,fields)))
                signed.recover(d,size,spec["waist_quadrature"],spec["substeps"],on_ring=capture)
                arr=np.asarray(sample);rows_t.append(arr)
                step=dict(spec=spec,all_rings=rows,summary=compact(rows),saved_full_material_circles=saved_targets)
                if j==len(cfg["readings"])-1:
                    step["fixed_label_jets"]=write_npz(out/f"signed-physical-six-jets-{lev}.npz",
                            dict(t=d["t"],u=2*np.pi*np.arange(size0)/size0,jets=arr,shape=np.asarray(shapes)))
                row["readings"].append(step);save()
                print("SIGNED_PHYSICAL_MAP",lev,j,json.dumps(step["summary"],allow_nan=False),flush=True)
            row["same_definition_six_jet_reading_difference"]=np.max(signed.norm(rows_t[-1]-rows_t[0]),axis=(0,2)).tolist()
            tables.append((d["t"].copy(),rows_t[-1]))
            for settings in cfg["certificates"]:
                print("START_WHOLE_BOUND",lev,settings,flush=True)
                result=bounds.certify(d,**settings)
                row["whole_enclosures"].append(result);save()
                prefix=[r for r in result["native_prefixes"] if r["prefix_pass"]]
                print("DIRECTED_POTENTIAL_BUDGET",lev,json.dumps(dict(
                      budget=result["whole_relative_Gram_operator_upper"],alltime=result["whole_strip_Gram_at_most_1e_6"],
                      greatest_certified_prefix=prefix[-1] if prefix else None,settings=settings)),flush=True)
        if len(tables)!=2:raise ValueError("Both returned fixed-boundary levels are required")
        m=min(len(tables[0][0]),len(tables[1][0]))
        if not np.array_equal(tables[0][0][:m],tables[1][0][:m]):raise ValueError("Different material stations")
        delta=signed.norm(tables[1][1][:m]-tables[0][1][:m])
        record["common_physical_differences"]=[dict(t=float(t),six_jets=v.max(axis=1).tolist())
                                              for t,v in zip(tables[0][0][:m],delta,strict=True)]
        record["maximum_common_six_jets"]=delta.max(axis=(0,2)).tolist()
        record["status"]="returned signed six-jet readings and full material bounds on both genuine available strips"
        save();print("SIGNED_CROSS",json.dumps(record["maximum_common_six_jets"]),flush=True)
    except Exception as exc:
        record.update(status="partial posterior calculation",error=repr(exc),traceback=traceback.format_exc())
        save();print("POTENTIAL_POSTERIOR_ERROR",record["error"],record["traceback"],flush=True);raise


if __name__=="__main__":
    main()
