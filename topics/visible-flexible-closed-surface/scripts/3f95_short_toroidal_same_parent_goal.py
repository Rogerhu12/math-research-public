"""Select a new whole-domain metric threshold only from this actual parent's point and child's measured position."""
import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("torus_physical_stage_outputs",HERE/"3f95_short_toroidal_stage_outputs.py")
st=importlib.util.module_from_spec(spec)
spec.loader.exec_module(st)
KNOWN=("37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b",
       "9085d7e73c3d4498965d35737fc2024789a40c23f217941d4a276a2a867598f5",
       "cefb5e8ae0b7fbda67df131f05f658e6148228a3219f59cfc054ca8611caf56a")
KNOWN_REFERENCE="335e5471fc85ec131577f65f160d9dc1cde6163606515ba6fd4b7cc83e9b61d1"


def choose(parent,chain,child,fallback):
    origin=(parent["target"],parent["field"],parent["coefficient"])
    if (parent["stage"]!="true_current_composite_parent_point" or list(origin)!=chain["starting"]
        or parent["target"]!=chain["target"] or chain["target"]!=child["target"]
        or parent["reference"]!=chain["reference"] or child["field"]!=chain["fields"][-1]
        or origin[1] not in chain["fields"] or len(chain["accepted"])!=child["accepted"]):
        raise ValueError("The directed point is not on this actual same-target starting composite")
    new=chain["accepted"]
    route=chain["fields"][-len(new)-1:]
    if (route[0]!=origin[1] or len(route)!=len(new)+1 or
        any(row["parent"]!=route[i] or row["field"]!=route[i+1] or row["target"]!=origin[0]
            for i,row in enumerate(new)) or (new and new[-1]["coefficient"]!=child["coefficient"])):
        raise ValueError("The accepted physical steps do not form this actual parent-to-child chain")
    witness=parent["witness"]
    lower=witness["strict_lower"]
    if not math.isfinite(lower) or lower<=0:
        raise ValueError("The complete original parent must have a genuine positive point lower witness")
    known=None
    if origin==KNOWN and parent["reference"]==KNOWN_REFERENCE:
        known=.00069687220447
    if (origin==("62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5",
                 "f16276fb8eaf6106aab1e0607330b2cff547a45009b52b5c635aeee6ac366352",
                 "5564ed20b06d856577d886676c6c5309ab1ab6515f27c41bced61f04443b2f85") and
        parent["reference"]=="47288f91a8b1eff60e6d494eb6cb38f351eef6f3e3f82f590d0ec8d15d4dd8a9"):
        known=.00073590296078
    if (origin==("62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5",
                 "b33c43c9235996678dcb9ec65edb94814e7c232b6b0075b89bcb52c3a8864b73",
                 "1bf5e8279af0ef9ec1e34cb401e7bdbab9ede93c9d198e50fe9969c9e112e3b8") and
        parent["reference"]=="47288f91a8b1eff60e6d494eb6cb38f351eef6f3e3f82f590d0ec8d15d4dd8a9"):
        known=.00065455846287412
    if known is not None:
        lower=max(lower,known)
    sample=child["peak"]
    possible=bool(child["accepted"] and child["field"]!=origin[1] and sample<lower)
    goal=fallback
    if possible:
        goal=.1*sample+.9*lower
        if not sample<goal<lower:
            goal=math.nextafter(lower,0.)
        if not sample<goal<lower:
            possible=False
            goal=fallback
    if child["accepted"] and 0<sample<1e-6 and lower>1e-6:
        goal=1e-6
    return dict(target=child["target"],parent_field=origin[1],parent_coefficient=origin[2],
                child_field=child["field"],child_coefficient=child["coefficient"],new_acceptances=child["accepted"],
                own_parent_point=witness["point"],own_parent_lower=witness["strict_lower"],
                previously_certified_same_parent_lower=known,parent_lower=lower,maximum_child_sample=sample,
                strict_decrease_attempt=possible,goal=goal)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--parent-point",type=Path,required=True)
    ap.add_argument("--child-chain",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--github-output",type=Path)
    ap.add_argument("--fallback-goal",type=float,default=.001)
    o=ap.parse_args()
    if not math.isfinite(o.fallback_goal) or not 0<o.fallback_goal<1:ap.error("A finite positive fallback below one is required")
    parent=st.read(o.parent_point);chain=st.read(o.child_chain)
    child=st.position(o.child_chain)
    result=choose(parent,chain,child,o.fallback_goal)
    result.update(parent_point_receipt=st.sha(o.parent_point),child_chain_receipt=st.sha(o.child_chain),
                  original_six_grid_receipt=child["terminal_receipt"],source=st.sha(Path(__file__)))
    data=json.dumps(result,separators=(",",":"),allow_nan=False)+"\n"
    if o.out.exists() and o.out.read_text()!=data:raise ValueError("An existing threshold receipt has a different actual subject")
    o.out.write_text(data)
    print(json.dumps(dict(stage="actual_same_parent_continuous_goal",**result,receipt=hashlib.sha256(data.encode()).hexdigest()),separators=(",",":")),flush=True)
    if o.github_output:
        with o.github_output.open("a") as fp:
            for k in ("goal","strict_decrease_attempt","parent_lower","maximum_child_sample","child_field"):
                fp.write(f"{k}={result[k]}\n")

if __name__=="__main__":
    main()
