"""Use the R338 physical enclosure with the sharper closed diameter budget."""
import argparse
import importlib.util
import json
from pathlib import Path
p=Path(__file__).with_name("3f95_strong_overlap_geometry.py")
spec=importlib.util.spec_from_file_location("composite_geometry",p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","seed","frenet","local","overlap","out"):ap.add_argument(n,type=Path)
    ap.add_argument("--angles",type=int,default=320);ap.add_argument("--radial",type=int,default=2000)
    ap.add_argument("--batch",type=int,default=160);ap.add_argument("--depth",type=int,default=5)
    ap.add_argument("--collar-modes",type=int,default=320);ap.set_defaults(height=1.55,kappa=8.84,inlet_only=False)
    o=ap.parse_args();r=mod.run(o);r["kappa"]=o.kappa;r["reach"]=.113
    if r["remaining"]==0:
        if any(x["acceptedBounds"]["norm"]>=1.737 or x["acceptedBounds"]["mixed"]>=3.590 for x in r["steps"]):
            raise ArithmeticError("The sharper mixed or non-arm diameter budget was not demonstrated")
    import hashlib
    r["budgetSourceSHA"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    with o.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
