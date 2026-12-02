"""Check the explicit acc8 strict-zero epoch boundary without a shell solve."""
import argparse
import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from amplitude_cycle_segment_c813950b import previous_settings
from amplitude_native_cycle_c813950b import save_state,stamp_step
import amplitude_phase_migration_c813950b as migration


def rejects(fn):
    try:
        fn()
    except ValueError:
        return True
    raise AssertionError("A different source, algorithm or physical setting passed")


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path);a=p.parse_args()
    frozen=Path(__file__).resolve().parent.parent
    proof=migration.upgrade_evidence(frozen)
    checks={"all_previously_tested_kernels_byte_identical":len(proof["identical_kernel_sha256"])==15}
    old="acc8b37ef68a63144b8880ae27609d954f0f36a9";new="f"*40
    cfg=dict(step=7.5,min_step=.46875,frame="polar_caps",phase_tangent="refresh",strict_zero_alias=True)
    with TemporaryDirectory() as tmp:
        root=Path(tmp);parent=root/"old";out=parent/"out";out.mkdir(parents=True)
        first=save_state(parent/"states","original",np.zeros(9))
        grid=dict(integration_sha256="int",peak_rule_sha256="peak",rule={"toy":1},source_sha256="grid-code",
                  positive_axis_sha256={"s":"1"},peak_axis_sha256={"p":"2"})
        rec=dict(accepted_step=True,state=first,solver_state_before_native_polish=first,parent_native_state_sha256=None,
                 native_readback=dict(state_sha256=first["sha256"],native_quadrature=grid,native_quadrature_identity="int"),
                 native_polish=dict(state_sha256=first["sha256"],hessian_quadrature_identity="int"))
        step=stamp_step("forward",rec,None)
        code={k:migration.sha(frozen/k) for k in migration.PHYSICS}
        code.update({"scripts/run_amplitude.py":"c"*64,"scripts/amplitude_native_cycle_c813950b.py":"a"*64})
        recipe=dict(script_sha256=code,numerical_source_commit=old,compact_predictor=False,targets=[["forward",0.],["forward",7.5]],
                    h_mm=.6,step=7.5,mesh={"frame":"polar_caps"},native_quadrature={"rule":"unchanged integration"})
        key=migration.fingerprint(recipe)
        journal=dict(fingerprint=key,recipe=recipe,steps=[step],cursor=1,first_run_id="101",events=[])
        journal_path=out/"old_checkpoint.json";journal_path.write_text(json.dumps(journal))
        files={"out/"+journal_path.name:migration.sha(journal_path),"states/"+first["file"]:first["sha256"]}
        segment=dict(run_id="101",numerical_source=old,fingerprint=key,accepted_entries=1,
                     last_entry_sha256=step["entry_sha256"],files_sha256=files)
        seg=parent/"segment.json";seg.write_text(json.dumps(segment));seg_sha=migration.sha(seg)
        args=(parent,frozen,new,"refresh","101",seg_sha,key)
        normal,_=migration.manifest(*args)
        upgraded,_=migration.manifest(*args,enable_strict_zero=True)
        checks["opt_in_new_fingerprint_and_fixed_strict_policy"]=(normal["schema"]==1 and "algorithmic_changes" not in normal
             and upgraded["schema"]==2 and upgraded["algorithmic_changes"]==migration.STRICT_UPGRADE
             and upgraded["reference_qa"]==proof and upgraded["new_fingerprint"]!=normal["new_fingerprint"])
        allowed=previous_settings(cfg,upgraded)
        checks["only_new_flags_removed_for_parent_settings"]=(allowed=={"step":7.5,"min_step":.46875,"frame":"polar_caps"}
             and previous_settings(dict(cfg,step=3.75),upgraded)!=allowed)
        dest=copy.deepcopy(recipe);dest.update(numerical_source_commit=new,phase_predictor=migration.descriptor("refresh"),strict_zero_alias=True)
        for name,d in upgraded["changed_script_sha256"].items():dest["script_sha256"][name]=d["after"]
        approved=root/"approved.json";approved.write_text(json.dumps(upgraded))
        def restore(current):
            return migration.import_prefix(parent,approved,frozen,new,"refresh",current,
                                           migration.fingerprint(current),grid,root/"states")
        child=restore(dest)
        checks["original_entries_fields_and_cursor_preserved"]=(child["steps"]==journal["steps"] and child["cursor"]==1 and
             migration.sha(root/"states"/first["file"])==first["sha256"] and child["numerical_source_transitions"][-1]==upgraded)
        checks["unreviewed_thickness_step_and_quadrature_rejected"]=all(rejects(lambda change=change:restore(dict(dest,**change))) for change in
              ({"h_mm":.8},{"step":3.75},{"native_quadrature":{"rule":"other"}},{"strict_zero_alias":False}))
        bad=copy.deepcopy(upgraded);bad["algorithmic_changes"]["phase_grid"]={"before":4,"after":6}
        approved.write_text(json.dumps(bad))
        checks["second_algorithm_change_rejected_in_importer_and_controller"]=(rejects(lambda:restore(dest))
                                                                               and rejects(lambda:previous_settings(cfg,bad)))
        checks["cannot_claim_old_093_implemented_new_boundary"]=rejects(lambda:migration.manifest(parent,frozen,migration.REFERENCE_093,
                "refresh","101",seg_sha,key,enable_strict_zero=True))
    report=dict(status="passed" if all(checks.values()) else "failed",checks=checks,
                reference_qa=proof,number_of_equilibrium_solves=0)
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__=="__main__":
    main()
