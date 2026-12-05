"""Continue only the failed new-reference finite model through new exact SOC subsets."""
import argparse,hashlib,json,shutil,time
from pathlib import Path
import numpy as np
from scipy import sparse
import r939_solve_exact_active_lorentz_subsets_of_the_retained_material_models_and_check_every_original_primal_and_dual_row as active
import r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads as soc
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat


def record(path):
    with path.open("rb") as stream:
        return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(stream,"sha256").hexdigest())


def main():
    parser=argparse.ArgumentParser()
    for name in ("config","input","out"):parser.add_argument("--"+name,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_text());args.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();index=int(cfg["time_index"]);prefix="new-initial-material-model-"+str(index)
    for row in json.loads((args.input/"input-manifest.json").read_text()):
        p=args.input/row["name"];r=record(p)
        assert r["bytes"]==row["bytes"] and r["sha256"]==row["sha256"]
    prior=json.loads((args.input/"summary.json").read_text())
    old=next(v for v in prior["models"] if v["index"]==index)
    if old["accepted_for_actual_trial"]:raise ValueError("A passed model must not be solved again")
    A=sparse.load_npz(args.input/(prefix+"-A.npz")).tocsc()
    with np.load(args.input/(prefix+"-base.npz"),allow_pickle=False) as z:d={k:z[k].copy() for k in z.files}
    with np.load(args.input/(prefix+"-solution.npz"),allow_pickle=False) as z:seed={k:z[k].copy() for k in ("primal","dual")}
    meta=json.loads((args.input/(prefix+"-metadata.json")).read_text())
    E=[sparse.load_npz(args.input/(prefix+"-E"+str(k)+".npz")).tocsr() for k in range(3)]
    counts=dict(reduced_conic_matrices_formed=0,new_reduced_conic_solves=0,
        full_original_kkt_checks=0,new_cuts_added=0,new_complete_model_assemblies=0,
        original_complete_model_solves_repeated=0,new_actual_physical_points=0,new_material_inversions=0,new_pdes=0)
    ans,z,dual,slack,solve_ns,reported,rounds=active.exchange(
        A,d["rhs"],d["objective"],meta,seed,cfg,args.out,prefix,counts)
    audit=soc.audit(A,d["rhs"],d["objective"],z,dual,slack,meta)
    F=mat.unpack(d["W"]);loads=soc.dual_covectors(dual,meta,d["whitener"],mat.tensor(F))
    layer=mat.Layer(d["knots"],int(d["angular"]),float(d["entry_bound"]))
    raw=z[:-1].reshape(2,layer.size).T;scale=1/max(1.,float(np.max(abs(raw))))
    coefficient=raw*scale*layer.box;layer.c[:]=coefficient;certificate=layer.certificate()
    zz=z.copy();zz[:-1]*=scale;H=d["H"].copy()
    for D,(i,j) in zip(E,((0,0),(0,1),(1,1))):
        H[:,i,j]+=D@zz
        if i!=j:H[:,j,i]=H[:,i,j]
    peak=float(np.max(abs(np.linalg.eigvalsh(H))))
    numeric=float(active.raw_defect(audit))
    qualified=str(ans.status)=="Solved" and numeric<=cfg["numeric_gate"]
    result=dict(old,index=index,status=str(ans.status),accepted_for_actual_trial=qualified,
        numeric_gate=numeric,model_peak=float(z[-1]),complete_linearized_peak=peak,
        audit=audit,uniform_box_scale=scale,actual_box_certificate=certificate,
        actual_nonlinear_step_accepted=False,solver_wall_ns=solve_ns,
        solver_reported_seconds=reported,active_rounds=rounds,
        previous_status=old["status"],previous_numeric_gate=old["numeric_gate"],
        fixed_original_complete_matrix=True)
    np.savez_compressed(args.out/(prefix+"-solution.npz"),primal=z,dual=dual,slack=slack,
        material=coefficient,uniform_box_scale=scale,linear_peak=peak,**loads)
    shutil.copyfile(args.input/(prefix+"-base.npz"),args.out/(prefix+"-base.npz"))
    with np.load(args.input/"proposed-new-reference-nine-time-material-family.npz",allow_pickle=False) as z:
        family={k:z[k].copy() for k in z.files}
    family["coeff"][index,0]=coefficient if qualified else 0.
    path=args.out/"proposed-new-reference-nine-time-material-family.npz"
    np.savez_compressed(path,**family)
    models=[result if row["index"]==index else row for row in prior["models"]]
    summary=dict(status="complete",scope=cfg["scope"],models=models,continued_model=result,counts=counts,
        scientific_wall_ns=time.perf_counter_ns()-start,
        original_full_matrix_source=cfg["original_model_definition"],
        files=[record(p) for p in sorted(args.out.iterdir()) if p.name!="summary.json"])
    (args.out/"summary.json").write_text(json.dumps(summary,default=mat.scalar,indent=2,allow_nan=False)+"\n")
    print("NEW_REFERENCE_ACTIVE_MODEL",json.dumps(result,default=mat.scalar),flush=True)
    print("NEW_REFERENCE_ACTIVE_COMPLETE",json.dumps(dict(status="complete",counts=counts,
        scientific_wall_ns=summary["scientific_wall_ns"],eligible_for_actual_trial=qualified,
        family=record(path),summary=record(args.out/"summary.json")),default=mat.scalar),flush=True)


if __name__=="__main__":main()
