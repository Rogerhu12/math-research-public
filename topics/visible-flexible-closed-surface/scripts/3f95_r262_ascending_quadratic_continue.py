"""Follow the recorded 543a physical parent and refine it on its four original material grids."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ascending_nested", HERE / "3f95_r262_ascending_nested_successor.py")
nested = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nested)
fixed, source = nested.fixed, nested.source
HISTORICAL = [
    (16, 12, 1, "rms22", 0.015625, "959c0a6e8bf4c638e4a341e332636f169274cdbdf6b5d6acafc215c805f18cd3", "b103a0d2fcfc4afebfbc1f02939fee911e6771d2056d3f113b846ba89f40d831"),
    (16, 12, 2, "rms22", 0.0078125, "367493956c6f0c6e3e75896bc45b00b68748ceae1e7f829a038c3ff774cc3d21", "3153b5fd5040737fda78744deeff0862ff59daedfebe7f01b33cd27a974a2721"),
    (16, 12, 3, "curvature8.64-0.25", 0.0625, "fa0a3f73ba1765a1c46503fbdb22699cf4c08caf920152e0c1c730d282b9f372", "bb15247d6e35117889fde1f96b179ccfa2ea45bd1f8ad9217600c5ae4aaa7420"),
    (16, 12, 4, "curvature8.64-0.25", 0.015625, "f528550cb0bfc6ca6611bd09532698e5aff22b60b8385fae5d4a03084bc198da", "774307a768fcd79c123173bda24420ecdfcde8809a415ec00366de11faa1d05f"),
    (16, 12, 5, "curvature8.64-0.25", 0.03125, "35687b6e10c074f2cc8189cc47f863b956ba13cec734262acd4f8c49afa1570b", "ed445dea54e19a655bb35e200446da0fce104972066e05c02c04ffbb609042cb"),
    (16, 12, 6, "curvature8.675-0.25", 0.03125, "e7bdfabf7349919835809a2238aaeef64808ade8930ab39f4028ef6a993d873c", "3d674824521713dc640064d845fefef2106ca0212df81e16a118ecec47d227ab"),
    (16, 12, 7, "curvature8.64-0.25", 0.03125, "3de8a12962280685bb502e8273e8822ffa8d9e8d318529b41e4c0ea2be6fbcb6", "df70d46e15c217c57bfd6dff4a9528f18fbd4e99fff423ba447cfcc14bc0f76c"),
    (16, 12, 8, "curvature8.64-0.25", 0.0625, "eadb681f4e5dfb9e31ed5760b9d423bd5e124681f9c75b11f9979410dce931b5", "d40964f58110616ecac80d0e9d6e055b4649e50ad9b2d0e5743c78966a1b2c32"),
    (16, 12, 9, "curvature8.675-0.25", 0.015625, "2ded5d6868e489cfca4c82d3a2284350619e50ef0b190915ef05ac09f30ad679", "c7dab32288d472d210063afdcbaecb425404e4073a2060883d16f9d6119858cc"),
    (16, 12, 10, "curvature8.675-0.25", 0.015625, "c4ac033b871e551b0332ed2d716a3ac62a2d6dd0b6274af54ea2eb8d5632b415", "46c275fcd922ca7a225c6da0260390183f2ea93dc17927156145c66e4cde79b1"),
    (16, 12, 11, "curvature8.675-0.25", 0.125, "787cefec59087341150442bdc62c411936269dc056336f0db2feabc21ebb9d76", "b4fb277f90cf4ad0608c8c8c5e4e8e10532bb5981398224f4fcf086a1a51bd25"),
    (16, 12, 12, "curvature8.64-0.25", 0.0625, "e6fdbb9f221fa07dcd4937500919eda23938159b5f1361eabda00c6dad287a2e", "c97d80363f198811335adeb119f67618772724774266c74168ab39f8343c567f"),
    (32, 16, 1, "curvature8.675-0.25", 0.0078125, "497e63c1a6f0bbfe8f8ce271d383411d6980e783c30fc41716b419f81aa209d4", "023cb91d83864b1ecc99dfc8d471ff44f73c3c20e4f17f4485bdd42c0ae22b15"),
    (32, 16, 2, "curvature8.675-1.0", 0.0078125, "20e1823f63a65ed9fc0d1387d81710f3b8151c90d3d1fbdcfc72694c9e0984c7", "2bdaa67fd0885e0fa9a03243b0d0353ab17eeaca9865daca57e5a9111fd821e4"),
    (32, 16, 3, "curvature8.675-1.0", 0.00390625, "543a85b312c4aa96fb128ab60045c14c42cfced931fe40d112d5c1b34c42d6ce", "308651ed8d5393715e8adce1ac7d3290d94dea2172832ee4fa92b9987f901604"),
]
MIN_ALPHA = 1.e-8
GAIN = 2.e-10


def digest(path):
    return source.inc.core.arc.hashfile(path)


def snapshot(path, x, space, meta):
    with path.open("xb") as fp:
        np.savez_compressed(fp, x=x, space=list(space), target_sha=nested.TARGET,
            source=meta["source"], design=list(meta["design"]), cut=meta["cut"],
            modal=json.dumps(meta["modal"], sort_keys=True))


def inspect_source(data, warmdir, current=False):
    warm = json.loads((warmdir/"same-g-receipt.json").read_bytes())
    parent = warmdir/"space8-8-step008.npz"
    parent_id=digest(parent)
    if warm["target_sha"] != nested.TARGET or (not current and parent_id!=nested.ALTERNATE):
        raise ValueError("Starting material field or frozen metric differs",parent_id,warm["target_sha"])
    original=warm["accepted"][-1]
    if (original["field"]!=parent_id or original["space"]!=[8,8] or original["step"]!=8 or
        not warm["sampled_geometry_feasible"]):
        raise ValueError("The supplied initial field is not its actual accepted 8/8 parent")
    with np.load(parent, allow_pickle=False) as z:
        x = z["x"].copy()
        meta = dict(source=str(z["source"]), cut=float(z["cut"]), design=tuple(z["design"]),
                    modal=json.loads(str(z["modal"])))
        if (source.digest(x) != original["coefficient"] or (not current and source.digest(x)!=nested.ALTERNATE_COEF)
            or tuple(z["space"]) != (8,8) or
            str(z["target_sha"]) != nested.TARGET or meta["cut"] != .85 or
            meta["design"] != (1.05,1.25,.07,.4089625397995302,0.)):
            raise ValueError("Incorrect numerical source, placement, field, or frozen metric")
    family = fixed.family(data,None)
    ports = family.at(meta["cut"],0)
    if ports.payload_sha != source.EXPECTED:
        raise ValueError("Incorrect genuine R358 donor")
    left = source.left(ports,source.MID)
    d = source.Design(meta["design"],tuple(float(left[0,0,:,j].mean()) for j in (0,2)))
    return x,meta,nested.create_models(ports,d,meta["modal"],warm),parent_id


def set_space(models, space, length):
    for model in models:
        model["ops"] = fixed.tensor(model["t"],model["u"],*space,length)


def current_data(models,x):
    jets = [fixed.physical(m,x) for m in models]
    obs = [fixed.observation(m,j) for m,j in zip(models,jets)]
    packs = [nested.actual_sites(m,j) for m,j in zip(models,jets)]
    for model,(rows,_) in zip(models,packs,strict=True):
        model["active_Gram_count"]=len(rows)
    return jets,obs,np.concatenate([q for q,_ in packs]),np.concatenate([j for _,j in packs])


def recorded_direction(models,x,obs,raw,jac,name):
    if name == "rms22":
        return fixed.propose(raw,jac,max(q["gram"] for q in obs),22)
    curvature = fixed.load("3f95_r262_ascending_curvature_exchange")
    labels = [f"curvature{k}-{s}" for k in (curvature.RESERVE,8.64) for s in (1.,.25)]
    wanted = labels.index(name)
    solve = curvature.linprog
    calls = []
    def one_lp(*args,**kwargs):
        index = len(calls)
        calls.append(index)
        return solve(*args,**kwargs) if index == wanted else SimpleNamespace(success=False)
    curvature.linprog = one_lp
    try:
        dirs,_ = curvature.directions(fixed,models,x,obs,raw,jac,True)
    finally:
        curvature.linprog = solve
    if len(calls)!=4 or (dirs and (len(dirs)!=1 or dirs[0][0]!=name)):
        raise ArithmeticError(("Recorded physical curvature direction changed",name,dirs))
    return dirs[0][1] if dirs else None


def replay(models,x,meta,out,parent,current):
    length = meta["design"][3]
    previous = (8,8)
    exact_chain = parent==nested.ALTERNATE
    ancestry=[]
    for n,m,step,name,alpha,want,coef in HISTORICAL:
        space = (n,m)
        if space != previous:
            set_space(models,previous,length)
            before=[fixed.observation(mm,fixed.physical(mm,x)) for mm in models]
            x,_ = fixed.nested.embed(x,previous,space,length)
            set_space(models,space,length)
            after=[fixed.observation(mm,fixed.physical(mm,x)) for mm in models]
            if any(abs(a["gram"]-b["gram"])>3e-12 or a["violation"] for a,b in zip(after,before)):
                raise ArithmeticError("Same-material spline transfer changed the accepted geometry or four grid losses")
            previous = space
        jets,obs,raw,jac = current_data(models,x)
        direction = recorded_direction(models,x,obs,raw,jac,name)
        if direction is None:
            if not current:raise ArithmeticError(("No historical LP solution",space,step,name))
            name="rms22-current"
            direction=fixed.propose(raw,jac,max(q["gram"] for q in obs),22)
        trial=x+alpha*direction
        ev=[fixed.observation(mm,fixed.physical(mm,trial)) for mm in models]
        approved=all(a["violation"]==0 and a["gram"]<b["gram"]*(1-GAIN) for a,b in zip(ev,obs))
        if not approved:
            if not current:raise ArithmeticError(("Historical physical acceptance did not reproduce",space,step))
            selected=trial_on_direction(models,x,jets,obs,direction)
            if selected is None:
                source.emit("own_physical_direction_rejected",parent=parent,space=space,attempt=step)
                exact_chain=False
                continue
            _,alpha,trial,ev=selected
        archive=out/f"replay-space{n}-{m}-step{step:03d}.npz"
        snapshot(archive,trial,space,meta)
        got=digest(archive);actual_coef=source.digest(trial)
        exact_chain=exact_chain and (got,actual_coef)==(want,coef)
        if not exact_chain and not current:
            raise ArithmeticError(("Independent replay differs from actual recorded parent",step,got,want))
        row=dict(parent=parent,space=list(space),step=step,field=got,coefficient=actual_coef,
                 line=alpha,direction=name,historical_chain=bool(exact_chain),observations=ev)
        ancestry.append(row);source.emit("verified_single_physical_direction",**row)
        x=trial;parent=got
    (out/"verified-route.json").write_text(json.dumps(ancestry,separators=(",",":"))+"\n")
    if not ancestry or ancestry[-1]["space"] != [32,16]:
        if not current:
            raise ArithmeticError("The recorded route has no fine-space accepted field")
        transfer = out/"actual-final-nested-transfer-32-16.npz"
        snapshot(transfer,x,(32,16),meta)
        fine_parent=digest(transfer)
        source.emit("actual_fine_nested_transfer_identity",ancestor=parent,field=fine_parent,
                    coefficient=source.digest(x),space=[32,16],new_nonlinear_step=False)
        parent=fine_parent;exact_chain=False
    return x,parent,bool(exact_chain)


def delta_jets(model, direction):
    R,A=model["ops"]
    c=direction.reshape(R[0].shape[1],A[0].shape[-1])
    return [np.einsum("tk,uck->tuc",R[a]@c,A[b],optimize=True) for a,b in source.KEY]


def coefficients(model,jets,delta):
    """Original relative Gram residual equals Q0 + a*Q1 + a*a*Q2 at every grid point."""
    g=model["g"][:,None,:]
    v,u=jets[1:3]
    dv,du=delta[1:3]
    def dot(a,b):return np.einsum("...j,...j->...",a,b)
    mixed=np.sqrt(g[...,0]*g[...,1])
    q0=fixed.forms(model,jets)
    q1=np.stack((2*dot(v,dv)/g[...,0],(dot(dv,u)+dot(v,du))/mixed,2*dot(u,du)/g[...,1]),axis=-1)
    q2=np.stack((dot(dv,dv)/g[...,0],dot(dv,du)/mixed,dot(du,du)/g[...,1]),axis=-1)
    return q0,q1,q2


def line_candidates(lines,old):
    def score(a):
        return max(float(fixed.op(c+a*(b+a*q)).max())/v for (c,b,q),v in zip(lines,old))
    grid=np.unique(np.r_[0.,MIN_ALPHA,np.exp2(-np.arange(27)),1.])
    grid=grid[(grid>=MIN_ALPHA)|(grid==0.)]
    values=np.array([score(a) for a in grid])
    pool={float(a):float(b) for a,b in zip(grid[1:],values[1:]) if b<1-GAIN}
    # Keep all resolved low samples; locate each bracketed local minimum independently.
    for i in range(1,len(grid)-1):
        if values[i]<=min(values[i-1],values[i+1]) and values[i]<1:
            trial=minimize_scalar(score,method="bounded",bounds=(max(MIN_ALPHA,grid[i-1]),grid[i+1]),
                                  options={"xatol":2e-12,"maxiter":36})
            if trial.fun<1-GAIN:
                pool[float(trial.x)]=float(trial.fun)
    return sorted(pool,key=pool.get)


def check_fixture():
    rng=np.random.default_rng(327)
    shape=(7,11,3)
    jets=[rng.normal(size=shape) for _ in source.KEY]
    delta=[.07*rng.normal(size=shape) for _ in source.KEY]
    model={"g":.2+rng.random((7,2))}
    q0,q1,q2=coefficients(model,jets,delta)
    discrepancy=0.
    for a in (0.,1e-8,.00390625,.133,.75,1.):
        direct=fixed.forms(model,[y+a*dy for y,dy in zip(jets,delta)])
        discrepancy=max(discrepancy,float(np.max(abs(direct-(q0+a*(q1+a*q2))))))
    if discrepancy>1e-12:raise ArithmeticError(("Full Gram quadratic",discrepancy))
    source.emit("nonzero_true_quadratic_line_fixture",maximum=discrepancy)


def trial_on_direction(models,x,jets,obs,direction):
    old=[q["gram"] for q in obs]
    changes=[delta_jets(m,direction) for m in models]
    lines=[coefficients(m,j,d) for m,j,d in zip(models,jets,changes)]
    for a in line_candidates(lines,old):
        # Gram ranking uses the exact degree-two form. Acceptance recomputes all physical
        # Cartesian jets from the literal candidate coordinates, including both II signs.
        approximate=[fixed.observation(m,[v+a*dv for v,dv in zip(j,d)]) for m,j,d in zip(models,jets,changes)]
        if any(q["violation"]>0 for q in approximate):continue
        y=x+a*direction
        new=[fixed.observation(m,fixed.physical(m,y)) for m in models]
        predicted=[float(fixed.op(c+a*(b+a*q)).max()) for c,b,q in lines]
        if max(abs(q["gram"]-b) for q,b in zip(new,predicted))>1e-12:
            raise ArithmeticError(("Quadratic line and physical field disagree",a,predicted,new))
        if all(q["violation"]==0 and q["gram"]<r*(1-GAIN) for q,r in zip(new,old)):
            return max(q["gram"] for q in new),a,y,new
    return None


def read_successor(report, initial, meta):
    data = json.loads(report.read_bytes())
    if data["target"] != nested.TARGET or data["initial_8"] != initial:
        raise ValueError("Continuation belongs to another original parent or metric")
    if data["history"]:
        row = data["history"][-1]
        path = report.parent / row["path"]
    elif data.get("initial_state"):
        row = data["initial_state"]
        path = report.parent / row["path"]
    else:
        route = json.loads((report.parent/"verified-route.json").read_bytes())
        row = route[-1]
        n,m = row["space"]
        path = report.parent / f"replay-space{n}-{m}-step{row['step']:03d}.npz"
        if row["field"] != data["parent"]:
            raise ValueError("The stored selected route and final report disagree")
    if row["space"] != [32,16] or digest(path) != row["field"]:
        raise ValueError("Different physical continuation archive")
    with np.load(path, allow_pickle=False) as z:
        x = z["x"].copy()
        if (source.digest(x) != row["coefficient"] or tuple(z["space"]) != (32,16)
            or str(z["target_sha"]) != nested.TARGET or str(z["source"]) != meta["source"]
            or tuple(z["design"]) != meta["design"] or float(z["cut"]) != meta["cut"]
            or json.loads(str(z["modal"])) != meta["modal"]):
            raise ValueError("Different physical coefficients, placement, donor, or metric")
    return x, row


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("manifest","warm","out"):p.add_argument("--"+key,type=Path,required=True)
    src=p.add_mutually_exclusive_group(required=True)
    src.add_argument("--direct-nesting",action="store_true",help="Embed the actual 8/8 parent exactly through 16 to 32, round once, and start a new physical branch")
    src.add_argument("--field",type=Path,help="The actual archived 543a physical parent")
    src.add_argument("--continue-report",type=Path,help="Continue the actual retained terminal 32/16 field after this driver's previous search")
    src.add_argument("--replay-recorded",action="store_true",help="Solve only the 15 selected directions and verify each actual archive")
    p.add_argument("--current-line",action="store_true",help="Follow the actual current accepted input with its own four-grid geometry gates and identities")
    p.add_argument("--steps",type=int,default=10)
    p.add_argument("--candidate-directions",choices=("full","local","tracked-local","covered-local","interior-local","both"),default="full")
    o=p.parse_args()
    if o.steps<1:p.error("At least one physical continuation step is required")
    o.out.mkdir(parents=True,exist_ok=False)
    check_fixture()
    if o.current_line and not o.replay_recorded:p.error("--current-line applies only to a fully physically tested route")
    x,meta,models,initial=inspect_source(o.manifest,o.warm,o.current_line or bool(o.continue_report) or o.direct_nesting)
    parent=HISTORICAL[-1][5];exact_chain=True;previous_row=None;direct_receipt=None
    if o.direct_nesting:
        transfer=fixed.load("3f95_r262_ascending_direct_transfer")
        compact=fixed.load("3f95_r262_ascending_local_support")
        fixture=transfer.fixture(fixed)
        source.emit("nonzero_exact_direct_transfer_fixture",**fixture)
        width=meta["design"][3]
        set_space(models,(8,8),width)
        starter=[fixed.observation(m,fixed.physical(m,x)) for m in models]
        input_coefficient=source.digest(x)
        x,audit=transfer.transfer(fixed,x,width)
        set_space(models,(32,16),width)
        checked=[fixed.observation(m,fixed.physical(m,x)) for m in models]
        if any(q["violation"] or abs(q["gram"]-r["gram"])>3e-12 for q,r in zip(checked,starter,strict=True)):
            raise ArithmeticError("The direct nested physical transfer changed the accepted geometry or observer")
        support=compact.tracked_support(32,checked)
        rows=compact.support_rows(fixed,32,*support)
        if (len(rows)!=5 or support[1]>compact.RIGHT or
            any(not compact.check_radial_zeros(m,rows,*support) for m in models)):
            raise ArithmeticError("The initial 250-column physical support changed")
        start=o.out/"direct-8-to-32.npz"
        snapshot(start,x,(32,16),meta)
        parent=digest(start);exact_chain=False
        direct_receipt=dict(initial_8=initial,initial_coefficient=input_coefficient,nested_32=parent,
                            nested_coefficient=source.digest(x),input_observations=starter,
                            nested_observations=checked,initial_support=list(map(str,support)),
                            control_rows=rows.tolist(),nonlinear_ancestors_replayed=0,**audit)
        source.emit("actual_direct_from_eight_to_thirtytwo",**direct_receipt)
    elif o.continue_report:
        x,previous_row=read_successor(o.continue_report,initial,meta)
        parent=previous_row["field"];exact_chain=parent==HISTORICAL[-1][5]
    elif o.field:
        if digest(o.field)!=HISTORICAL[-1][5]:raise ValueError("Expected the literal 543a field")
        with np.load(o.field,allow_pickle=False) as z:x=z["x"].copy()
    else:
        x,parent,exact_chain=replay(models,x,meta,o.out,initial,o.current_line)
    if exact_chain and source.digest(x)!=HISTORICAL[-1][6]:raise ValueError("Wrong 32/16 starting coefficients")
    set_space(models,(32,16),meta["design"][3])
    starting_parent=parent
    history=[];validated=False;initial_state=None
    for step in range(1,o.steps+1):
        jets,obs,raw,jac=current_data(models,x)
        peak=max(q["gram"] for q in obs)
        if step==1:
            if previous_row and any(o["violation"] or abs(o["gram"]-q["gram"])>3e-12
                                    for o,q in zip(obs,previous_row["observations"],strict=True)):
                raise ArithmeticError("The retained physical parent changed on its original four observer grids")
            if exact_chain and abs(peak-.029222790137660163)>3e-12:raise ArithmeticError(("Physical parent changed",peak))
            initial_file=o.out/"actual-starting-field-32-16.npz"
            snapshot(initial_file,x,(32,16),meta)
            initial_state=dict(field=digest(initial_file),coefficient=source.digest(x),path=initial_file.name,
                               source_parent=parent,space=[32,16],observations=obs)
            source.emit("actual_quadratic_starting_field",field=parent,coefficient=source.digest(x),historical_543a=exact_chain,observations=obs)
        dirs=[]
        curvature=fixed.load("3f95_r262_ascending_curvature_exchange")
        if o.candidate_directions in ("full","both"):
            dirs=[("rms8",fixed.propose(raw,jac,peak,8)),("rms22",fixed.propose(raw,jac,peak,22)),
                  ("support",fixed.exchange(raw,jac,peak))]
            extras,gate=curvature.directions(fixed,models,x,obs,raw,jac,validated)
            if gate:validated=True
            dirs.extend(extras)
        if o.candidate_directions in ("local","tracked-local","covered-local","interior-local","both"):
            compact=fixed.load("3f95_r262_ascending_local_support")
            tracked=o.candidate_directions in ("tracked-local","covered-local")
            if o.candidate_directions=="covered-local" and not (o.direct_nesting and step==1):
                tracked="cover"
            if o.candidate_directions=="interior-local":tracked="interior"
            local,bounds=compact.directions(fixed,curvature,models,jets,obs,raw,jac,x,tracked=tracked)
            source.emit("physical_compact_radial_displacements",step=step,parent=parent,**bounds)
            dirs.extend(local)
        choices=[]
        for name,direction in dirs:
            if direction is None:continue
            choice=trial_on_direction(models,x,jets,obs,direction)
            if choice is not None:choices.append((*choice,name))
        if not choices:
            source.emit("quadratic_full_grid_no_decrease",parent=parent,step=step,minimum_step=MIN_ALPHA)
            break
        _,a,x,obs,name=min(choices,key=lambda z:z[0])
        archive=o.out/f"space32-16-quadratic-{step:03d}.npz"
        snapshot(archive,x,(32,16),meta)
        row=dict(parent=parent,field=digest(archive),coefficient=source.digest(x),target=nested.TARGET,
                 strategy=name,line=a,observations=obs,space=[32,16],step=step,path=archive.name)
        parent=row["field"];history.append(row);source.emit("actual_quadratic_full_grid_successor",**row)
    f=o.out/"quadratic-receipt.json"
    f.write_text(json.dumps(dict(parent=starting_parent,initial_8=initial,initial_state=initial_state,
        historical_543a=exact_chain,target=nested.TARGET,history=history,direct_transfer=direct_receipt,
        steps=len(history),source=digest(Path(__file__)),candidate_directions=o.candidate_directions),separators=(",",":"))+"\n")
    source.emit("quadratic_search_finished",accepted=len(history),final=parent,receipt=digest(f))


if __name__=="__main__":main()
