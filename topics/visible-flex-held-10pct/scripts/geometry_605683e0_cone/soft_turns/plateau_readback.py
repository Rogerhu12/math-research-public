"""Reconstruct the actual sampled geometry, disk and native Frenet margin of the broad or narrow plateau."""
import argparse
import json
from pathlib import Path

import numpy as np
import broad_protected as broad
from material_frenet_cubic import check
from plateau_profile import PlateauTurns
from regular_joint import CAP
from regular_cap_factory import FIXED_R052_W030
from solve import digest,write
from steep_joint import disk_port

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("source","packet","out"):p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    meta=json.loads((a.packet/"summary.json").read_text())
    resp=json.loads((a.packet/"response.json").read_text())
    disk=FIXED_R052_W030
    if (not meta["solver_success"] or meta["config_sha256"]!=disk.sha256 or meta["cap_metric_sha256"]!=disk.sha256
       or meta["physical_shoulder_kind"]!=PlateauTurns.family or meta["physical_shoulder_sha256"]!=digest(Path(__file__).with_name("plateau_profile.py"))):
        raise ValueError("Incompatible material shoulder or radius/slope")
    for name,key in (("state.npz","raw_sha256"),("physical.npz","quintic_sha256"),("response.json","cap_response_sha256")):
        if digest(a.packet/name)!=meta[key]:raise ValueError("Different complete the source "+name)
    if resp["metric_sha256"]!=disk.sha256 or resp["cap_field_sha256"]!=digest(a.packet/"cap-field.npz"):
        raise ValueError("The complete finite cap is not on this disk")
    broad_case=meta["material_halfwidth"]==broad.HALFWIDTH
    if broad_case and meta["target_curvature"]!=broad.K:raise ValueError("Different broad exact core")
    row={key:meta[key] for key in ("modes","protection_homotopy","true_inlet_lift","material_halfwidth","target_curvature",
        "measured_full_inlet_jet","core_arc_curvature_residual","nodes","normalized_bc","rms","peak","axis_support_gap",
        "tent_control","tent_gap_derivative","raw_sha256","quintic_sha256","config_sha256")}
    row.update(accepted_cap_sha=resp["cap_field_sha256"],projected_boundary_gap=resp["all_represented_first_gap"],
        projected_second_gap=resp["all_represented_second_gap"],metric_l1=meta["audit"]["metric_l1"],disk_minimum_A=resp["minimum_A"],
        full_sampled_disk_darboux=resp["full_darboux_grid_max"],disk_modes=resp["cap_angular_modes"])
    if broad_case:row["tent_lambda"]=meta["tent_control_lambda_derivative"]
    print(json.dumps({"complete_plateau_readback":row}),flush=True);write(a.out/"verified.json",row)
    check(a.source,a.packet,a.out/"cubic.json",profile=PlateauTurns,port_source=lambda _:disk_port(disk)[0],
          core_builder=broad.install if broad_case else None)
if __name__=="__main__":main()
