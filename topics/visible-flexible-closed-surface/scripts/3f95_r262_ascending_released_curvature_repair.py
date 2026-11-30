"""Repair the actual released crown where its last two spans missed the curvature budget."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np


HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("released",HERE/"3f95_r262_ascending_tail_continue.py")
tail=importlib.util.module_from_spec(sp);sp.loader.exec_module(tail)
quad,fixed,source=tail.quad,tail.fixed,tail.source
SPACE=tail.SPACE
BASE="c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d"
PARENT="97ee90654c9fb86399956ab7e970631eadfc8aa340d5d8247b7eae7e88a61942"
RELEASED="8333366613f6b9b4ffdd6b7effcf2aafea75a77fb979e1650b071aaefe554dec"
COEF="4465d6609e10d66ef1934dbfe9658969fa2c43d2ceb707fb4945609913773ea0"
CAP=8.61


def grid(family,meta,base_x):
    ports=family.at(meta["cut"],0)
    if ports.payload_sha!=source.EXPECTED:raise ValueError("Different genuine R358 donor")
    mid=source.MID;lm=source.left(ports,mid)
    d=source.Design(meta["design"],tuple(float(lm[0,0,:,j].mean()) for j in (0,2)))
    t=np.unique(np.r_[np.linspace(57/64,1,113),np.arange(16092,16160.5,.5)/16384,
                      np.linspace(15/16,1,101),.9841494252873563,1.])
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(513)+.5)*np.pi/(3*513),.193158978526112,
                      np.linspace(.175,.210,57)])
    target=source.metric(ports,t,source.physical(lm,None,t,mid,d),d)
    native=source.physical(source.left(ports,u),None,t,u,d)
    md=meta["modal"]
    wave=fixed.load("3f95_short_toroidal_true_solve")
    opts=SimpleNamespace(donor=ports,threshold=md["threshold"],decay=md["decay"],length=d[3],fraction=md["fraction"])
    correction=wave.Modal.correction(opts,t,u)
    actual=[v+md["amplitude"]*correction[k] for v,k in zip(native,source.KEY,strict=True)]
    m=dict(t=t,u=u,g=target,base=actual)
    quad.set_space([m],(32,16),d[3])
    m["base"]=fixed.physical(m,base_x)
    quad.set_space([m],SPACE,d[3])
    return m


def load_row(work,row):
    p=work/row["path"]
    if quad.digest(p)!=row["field"]:raise ArithmeticError("Changed real replay archive")
    with np.load(p,allow_pickle=False) as z:
        x=z["x"].copy()
        if source.digest(x)!=row["coefficient"] or str(z["additive_base_field"])!=BASE or str(z["target_sha"])!=tail.nested.TARGET:
            raise ArithmeticError("Changed saved displacement or metric")
    return x,p


def observed(models,x):
    return [fixed.observation(m,fixed.physical(m,x)) for m in models]


def acceptable(obs,old):
    return all(q["violation"]==0 and q["gram"]<p["gram"]*(1-quad.GAIN)
               for q,p in zip(obs,old,strict=True))


def shape(q):return q["K"]<=CAP and q["violation"]==0


def controls():
    k=np.r_[np.zeros(6),np.arange(1,64)/64,np.ones(6)]
    return np.asarray([k[i+4:i+9].mean() for i in range(63)])


def masks():
    z=controls()
    for a,b in ((55/64,61/64),(57/64,62/64),(59/64,63/64),(60/64,63/64),(61/64,63/64)):
        p=np.clip((z-a)/(b-a),0.,1.)
        yield f"greville-{a.hex()}-{b.hex()}",p**3*(10+p*(-15+6*p))
    yield "uniform",np.ones_like(z)


def repair(models,guard,replay,record):
    root,_=load_row(replay,record[3]);full,_=load_row(replay,record[-1])
    observations=observed(models,root)
    prior=observed(models,full)
    winner=None;score=None
    def candidate(name,x):
        nonlocal winner,score
        g=fixed.observation(guard,fixed.physical(guard,x))
        if not shape(g):return
        obs=observed(models,x)
        if not acceptable(obs,observations):return
        # First retain the largest gain on the four complete grids. Distinguish
        # ties by the worst relative exterior score, then the real curvature.
        objective=(max(z["gram"] for z in obs[:4]),max(z["gram"]/p["gram"] for z,p in zip(obs[4:],observations[4:],strict=True)),g["K"])
        if score is None or objective<score:
            winner=(name,x.copy(),obs,g);score=objective
    for row in record[3:]:
        x,_=load_row(replay,row)
        g=fixed.observation(guard,fixed.physical(guard,x))
        source.emit("released_parent_dense_curvature",field=row["field"],step=row["step"],K=g["K"],
                    at=g["K_at"],principal=g["K_principal_ray"],cap=CAP,reported_violation=g["violation"])
        candidate("original-step-"+str(row["step"]),x)
    delta=(full-root).reshape(63,-1)
    for label,mask in masks():
        for fraction in (1/32,1/16,1/8,1/4,3/8,1/2,3/4,7/8,15/16,31/32,1.):
            x=full-(fraction*mask[:,None]*delta).ravel()
            candidate(label+"@"+float(fraction).hex(),x)
    if winner is None:
        raise ArithmeticError("No actual retained external improvement also met the denser curvature reserve")
    name,x,obs,g=winner
    source.emit("actual_local_released_repair",choice=name,observations=obs,guard=g,improved_against_protected=True,
                strictly_below_unrepaired=[z["gram"]<p["gram"] for z,p in zip(obs,prior,strict=True)])
    return winner,observations

def control_recipe(path):
    if path is None:return None
    if quad.digest(path)!="692e7d5dbeaa3d837ec68f9cf8f066530491ba686835831ad8943b124ef73245":
        raise ValueError("Different accepted ascending-crown control recipe")
    c=json.loads(path.read_bytes())
    if (c["scheme"]!="ascending-guarded-physical-columns-v1" or c["base"]!=BASE or
        c["target"]!=tail.nested.TARGET or c["protected_parent"]!=PARENT or
        c["released_parent"]!=RELEASED or c["guard_cap"]!=CAP or len(c["controls"])!=4):
        raise ValueError("Different complete physical problem or parent")
    return c


def exact_repair(models,guard,work,rows,c):
    protected,_=load_row(work,rows[3]);released,_=load_row(work,rows[-1])
    delta=(released-protected).reshape(63,-1)
    left,right=c["repair"]["greville_window"]
    fraction=c["repair"]["attenuation"]
    p=np.clip((controls()-left)/(right-left),0.,1.)
    mask=p**3*(10+p*(-15+6*p))
    x=released-(fraction*mask[:,None]*delta).ravel()
    old=observed(models,protected)
    new=observed(models,x)
    g=fixed.observation(guard,fixed.physical(guard,x))
    if not acceptable(new,old) or not shape(g):
        raise ArithmeticError("Original local repair lost its physical gates")
    return (c["repair"]["choice"],x,new,g),old


def guarded_trial(models,x,jets,old,guard,guard_jets,d):
    changes=[quad.delta_jets(m,d) for m in models]
    lines=[quad.coefficients(m,j,v) for m,j,v in zip(models,jets,changes,strict=True)]
    extra=quad.delta_jets(guard,d)
    for alpha in quad.line_candidates(lines,[v["gram"] for v in old]):
        predicted=fixed.observation(guard,[v+alpha*dv for v,dv in zip(guard_jets,extra,strict=True)])
        if not shape(predicted):continue
        y=x+alpha*d
        new=observed(models,y);g=fixed.observation(guard,fixed.physical(guard,y))
        if shape(g) and acceptable(new,old):
            exact=[float(fixed.op(p+alpha*(v+alpha*q)).max()) for p,v,q in lines]
            if max(abs(v-k["gram"]) for v,k in zip(exact,new,strict=True))>1e-12:raise ArithmeticError("Changed true nonlinear continuation")
            return max(q["gram"] for q in new),alpha,y,new,g
    return None


def run(o):
    o.out.mkdir(parents=True,exist_ok=False)
    quad.check_fixture();opt=fixed.load("3f95_r262_ascending_material_cone")
    source.emit("nonzero_all_material_eigen_fixture",**opt.fixture())
    replay=json.loads((o.replay/"additive-receipt.json").read_bytes());records=replay["history"]
    if (len(records)!=10 or records[3]["field"]!=PARENT or records[-1]["field"]!=RELEASED or
        records[-1]["coefficient"]!=COEF or replay["base"]!=BASE or replay["replayed_steps"]!=10):
        raise ValueError("The ten released scalar controls did not reproduce their original fields")
    _,meta,models,initial=quad.inspect_source(o.manifest,o.warm,True)
    base_x,origin,base_path=tail.retained_origin(o.report,initial,meta)
    if origin["field"]!=BASE:raise ValueError("Different 32-span physical base")
    L=meta["design"][3]
    quad.set_space(models,(32,16),L)
    for m in models:m["base"]=fixed.physical(m,base_x)
    quad.set_space(models,SPACE,L)
    models+=tail.exterior_models(models)
    guard=grid(fixed.family(o.manifest,None),meta,base_x)
    recipe=control_recipe(o.guarded_recipe)
    if recipe is None:
        (name,x,obs,g),protected=repair(models,guard,o.replay,records)
    else:
        if [len(guard["t"]),len(guard["u"])]!=recipe["guard_grid"]:
            raise ArithmeticError("Different independent terminal curvature grid")
        (name,x,obs,g),protected=exact_repair(models,guard,o.replay,records,recipe)
    def save(step,x,ancestor,choice,alpha,obs,g):
        path=o.out/f"guarded-position-{step:03d}.npz"
        tail.save_increment(path,x,meta,origin,True)
        field=quad.digest(path)
        q=dict(step=step,field=field,coefficient=source.digest(x),path=path.name,parent=ancestor,
               choice=choice,line=alpha,observations=obs[:4],tail_observations=obs[4:],guard=g,
               base=BASE,target=tail.nested.TARGET,support_end="1")
        source.emit("actual_guarded_released_field",**q)
        return q
    history=[save(0,x,RELEASED,name,None,obs,g)]
    if recipe is not None:
        def identity(row,saved):
            if any(row[k]!=saved[k] for k in ("coefficient","field","choice")):
                raise ArithmeticError(("Recorded physical outcome differs",row["step"],row["field"],saved["field"]))
        identity(history[0],recipe["repair"])
        for saved in recipe["controls"]:
            if saved["parent"]!=history[-1]["field"] or saved["step"]!=len(history):
                raise ValueError("Nonconsecutive recorded physical controls")
            jets=[fixed.physical(m,x) for m in models]
            windows,_=tail.compact.interior_supports(fixed,models,jets,obs,SPACE[0],end=1)
            only=list(tail.candidate_directions(models,jets,obs,windows,selected=saved["choice"],recorded_cone=saved))
            if len(only)!=1 or only[0][0]!=saved["choice"]:raise ArithmeticError("Missing genuine material-cone direction")
            _,alpha,x,obs=tail.exact_control_trial(models,x,jets,obs,only[0][1],saved["line"])
            g=fixed.observation(guard,fixed.physical(guard,x))
            if not shape(g):raise ArithmeticError("The replayed trial breaks its original physical guard")
            row=save(len(history),x,history[-1]["field"],saved["choice"],alpha,obs,g)
            identity(row,saved)
            history.append(row)
        source.emit("actual_four_guarded_controls_replayed",field=history[-1]["field"],coefficient=history[-1]["coefficient"],
                    repair=history[0]["field"],recipe=quad.digest(o.guarded_recipe),original_cone_exchanges=0)
    replayed=len(history)-1
    for step in range(1+replayed,1+replayed+o.steps):
        old=obs
        jets=[fixed.physical(m,x) for m in models]
        guard_jets=fixed.physical(guard,x)
        windows,info=tail.compact.interior_supports(fixed,models,jets,old,SPACE[0],end=1)
        if not windows:break
        choices=[]
        for label,d in tail.candidate_directions(models,jets,old,windows,priced=True,material_cone=True,
                                                  guard_jet_pairs=[(guard,guard_jets,CAP)]):
            trial=guarded_trial(models,x,jets,old,guard,guard_jets,d)
            if trial:choices.append((*trial,label))
        if not choices:break
        _,alpha,x,obs,g,label=min(choices,key=lambda c:c[0])
        history.append(save(step,x,history[-1]["field"],label,alpha,obs,g))
    result=dict(base=BASE,base_path=str(base_path.resolve()),replayed_parent=RELEASED,
                protected_parent=PARENT,protected_observations=protected,accepted=len(history)-1,history=history,
                source=quad.digest(Path(__file__)),dense_guard_shape=[len(guard["t"]),len(guard["u"])],
                prescribed_curvature_cap=CAP,replayed_guarded_steps=replayed,new_steps=len(history)-1-replayed)
    (o.out/"guarded-result.json").write_text(json.dumps(result,allow_nan=False,separators=(",",":"))+"\n")
    source.emit("actual_guarded_crown_terminal",receipt=quad.digest(o.out/"guarded-result.json"),field=history[-1]["field"],
                coefficient=history[-1]["coefficient"],accepted=result["accepted"],guard_shape=result["dense_guard_shape"])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("manifest","warm","report","replay","out"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--guarded-recipe",type=Path)
    p.add_argument("--steps",type=int,default=4)
    run(p.parse_args())
