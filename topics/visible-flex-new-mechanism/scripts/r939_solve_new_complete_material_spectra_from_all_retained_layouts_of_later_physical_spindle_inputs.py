"""New complete material-spectrum models at the newly changed true initial metric.

Every source six-jet is read from the retained physical movie named in the configuration.
All requested positive times are beyond the new initial layer's exact time support.
The physical fields and the declared sample times come from the new retained input;
all target tensors refer to the already retained genuine new F_0 metric.
This stage forms and solves new finite models; it does not evaluate any world,
fit a previously paid model, or claim that its proposed labels are accepted.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads as soc


def record(path):
    with path.open("rb") as f:
        return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,"sha256").hexdigest())


def derivatives(W,G0,x,u,layer):
    """The already used exact common-material two-jet chain rule, with no physical columns."""
    F=mat.unpack(W);T,A=F["T"],F["acc"];n=len(T)
    L=np.linalg.inv(np.linalg.cholesky(G0));Z=L@T
    B,Bx,Bu=layer.tensor_basis(x,u)[:3];S=(Bx,Bu)
    def entry(i,j,a):
        AZ=np.einsum("nk,nkd->nd",L[:,j],A[:,:,a])
        z=Z[:,i]
        result=B.multiply(np.sum(z*AZ,axis=1)[:,None])
        b=np.einsum("nd,nd->n",z,T[:,a])
        for k in range(2):
            result=result+S[k].multiply((b*L[:,j,k])[:,None])
        return result.multiply(((1 if a==0 else mat.PER)*layer.box[:,a])[None,:])
    E=[]
    for i,j in ((0,0),(0,1),(1,1)):
        E.append(sparse.hstack((entry(i,j,0)+entry(j,i,0),
            entry(i,j,1)+entry(j,i,1),sparse.csr_matrix((n,1))),format="csr"))
    return Z@Z.transpose(0,2,1)-np.eye(2),E,L,F


def finite_cone_model(H,E,L,F,layer,settings_values,gate,out,index,x,u,G0,layout):
    nv=2*layer.size+1
    objective=np.zeros(nv);objective[-1]=1.
    lower=np.r_[-np.ones(nv-1),0.]
    base_peak=float(np.max(abs(np.linalg.eigvalsh(H))))
    upper=np.r_[np.ones(nv-1),max(2.,base_peak+.5)]
    A,b,meta=soc.assemble(H,E,objective,lower,upper,nv-1)
    stem="new-initial-material-model-"+str(index)
    sparse.save_npz(out/(stem+"-A.npz"),A)
    for k,D in enumerate(E):sparse.save_npz(out/(stem+"-E"+str(k)+".npz"),D)
    np.savez_compressed(out/(stem+"-base.npz"),H=H,whitener=L,reference_G=G0,
        W=mat.pack(F),x=x,u=u,layout=layout,rhs=b,objective=objective,
        lower=lower,upper=upper,knots=np.unique(layer.k),angular=layer.na,
        entry_bound=layer.entry_bound,box=layer.box)
    (out/(stem+"-metadata.json")).write_text(json.dumps(meta,default=mat.scalar,indent=2)+"\n")
    settings=clarabel.DefaultSettings()
    for key,value in settings_values.items():setattr(settings,key,value)
    cones=[clarabel.NonnegativeConeT(meta["linear_rows"])]+[clarabel.SecondOrderConeT(3)]*meta["soc_count"]
    start=time.perf_counter_ns()
    answer=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),objective,A,b,cones,settings).solve()
    duration=time.perf_counter_ns()-start
    primal=np.asarray(answer.x);dual=np.asarray(answer.z);slack=np.asarray(answer.s)
    audit=soc.audit(A,b,objective,primal,dual,slack,meta)
    if not audit.get("available"):
        np.savez_compressed(out/(stem+"-raw-solution.npz"),primal=primal,dual=dual,slack=slack)
        return dict(index=index,status=str(answer.status),accepted_for_actual_trial=False,
            audit=audit,scientific_solve_ns=duration,base_peak=base_peak),None
    error=max(audit["maximum_stationarity"],abs(audit["signed_primal_dual_gap"]),
        audit["maximum_primal_equation"],-audit["minimum_actual_linear_margin"],
        -audit["minimum_actual_soc_margin"],-audit["minimum_dual_linear_margin"],
        -audit["minimum_dual_soc_margin"])
    correction=[D@primal for D in E]
    linear=H.copy()
    for v,(i,j) in zip(correction,((0,0),(0,1),(1,1))):
        linear[:,i,j]+=v
        if i!=j:linear[:,j,i]+=v
    linear_peak=float(np.max(abs(np.linalg.eigvalsh(linear))))
    loads=soc.dual_covectors(dual,meta,L,mat.tensor(F))
    raw=primal[:-1].reshape(2,layer.size).T
    box_scale=1/max(1.,float(np.max(abs(raw))))
    coefficient=raw*box_scale*layer.box
    layer.c[:]=coefficient
    certificate=layer.certificate()
    eligible=str(answer.status)=="Solved" and error<=gate
    np.savez_compressed(out/(stem+"-solution.npz"),primal=primal,dual=dual,slack=slack,
        material=coefficient,uniform_box_scale=box_scale,linear_peak=linear_peak,**loads)
    report=dict(index=index,status=str(answer.status),iterations=answer.iterations,
        solver_reported_seconds=answer.solve_time,scientific_solve_ns=duration,
        base_peak=base_peak,model_peak=float(primal[-1]),complete_linearized_peak=linear_peak,
        numeric_gate=float(error),required_numeric_gate=gate,uniform_box_scale=box_scale,
        actual_box_certificate=certificate,audit=audit,accepted_for_actual_trial=eligible,
        actual_nonlinear_step_accepted=False,points=len(H),variables=nv,cones=meta["soc_count"],
        stored_model_nnz=int(A.nnz))
    return report,coefficient if eligible else None


def main():
    parser=argparse.ArgumentParser()
    for name in ("config","input","out"):parser.add_argument("--"+name,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_text());a.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();history=[];manifest=json.loads((a.input/"input-manifest.json").read_text())
    for rec in manifest:
        p=a.input/rec["name"]
        assert p.stat().st_size==rec["bytes"]
        with p.open("rb") as f:assert hashlib.file_digest(f,"sha256").hexdigest()==rec["sha256"]
    with np.load(a.input/cfg["material_basis_file"],allow_pickle=False) as z:
        knots=z["knots"].copy();angular=int(z["angular"]);entry=float(z["entry_bound"])
        old_times=z["times"].copy()
    if "physical_times" in cfg:
        old_times=np.asarray(cfg["physical_times"],dtype=float)
    refs=[]
    for name in cfg["new_initial_reference_files"]:
        with np.load(a.input/name,allow_pickle=False) as z:
            refs.append({key:z[key].copy() for key in ("x","u","G")})
    # Obtain the exact supported size from the proven map implementation.
    prototype=mat.Layer(knots,angular,entry)
    coefficients=np.zeros((len(old_times),1,prototype.size,2))
    counts=dict(retained_source_fields=0,retained_new_reference_fields=2,new_complete_models=0,
        new_actual_world_evaluations=0,new_actual_physical_points=0,new_material_inversions=0,
        new_geometry_fits=0,new_pdes=0,previous_complete_models_repeated=0)
    for index in cfg["time_indices"]:
        layer=mat.Layer(knots,angular,entry);chunks=[];reads=[]
        for k,ref in enumerate(refs):
            name=cfg["source_pattern"].format(index=index,layout=k)
            with np.load(a.input/name,allow_pickle=False) as z:
                data={key:z[key].copy() for key in ("x","u","W","G","reference_G")}
            if not (np.array_equal(data["x"],ref["x"]) and np.array_equal(data["u"],ref["u"])):
                raise ValueError("New reference and retained physical coordinates disagree")
            actual=mat.gram(data["W"])
            reconstruction=float(np.max(abs(actual-data["G"])))
            if reconstruction>5e-11:raise ValueError("Retained G differs from its true complete six-jet")
            old=mat.metric(data["reference_G"],actual);new=mat.metric(ref["G"],actual)
            changes=float(np.max(abs(ref["G"]-data["reference_G"])))
            reads.append(dict(layout=k,points=len(data["x"]),old_fixed_metric=old,
                genuinely_new_fixed_metric=new,new_reference_entry_change=changes,
                saved_gram_reconstruction_error=reconstruction))
            chunks.append(dict(x=data["x"],u=data["u"],W=data["W"],reference_G=ref["G"],
                               layout=np.full(len(data["x"]),k,dtype=np.int64)))
            counts["retained_source_fields"]+=1
        x=np.concatenate([d["x"] for d in chunks]);u=np.concatenate([d["u"] for d in chunks])
        W=np.concatenate([d["W"] for d in chunks],axis=1)
        G0=np.concatenate([d["reference_G"] for d in chunks]);layout=np.concatenate([d["layout"] for d in chunks])
        H,E,L,F=derivatives(W,G0,x,u,layer)
        report,co=finite_cone_model(H,E,L,F,layer,cfg["solver_settings"],cfg["numeric_gate"],
                                   a.out,index,x,u,G0,layout)
        counts["new_complete_models"]+=1
        report["layouts"]=reads;report["time"]=float(old_times[index])
        if co is not None:coefficients[index,0]=co
        history.append(report)
        (a.out/"summary.json").write_text(json.dumps(dict(status="in_progress",models=history,counts=counts),
            default=mat.scalar,indent=2,allow_nan=False)+"\n")
        print("NEW_REFERENCE_MATERIAL_MODEL",json.dumps(report,default=mat.scalar,allow_nan=False),flush=True)
    path=a.out/"proposed-new-reference-nine-time-material-family.npz"
    np.savez_compressed(path,times=old_times,coeff=coefficients,knots=knots,angular=angular,
        entry_bound=entry,source_definition=cfg["physical_definition"],
        fixed_reference_definition=cfg["new_initial_definition"],actual_trial_completed=False)
    summary=dict(status="complete",scope=cfg["scope"],models=history,counts=counts,
        new_complete_models=len(history),eligible_for_actual_trial=sum(r["accepted_for_actual_trial"] for r in history),
        actual_nonlinear_steps_accepted=0,source_definition=cfg["physical_definition"],
        fixed_reference_definition=cfg["new_initial_definition"],scientific_wall_ns=time.perf_counter_ns()-start,
        files=[record(p) for p in sorted(a.out.iterdir()) if p.name!="summary.json"])
    (a.out/"summary.json").write_text(json.dumps(summary,default=mat.scalar,indent=2,allow_nan=False)+"\n")
    print("NEW_REFERENCE_MATERIAL_COMPLETE",json.dumps(dict(status="complete",counts=counts,
        scientific_wall_ns=summary["scientific_wall_ns"],eligible_for_actual_trial=summary["eligible_for_actual_trial"],
        proposed_family=record(path),summary=record(a.out/"summary.json"))),flush=True)


if __name__=="__main__":main()
