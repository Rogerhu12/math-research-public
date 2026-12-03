"""Bound one registered fine conical strip without repeating earlier positions or product covers."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
import r938_enclose_the_combined_conical_ruling_jacobian_and_radius_in_one_angular_Taylor_model as combined


def info(path):
    data=path.read_bytes()
    return dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())


def summary(folder,p):
    f=folder/"summary.json"
    if info(f)!=dict(name="summary.json",bytes=p["summary_bytes"],sha256=p["summary_sha256"]):
        raise ValueError("The signed parent summary differs")
    d=json.loads(f.read_bytes())
    if d["source_sha256"]!=p["source_sha256"]:raise ValueError("Different scientific generator")
    return d


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("config","parents","out"):p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    doc=dict(status="entered",source_sha256=info(Path(__file__))["sha256"],new_Physical_PDE_steps=0,
             repeated_numerical_six_jet_readings=0,repeated_old_Darboux_covers=0,coverage=[],
             waist_to_inlet_connection=False,complete_closed_surface=False,whole_surface_reach=False)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        f=out/"summary.tmp";f.write_text(json.dumps(doc,allow_nan=False)+"\n");f.replace(out/"summary.json")
    save()
    try:
        p0,p1=cfg["parents"];c0=summary(a.parents/"0",p0);c1=summary(a.parents/"1",p1)
        x=p0["files"][0];f=a.parents/"0"/x["name"]
        if info(f)!=x or any(doc0["levels"][1]["definition"]!=x for doc0 in (c0,c1)):
            raise ValueError("A different registered fine curve was supplied")
        prior=[z for z in c1["levels"][1]["directed"] if z["settings"]["quarter_cells"]==8192]
        if len(prior)!=1 or not prior[0]["result"]["all_cells_regular"]:
            raise ValueError("The genuine all-angle height and azimuth cover is missing")
        doc["definition"]=x;doc["original_positions"]=c1["levels"][1]["existing_physical_positions"]
        with np.load(f,allow_pickle=False) as data:d={k:data[k] for k in data.files}
        if int(d["native_angles"])!=1920 or float(d["uniform_material"][2])!=0:
            raise ValueError("Wrong material inlet")
        save()
        for settings in cfg["directed"]:
            state=dict(settings=settings);doc["coverage"].append(state);save()
            def progress(n,bad,first):
                state["completed_angular_nodes"]=n;state["unresolved_so_far"]=bad;state["first"]=first;save()
            state["result"]=combined.certify(d,cfg["widths"],settings,prior[0]["result"],progress);save()
            print("TRUE_COMBINED_CONICAL_WIDTHS",json.dumps(state["result"],allow_nan=False),flush=True)
        doc["status"]="full material Taylor enclosures of the registered ruling returned";save()
    except Exception as exc:
        doc.update(status="partial combined conical audit",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":main()
