"""Move the actual 6f55 physical position with the certified 56a9 material chart held fixed."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

def load(n):
    p=Path(__file__).with_name(n+".py");s=importlib.util.spec_from_file_location(n,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

X=load("3f95_r262_ascending_exchanged_peak")
P=load("3f95_r262_ascending_sparse_physical")
M=load("3f95_r262_ascending_angular_chart")
guard,fixed,quad,tail=X.guard,X.fixed,X.quad,X.tail
CHART="56a949339562948d17036b2147ddce1346a21b401880ca4ecaf594ce4114d587"
COEF="da2285eb84e44a78f35ddcc08d5d7f82391544076812e712b1f940dd88b90af6"


def tag(models,coef,length):
    arc=fixed.load("3f95_short_arc_material_angular_map")
    if guard.source.digest(coef)!=COEF or arc.positivity(coef)>=.00295:
        raise ValueError("The actual original complete marked position differs")
    for m in models:
        lattice=arc.Lattice(m["t"],m["u"],16,10,length,M.radial)
        _,bs,bu=lattice.jets(coef)
        m["material_chart"]=(bs,1+bu)


def marked_jets(model,jets):
    v,u=P.material_pair(model,jets[1],jets[2])
    # Only callers that measure the two tangents may use this tuple.
    return (jets[0],v,u,*jets[3:])


def observe(models,jets):
    results=[]
    for m,j in zip(models,jets,strict=True):
        raw=fixed.observation(m,j)
        residual=fixed.op(P.material_forms(fixed,m,j))
        i,k=np.unravel_index(np.argmax(residual),residual.shape)
        bs,p=m["material_chart"]
        # The native abscissa u is a label for the same fixed material value
        # v=u+b(t,u) in both physical objects. Neither chart derivative varies.
        raw.update(unmarked_gram=raw["gram"],gram=float(residual[i,k]),gram_index=[int(i),int(k)],
                   gram_at=[float(m["t"][i]),float(m["u"][k])],signed_chart_speed=[float(bs[i,k]),float(p[i,k])])
        results.append(raw)
    return results


def trial(models,x,jets,old,wall,gj,d):
    direction=[quad.delta_jets(m,d) for m in models]
    lines=[quad.coefficients(m,marked_jets(m,j),marked_jets(m,dj)) for m,j,dj in zip(models,jets,direction,strict=True)]
    peak=max(z["gram"] for z in old)
    alphas=quad.line_candidates(lines,[peak]*len(lines))
    def rank(a):return max(float(fixed.op(q0+a*(q1+a*q2)).max()) for q0,q1,q2 in lines)
    alphas=sorted(set(alphas+[a for a in (1.25,1.5,2.) if rank(a)<peak*(1-quad.GAIN)]),key=rank)
    dguard=quad.delta_jets(wall,d)
    for a in alphas:
        est=fixed.observation(wall,[u+a*v for u,v in zip(gj,dguard,strict=True)])
        if est["violation"] or est["K"]>X.GUARD:continue
        y=x+a*d
        true=[fixed.physical(m,y) for m in models]
        measured=observe(models,true)
        wall_true=fixed.observation(wall,fixed.physical(wall,y))
        if wall_true["violation"] or wall_true["K"]>X.GUARD or any(z["violation"] for z in measured):continue
        value=max(z["gram"] for z in measured)
        if value>=peak*(1-quad.GAIN):continue
        if max(abs(float(fixed.op(q0+a*(q1+a*q2)).max())-z["gram"]) for z,(q0,q1,q2) in zip(measured,lines,strict=True))>1e-12:
            raise ArithmeticError("The exact quadratic in the fixed chart differs from direct physical evaluation")
        return value,a,y,measured,wall_true
    return None


def main(o):
    w=o.work;out=o.out;out.mkdir(parents=True,exist_ok=False)
    doc=json.loads((w/"guarded-result.json").read_bytes());rows=doc["history"]
    origin=rows[-1];x,_=guard.load_row(w,origin)
    bp=Path(doc["base_path"])
    if (len(rows)!=45 or doc["replayed_guarded_steps"]!=44 or doc["new_steps"]!=0 or
        doc["base"]!=guard.BASE or quad.digest(bp)!=guard.BASE or (origin["field"],origin["coefficient"])!=(X.PARENT,X.COEF)):
        raise ValueError("Expected the original exact 6f55 physical position and retained 32-span base")
    with np.load(bp,allow_pickle=False) as z:base_x=z["x"].copy()
    _,meta,models,_=quad.inspect_source(o.manifest,o.warm,True)
    L=meta["design"][3];quad.set_space(models,(32,16),L)
    for m in models:m["base"]=fixed.physical(m,base_x)
    quad.set_space(models,guard.SPACE,L);models+=tail.exterior_models(models)
    family=fixed.family(o.manifest,None)
    raw_grid=lambda t,u:guard.physical_grid(family,meta,base_x,t,u)
    models.append(guard.latitude_grid(family,meta,base_x,rows[:13]))
    chart=out/"original-56a9.npz"
    M.search(fixed,models,x,guard.BASE,X.PARENT,X.COEF,origin["target"],L,chart,build=raw_grid)
    if quad.digest(chart)!=CHART:raise ValueError("The proven marked parent was not recovered exactly")
    with np.load(chart,allow_pickle=False) as z:coeff=z["normalized_angular_coefficients"].copy()
    models.append(X.exchange(family,meta,base_x,doc["parent_peak_proposals"]["radial_proposals"]))
    tag(models,coeff,L)
    wall0=guard.grid(family,meta,base_x)
    t=np.unique(np.r_[wall0["t"],np.arange(16216,16252.5,.5)/16384,np.linspace(.896,.927,45),
                      np.linspace(.935,.957,31),np.linspace(.975,1.,39)])
    u=np.unique(np.r_[wall0["u"],np.arange(1248,1345,4)*np.pi/(3*8192),np.linspace(.154,.178,49)])
    del wall0
    wall=raw_grid(t,u)
    actual=[fixed.physical(m,x) for m in models]
    old=observe(models,actual)
    if max(abs(a["gram"]-v) for a,v in zip(old[:9],json.loads(chart.with_suffix(".json").read_bytes())["final_grids"],strict=True))>1e-13:
        raise ArithmeticError("The actual certified original chart changed on the nine historical grids")
    fixture=P.fixture()
    fixed.source.emit("genuine_complete_marked_parent_and_full_physical_Jacobian",physical=X.PARENT,chart=CHART,
                      chart_coefficient=COEF,target=origin["target"],peaks=[v["gram"] for v in old],fixture=fixture)
    history=[];parent=X.PARENT
    for step in range(1,o.steps+1):
        jets=[fixed.physical(m,x) for m in models];gj=fixed.physical(wall,x)
        candidates=[]
        opt=load("3f95_r262_ascending_material_cone")
        for name,d,diag in P.model_directions(fixed,tail.curvature,opt,models,jets,old,wall,gj,X.GUARD):
            if d is None:
                fixed.source.emit("unchanged_charted_XYZ_proposal",parent=parent,method=name,diagnosis=diag);continue
            answer=trial(models,x,jets,old,wall,gj,d)
            fixed.source.emit("true_repriced_marked_XYZ_direction",parent=parent,method=name,direction=guard.source.digest(d),
                              diagnosis=diag,selected_line=None if answer is None else answer[1])
            if answer:candidates.append((*answer,name))
        if not candidates:break
        _,line,x,new,shape,label=min(candidates,key=lambda v:v[0])
        path=out/f"physical-{step:02d}.npz"
        tail.save_increment(path,x,meta,dict(field=guard.BASE,coefficient=guard.source.digest(base_x)),True)
        field=quad.digest(path);code=guard.source.digest(x)
        row=dict(step=step,parent=parent,physical=field,coefficient=code,base=guard.BASE,target=origin["target"],
                 chart=CHART,chart_coefficient=COEF,method=label,line=line,observations=new,guard=shape,path=path.name)
        fixed.source.emit("actual_true_same_material_chart_changed_physical_field",before=[v["gram"] for v in old],**row)
        history.append(row);parent=field;old=new
    result=dict(base=guard.BASE,base_path=str(bp),target=origin["target"],parent=X.PARENT,parent_coefficient=X.COEF,
                parent_path=str(w/origin["path"]),chart=CHART,chart_coefficient=COEF,history=history)
    p=out/"physical-results.json";p.write_text(json.dumps(result,allow_nan=False)+"\n")
    fixed.source.emit("actual_marked_coordinate_full_physical_terminal",accepted=len(history),physical=parent,
                      chart=CHART,target=origin["target"],receipt=quad.digest(p))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("manifest","warm","work","out"):p.add_argument("--"+n,required=True,type=Path)
    p.add_argument("--steps",type=int,default=4);o=p.parse_args()
    if not 1<=o.steps<=12:raise ValueError("Unexpected number of physical iterations")
    main(o)
