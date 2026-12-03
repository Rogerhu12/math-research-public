"""Read only the two frozen curve definitions; certify physical cone widths on them."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
import r938_the_exact_developable_of_the_returned_nonround_cone_entrance as geom


def meta(path):
    data=path.read_bytes()
    return dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())


def main():
    q=argparse.ArgumentParser(description=__doc__)
    for arg in ("config","parents","out"):
        q.add_argument("--"+arg,type=Path,required=True)
    a=q.parse_args();spec=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    doc=dict(status="entered",source_sha256=meta(Path(__file__))["sha256"],levels=[],
             old_PDE_steps=0,tangent_refits=0,repeated_position_readings=0,
             original_waist_global_attachment_certified=False,whole_normal_tube_certified=False)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"summary.tmp";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save()
    try:
        p=spec["parents"][0];folder=a.parents/"0";sf=folder/"summary.json"
        if meta(sf)!=dict(name="summary.json",bytes=p["summary_bytes"],sha256=p["summary_sha256"]):
            raise ValueError("Wrong genuine developable receipt")
        prior=json.loads(sf.read_bytes())
        if prior["source_sha256"]!=p["source_sha256"] or len(prior["levels"])!=2:
            raise ValueError("A different original scientific run was restored")
        for i,stored in enumerate(prior["levels"]):
            token=p["files"][i];file=folder/token["name"]
            if meta(file)!=token or stored["definition"]!=token or len(stored["numerical_readings"])!=2:
                raise ValueError("The saved original registered input differs")
            with np.load(file,allow_pickle=False) as inp:
                d={name:inp[name] for name in inp.files}
            if int(d["native_angles"])!=[960,1920][i] or float(d["uniform_material"][2])!=0:
                raise ValueError("Unexpected material angle grid or entrance")
            row=dict(level=i,definition=token,existing_physical_positions=[
                dict(width=x["requested_s"],field=x["position"]) for x in stored["numerical_readings"][-1]["widths"]
                if "position" in x],directed=[])
            doc["levels"].append(row);save()
            for settings in spec["directed"]:
                audit=dict(settings=settings);row["directed"].append(audit);save()
                try:
                    result=geom.certify(d,d["controls"],settings["quarter_cells"],spec["widths"],
                                        settings["bits"],settings["taylor_order"])
                    audit["result"]=result
                except Exception as exc:
                    audit["error"]=repr(exc);audit["traceback"]=traceback.format_exc();save()
                    print("DIRECTED_CONE_EXCEPTION",i,settings,repr(exc),flush=True)
                    continue
                save()
                print("WHOLE_EXACT_CONE",i,settings,json.dumps(result,allow_nan=False),flush=True)
        if not all(row["directed"] and all("result" in x for x in row["directed"]) for row in doc["levels"]):
            raise ArithmeticError("At least one directed audit failed; partial states preserved")
        doc["status"]="same two registered curve definitions enclosed";save()
    except Exception as exc:
        doc.update(status="partial directed cone audit",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
