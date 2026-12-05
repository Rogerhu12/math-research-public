"""Evaluate only genuinely new material points of the frozen full physical movie.

The finite models are already solved and retained. This driver requires either the original complete solved gate or a new directed
finite feasibility proof, and recomputes no old complete model or physical grid.
Every new source six-jet is retained before any trial can be rejected.
"""
import argparse,hashlib,importlib,json,time
from pathlib import Path
import numpy as np
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat


def record(path):
    with path.open("rb") as f:
        return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,"sha256").hexdigest())


class Frozen:
    def __init__(self,movie,t):
        self.movie=movie;self.t=float(t)
    def eval(self,x,u,second=True):
        return self.movie.eval(self.t,x,u,second)


class RetainedPoints:
    def __init__(self,surface,index,out,counts,definition,x,u,W,batch):
        self.raw=mat.Cached(surface,index,out,counts,definition)
        self.rows={};self.counts=counts;self.batch=int(batch)
        for i,(q,a) in enumerate(zip(x,u)):
            key=(float(q).hex(),float(a).hex())
            if key in self.rows and np.max(abs(self.rows[key]-W[:,i]))>5e-11:
                raise ArithmeticError("The retained baseline has inconsistent repeated points")
            self.rows[key]=W[:,i].copy()
        counts.setdefault("retained_point_hits",0);counts.setdefault("new_point_reuses",0)
        self.old=frozenset(self.rows)
    def eval(self,x,u):
        keys=[(float(q).hex(),float(a).hex()) for q,a in zip(x,u)]
        missing={};new=[]
        for i,key in enumerate(keys):
            if key in self.rows:
                field="retained_point_hits" if key in self.old else "new_point_reuses"
                self.counts[field]+=1
            elif key not in missing:
                missing[key]=i;new.append(key)
            else:self.counts["new_point_reuses"]+=1
        for j in range(0,len(new),self.batch):
            chunk=new[j:j+self.batch];indices=np.array([missing[key] for key in chunk],dtype=int)
            F=self.raw.eval(x[indices],u[indices]);W=mat.pack(F)
            for k,key in enumerate(chunk):self.rows[key]=W[:,k].copy()
        return mat.unpack(np.stack([self.rows[key] for key in keys],axis=1))


def pullback(source,layer,x,u):
    q,a,J,H=layer.jet(x,u)
    F=source.eval(q,a)
    A=np.einsum("nri,nsj,nijk->nrsk",J,J,F["acc"])+np.einsum("nrsj,njk->nrsk",H,F["T"])
    return dict(X=F["X"],T=J@F["T"],acc=A,q=q,a=a,J=J,H=H)


def trial_report(F,G):
    I=mat.tensor(F);k=mat.curvature(F)
    N=np.cross(F["T"][:,0],F["T"][:,1]);area=np.linalg.norm(N,axis=1);N/=area[:,None]
    II=-np.einsum("nk,nijk->nij",N,F["acc"])
    return dict(metric=mat.metric(G,I),curvature_min=float(k.min()),
                curvature_max=float(k.max()),maximum_absolute_curvature=float(np.max(abs(k))),
                minimum_material_area=float(area.min()),points=len(I)),I,N,II,k


def time_coefficients(times,coeff,t):
    if t<=times[0]:return coeff[0]
    if t>=times[-1]:return coeff[-1]
    j=int(np.searchsorted(times,t,side="right")-1)
    q=(float(t)-times[j])/(times[j+1]-times[j]);s=q*q*q*(10+q*(-15+6*q))
    return (1-s)*coeff[j]+s*coeff[j+1]


class MaterialMovie:
    """Accepted layers composed at the input, using the retained full second-order chain rule."""
    def __init__(self,parent,family):
        self.parent=parent;self.initial=parent.initial
        with np.load(family,allow_pickle=False) as z:
            self.times=z["times"].copy();self.coeff=z["coeff"].copy()
            self.layer=mat.Layer(z["knots"],int(z["angular"]),float(z["entry_bound"]))
        if np.any(self.coeff[0]):raise ValueError("The new fixed initial metric must not change")
        self.layers=[mat.Layer(self.layer.k[3:-3],self.layer.na,self.layer.entry_bound)
                     for _ in range(self.coeff.shape[1])]
        for row in self.coeff:
            for layer,co in zip(self.layers,row):
                layer.c[:]=co;layer.certificate()
    def eval(self,t,x,u,second=True):
        values=time_coefficients(self.times,self.coeff,t)
        if not np.any(values):return self.parent.eval(t,x,u,second)
        for layer,co in zip(self.layers,values):layer.c[:]=co
        class Source:
            def eval(_,q,a):return self.parent.eval(t,q,a,True)
        F=mat.compose(Source(),self.layers,np.asarray(x),np.asarray(u))
        I=mat.tensor(F);N=np.cross(F["T"][:,0],F["T"][:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        F.update(I=I,G=I,N=N,frame=F["T"])
        if not second:F.pop("acc",None)
        return F
    def hard(self,t):
        return self.parent.hard(t)


def main():
    parser=argparse.ArgumentParser()
    for name in ("config","movie-config","input","models","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_text())
    movie_cfg=json.loads(args.movie_config.read_text())
    args.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();counts=dict(world_instances_constructed=0,new_complete_models=0,
        old_complete_models_repeated=0,old_physical_grid_evaluations=0,new_pdes=0,
        actual_trial_layouts=0,accepted_actual_layers=0)
    report=json.loads((args.models/"summary.json").read_text())
    models={int(x["index"]):x for x in report["models"]}
    with np.load(args.models/"proposed-new-reference-nine-time-material-family.npz",allow_pickle=False) as z:
        times=z["times"].copy();knots=z["knots"].copy();angular=int(z["angular"])
        entry=float(z["entry_bound"]);proposed=z["coeff"].copy()
    accepted=np.zeros_like(proposed)
    if cfg.get("carry_accepted_family"):
        with np.load(args.input/cfg["carry_accepted_family"],allow_pickle=False) as z:
            old_times=z["times"].copy()
            assert np.array_equal(z["knots"],knots)
            assert int(z["angular"])==angular and float(z["entry_bound"])==entry
            accepted=z["coeff"].copy()
        active_times=np.flatnonzero(np.any(accepted!=0,axis=tuple(range(1,accepted.ndim))))
        if not np.array_equal(old_times[active_times],times[active_times]):
            raise ArithmeticError("A previously accepted nonzero material anchor moved")
        if not np.array_equal(old_times,times):
            print("MATERIAL_KNOTS_MATCHED_TO_ACTUAL_PHYSICAL_TIMES",json.dumps(dict(
                old=old_times,new=times,preserved_nonzero_indices=active_times),default=mat.scalar),flush=True)
        if np.any(accepted[0]):raise ArithmeticError("The carried actual family changes the initial metric")
    parent_family=None
    if cfg.get("parent_material_family"):
        with np.load(args.input/cfg["parent_material_family"],allow_pickle=False) as z:
            assert np.array_equal(z["times"],times) and np.array_equal(z["knots"],knots)
            assert int(z["angular"])==angular and float(z["entry_bound"])==entry
            parent_family=z["coeff"].copy()
        if np.any(parent_family[0]):raise ArithmeticError("The parent changes the fixed initial metric")
    history=[];movie=None;restore_ns=0;composed_path=None
    definition=cfg["frozen_physical_definition"]
    for index in cfg["time_indices"]:
        model=models[index]
        primal=model.get("strict_primal_certificate",{})
        verified=all(primal.get(k,False) for k in ("all_original_linear_rows",
            "all_original_lorentz_cones","direct_original_affine_field","actual_stored_material_coefficients"))
        if not (model["accepted_for_actual_trial"] and ((model["status"]=="Solved" and model["numeric_gate"]<=cfg["numeric_gate"]) or verified)):
            raise ArithmeticError("Neither the complete solved gate nor a directed finite feasibility proof is available")
        if np.any(accepted[index]):raise ArithmeticError("An already accepted actual time must not be repeated")
        stem="new-initial-material-model-"+str(index)
        with np.load(args.models/(stem+"-base.npz"),allow_pickle=False) as z:
            x=z["x"].copy();u=z["u"].copy();W=z["W"].copy()
            G=z["reference_G"].copy();layout=z["layout"].copy()
        with np.load(args.models/(stem+"-solution.npz"),allow_pickle=False) as z:direction=z["material"].copy()
        if not np.array_equal(direction,proposed[index,0]):
            raise ArithmeticError("Proposed direction differs from the retained full solution")
        t=float(times[index])
        if t<movie_cfg["new_initial"]["first_positive_time"]:
            raise ArithmeticError("The unchanged saved positive-time source assumption fails")
        if movie is None:
            stamp=time.perf_counter_ns()
            module=importlib.import_module(Path(movie_cfg["source_script"]).stem)
            movie=module.Movie(movie_cfg,args.input)
            if cfg.get("parent_material_family"):
                movie=MaterialMovie(movie,args.input/cfg["parent_material_family"])
            counts["world_instances_constructed"]+=1;restore_ns=time.perf_counter_ns()-stamp
        retained=RetainedPoints(Frozen(movie,t),index,args.out,counts,definition,x,u,W,cfg["physical_batch"])
        layer=mat.Layer(knots,angular,entry);attempts=[]
        for trial,alpha in enumerate(cfg["amplitudes"]):
            layer.c[:]=float(alpha)*direction;certificate=layer.certificate()
            predicted_drop=max(0.,model["base_peak"]-model["complete_linearized_peak"])
            target=model["base_peak"]-max(cfg["minimum_improvement"],cfg["sufficient_fraction"]*float(alpha)*predicted_drop)
            reads=[];kept=[];rejected=False
            for atlas in sorted(np.unique(layout).tolist()):
                ids=np.flatnonzero(layout==atlas)
                F=pullback(retained,layer,x[ids],u[ids])
                value,I,N,II,K=trial_report(F,G[ids])
                value.update(layout=int(atlas),trial=int(trial),alpha=float(alpha))
                path=args.out/("actual-material-pullback-"+str(index)+"-"+str(trial)+"-"+str(atlas)+".npz")
                np.savez_compressed(path,x=x[ids],u=u[ids],W=mat.pack(F),G=I,N=N,II=II,K=K,
                    reference_G=G[ids],source_x=F["q"],source_u=F["a"],material_J=F["J"],material_H=F["H"],
                    time=t,definition=definition,reference_definition=cfg["fixed_reference_definition"])
                value["retained"]=record(path);reads.append(value);kept.append(path.name)
                counts["actual_trial_layouts"]+=1
                print("NEW_REFERENCE_ACTUAL_LAYOUT",json.dumps(dict(index=index,time=t,**value),default=mat.scalar),flush=True)
                if value["metric"]["gram"]>target:
                    rejected=True;break
            ok=not rejected and len(reads)==len(np.unique(layout))
            result=dict(index=index,time=t,trial=trial,alpha=float(alpha),required_peak=float(target),
                baseline_peak=model["base_peak"],complete_linearized_peak=model["complete_linearized_peak"],
                actual_complete_peak=max(r["metric"]["gram"] for r in reads),
                all_layouts_completed=len(reads)==len(np.unique(layout)),
                accepted=ok,actual_box_certificate=certificate,layouts=reads)
            attempts.append(result)
            (args.out/("trial-history-"+str(index)+".json")).write_text(json.dumps(attempts,default=mat.scalar,indent=2)+"\n")
            print("NEW_REFERENCE_ACTUAL_TRIAL",json.dumps(result,default=mat.scalar),flush=True)
            if ok:
                accepted[index,0]=layer.c;counts["accepted_actual_layers"]+=1
                break
        history.append(dict(index=index,time=t,attempts=attempts,accepted=bool(np.any(accepted[index,0]))))
        path=args.out/"accepted-new-reference-nine-time-material-family.npz"
        np.savez_compressed(path,times=times,knots=knots,angular=angular,entry_bound=entry,coeff=accepted,
            frozen_physical_definition=definition,fixed_reference_definition=cfg["fixed_reference_definition"],
            actual_trial_completed=True)
        if parent_family is not None:
            composed_path=args.out/"accepted-composed-nine-time-material-family.npz"
            np.savez_compressed(composed_path,times=times,knots=knots,angular=angular,entry_bound=entry,
                coeff=np.concatenate((parent_family,accepted),axis=1),
                frozen_physical_definition=cfg.get("bare_physical_definition",definition),
                parent_parameterized_definition=definition,fixed_reference_definition=cfg["fixed_reference_definition"],
                composition_order="physical movie after layer0 after layer1 ...; newest layer acts first on input",
                actual_trial_completed=True)
        state=dict(status="in_progress",counts=counts,models=history,world_restore_ns=restore_ns)
        (args.out/"summary.json").write_text(json.dumps(state,default=mat.scalar,indent=2)+"\n")
    state=dict(status="complete",counts=counts,models=history,world_restore_ns=restore_ns,
        scientific_wall_ns=time.perf_counter_ns()-start,scope=cfg["scope"],
        frozen_physical_definition=definition,fixed_reference_definition=cfg["fixed_reference_definition"],
        files=[record(p) for p in sorted(args.out.iterdir()) if p.name!="summary.json"])
    (args.out/"summary.json").write_text(json.dumps(state,default=mat.scalar,indent=2,allow_nan=False)+"\n")
    print("NEW_REFERENCE_ACTUAL_COMPLETE",json.dumps(dict(status="complete",counts=counts,
        world_restore_ns=restore_ns,scientific_wall_ns=state["scientific_wall_ns"],
        accepted_family=record(path),composed_family=None if composed_path is None else record(composed_path),
        summary=record(args.out/"summary.json")),default=mat.scalar),flush=True)


if __name__=="__main__":main()
