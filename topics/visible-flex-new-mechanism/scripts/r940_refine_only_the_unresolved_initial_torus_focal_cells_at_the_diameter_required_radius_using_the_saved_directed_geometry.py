"""Refine only those authentic raw material cells whose whole-interval focal lower bound is still too small."""
import hashlib
import json
import subprocess
import tarfile
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


def one(name):
    files=list(Path(".").rglob(name))
    if len(files)!=1:raise ValueError((name,len(files)))
    return files[0]


def main():
    source=json.loads(one("entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json").read_text())
    markers=json.loads(one("current-centered-materials-and-affine-image-motion.json").read_text())
    saved=one("directed-initial-position-normal-and-material-grid.npz")
    with np.load(saved) as z:
        labels=z["integer_stations"][:,:5]
        unit=int(z["focal_radius_unit"])
        radii=z["focal_bounds"]
    if unit!=2**20 or radii.shape!=(len(labels),2):
        raise ValueError("bad certified material station grid")
    lower=Q(source["net_diameter"][0])/10
    upper=Q(markers["D0_upper"])/10
    if source["complete"]:upper=min(upper,Q(source["diameter_upper"])/10)
    if not lower<=upper:raise ArithmeticError("inconsistent initial diameter certificates")
    k=-(-(upper.numerator*unit)//upper.denominator)
    floor=(lower.numerator*unit)//lower.denominator
    active=labels[radii[:,0]<k]
    first_upper=int(radii[:,1].min())
    first_witness=labels[int(radii[:,1].argmin())].tolist()
    archive=one("actual-initial-focal-oracle-and-verified-world-inputs.tgz")
    sha=hashlib.sha256(archive.read_bytes()).hexdigest()
    prior=list(Path("prior-focal").glob("initial-reach-focal-subdivision-result.json"))
    if len(prior)>1:raise ValueError("ambiguous held prefix")
    if prior:
        previous=json.loads(prior[0].read_text())
        if previous["oracle_sha256"]!=sha or previous["dyadic_target"]!=k or previous["dyadic_diameter_lower"]!=floor:
            raise ValueError("the previous uncertain cells concern a different geometry or radius")
        if previous["strict_initial_focal_exclusion"] or previous["remaining"]==0:
            raise ValueError("the earlier focal decision was complete")
        path=Path("prior-focal/remaining-new-initial-focal-labels.txt")
        active=np.loadtxt(path,dtype="<i8",ndmin=2)
        if active.shape!=(previous["remaining"],5):raise ValueError("incomplete held label sequence")
        first_upper=min(first_upper,previous["best_point_upper_units"])
        if first_upper==previous["best_point_upper_units"]:first_witness=previous["best_raw_cell"]
    with tarfile.open(archive) as arc:
        manifest=json.load(arc.extractfile("initial-focal-input-manifest.json"))
        for name,record in manifest.items():
            if Path(name).name!=name:raise ValueError("unexpected path in the geometric oracle")
            data=arc.extractfile(name).read()
            if len(data)!=record["bytes"] or hashlib.sha256(data).hexdigest()!=record["sha256"]:
                raise ArithmeticError(("wrong prepared input",name))
            Path(name).write_bytes(data)
    engine=Path("initial-diameter-net.cpp").read_text()
    marker="int main(){\n    phase=0;read_parameters();nets();"
    if engine.count(marker)!=1:raise ValueError("unknown frozen geometry engine")
    fresh=engine.replace(marker,marker.replace("int main()","int retained_diameter_entry()"))+"\n"+Path(__file__).with_suffix(".cpp").read_text()
    Path("initial-focal-subdivision.cpp").write_text(fresh)
    excluded=first_upper<=floor
    if len(active) and not excluded:
        rows=Path("initial-focal-subdivision-input.txt")
        with rows.open("w") as f:
            print(k,floor,len(labels)-len(active) if not prior else 0,len(active),file=f)
            np.savetxt(f,active,fmt="%d")
        subprocess.run(["g++","-std=c++17","-O3","-fno-fast-math","-ffp-contract=off","initial-focal-subdivision.cpp","-o","initial-focal-subdivision"],check=True)
        subprocess.run(["./initial-focal-subdivision"],check=True)
        visited,passed,remaining,checked,value,ex,*witness=map(int,Path("initial-directed-focal-refinement-counts.txt").read_text().split())
        if value<first_upper:first_upper,first_witness=value,witness
        excluded=bool(ex)
    else:
        visited,passed,checked,remaining=0,0,0,len(active)
        with Path("remaining-new-initial-focal-labels.txt").open("w") as f:np.savetxt(f,active,fmt="%d")
    initial_complete=bool(source["complete"] and not excluded and remaining==0)
    out=dict(oracle_sha256=sha,source_stage=source["stage"],whole_original_cover=source["complete"],
        radius_denominator=unit,dyadic_target=k,dyadic_diameter_lower=floor,required_radius_upper=str(upper),
        initial_diameter_lower=str(10*lower),whole_initial_focal_lower=str(Q(k,unit)) if initial_complete else None,
        strict_initial_focal_exclusion=excluded,best_point_upper_units=first_upper,best_raw_cell=first_witness,
        smallest_certified_point_upper=str(Q(first_upper,unit)) if first_upper<=8*unit else None,
        initial_uncertain_in_this_run=len(active),visited=visited,passed=passed,point_checks=checked,remaining=remaining,
        resumed=bool(prior),whole_surface_focal_threshold_certified=initial_complete)
    Path("initial-reach-focal-subdivision-result.json").write_text(json.dumps(out,indent=2))
    print("RESULT "+json.dumps(out,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
