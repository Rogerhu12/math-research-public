"""Exercise the deployed segment controller across an explicit source transition."""
import argparse
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
import amplitude_cycle_segment_c813950b as segment
import amplitude_exact_axes_bridge_c813950b as bridge
import amplitude_phase_migration_c813950b as migration
import amplitude_restore_cap_axes_c813950b as restore
from amplitude_native_cycle_c813950b import save_state, stamp_step
from amplitude_native_quadrature import NativeQuadrature
from q151_ritz import L,R


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    frozen=Path(__file__).resolve().parent.parent
    geom=SimpleNamespace(R=R,data=dict(knots=np.linspace(0.,L,9),lift_width=.018))
    cfg=dict(angular_rule="cell_gauss",angular_cells=64,angular_order=4,radial_common_n=48,peak_n_angle=512)
    plan=NativeQuadrature(geom,4,256,cfg);grid=plan.metadata()
    def row(entry,parent):
        return dict(state=entry,solver_state_before_native_polish=entry,accepted_step=True,
                    parent_native_state_sha256=parent,native_readback=dict(native_quadrature=grid,
                    native_quadrature_identity=grid["integration_sha256"],state_sha256=entry["sha256"]),
                    native_polish=dict(hessian_quadrature_identity=grid["integration_sha256"],state_sha256=entry["sha256"]))
    checks={}
    old="acc8b37ef68a63144b8880ae27609d954f0f36a9";new="f"*40
    with TemporaryDirectory() as temp:
        w=Path(temp);pkg=w/"bundle";(pkg/"out").mkdir(parents=True)
        task=w/"task";(task/"parameters").mkdir(parents=True)
        source_states=pkg/"states";first=save_state(source_states,"x0",np.zeros(10))
        step=stamp_step("forward",row(first,None),None)
        files={name:migration.sha(frozen/name) for name in migration.PHYSICS}
        files.update({"scripts/run_amplitude.py":"c"*64,"scripts/amplitude_native_cycle_c813950b.py":"d"*64})
        recipe=dict(numerical_source_commit=old,script_sha256=files,compact_predictor=False,targets=[["forward",0.],["forward",7.5]])
        key=migration.fingerprint(recipe)
        journal=dict(fingerprint=key,recipe=recipe,steps=[step],cursor=1,first_run_id="101",events=[],status="paused_at_complete_native_step_count")
        jfile=pkg/"out"/"toy_checkpoint.json";bridge.write(jfile,journal)
        env=dict(CYCLE_CASE="case",CYCLE_LEVEL="mesh",CYCLE_STEP="7.5",CYCLE_OPTIONS="{}",RESUME_ID="",
                 GITHUB_SHA="a"*40,GITHUB_RUN_ID="102",GITHUB_ENV="",SOURCE_REF=new,TASK=str(task))
        with patch.dict(os.environ,env,clear=True):
            prior=dict(schema=1,run_id="101",settings=segment.settings(),numerical_source=old,
                       fingerprint=key,accepted_entries=1,last_entry_sha256=step["entry_sha256"],files_sha256=segment.files(pkg))
            bridge.write(pkg/"segment.json",prior)
            segment_sha=migration.sha(pkg/"segment.json")
            req,_=migration.manifest(pkg,frozen,new,"refresh","101",segment_sha,key)
            reviewed=task/"parameters"/"approved.json";bridge.write(reviewed,req)
            request=task/"parameters"/"launch.json"
            def write_request(digest):
                bridge.write(request,dict(phase_migration_path="parameters/approved.json",phase_migration_sha256=digest))
            write_request("0"*64)
            os.environ.update(RESUME_ID="101",Q151_LAUNCH_PARAMETER_PATH=str(request),CYCLE_OPTIONS='{"phase_tangent":"refresh"}')
            try:
                segment.prepare(pkg)
            except ValueError as exc:
                checks["tampered_request_rejected_before_moving_parent"]=("manifest differs" in str(exc) and not (w/"phase-parent").exists())
            else:
                raise AssertionError("Changed migration request was admitted")
            write_request(migration.sha(reviewed));segment.prepare(pkg)
            info=json.loads((w/"segment_request.json").read_text())
            olddir=w/"phase-parent";cmd=segment.command(pkg,frozen,w/"cache")
            checks["verified_parent_separated_from_new_outputs"]=(not list((pkg/"out").glob("*")) and
                migration.sha(olddir/"segment.json")==segment_sha and migration.sha(olddir/"states"/first["file"])==first["sha256"])
            checks["command_pins_actual_source_and_two_fingerprints"]=(info["numerical_source"]==new and
                info["parent_fingerprint"]==key and info["destination_fingerprint"]==req["new_fingerprint"] and
                cmd[cmd.index("--expect-fingerprint")+1]==req["new_fingerprint"] and
                cmd[cmd.index("--phase-parent-bundle")+1]==str(olddir))
            new_recipe=json.loads(json.dumps(recipe));new_recipe["numerical_source_commit"]=new
            new_recipe["phase_predictor"]=migration.descriptor("refresh")
            for name,digests in req["changed_script_sha256"].items():
                new_recipe["script_sha256"][name]=digests["after"]
            new_key=migration.fingerprint(new_recipe)
            restored=migration.import_prefix(olddir,pkg/"phase_migration.json",frozen,new,"refresh",new_recipe,new_key,grid,pkg/"states")
            second=save_state(pkg/"states","x1",np.ones(10)*.01)
            next_step=stamp_step("forward",row(second,first["sha256"]),step["entry_sha256"])
            restored["steps"].append(next_step);restored["cursor"]=2
            restored["status"]="paused_at_complete_native_step_count"
            bridge.write(pkg/"out"/"child_checkpoint.json",restored)
            bridge.prepare_witness(plan,grid,pkg/"quadrature",restore)
            segment.finish(pkg)
            sealed=json.loads((pkg/"segment.json").read_text())
            checks["new_segment_counts_only_next_step_and_records_prior_hashes"]=(sealed["accepted_this_segment"]==1 and
                sealed["accepted_entries"]==2 and sealed["last_entry_sha256"]==next_step["entry_sha256"] and
                sealed["phase_migration_sha256"]==migration.sha(reviewed) and sealed["parent_segment_sha256"]==segment_sha and
                sealed["files_sha256"]["phase_migration.json"]==migration.sha(reviewed))
            bridge.write(request,{})
            os.environ.update(RESUME_ID="102",GITHUB_RUN_ID="103")
            segment.prepare(pkg)
            after=json.loads((w/"segment_request.json").read_text())
            cmd=segment.command(pkg,frozen,w/"cache")
            checks["later_same_source_segment_resumes_without_reimport"]=(after["parent_fingerprint"]==new_key and
                "--phase-parent-bundle" not in cmd and "--phase-tangent" in cmd and
                cmd[cmd.index("--expect-fingerprint")+1]==new_key and len(restored["steps"])==2)
    report=dict(status="passed" if all(checks.values()) else "failed",checks=checks)
    if args.out:
        bridge.write(args.out,report)
    print(json.dumps(report))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__=="__main__":
    main()
