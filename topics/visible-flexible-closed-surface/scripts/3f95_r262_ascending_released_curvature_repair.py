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


def physical_grid(family,meta,base_x,t,u):
    ports=family.at(meta["cut"],0)
    if ports.payload_sha!=source.EXPECTED:raise ValueError("Different genuine R358 donor")
    mid=source.MID;lm=source.left(ports,mid)
    d=source.Design(meta["design"],tuple(float(lm[0,0,:,j].mean()) for j in (0,2)))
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


def grid(family,meta,base_x):
    t=np.unique(np.r_[np.linspace(57/64,1,113),np.arange(16092,16160.5,.5)/16384,
                      np.linspace(15/16,1,101),.9841494252873563,1.])
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(513)+.5)*np.pi/(3*513),.193158978526112,
                      np.linspace(.175,.210,57)])
    return physical_grid(family,meta,base_x,t,u)


def latitude_grid(family,meta,base_x,history):
    # These 22 material rows were probed in the original all-angle certificate.
    # An additional uniform mesh does not change the 181-angle reference metric.
    historical=["0x1.54db2d840886cp-1","0x1.5832a0c6f83b7p-1","0x1.58f6728b76e9bp-1","0x1.58fcea8e0aaffp-1","0x1.5f4e1dd7a0096p-1","0x1.5ca47fc6c00a8p-2","0x1.c0cb7b7eeedb6p-1","0x1.5ccf74f518854p-1","0x1.2b0f6c35aa7c5p-1","0x1.6869a6077c5cfp-2","0x1.437aec476fc08p-1","0x1.64499494dbb54p-2","0x1.e724521651ab6p-1","0x1.e058227680636p-1","0x1.e104c4e4f9993p-1","0x1.e2937e2ec0e18p-1","0x1.e000000000000p-1","0x1.e400000000000p-1","0x1.e800000000000p-1","0x1.f000000000000p-1","0x1.f800000000000p-1","0x1.0000000000000p+0"]
    marked=[z["gram_at"][0] for v in (history[0],history[-1])
            for z in v["observations"]+v["tail_observations"]]
    t=np.unique(np.r_[0.,1.,(np.arange(64)+.5)/64.,[float.fromhex(v) for v in historical],marked])
    u=np.r_[0.,(np.arange(2048)+.5)*np.pi/(3*2048),np.pi/3]
    return physical_grid(family,meta,base_x,t,u)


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


def guarded_trial(models,x,jets,old,guard,guard_jets,d,refine_wall=False,absolute=None,policy=None,only_line=None):
    changes=[quad.delta_jets(m,d) for m in models]
    lines=[quad.coefficients(m,j,v) for m,j,v in zip(models,jets,changes,strict=True)]
    extra=quad.delta_jets(guard,d)
    old_peak=[v["gram"] for v in old]
    denominator=[max(old_peak)]*len(old_peak) if policy else old_peak
    def measure(alpha):
        predicted=fixed.observation(guard,[v+alpha*dv for v,dv in zip(guard_jets,extra,strict=True)])
        if not shape(predicted):return None,"guard",predicted["K"]
        y=x+alpha*d
        new=observed(models,y);g=fixed.observation(guard,fixed.physical(guard,y))
        if not shape(g):return None,"guard",g["K"]
        accept=absolute.improvements(old,new,quad.GAIN,policy) if policy else acceptable(new,old)
        if not accept:
            why="shape" if any(v["violation"] for v in new) else "gram"
            return None,why,max(v["K"] for v in new)
        exact=[float(fixed.op(c+alpha*(v+alpha*q)).max()) for c,v,q in lines]
        if max(abs(v-k["gram"]) for v,k in zip(exact,new,strict=True))>1e-12:raise ArithmeticError("Changed true nonlinear continuation")
        return (max(q["gram"] for q in new),alpha,y,new,g),"accepted",g["K"]
    if only_line is not None:
        return measure(only_line)[0]
    points=quad.line_candidates(lines,denominator)
    if refine_wall:
        scores={}
        def rank(a):
            if a not in scores:
                scores[a]=max(float(fixed.op(c+a*(v+a*q)).max())/p for (c,v,q),p in zip(lines,denominator,strict=True))
            return scores[a]
        for a in (1.125,1.25,1.5,2.):
            if rank(a)<1.-quad.GAIN:points.append(a)
        points=sorted(set(points),key=rank)
    rejected=[]
    for alpha in points:
        trial,reason,k=measure(alpha)
        if trial is None:
            if reason in ("guard","shape"):rejected.append((alpha,reason,k))
            continue
        if not refine_wall:return trial
        better=[v for v in rejected if v[0]>alpha and rank(v[0])<rank(alpha)]
        if not better:
            source.emit("actual_nine_grid_feasible_line",selected=alpha,unit_relative_peak=rank(1.),
                        selected_relative_peak=rank(alpha),earlier_shape_rejections=rejected)
            return trial
        right,why,curvature=min(better,key=lambda v:v[0]);left=alpha
        best=trial;best_score=rank(alpha);trace=[]
        # A sign-preserving bracket produces actual intermediate candidates.
        # No monotonicity of the principal curvatures or global feasibility
        # follows from these finite evaluations; every chosen field is rechecked.
        for _ in range(8):
            t=(left+right)/2
            test,status,kk=measure(t)
            trace.append([t,status,kk])
            if test is None:right=t
            else:
                left=t
                score=rank(t)
                if score<best_score:best,best_score=test,score
        source.emit("actual_nine_grid_geometric_line_bracket",accepted_seed=alpha,rejected_at=min(better,key=lambda v:v[0])[0],
                    rejected_by=why,rejected_K=curvature,trials=trace,selected=best[1],selected_relative_peak=best_score)
        return best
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
    family=fixed.family(o.manifest,None)
    guard=grid(family,meta,base_x)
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
        more=[]
        if o.append_recipe is not None:
            if not o.append_sha or quad.digest(o.append_recipe)!=o.append_sha:
                raise ValueError("The appended actual numerical lineage differs")
            ext=json.loads(o.append_recipe.read_bytes())
            if (ext["scheme"]!="ascending-subsequent-guarded-controls-v1" or ext["target"]!=tail.nested.TARGET or
                ext["base"]!=BASE or ext["parent"]!=recipe["controls"][-1]["field"] or
                ext["previous_recipe"]!=quad.digest(o.guarded_recipe) or not ext["controls"]):
                raise ValueError("Different continuation problem or physical parent")
            more=ext["controls"]
        for saved in recipe["controls"]+more:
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
        source.emit("actual_four_guarded_controls_replayed",field=history[4]["field"],coefficient=history[4]["coefficient"],
                    repair=history[0]["field"],recipe=quad.digest(o.guarded_recipe),original_cone_exchanges=0)
        if more:
            source.emit("additional_guarded_controls_replayed",count=len(more),field=history[-1]["field"],
                        coefficient=history[-1]["coefficient"],recipe=quad.digest(o.append_recipe),original_cone_exchanges=0)
    replayed=len(history)-1
    latitude=None
    absolute=fixed.load("3f95_r262_ascending_absolute_peak")
    if o.absolute_peak:
        if not o.latitude_cone:raise ValueError("The common absolute peak requires the real ninth material grid")
        source.emit("absolute_union_and_individual_caps_fixture",**absolute.fixture(opt))
    if o.latitude_cone:
        lowrank=fixed.load("3f95_r262_ascending_guarded_latitude_cone")
        source.emit("additional_latitude_displacement_fixture",**lowrank.fixture())
        if o.tangent_majorant:source.emit("nonzero_tangent_majorant_fixture",**opt.tangent_fixture())
        sites=fixed.load("3f95_r262_ascending_material_hotspots") if o.material_hotspots else None
        if sites is not None:source.emit("true_marked_covector_fixture",**sites.fixture())
        if recipe is None:raise ValueError("The complete repaired true parent is required")
        root,_=load_row(o.replay,records[3]);full,_=load_row(o.replay,records[-1])
        first,_=load_row(o.out,history[0])
        relief=first-full
        if source.digest(full)==source.digest(root) or not np.any(relief):
            raise ArithmeticError("Missing original localized physical repair")
        latitude=latitude_grid(family,meta,base_x,history)
        dense=fixed.observation(latitude,fixed.physical(latitude,x))
        source.emit("actual_initial_dense_latitudes",target=tail.nested.TARGET,base=BASE,field=history[-1]["field"],
                    observation=dense,shape=[len(latitude["t"]),len(latitude["u"])])
        history[-1]["dense_latitudes"]=dense
        if o.latitude_recipe is not None:
            if not o.latitude_sha or quad.digest(o.latitude_recipe)!=o.latitude_sha:
                raise ValueError("Different low-dimensional latitude displacement recipe")
            lr=absolute.latitude_history(o.latitude_recipe)
            if (lr["scheme"]!="ascending-latitude-displacement-controls-v1" or lr["target"]!=tail.nested.TARGET or
                lr["base"]!=BASE or lr["parent"]!=history[-1]["field"] or lr["coefficient"]!=history[-1]["coefficient"] or
                lr["previous_recipe"]!=quad.digest(o.append_recipe) or not lr["controls"]):
                raise ValueError("The fixed material target or true incoming position differs")
            for saved in lr["controls"]:
                if (saved["step"]!=len(history) or saved["parent"]!=history[-1]["field"] or
                    not any(saved["choice"]==prefix+end for prefix in ("latitude16","latitude16-sites")
                            for end in ("-affine","-tangent","-nine-affine","-nine-tangent","-union-affine","-union-tangent"))):
                    raise ValueError("Incomplete marked-latitude lineage")
                jets=[fixed.physical(m,x) for m in models]
                windows,_=tail.compact.interior_supports(fixed,models,jets,obs,SPACE[0],end=1)
                chosen=list(tail.candidate_directions(models,jets,obs,windows,selected="overlay-16-rms22"))
                if len(chosen)!=1:raise ArithmeticError("Original full physical RMS seed is absent")
                all_models=models+[latitude];all_jets=jets+[fixed.physical(latitude,x)]
                policy=next((k for k in ("nine","union") if "-"+k+"-" in saved["choice"]),None)
                extras=[]
                if "-sites-" in saved["choice"]:
                    site_module=fixed.load("3f95_r262_ascending_material_hotspots")
                    extras,_=site_module.directions(fixed,all_models,all_jets,obs+[dense],
                                                   common_peak=max(q["gram"] for q in obs+[dense]) if policy=="union" else None)
                observed_before=obs+[dense]
                normalized=absolute.normalization(observed_before) if policy else observed_before
                d,_=lowrank.options((fixed,tail.curvature,opt),all_models,all_jets,normalized,guard,
                                    fixed.physical(guard,x),CAP,chosen[0][1],controls(),relief,recorded=saved,anchored=saved["choice"].endswith("-tangent"),extra_seeds=extras)
                if policy:
                    result=guarded_trial(all_models,x,all_jets,observed_before,guard,fixed.physical(guard,x),d,
                                         absolute=absolute,policy=policy,only_line=saved["line"])
                    if result is None:raise ArithmeticError("Recorded absolute-peak trial lost its physical gates")
                    _,alpha,x,fresh,_=result
                else:
                    _,alpha,x,fresh=tail.exact_control_trial(all_models,x,all_jets,observed_before,d,saved["line"])
                obs,dense=fresh[:-1],fresh[-1]
                g=fixed.observation(guard,fixed.physical(guard,x))
                if not shape(g):raise ArithmeticError("The original dense terminal curvature reserve differs")
                row=save(len(history),x,history[-1]["field"],saved["choice"],alpha,obs,g)
                identity(row,saved)
                row["dense_latitudes"]=dense
                history.append(row)
            replayed=len(history)-1
            source.emit("all_original_latitude_coordinates_replayed",count=len(lr["controls"]),recipe=quad.digest(o.latitude_recipe),
                        field=history[-1]["field"],coefficient=history[-1]["coefficient"],observation=dense)
    if o.three_903c_original is not None:
        if o.three_903c_frame is None or o.three_903c_out is None:raise ValueError("Missing actual 903c angular frame or proof output")
        check=fixed.load("3f95_r262_ascending_903c_three_cells")
        if history[-1]["field"]!=check.FIELD or history[-1]["coefficient"]!=check.COEF:
            raise ValueError("The exact 903c position is absent before its three-cell curvature check")
        fields=SimpleNamespace(manifest=o.manifest,frame=o.three_903c_frame,original=o.three_903c_original,
                               field=o.out/history[-1]["path"],base=base_path,out=o.three_903c_out)
        try:check.run(fields)
        except ArithmeticError:
            if not o.three_903c_out.is_file():raise
            old_proof=json.loads(o.three_903c_out.read_bytes())
            if old_proof["field"]!=check.FIELD or not old_proof["failed"]:raise
            source.emit("original_903c_unresolved_after_refinement",remaining=old_proof["remaining"],
                        continue_with_independent_physical_children=True)
    parent_probes=None
    if o.absolute_peak:
        probe=fixed.load("3f95_r262_ascending_true_peak_probes")
        parent_probes=probe.find(fixed,lambda t,u:physical_grid(family,meta,base_x,t,u),x,obs+[dense])
        source.emit("actual_parent_absolute_peak_proposals",field=history[-1]["field"],**parent_probes)
    for step in range(1+replayed,1+replayed+o.steps):
        old=obs
        jets=[fixed.physical(m,x) for m in models]
        guard_jets=fixed.physical(guard,x)
        windows,info=tail.compact.interior_supports(fixed,models,jets,old,SPACE[0],end=1)
        if not windows:break
        choices=[]
        if latitude is not None:
            chosen=list(tail.candidate_directions(models,jets,old,windows,selected="overlay-16-rms22"))
            if len(chosen)!=1:raise ArithmeticError("The registered full sixteen-mode RMS seed is missing")
            dense_jets=fixed.physical(latitude,x)
            all_models=models+[latitude];all_jets=jets+[dense_jets];all_old=old+[dense]
            extra=[];prefix="latitude16"
            if sites is not None:
                extra,site_report=sites.directions(fixed,all_models,all_jets,all_old,
                                                   common_peak=max(q["gram"] for q in all_old) if o.absolute_peak=="union" else None)
                prefix+="-sites"
                source.emit("true_marked_physical_covectors",parent=history[-1]["field"],sites=site_report)
            if o.absolute_peak:
                prefix+="-"+o.absolute_peak
                model_old=absolute.normalization(all_old)
                model_oracle=absolute.modules(opt,all_old,o.absolute_peak,quad.GAIN)
            else:
                model_old=all_old;model_oracle=opt
            for anchored in ((False,True) if o.tangent_majorant else (False,)):
                label=prefix+("-tangent" if anchored else "-affine")
                direction,record=lowrank.options((fixed,tail.curvature,model_oracle),all_models,all_jets,model_old,guard,guard_jets,
                                                 CAP,chosen[0][1],controls(),relief,anchored=anchored,extra_seeds=extra)
                source.emit("actual_independent_latitude_displacement",field=history[-1]["field"],method=label,**record)
                if direction is not None:
                    trial=guarded_trial(all_models,x,all_jets,all_old,guard,guard_jets,direction,refine_wall=o.bracket_wall,
                                        absolute=absolute,policy=o.absolute_peak)
                    if trial:choices.append((*trial,label))
        else:
            for label,d in tail.candidate_directions(models,jets,old,windows,priced=True,material_cone=True,
                                                      guard_jet_pairs=[(guard,guard_jets,CAP)]):
                trial=guarded_trial(models,x,jets,old,guard,guard_jets,d)
                if trial:choices.append((*trial,label))
        if not choices:break
        _,alpha,x,obs,g,label=min(choices,key=lambda c:c[0])
        if latitude is not None:
            if o.absolute_peak:
                source.emit("actual_absolute_union_child_samples",policy=o.absolute_peak,
                            parent=history[-1]["field"],before=absolute.peaks(all_old).tolist(),
                            after=absolute.peaks(obs).tolist(),violations=[q["violation"] for q in obs])
            dense=obs[-1];obs=obs[:-1]
        row=save(step,x,history[-1]["field"],label,alpha,obs,g)
        if latitude is not None:
            row["dense_latitudes"]=dense
            source.emit("actual_selected_dense_latitudes",field=row["field"],coefficient=row["coefficient"],observation=dense)
        history.append(row)
    result=dict(base=BASE,base_path=str(base_path.resolve()),replayed_parent=RELEASED,
                parent_peak_proposals=parent_probes,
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
    p.add_argument("--append-recipe",type=Path)
    p.add_argument("--append-sha")
    p.add_argument("--latitude-cone",action="store_true")
    p.add_argument("--latitude-recipe",type=Path)
    p.add_argument("--latitude-sha")
    p.add_argument("--tangent-majorant",action="store_true")
    p.add_argument("--material-hotspots",action="store_true")
    p.add_argument("--bracket-wall",action="store_true")
    p.add_argument("--absolute-peak",choices=("nine","union"))
    for n in ("three-903c-original","three-903c-frame","three-903c-out"):
        p.add_argument("--"+n,type=Path)
    p.add_argument("--steps",type=int,default=4)
    run(p.parse_args())
