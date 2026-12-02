"""Fast receipt/continuation protocol checks with toy NPY states; no shell solve."""
import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import retry_amplitude_native_c813950b as retry
from run_amplitude import save, sha, write


def old_doc(data,recipe,parameters,pol):
    cfg=copy.deepcopy(data)
    c=next(c for c in cfg["cases"] if c["id"]=="H150-h060")
    mesh=cfg["levels"][0]
    scripts=dict(pol["active_numerical_sha256"],**recipe["source_overrides"])
    scripts={k:v for k,v in scripts.items() if k not in retry.OPTIONAL_OLD}
    doc=dict(source_commit=recipe["effective_source_commit"],run_id="toy",script_sha256=scripts,
             input_sha256=pol["input_sha256"],parameter_sha256={parameters.name:recipe["parameter_sha256"]},
             parameters=cfg,mesh=mesh,level=mesh["name"],case_id=c["id"],size=c["size"],h_mm=c["h_mm"],
             branch="fixed",status="complete_original_span_correction_and_inertia",records=[])
    if "seed_commit" in recipe:
        core="scripts/amplitude_free_spline.py"
        doc["compact_seed_source_commit"]=recipe["seed_commit"]
        doc["compact_seed_script_sha256"]=dict(scripts,**{
            core:pol["old_recipes"]["formal_72"]["source_overrides"][core]})
        scripts["scripts/resume_amplitude_native_c813950b.py"]=recipe["old_launcher_sha256"]
        doc["native_execution_source"]=dict(effective_file_sha256=dict(scripts),
            unchanged_dependencies_source_commit=recipe["seed_commit"],constructor_lifetime_patch=True)
    return doc


def row(state,cfg,i):
    fraction=1.-i/4.
    accepted=i==0
    stationary=accepted or i==2
    dual=1e-7 if stationary else 1e-3
    rule=dict(cfg["native_quadrature"],radial_order=cfg["readback_gauss"],peak_angular_rule="uniform")
    ctrl=dict(kind="fixed",alpha_deg=30.,fraction=fraction)
    audit=dict(controls=ctrl,state_sha256=state["sha256"],native_stationarity_pass=stationary)
    if stationary:
        audit.update(critical_tangent_inertia=dict(negative=0 if accepted else 1,near_zero=0),
                     stable_computed_tangent=accepted,hessian_quadrature_identity="grid")
    rb=dict(state_sha256=state["sha256"],control_kind="fixed",control_alpha_deg=30.,
            control_C_mm=9*fraction,control_S_mm=0.,native_peak_search_performed=True,
            native_quadrature_identity="grid",native_peak_grid_identity="peak",
            native_quadrature={"rule":rule},projected_gradient_dual_norm=dual,min_area_ratio=.997)
    return dict(state=state,native_readback=rb,native_polish=audit,alpha_deg=30.,fraction=fraction,
                C0_mm=9.,frame_proper=True,rigid_orbit_rank=6,constraint_inf=1e-14,
                basis_signature="basis",control_signature="control",converged=accepted)


def expect_error(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("Expected a provenance or custody error")


def main():
    pol=retry.read(retry.POLICY)
    with TemporaryDirectory() as top:
        d=Path(top)
        for recipe in pol["old_recipes"].values():
            params=retry.ROOT/"parameters"/recipe["parameter_file"]
            doc=old_doc(retry.read(params),recipe,params,pol)
            retry.old_sources(doc,pol,params)
            altered=copy.deepcopy(doc)
            altered["script_sha256"]["scripts/amplitude_native_polish.py"]="foreign"
            expect_error(lambda:retry.old_sources(altered,pol,params))
        recipe=pol["old_recipes"]["formal_72"]
        params=retry.ROOT/"parameters"/recipe["parameter_file"]
        doc=old_doc(retry.read(params),recipe,params,pol)
        # Use small toy file hashes in this temporary policy only.
        cache=d/"cache"
        cache.mkdir()
        for name in doc["input_sha256"]:
            path=cache/name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(name.encode())
        pol["input_sha256"]={n:sha(cache/n) for n in pol["input_sha256"]}
        doc["input_sha256"]=dict(pol["input_sha256"])
        policy_file=d/"toy-policy.json"
        write(policy_file,pol)
        artifact=d/"original"
        states=artifact/"states"
        for i in range(4):
            entry=save(states,f"x{i}",np.array([float(i),float(i)+.1]))
            doc["records"].append(row(entry,doc["parameters"],i))
        receipt=artifact/"lane.json"
        write(receipt,doc)
        original_receipt_hash=sha(receipt)
        args=SimpleNamespace(receipt=receipt,states=states,parameters=params,out=d/"new",
            cache=cache,source_checkout=d,active_source="f"*40,native_newton_after=2,max_steps=12,
            max_parts=1,check_only=False)
        fake=SimpleNamespace(n=2,basis_signature="basis",control_signature="control",geometry=None)
        grid=SimpleNamespace(metadata=lambda:dict(integration_sha256="grid",peak_rule_sha256="peak"))
        called=[]
        def finish(model,xx,controls,paths,case,mesh,cfg,part,target,cache,stage):
            (path,_),=paths
            staged=retry.read(path)
            r,=staged["records"]
            init,=xx
            called.append(float(init[0]))
            r["solver_state_before_native_polish"]=save(target,"old",init)
            r["state"]=save(target,"new",init+.01)
            sig=r["state"]["sha256"]
            r["native_readback"].update(state_sha256=sig,projected_gradient_dual_norm=1e-8)
            r["native_polish"].update(state_sha256=sig,native_stationarity_pass=True,
                hessian_quadrature_identity="grid",stable_computed_tangent=True,
                critical_tangent_inertia={"negative":0,"near_zero":0})
            r["converged"]=True
            write(path,staged)
        with (patch.object(retry,"POLICY",policy_file),
              patch.object(retry,"active_sources",return_value=pol["active_numerical_sha256"]),
              patch.object(retry,"make_model",return_value=fake),
              patch.object(retry,"NativeQuadrature",return_value=grid),
              patch.object(retry,"finalize",side_effect=finish)):
            retry.run(args)
            assert called==[1.]
            summary=retry.read(args.out/"progress.json")["items"]
            assert [r["outcome"] for r in summary]==["reused_accepted_parent","accepted",
                "requires_branch_escape_or_null_mode_resolution","pending"]
            retry.run(args)
            retry.run(args)
            assert called==[1.,3.]
            assert sha(receipt)==original_receipt_hash
            for r in doc["records"]:
                retry.checked_file(states,r["state"])
            new_result=retry.read(args.out/retry.read(args.out/"progress.json")["items"][1]["result_receipt"])
            assert new_result["records"][0]["solver_state_before_native_polish"]["sha256"]==doc["records"][1]["state"]["sha256"]
            args.native_newton_after=3
            expect_error(lambda:retry.run(args))
            args.native_newton_after=2
            (states/doc["records"][0]["state"]["file"]).write_bytes(b"bad")
            expect_error(lambda:retry.run(args))
    print(json.dumps(dict(status="pass",old_recipes=2,failed_only_corrected=True,
        source_changes_rejected=True,accepted_parent_untouched=True,stationary_saddle_separate=True,
        different_retry_parameters_rejected=True,hash_corruption_rejected=True,
        resumed_without_repeating_completed_parts=True,physics_solve_performed=False)))


if __name__=="__main__":
    main()
