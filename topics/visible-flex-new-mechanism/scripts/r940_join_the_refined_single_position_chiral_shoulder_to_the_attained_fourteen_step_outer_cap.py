"""Keep all fourteen attained outer corrections while changing the hard position and its true boundary jets."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import r940_recover_the_whole_spectral_chiral_cap_by_pole_regular_cartesian_minimax as root
from r940_evaluate_the_actual_spectrally_extended_chiral_cap_at_arbitrary_material_points import Evaluator, ext

PI=np.pi


def checked(base,name,expected=None):
    p=next(base.rglob(name))
    m=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""):m.update(b)
    h=m.hexdigest()
    if expected is not None and expected!=h:raise ValueError((str(p),h,expected))
    return np.load(p),h


def seed_and_world(rootdir,cfg):
    core,cs=checked(rootdir,"angular-primitive-single-position-chiral-shoulder.npz",cfg.get("core_member_sha"))
    parent,ps=checked(rootdir,"chiral-closed-cap-with-a-developed-periodic-negative-strip.npz",cfg["parent_member"])
    source,ss=checked(rootdir,"spectrally-extended-physical-chiral-cap-and-waist-terminal.npz",cfg["seed_member_sha"])
    final,fs=checked(rootdir,"actual-final-physical-spectral-cap.npz",cfg["final385_sha"])
    # Retain the precise degrees, switch, decay rates and old world. The new
    # position itself supplies all three traces used in the extension.
    meta={key:core[key] for key in ("shared_deviation_jet","control_coefficients")}
    meta.update({key:source[key] for key in ("outward_extension_parameters","outward_extension_modes")})
    seed=Evaluator(meta,parent,cfg)
    directions=root.Directions(seed.b,cfg["physical_basis_count"],cfg["physical_frequency"],cfg["physical_degree"])
    coeff=final["physical_coefficients"]
    if coeff.shape!=(len(directions.axes),):raise ValueError("dimension")
    return seed,root.World(seed,directions,coeff),dict(core=cs,spectral=ss,parent=ps,outer=fs)


def price(w,sp):
    nr,nu,rt,au=sp
    t=(np.arange(nr)+rt)*PI/(2*nr)
    u=(np.arange(nu)+au)*2*PI/nu
    tt=np.repeat(t,nu);uu=np.tile(u,nr)
    jets=w.jets(tt,uu)
    info=ext.seam.prices(jets,(nr,nu),.284)
    i=info["focal_index"];info["worst_y_u"]=[float(np.cos(tt[i])),float(uu[i])]
    hard=np.cos(tt)<=w.b
    J=w.seed.dev.rad(np.zeros(1)) if hasattr(w.seed.dev,"rad") else None
    J=ext.seam.profile()(np.cos(tt[hard])*ext.seam.L/w.b)[0]
    tang=np.stack((jets[1,hard]/(-np.sin(tt[hard])*ext.seam.L/w.b)[:,None],jets[2,hard]/J[:,None]),axis=1)
    info["hard_spectral"]=float(abs(np.linalg.eigvalsh(tang@tang.swapaxes(1,2))-1).max())
    return info


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    seed,w,ids=seed_and_world(base,cfg);report=dict(members=ids,grid=cfg["bridge_grids"],coefficients=len(w.coefficients))
    report["full_prices"]=[price(w,g) for g in cfg["bridge_grids"]]
    report["changed_world_steps"]=0
    np.savez_compressed(out/"fourteen-step-outer-cap-with-the-refined-angular-position-shoulder.npz",
        physical_coefficients=w.coefficients,control_coefficients=seed.dev.waist.control,
        parameters=[seed.b,seed.end,seed.g0,seed.rate],modes=len(seed.k)-1,
        directions=[w.directions.n,w.directions.frequency,w.directions.degree],**ids)
    (out/"physical-core-transfer-and-full-pair-prices.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report),flush=True)


if __name__=="__main__":main()
