"""Develop and certify the actual R=.52 W=.30 cap attached to a complete protected shoulder tensor."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

from regular_cap_darboux import digest,write
from regular_cap_factory import FIXED_R052_W030
from regular_cap_certify import certificate

HERE=Path(__file__).resolve().parent

def one(folder,name):
    f,=Path(folder).rglob(name)
    return f

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("joint","representation","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--radial-fit",type=int,default=22)
    p.add_argument("--localization",type=int,default=8)
    p.add_argument("--protection",type=float,default=1.,help="Required actual core homotopy of the supplied field")
    a=p.parse_args();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    d=FIXED_R052_W030;j=one(a.joint,"summary.json");folder=j.parent
    summary=json.loads(j.read_text());cp=folder/"cap-field.npz";response=folder/"response.json";rr=json.loads(response.read_text())
    tensor=one(a.representation,"protected-tensor.npz");prov=json.loads((tensor.parent/"provenance.json").read_text())
    if not (summary["solver_success"] and summary["true_inlet_lift"]==1. and 0.<=a.protection<=1. and summary["protection_homotopy"]==a.protection
            and prov["exact_full_inlet"] and prov["exact_circular_window"]==(a.protection==1.)
            and digest(j)==prov["source_metadata_sha256"] and digest(tensor)==prov["tensor_sha256"]
            and digest(cp)==rr["cap_field_sha256"] and digest(response)==summary["cap_response_sha256"]
            and digest(folder/"physical.npz")==summary["quintic_sha256"]==prov["source_physical_sha256"]
            and digest(folder/"state.npz")==summary["raw_sha256"]==prov["source_raw_sha256"]
            and summary["cap_metric_sha256"]==rr["metric_sha256"]==d.sha256):
        raise ValueError("The nonlinear cap and protected Cartesian tensor must be the same complete physical step")
    with np.load(cp,allow_pickle=False) as z:
        if z["cut"].item()!=summary["quintic_sha256"] or z["metric"].item()!=d.sha256 or z["scale"].item()!=1.:
            raise ValueError("Different cap coefficients or normalization")
        b=z["b"].copy();H=z["H"].copy()
    with np.load(tensor,allow_pickle=False) as z:
        if not np.all(z["alpha_jets"][...,-1]==0):raise ValueError("Nonzero omitted analytic correction at physical cut")
        high=int(np.max(z["odd"]));radius=float(z["radius_jets"][0,0,-1]);rate=float(z["radius_jets"][1,0,-1])
        if abs(radius-d.radius)>2e-12 or rate>=0:raise ValueError("Different disk radius or physical orientation")
    roll=dict(source_joint=digest(j),source_tensor=digest(tensor),cap_field=digest(cp),cap_metric=d.sha256,
              true_inlet=summary["true_inlet_lift"],protection=summary["protection_homotopy"],exact_circular_window=prov["exact_circular_window"],
              frozen=summary["fixed"],peak=summary["peak"],intermediate_angle=summary["intermediate_cone_angle"],samples=[])
    write(out/"binding.json",roll)
    cert=certificate(cp,out/"height-polynomial-continuous.json",radius=d.radius,slope=d.slope,metric_sha=d.sha256,expected_field=digest(cp))
    print(json.dumps(dict(unjoined_continuous=cert["continuous_developed_metric_operator_error"],minimum_A=cert["minimum_A"],minimum_D=cert["minimum_D"])),flush=True)
    na=2**int(np.ceil(np.log2(max(1024,2*high+4,8*(b.shape[0]-1)+8))))
    disk=out/"unjoined-cartesian-source.npz";previous=None
    for nr in (513,1025):
        obs,ring,X=d.cartesian(b,H,nr,na)
        if previous is not None:obs["grid_position_difference"]=float(np.max(np.linalg.norm(X[::2]-previous,axis=2)))
        previous=X
        roll["samples"].append(obs)
        write(out/"binding.json",roll)
        print(json.dumps(obs),flush=True)
    np.savez_compressed(disk,r=np.linspace(0.,d.radius,nr),theta=ring["theta"],X=X)
    np.savez_compressed(out/"actual-unjoined-cap-rim.npz",**ring)
    definition=out/"bound-polynomial";full=out/"common-seam-certificate"
    subprocess.run([sys.executable,HERE/"regular_tensor_cap.py","--tensor",tensor,"--capstate",cp,"--disk",disk,
                    "--config",d.config_path,"--order",str(a.localization),"--radial",str(a.radial_fit),"--out",definition],check=True)
    subprocess.run([sys.executable,HERE/"regular_tensor_certificate.py","--tensor",tensor,"--capstate",cp,
                    "--base",definition/"cartesian-cap-basis.npz","--config",d.config_path,"--out",full],check=True)
    result=json.loads((full/"continuous-cartesian-cap.json").read_text());roll["common_seam"]=result
    if result["tensor_sha256"]!=digest(tensor) or result["cap_state_sha256"]!=digest(cp):
        raise ValueError("Different final physical two-jet target")
    subprocess.run([sys.executable,HERE/"regular_tensor_position.py","--tensor",tensor,"--field",cp,
                    "--basis",definition/"cartesian-cap-basis.npz","--certificate",full/"continuous-cartesian-cap.json",
                    "--config",d.config_path,"--out",full/"complete-radius.json"],check=True)
    roll["position"]=json.loads((full/"complete-radius.json").read_text())
    write(out/"complete.json",roll)
    print(json.dumps(dict(shared_twojet=result["exact_common_cartesian_twojet"],metric=result["continuous_relative_metric_operator_error"],
                          curvature=result["actual_principal_curvature_max"],support=result["outward_support_lower"],
                          radius=roll["position"]["all_point_radius_upper"],rim_metric_lower=roll["position"]["prescribed_rim_metric_lower"]["absolute_lower"])),flush=True)
if __name__=="__main__":main()
