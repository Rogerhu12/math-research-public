"""Authenticate the actual predecessor of an exchanged quadratic torus solve."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE=Path(__file__).resolve().parent


def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    out=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


parents=load("3f95_short_full_metric_parents")
expected={
    "r372_f162":("b33c43c9235996678dcb9ec65edb94814e7c232b6b0075b89bcb52c3a8864b73",4,
                  "1bf5e8279af0ef9ec1e34cb401e7bdbab9ede93c9d198e50fe9969c9e112e3b8"),
    "original_6774":("bbf9bbecd0ff8d700a8f107eb1b0a7934148086192b41902762d78005f98ff94",3,None),
}


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("case",choices=expected)
    ap.add_argument("phase",choices=["ancestry","packet"])
    ap.add_argument("--work",type=Path,required=True)
    ap.add_argument("--sites",type=Path,required=True)
    ap.add_argument("--position",type=Path)
    ap.add_argument("--fitted",type=Path)
    ap.add_argument("--github-output",type=Path)
    o=ap.parse_args()
    start=parents.CASES[o.case];tail,n,external_coefficient=expected[o.case]
    chain=read(o.work/"complete-stress-continuation.json");sites=read(o.sites)
    if (chain["target"]!=start["target"] or chain["reference"]!=start["reference"] or
        chain["starting"]!=[start[k] for k in ("target","parent","coefficient")] or
        len(chain["accepted"])!=n or len(chain["ancestors"])!=5+n or
        chain["fields"][-n-1]!=start["parent"] or chain["fields"][-1]!=tail or
        sites["field"]!=tail or sites["target"]!=start["target"] or sites["accepted"]!=n):
        raise ValueError("The stored physical chain does not start and end at the required registered inputs")
    subject=start["parent"]
    coef=None
    arrsha=load("3f95_short_toroidal_chart_strain").D.arrsha
    for record,(result,archive) in zip(chain["accepted"],chain["ancestors"][-n:],strict=True):
        q=read(Path(result));p=Path(archive);file_id=sha(p)
        if not (q["field"]==record["field"]==file_id and q["target"]==record["target"]==start["target"]
                and q["parent"]==record["parent"]==subject and record["receipt"]==sha(Path(result))):
            raise ValueError("The predecessor's accepted archive changed")
        with np.load(p,allow_pickle=False) as z:
            coef=arrsha(np.ascontiguousarray(z["c"],dtype="<f8"))
            if (q["coefficient"]!=record["coefficient"] or str(z["coef"])!=coef or coef!=q["coefficient"]
                or str(z["parent"])!=subject or str(z["target"])!=start["target"]):
                raise ValueError("Physical coefficient bytes do not match the authenticated archive")
        subject=file_id
    if (subject!=tail or coef!=sites["coefficient"] or (external_coefficient and coef!=external_coefficient)):
        raise ValueError("The physical predecessor does not bind the final coefficients")
    if o.phase=="packet":
        if not o.position or not o.fitted:ap.error("The complete interval packet and the frozen reference are required")
        p=read(o.position)
        if (p["actual"]!=tail or p["final_coefficient"]!=coef or p["target"]!=start["target"]
            or any(p[k]!=start[k] for k in ("reference","spectral","spectral_coefficient","native","local"))
            or len(p["chart"])!=5+n or p["base_packet"]!=start["fitted"] or sha(o.fitted)!=start["fitted"]):
            raise ValueError("The full interval surface differs from the authenticated physical branch")
    out=dict(stage="exact_compound_parent_for_quadratic_spectral_exchange",case=o.case,phase=o.phase,
             target=start["target"],field=tail,coefficient=coef,path=str(o.work),sites=str(o.sites))
    print(json.dumps(out,separators=(",",":")),flush=True)
    if o.github_output:
        with o.github_output.open("a") as f:
            for k in ("target","field","coefficient","path","sites"):f.write(f"{k}={out[k]}\n")


if __name__=="__main__":main()
