"""Rebuild a real W=.20 material-complement field and its native cubic coordinate margins."""
import argparse
import json
from pathlib import Path

import numpy as np
import material_frenet_cubic
from regular_joint import CAP
from regular_cap_factory import FIXED_W020
from solve import digest
from steep_joint import port

def main():
    p=argparse.ArgumentParser()
    for k in ("source","packet","out"):p.add_argument("--"+k,type=Path,required=True)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    packet=o.packet;meta=json.loads((packet/"summary.json").read_text())
    if meta["config_sha256"]!=FIXED_W020.sha256 or meta["cap_metric_sha256"]!=FIXED_W020.sha256 or not meta["solver_success"]:
        raise ValueError("Wrong complete W=.20 field")
    response=json.loads((packet/"response.json").read_text())
    for filename,key in (("response.json","cap_response_sha256"),("state.npz","raw_sha256"),("physical.npz","quintic_sha256")):
        if digest(packet/filename)!=meta[key]:raise ValueError("Different "+filename)
    if digest(packet/"cap-field.npz")!=response["cap_field_sha256"] or response["metric_sha256"]!=FIXED_W020.sha256:
        raise ValueError("Wrong native disk")
    with np.load(packet/"cap-field.npz",allow_pickle=False) as z:
        if z["metric"].item()!=FIXED_W020.sha256 or z["scale"].item()!=1. or not np.isfinite(z["b"]).all():
            raise ValueError("Incomplete nonlinear regular disk")
    if meta["port_file_sha256"]!=digest(FIXED_W020.config_path):raise ValueError("Wrong sharp disk file")
    row={k:meta[k] for k in ("modes","nodes","rms","normalized_bc","protection_homotopy","true_inlet_lift",
                             "axis_support_gap","tent_control","tent_gap_derivative","peak","raw_sha256",
                             "core_arc_curvature_residual","measured_full_inlet_jet")}
    row.update(residual=meta["audit"]["metric_l1"],minimum_A=response["minimum_A"],disk_residual=response["full_darboux_grid_max"])
    print(json.dumps({"verified_steep_material":row}),flush=True)
    material_frenet_cubic.source_port=lambda _:port()[0]
    material_frenet_cubic.check(o.source,packet,o.out/"cubic.json")
    (o.out/"port-return.json").write_text(json.dumps(row,indent=2)+"\n")

if __name__=="__main__":main()
