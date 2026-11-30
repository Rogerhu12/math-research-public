"""Price both signed Rayleigh rows of the crown exchange and test both directions on every material site."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("physical_crown64",HERE/"3f95_r262_ascending_additive_64.py")
base=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)
fixed,quad,source=base.fixed,base.quad,base.source
price=fixed.load("3f95_r262_ascending_priced_support")
PARENT="c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d"
COEF="3d2731f7418ef866c1a3429dcd56e4c3b8da7c49bea1af7037ab2f997a865587"


def directions(models,jets,observations,windows,selected=None):
    if selected is not None:
        raise ValueError("This independent bounded-price search starts from the actual 32-span parent")
    spans,modes=base.SPACE
    channels=3*modes+2
    rows=np.unique(np.concatenate([base.compact.support_rows(fixed,spans,a,b) for a,b in windows]))
    for model in models:
        base.compact.check_radial_zeros(model,rows,*windows[0],windows[1:])
    peak=max(o["gram"] for o in observations)
    scales=[peak/o["gram"] for o in observations]
    for limit in (6,modes):
        count=3*limit+2
        active=(channels*rows[:,None]+np.arange(count)).ravel()
        local=[]
        for m,j in zip(models,jets,strict=True):
            r,a=m["ops"]
            local.append(dict(m,ops=([v[:,rows] for v in r],[v[:,:,:count] for v in a]),original_jets=j))
        packs=[base.nested.actual_sites(m,j) for m,j in zip(local,jets,strict=True)]
        raw=np.concatenate([v*scale for (v,_),scale in zip(packs,scales,strict=True)])
        jac=np.concatenate([v*scale for (_,v),scale in zip(packs,scales,strict=True)])
        proposed,rounds=price.physical(base.curvature,local,jets,observations,raw,jac)
        source.emit("actual_crown_signed_row_pricing",angular_limit=limit,active_position_parameters=len(active),
                    signed_active_rows=2*len(raw),full_material_sites=[len(m["u"])*len(m["t"]) for m in models],
                    max_seconds_per_lp=25,pricing_rounds=rounds)
        for name,d in (("priced",proposed),("rms22",fixed.propose(raw,jac,peak,22))):
            if d is None:
                continue
            full=np.zeros((spans-1)*channels)
            full[active]=d
            yield f"overlay-{limit}-{name}",full


def run(o):
    start=json.loads(o.report.read_bytes())
    last=start["history"][-1]
    if ((last["field"],last["coefficient"])!=(PARENT,COEF) or start["selected_control_replay"]["verified_steps"]!=12
            or quad.digest(o.report.parent/last["path"])!=PARENT):
        raise ValueError("The actual twelve-step c4b3 position has not been restored")
    if quad.digest(Path(base.__file__))!="3940ac0e92589f9800f21e92544cdf852379b73d451a8b98fa5392eca1ae3700":
        raise ValueError("Different physical additive replay interface")
    o.replay_recipe=None
    if base.controls(o.replay_recipe,last)!=[]:
        raise ValueError("The independent group must start from a literal zero increment")
    base.candidate_directions=directions
    base.run(o)
    p=o.out/"additive-receipt.json"
    record=json.loads(p.read_bytes())
    if (record["base"],record["base_coefficient"])!=(PARENT,COEF):
        raise ValueError("Incorrect genuine position after opening the new compact group")
    prior=PARENT;observers=record["base_observations"]
    for row in record["history"]:
        archive=o.out/row["path"]
        if (row["parent"]!=prior or quad.digest(archive)!=row["field"] or row["target"]!=start["target"]
                or not all(q["violation"]==0 and q["gram"]<p["gram"]*(1-quad.GAIN)
                           for p,q in zip(observers,row["observations"],strict=True))):
            raise ArithmeticError("The complete nonlinear four-grid chain failed")
        with np.load(archive,allow_pickle=False) as z:
            if (source.digest(z["x"])!=row["coefficient"] or str(z["additive_base_field"])!=PARENT or
                    str(z["additive_base_coefficient"])!=COEF):
                raise ValueError("Different physical 32+64 additive position")
        observers=row["observations"];prior=row["field"]
    record.update(pricing="both-signed-Rayleigh-rows-at-all-exchange-sites",pricing_source=quad.digest(Path(price.__file__)),
                  production_driver=quad.digest(Path(__file__)),base_replay=quad.digest(o.report))
    p.write_text(json.dumps(record,separators=(",",":"),allow_nan=False)+"\n")
    source.emit("actual_bounded_price_terminal",parent=PARENT,parent_coefficient=COEF,accepted=len(record["history"]),
                terminal=prior,observations=observers,record=quad.digest(p))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("manifest","warm","report","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    parser.add_argument("--steps",type=int,default=4,choices=range(1,9))
    run(parser.parse_args())
