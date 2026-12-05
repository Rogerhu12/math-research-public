"""Directed feasibility and strict finite descent of an already retained material direction.

This is not a new optimization solve. The old solver status is preserved.
Every stored binary coefficient is interpreted as an exact rational number.
"""
import argparse,hashlib,json,shutil,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import sparse
from flint import arb,fmpq,ctx
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat


def R(x):
    if isinstance(x,Fraction):return arb(fmpq(x.numerator,x.denominator))
    n,d=float(x).as_integer_ratio();return arb(fmpq(n,d))


def record(path):
    with path.open("rb") as stream:
        return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(stream,"sha256").hexdigest())


def dot_row(A,j,variables,counts):
    begin,end=A.indptr[j:j+2];value=arb(0)
    for k in range(begin,end):value+=R(A.data[k])*variables[int(A.indices[k])]
    counts["exact_input_interval_products"]+=int(end-begin)
    return value


def main():
    p=argparse.ArgumentParser()
    for name in ("config","original","active","out"):p.add_argument("--"+name,type=Path,required=True)
    args=p.parse_args();cfg=json.loads(args.config.read_text());args.out.mkdir(exist_ok=True)
    ctx.prec=int(cfg["directed_precision"]);start=time.perf_counter_ns()
    index=int(cfg["time_index"]);prefix="new-initial-material-model-"+str(index)
    previous=json.loads((args.active/"summary.json").read_text())
    model=next(r for r in previous["models"] if r["index"]==index)
    if model["accepted_for_actual_trial"]:raise ValueError("The proposed new proof must not repeat an already admitted direction")
    with np.load(args.original/(prefix+"-base.npz"),allow_pickle=False) as z:base={k:z[k].copy() for k in z.files}
    with np.load(args.active/(prefix+"-solution.npz"),allow_pickle=False) as z:solution={k:z[k].copy() for k in z.files}
    meta=json.loads((args.original/(prefix+"-metadata.json")).read_text())
    A=sparse.load_npz(args.original/(prefix+"-A.npz")).tocsr()
    E=[sparse.load_npz(args.original/(prefix+"-E"+str(k)+".npz")).tocsr() for k in range(3)]
    layer=mat.Layer(base["knots"],int(base["angular"]),float(base["entry_bound"]))
    co=solution["material"];assert co.shape==layer.box.shape
    layer.c[:]=co;map_certificate=layer.certificate()
    v=[]
    for axis in range(2):
        for j in range(layer.size):
            value=float(co[j,axis]);box=float(layer.box[j,axis])
            assert abs(value)<=box
            v.append(arb(1) if value==box else arb(-1) if value==-box else R(value)/R(box))
    peak=Fraction(cfg["certified_peak"]);baseline=Fraction(cfg.get("baseline_lower_bound","1"))
    if not peak<baseline:raise ArithmeticError("No strictly separated finite descent bounds were supplied")
    v.append(R(peak))
    assert len(v)==A.shape[1]
    counts=dict(exact_input_interval_products=0,original_linear_rows=0,original_lorentz_cones=0,
        direct_affine_symmetric_fields=0,new_solvers=0,new_geometry_points=0,new_material_inverses=0,new_pdes=0)
    ml=int(meta["linear_rows"]);slack=[]
    for j in range(A.shape[0]):
        value=R(base["rhs"][j])-dot_row(A,j,v,counts)
        if j<ml:
            if not value>=0:raise ArithmeticError("Unproved original linear constraint "+str(j)+": "+str(value))
            counts["original_linear_rows"]+=1
        else:slack.append(value)
    for j in range(0,len(slack),3):
        t,a,b=slack[j:j+3]
        if not (t>0 and t**2-a**2-b**2>0):
            raise ArithmeticError("Unproved original Lorentz cone "+str(j//3))
        counts["original_lorentz_cones"]+=1
    witnessed=None
    for j,H in enumerate(base["H"]):
        old=(R(H[0,0]),R(H[0,1]),R(H[1,1]))
        if witnessed is None:
            for sign in (-1,1):
                a=R(baseline)-sign*old[0];b=R(baseline)-sign*old[2]
                if a<0 or b<0 or a*b-old[1]**2<0:
                    witnessed=dict(point=j,sign=sign,baseline_objective_strictly_greater_than=str(baseline))
                    break
        h00=old[0]+dot_row(E[0],j,v,counts)
        h01=old[1]+dot_row(E[1],j,v,counts)
        h11=old[2]+dot_row(E[2],j,v,counts)
        trace=(h00+h11)/2;diff=(h00-h11)/2
        for sign in (-1,1):
            t=R(peak)+sign*trace
            if not (t>0 and t**2-diff**2-h01**2>0):
                raise ArithmeticError("Unproved direct original two-by-two field "+str(j))
        counts["direct_affine_symmetric_fields"]+=1
    if witnessed is None:raise ArithmeticError("No strict baseline descent witness was proved")
    certificate=dict(all_original_linear_rows=True,all_original_lorentz_cones=True,
        direct_original_affine_field=True,actual_stored_material_coefficients=True,
        certified_peak=str(peak),directed_precision=ctx.prec,baseline_witness=witnessed,
        actual_map_certificate=map_certificate,original_solver_status=model["status"],
        optimality_claimed=False,full_model_data_definition=cfg["original_model_definition"],counts=counts)
    (args.out/"directed-primal-certificate.json").write_text(json.dumps(certificate,default=mat.scalar,indent=2)+"\n")
    result=dict(model,accepted_for_actual_trial=True,strict_primal_certificate=certificate,
        complete_linearized_peak=float(peak),actual_box_certificate=map_certificate,
        original_status_gate_passed=False,candidate_admissibility="directed exact-input finite feasibility and strict descent",
        actual_nonlinear_step_accepted=False)
    shutil.copyfile(args.original/(prefix+"-base.npz"),args.out/(prefix+"-base.npz"))
    np.savez_compressed(args.out/(prefix+"-solution.npz"),**solution)
    with np.load(args.active/"proposed-new-reference-nine-time-material-family.npz",allow_pickle=False) as z:
        family={k:z[k].copy() for k in z.files}
    family["coeff"][index,0]=co
    np.savez_compressed(args.out/"proposed-new-reference-nine-time-material-family.npz",**family)
    summary=dict(status="complete",scope=cfg["certificate_scope"],models=[result],counts=counts,
        scientific_wall_ns=time.perf_counter_ns()-start,certificate=certificate,
        files=[record(path) for path in sorted(args.out.iterdir()) if path.name!="summary.json"])
    (args.out/"summary.json").write_text(json.dumps(summary,default=mat.scalar,indent=2)+"\n")
    print("DIRECTED_NEW_REFERENCE_PRIMAL",json.dumps(dict(certificate=certificate,
        scientific_wall_ns=summary["scientific_wall_ns"],summary=record(args.out/"summary.json")),default=mat.scalar),flush=True)


if __name__=="__main__":main()
