"""Check native phase derivatives, local seed selection, caching and exact prefix migration."""
import argparse
import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy import sparse
from scipy.linalg import null_space

import amplitude_phase_predictor_c813950b as phase
import amplitude_phase_migration_c813950b as migration
from amplitude_native_cycle_c813950b import save_state, stamp_step
from amplitude_orientation import EqualitySystem


def demanded_failure(fn):
    try:
        fn()
    except ValueError:
        return True
    raise AssertionError("Expected an identity or physical-source rejection")


def model():
    rng=np.random.default_rng(361)
    V=rng.normal(size=(10,10))*.3
    H=sparse.csc_matrix(V.T@V+np.diag(np.linspace(.8,2.,10)))
    A=np.zeros((2,10));A[:,6:]=[[1.,.2,.3,-.16],[.1,1.,-.2,.21]]
    m=SimpleNamespace(n=10,G=np.eye(10)[:6],A=A,q0=np.array([2.,.3]),C0=2.,
                      reference_hessian=sparse.eye(10,format="csc"),polar_frame_record=lambda x:{"frame_proper":True})
    return m,H,np.linspace(-.2,.25,10)


def stationary(m,H,z,a):
    e,s=phase.directions(a)
    B=np.vstack((m.G,s@m.A))
    K=np.block([[H.toarray(),B.T],[B,np.zeros((len(B),len(B)))]])
    ans=np.linalg.solve(K,np.r_[H@z,np.zeros(len(m.G)),-s@m.q0])
    x=ans[:m.n]
    return x, float(e@(m.q0+m.A@x)),float(ans[-1])


def raw(m,H,z,x,a):
    e,s=phase.directions(a)
    b=np.vstack((m.G,s@m.A))
    zz=x-z
    C=float(e@(m.q0+m.A@x))
    return dict(U_J=float(zz@(H@zz))/2000.,orientation_kkt_dual_residual=float(np.linalg.norm(null_space(b).T@(H@zz))),
                control_C_mm=C,ray_feasible=C>0.,min_area_ratio=1.,native_quadrature_identity="grid")


def tangent_tests(results):
    m,H,z=model()
    residuals=[]
    for angle in (7.5,15.,27.):
        point,C,multiplier=stationary(m,H,z,angle)
        velocity,err=phase.derivative(m,H,angle,C,multiplier)
        eps=1.e-5
        hi=stationary(m,H,z,angle+np.rad2deg(eps))[0]
        lo=stationary(m,H,z,angle-np.rad2deg(eps))[0]
        rel=np.linalg.norm((hi-lo)/(2.*eps)-velocity)/np.linalg.norm(velocity)
        residuals.append(dict(alpha_deg=angle,C_mm=C,lambda_s=multiplier,
                              relative_central_difference=float(rel),relative_bordered_residual=err))
    results["manufactured_bordered_phase_derivative"]=all(r["relative_central_difference"]<2.e-8 and
            r["relative_bordered_residual"]<1.e-11 and r["C_mm"]>0 for r in residuals)
    angle,new=15.,15.3
    x,C,lam=stationary(m,H,z,angle)
    e,s=phase.directions(new)
    B=np.vstack((m.G,s@m.A));ray=EqualitySystem(m,B);target=np.r_[np.zeros(6),-s@m.q0]
    base=ray.fix(x,target)
    state_sha="1"*64
    rb=raw(m,H,z,x,angle);rb.update(torque_Nmm=-2.*C*lam,state_sha256=state_sha)
    rec=dict(state=dict(sha256=state_sha),accepted_step=True,native_readback=rb,
             native_polish=dict(stable_computed_tangent=True,state_sha256=state_sha,hessian_quadrature_identity="grid"),
             alpha_deg=angle,native_lowest_reference_normalized={"free_C_ray":{"lowest":.07}},active_zero=False)
    engine=SimpleNamespace(m=m,grid_id=dict(integration_sha256="grid"),grid={"toy":1},cache=None,order=4,nangle=256,
             tol=2e-5,tie=1e-12,distances=lambda v:(float(np.sqrt(np.mean(v*v))),float(np.max(np.abs(v)))))
    ctrl=dict(alpha_deg=new,kind="orientation",active_zero=False)
    def read(model,states,cache,controls,**unused):
        return [raw(m,H,z,t,c["alpha_deg"]) for t,c in zip(states,controls)]
    with patch.object(phase,"readback_many",read),patch.object(phase,"native_hessian_many",return_value=[H]) as assemble:
        predictor=phase.PhasePredictor("refresh");predictor.record=rec
        chosen,start=predictor.propose(engine,x,new,base,ctrl,ray,target)
        chosen2,cached=predictor.propose(engine,x,new,base,ctrl,ray,target)
        results["refresh_once_then_reuse_same_native_field"]=(assemble.call_count==1 and
              start["source"]=="same_accepted_field_refreshed_native_H" and cached["source"]=="same_accepted_field_cached_native_H")
        results["same_target_original_grid_merit_and_constraint"]=(start["original_span_seed_comparison"] and
              start["selected"]!="reference_projection" and np.allclose(chosen,chosen2) and
              np.linalg.norm(B@chosen-target,np.inf)<1e-12 and start["comparison"][1]["U_J"]<start["comparison"][0]["U_J"] and
              start["comparison"][1]["native_dual"]<start["comparison"][0]["native_dual"])
        predictor.record=dict(rec,active_zero=True)
        fallback,why=predictor.propose(engine,x,new,base,ctrl,ray,target)
        results["active_zero_returns_existing_active_set_solver"]=np.array_equal(fallback,base) and not why["original_span_seed_comparison"]
        secant=phase.PhasePredictor("secant");secant.record=rec
        p2,_,_=stationary(m,H,z,14.7);secant.prior2=({"alpha_deg":14.7},p2)
        _,seen=secant.propose(engine,x,new,base,ctrl,ray,target)
        results["explicit_two_native_state_secant_no_H_refresh"]=seen["source"]=="two_previous_native_fields_secant" and assemble.call_count==1
        secant.record=dict(rec,native_lowest_reference_normalized={"free_C_ray":{"lowest":1e-12}})
        _,weak=secant.propose(engine,x,new,base,ctrl,ray,target)
        results["soft_parent_uses_original_projection"]=not weak["original_span_seed_comparison"]
    a=raw(m,H,z,base,new)
    results["lower_energy_but_higher_dual_does_not_win"]=phase.select_initial([a,dict(a,U_J=a["U_J"]-1,orientation_kkt_dual_residual=a["orientation_kkt_dual_residual"]+1)],1e-12)==0
    return residuals


def migration_tests(results):
    frozen=Path(__file__).resolve().parent.parent
    with TemporaryDirectory() as temp:
        root=Path(temp);old=root/"old";out=old/"out";out.mkdir(parents=True)
        entry=save_state(old/"states","fixture",np.zeros(9))
        source="acc8b37ef68a63144b8880ae27609d954f0f36a9";newsource="f"*40
        code={n:migration.sha(frozen/n) for n in migration.PHYSICS}
        code.update({"scripts/run_amplitude.py":"c"*64,"scripts/amplitude_native_cycle_c813950b.py":"d"*64})
        recipe=dict(numerical_source_commit=source,compact_predictor=False,script_sha256=code,targets=[["forward",0],["forward",7.5]])
        oldkey=migration.fingerprint(recipe)
        grid=dict(integration_sha256="int",peak_rule_sha256="peak",positive_axis_sha256={"a":"1"},
                  peak_axis_sha256={"b":"2"},rule={"toy":1},source_sha256="grid-src")
        row=dict(accepted_step=True,alpha_deg=0.,parent_native_state_sha256=None,state=entry,solver_state_before_native_polish=entry,
                 native_readback=dict(state_sha256=entry["sha256"],native_quadrature=grid,native_quadrature_identity="int"),
                 native_polish=dict(state_sha256=entry["sha256"],hessian_quadrature_identity="int"))
        step=stamp_step("forward",row,None)
        journal=dict(fingerprint=oldkey,recipe=recipe,steps=[step],cursor=1,first_run_id="101",events=[])
        checkpoint=out/"toy_checkpoint.json";checkpoint.write_text(json.dumps(journal))
        files={"out/"+checkpoint.name:migration.sha(checkpoint),"states/"+entry["file"]:entry["sha256"]}
        seg=dict(run_id="101",numerical_source=source,fingerprint=oldkey,files_sha256=files,accepted_entries=1,last_entry_sha256=step["entry_sha256"])
        seg_path=old/"segment.json";seg_path.write_text(json.dumps(seg));digest=migration.sha(seg_path)
        req,_=migration.manifest(old,frozen,newsource,"refresh","101",digest,oldkey)
        path=root/"approved.json";path.write_text(json.dumps(req))
        new=copy.deepcopy(recipe);new.update(numerical_source_commit=newsource,phase_predictor=migration.descriptor("refresh"))
        for name,d in req["changed_script_sha256"].items():new["script_sha256"][name]=d["after"]
        key=migration.fingerprint(new)
        call=lambda: migration.import_prefix(old,path,frozen,newsource,"refresh",new,key,grid,root/"states")
        imported=call()
        results["migration_preserves_entries_cursor_and_state_bytes"]=(imported["steps"]==journal["steps"] and imported["cursor"]==1
             and migration.sha(root/"states"/entry["file"])==entry["sha256"] and key!=oldkey
             and imported["numerical_source_transitions"][-1]==req)
        grid["integration_sha256"]="changed"
        results["mismatched_native_grid_blocked_before_transfer"]=demanded_failure(call)
        grid["integration_sha256"]="int"
        path.write_text(json.dumps(dict(req,old_fingerprint="different")))
        results["unapproved_source_or_fingerprint_blocked"]=demanded_failure(call)
        path.write_text(json.dumps(req))
        (old/"states"/entry["file"]).write_bytes(b"changed")
        results["prior_state_tamper_rejected"]=demanded_failure(call)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path)
    args=p.parse_args();checks={}
    differences=tangent_tests(checks)
    migration_tests(checks)
    doc=dict(status="passed" if all(checks.values()) else "failed",checks={k:bool(v) for k,v in checks.items()},
             manufactured_derivative_comparison=differences)
    if args.out:
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(doc,indent=2)+"\n")
    print(json.dumps(doc))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__=="__main__":
    main()
