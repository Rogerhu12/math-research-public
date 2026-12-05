"""Follow the 30-degree K81 local reaction minimum from the actual shared interior field."""
import inspect
from types import SimpleNamespace

import numpy as np

import fold_a30_h00365_connected_root_inputs_4f20805d as inputs
import fold_a90_connected_pair_actual_center_4f20805d as center

branch, section, radial, require = inputs.branch, inputs.section, inputs.radial, inputs.require


def frame(a, plan, tmp):
    physical = inputs.checked(a, plan["physical_request"])
    previous = inputs.checked(a, plan["branch_evidence"])["alpha30"]
    bracket = inputs.checked(a, physical["bracket_receipt"])
    middle = next(r for r in bracket["sections"] if r["label"] == "middle")
    g5 = middle["by_rule"]["G5"]
    require(physical["role"] == "saddle" and all(radial.sha(a.base / n) == v for n,v in physical["operators"].items()) and
            previous["common_middle_state"] == plan["seed_state"] == g5["state_sha256"] and
            previous["common_middle_x"] == g5["field"] and previous["h_mm"] == bracket["h_mm"] and
            middle["force_interval_N"][1] < 0 and previous["saddle_C_mm"] < middle["C_mm"] and
            all(r["fixed_section_dimensions"] == 4648 and r["fixed_section_positive"] and r["k_N_per_mm"] < 0
                for r in previous["saddle_by_rule"].values()) and
            any(c > middle["C_mm"] for c in previous["accepted_high_path_C_mm"]),
            "Different common field, widened sections or connected saddle")
    capture = {}
    def archived(index, state, setup):
        require(state["m"]["order"] == 5 and state["m"]["angle_deg"] == 30 and
                state["m"]["reference_seed_h_mm"] == .05 and state["m"]["K"] == 81 and
                radial.sha(index) == g5["full_section"]["index_sha256"] and
                g5["full_section"]["completed_blocks"] == 556, "Changed 30-degree interior tangent")
        w,vh,audit = center.responses(index,state,setup)
        require(abs(audit["replay"]["relaxed_radial_force_N"] - g5["relaxed_force_N"]) <= 1e-9 and
                abs(audit["replay"]["dr_dh_N_per_mm"] - g5["dr_dh_N_per_mm"]) <= 1e-9 and
                abs(audit["replay"]["k_N_per_mm"] - g5["k_N_per_mm"]) <= 1e-9,
                "Original interior force or thickness response did not replay")
        capture["vectors"] = (w,vh,audit)
        return w,audit
    recover = branch.bound(inputs.recover, direction=archived)
    setup, reg, state, _ = recover(a, physical, tmp)
    model, off, A, L, D, _, _ = setup
    a.reference_whitening_error = reg["complete_natural_whitening_inf"]
    require(model.size == 4656 and D.shape == (4656,4648) and a.angle == 30 and reg["natural_h_mm"] == .05 and
            a.reference_whitening_error < 1e-5 and state["sha"] == plan["seed_state"] and
            radial.digest(state["x"]) == previous["common_middle_x"] and
            np.max(abs(off + A @ state["x"] - [middle["C_mm"],0.])) < 1e-8,
            "Different actual interior or 30-degree material frame")
    original = dict(source=state["member"], field=previous["common_middle_x"], checkpoint=state["sha"],
                    h_mm=state["m"]["h_mm"], C_mm=state["m"]["C_mm"], source_force_interval_N=middle["force_interval_N"],
                    source_H_index=g5["full_section"], recovered_source=capture["vectors"][2],
                    measured_saddle_state=previous["saddle_state"], measured_saddle_C_mm=previous["saddle_C_mm"],
                    measured_high_path_C_mm=previous["accepted_high_path_C_mm"], high_well_not_assumed=True,
                    source_H_recomputed=False, displacement_space_convergence_verified=False)
    a.actual_30_fold_seed = state,capture["vectors"],original
    radial.save(a.out / "recovered_interior.json", original)
    return setup,reg


def seed(a,plan,tmp,setup):
    value = a.actual_30_fold_seed
    del a.actual_30_fold_seed
    return value


def main():
    source = inspect.getsource(center.run)
    substitutions = {
        "K=65,M=9,angle_deg=90,native_grid=raw":"K=a.K,M=9,angle_deg=a.angle,native_grid=raw",
        "source_pair=p['pair']":"source_branch=p['branch_evidence'],path_scope='local 30-degree K81 M9 plus 24'",
        "original_pair_directional_rank_unresolved":"original_section_directional_rank_unresolved",
    }
    for before,after in substitutions.items():
        require(source.count(before)==1, "Changed registered coupled-fold interface")
        source=source.replace(before,after)
    solve = branch.bound(center.roots.make_section_solver,section=section,branch=branch)
    env=dict(center.run.__globals__,__file__=__file__,branch=branch,frame=frame,seed=seed,
             roots=SimpleNamespace(make_section_solver=solve))
    exec(compile(source,__file__+"::actual_K81_coupled_center","exec"),env)
    branch.bound(branch.main,__file__=__file__,run=env["run"])()


if __name__ == "__main__":
    main()
