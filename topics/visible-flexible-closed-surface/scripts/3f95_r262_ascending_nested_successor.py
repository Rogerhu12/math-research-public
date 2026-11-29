"""Refine the registered full ascending crown on its original frozen metric at 16 and 32 radial spans."""
import argparse
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ascending", HERE / "3f95_r262_ascending_crown_fixed.py")
fixed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixed)
source = fixed.source
PARENT = "ef4ace5203db8b066a7314ee1041829638e2a5d7a8d18d8b93d64557a033714b"
COEF = "b08d6736c7d859fd42e439d029c605f1335fb1c3bc8657b88c0091763fc28071"
TARGET = "a1b9686566539dd1d595ff96608057b969af516f55af9f0efa0e5b16e7da36e0"
ALTERNATE = "d3e20f1267d0152ed419de4f4a0f5839afbcc180baedb8f3cb187040a95af6be"
ALTERNATE_COEF = "eb9e5f3edd64ea2d65702bf7e84dbb4e2a9b789b15444cc511aedec0cf2abe8e"
APPROVED_PARENTS = {PARENT:COEF, ALTERNATE:ALTERNATE_COEF}
def actual_sites(model, jets):
    raw = fixed.forms(model, jets)
    loss = fixed.op(raw)
    ti, ui = np.indices(loss.shape)
    active = set(zip(ti[::7, ::17].ravel(), ui[::7, ::17].ravel()))
    # Exchange includes the maximum of each angular/radial block and every
    # material row. The independent whole-circle observer is never downsampled
    # for a step acceptance.
    for a in range(0, len(model["t"]), 6):
        for b in range(0, len(model["u"]), 23):
            block = loss[a:a+6,b:b+23]
            i,j = np.unravel_index(np.argmax(block),block.shape)
            active.add((a+i,b+j))
    active.update(enumerate(loss.argmax(axis=1)))
    active.update(zip(*np.unravel_index(np.argpartition(loss.ravel(),-48)[-48:],loss.shape)))
    i,j = map(np.array,zip(*sorted(active)))
    return raw[i,j], fixed.jacobian(model,jets,i,j)

def create_models(ports, d, md, warm):
    L = d[3]
    left = source.left(ports,source.MID)
    wave = fixed.load("3f95_short_toroidal_true_solve")
    ctx = SimpleNamespace(donor=ports,threshold=md["threshold"],decay=md["decay"],length=L,fraction=md["fraction"])
    models = []
    for nr,nu,full in ((49,79,False),(87,139,False),(143,631,True),(111,199,False)):
        t,u = source.grid(nr,nu,full)
        g = source.metric(ports,t,source.physical(left,None,t,source.MID,d),d)
        bare = source.physical(source.left(ports,u),None,t,u,d)
        correction = wave.Modal.correction(ctx,t,u)
        field = [v+md["amplitude"]*correction[k] for v,k in zip(bare,source.KEY)]
        models.append(dict(t=t,u=u,g=g,base=field))
    if source.digest(models[2]["g"])!=warm["definition"]["observers"][2] or any(source.digest(m["g"])!=h for m,h in zip(models,warm["definition"]["observers"])):
        raise ArithmeticError("The three historical 181-angle target arrays changed")
    return models

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","warm","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--steps",type=int,default=24)
    p.add_argument("--curvature-after-wall",action="store_true")
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=False)
    zpath=o.warm/"space8-8-step008.npz"
    parent_archive=source.inc.core.arc.hashfile(zpath)
    if parent_archive not in APPROVED_PARENTS:raise ValueError("Different genuine parent archive: "+parent_archive)
    parent_coef=APPROVED_PARENTS[parent_archive]
    warm=json.loads((o.warm/"same-g-receipt.json").read_text())
    with np.load(zpath,allow_pickle=False) as z:
        x=z["x"].copy(); previous=tuple(int(k) for k in z["space"]);md=json.loads(str(z["modal"]))
        tname=str(z["target_sha"]);oldsource=str(z["source"]);cut=float(z["cut"])
        if (tname!=TARGET or warm["target_sha"]!=tname or source.digest(x)!=parent_coef or previous!=(8,8)
            or tuple(z["design"])!=(1.05,1.25,.07,.4089625397995302,0.) or cut!=.85):
            raise ValueError("Frozen target, geometry or coefficients differ")
    fam=fixed.family(o.manifest,None);ports=fam.at(cut,0)
    if ports.payload_sha!=source.EXPECTED:raise ArithmeticError("Unexpected native donor")
    left=source.left(ports,source.MID);d=source.Design((1.05,1.25,.07,.4089625397995302,0.),(float(left[0,0,:,0].mean()),float(left[0,0,:,2].mean())))
    models=create_models(ports,d,md,warm);L=d[3]
    def evaluate(v):return [fixed.observation(m,fixed.physical(m,v)) for m in models]
    for model in models:model["ops"]=fixed.tensor(model["t"],model["u"],*previous,L)
    obs=evaluate(x);oldpeaks=[q["gram"] for q in obs]
    if (abs(max(oldpeaks[:3])-.03245932885020136)>3e-14 or any(q["violation"]>0 for q in obs)):
        raise ArithmeticError(("Physical warm observations differ",oldpeaks))
    source.emit("real_ascending_nested_warm",target=TARGET,archive=parent_archive,coefficient=parent_coef,observations=obs,original_ef4a=(parent_archive==PARENT),continuous_parent_run=(46312880134 if parent_archive==PARENT else 46313611323))
    history=[];parent=parent_archive;best=None
    for space in ((16,12),(32,16)):
        y,transfer=fixed.nested.embed(x,previous,space,L)
        for model in models:model["ops"]=fixed.tensor(model["t"],model["u"],*space,L)
        new=evaluate(y)
        if any(abs(q["gram"]-r["gram"])>3e-12 or q["violation"] for q,r in zip(new,obs)):
            raise ArithmeticError("Nested transfer failed independent geometry or induced metric comparison")
        source.emit("real_ascending_higher_nested_transfer",space=space,transfer=transfer,target=TARGET,
                    exact_basis_source=source.inc.core.arc.hashfile(Path(fixed.nested.__file__)))
        previous=space;x=y;obs=new
        validated=False
        for step in range(1,o.steps+1):
            packs=[actual_sites(m,fixed.physical(m,x)) for m in models]
            raw=np.concatenate([q for q,_ in packs]);J=np.concatenate([j for _,j in packs]);del packs
            peak=max(q["gram"] for q in obs)
            dirs=[("rms8",fixed.propose(raw,J,peak,8)),("rms22",fixed.propose(raw,J,peak,22)),("support",fixed.exchange(raw,J,peak))]
            if o.curvature_after_wall and (space[0]>16 or step>=3):
                curvature=fixed.load("3f95_r262_ascending_curvature_exchange")
                extra,info=curvature.directions(fixed,models,x,obs,raw,J,validated)
                if info:
                    if not validated:
                        source.emit("ascending_verified_curvature_direction",physical_parent=parent,target=TARGET,
                                    space=space,step=step,**info)
                    validated=True
                dirs.extend(extra)
            choices=[]
            for name,v in dirs:
                if v is None:continue
                dJ=np.einsum("irn,n->ir",J,v)
                line=sorted((float(fixed.op(raw+a*dJ).max()),a) for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625))
                for _,a in line[:3]:
                    trial=x+a*v;ev=evaluate(trial)
                    if all(q["violation"]==0 and q["gram"]<r["gram"]*(1-2e-10) for q,r in zip(ev,obs)):
                        choices.append((max(q["gram"] for q in ev),name,a,trial,ev))
            if not choices:
                source.emit("ascending_actual_space_halt",space=space,step=step,observations=obs);break
            _,name,a,x,obs=min(choices,key=lambda c:c[0])
            file=o.out/f"space{space[0]}-{space[1]}-step{step:03d}.npz"
            with file.open("xb") as f:np.savez_compressed(f,x=x,space=list(space),target_sha=TARGET,source=oldsource,design=list(d),cut=cut,modal=json.dumps(md,sort_keys=True))
            row=dict(file=file.name,field=source.inc.core.arc.hashfile(file),coefficient=source.digest(x),parent=parent,
                     space=space,step=step,strategy=name,line=a,observations=obs,target=TARGET)
            parent=row["field"];best=row;history.append(row);source.emit("real_ascending_nested_accepted",**row)
    result=dict(source=source.inc.core.arc.hashfile(Path(__file__)),parent=parent_archive,starting_coeff=parent_coef,target=TARGET,
                original_peaks=oldpeaks,accepted=len(history),history=history,best=best,
                four_grid_strict=bool(history) and all(q["gram"]<v for q,v in zip(best["observations"],oldpeaks)))
    f=o.out/"actual-same-g-continuation.json";f.write_text(json.dumps(result,separators=(",",":"),allow_nan=False)+"\n")
    source.emit("ascending_fixed_same_g_nested_complete",receipt=source.inc.core.arc.hashfile(f),original=oldpeaks,best=best,accepted=len(history),
                four_grid_strict=result["four_grid_strict"])
if __name__=="__main__":main()
