"""Continue the resolved local 60-degree amplitude branch to a positive-thickness fold."""
import inspect
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import fold_a60_same_wall_connected_amplitude_roots_4f20805d as traced
import fold_a90_connected_pair_actual_center_4f20805d as center

inputs, branch, radial, require = traced.inputs, traced.branch, traced.radial, traced.require


def proxy(module, **changes):
    return SimpleNamespace(**{**vars(module), **changes})


def source_frame(a, plan, temporary):
    registration = inputs.checked(a, plan["connected_request"])
    require(registration["role"] == "saddle" and registration["receipt"] == plan["branch_receipt"],
            "Different sixty-degree fixed-wall branch")
    physical_plan = inputs.checked(a, registration["parent_plan"])
    for spec in (registration, physical_plan):
        require(all(radial.sha(a.base / name) == digest for name, digest in spec["operators"].items()),
                "Changed physical source or state reader")
    report = inputs.checked(a, registration["receipt"])
    spec = inputs.checked(a, registration["registration"])
    a.fold_plan = inputs.checked(a, physical_plan["fold_plan"])
    setup, _, _, info = inputs.initial(a, physical_plan, temporary)
    model, off, controls, lift, fixed, _, _ = setup
    a.coordinates = info["coordinates"]
    a.chord_coordinate = info["preserved_chord_coordinate"]
    a.target_h_mm = report["h_mm"]
    require(a.angle == 60 and model.size == 3745 and fixed.shape == (3745,3736)
            and np.all(fixed[-1] == 0) and np.all(lift[-1] == 0)
            and a.chord_coordinate == report["coordinates"]["preserved_chord_coordinate"]
            and info["original_3745_field"] == report["coordinates"]["original_3745_field"]
            and info["old_reference_h_mm"] == .028 and not info["raw_chord_status"]["chord_residual_resolved"],
            "Different physical field, amplitude lift or retained affine section")
    measured = report["sections"]["adaptive_flank"]
    recorded = measured["field_and_force"]["G5"]
    expected = measured["response"]
    require(measured["parent"] == report["sections"]["same_amplitude"]["response"]["checkpoint"]
            and recorded["state_sha256"] == plan["seed_state"] and expected["field"] == plan["seed_field"]
            and expected["full_H_sha256"] == plan["seed_H"] and expected["source_index"]["index_sha256"] == plan["seed_index"]
            and measured["force_interval_N"][1] < 0 and recorded["fixed_section_min_eigen"] > 0
            and recorded["source_index"]["completed_blocks"] == 556, "Different signed interior section")

    captured = {}
    def archived_direction(index, state, actual_setup):
        w, vh, audit = center.responses(index, state, actual_setup)
        require(state["sha"] == plan["seed_state"] and state["m"]["x_sha256"] == plan["seed_field"]
                and radial.sha(index) == plan["seed_index"] and audit["H_sha256"] == plan["seed_H"]
                and w[-1] == vh[-1] == 0 and max(abs(controls @ w - [1.,0.])) < 1e-8
                and max(abs(controls @ vh)) < 1e-8, "Changed amplitude/thickness responses")
        captured["vectors"] = (w, vh, audit)
        return w, audit

    old_inputs = proxy(traced.connected.inputs, direction=archived_direction)
    recover = branch.bound(traced.parents, connected=proxy(traced.connected, inputs=old_inputs))
    states, audits, wall = recover(a, registration, temporary, setup, report, spec, physical_plan)
    state = states["adaptive_flank"]
    w, vh, audit = captured["vectors"]
    a_seed = state["m"]
    require(a_seed["angle_deg"] == 60 and a_seed["order"] == 5 and a_seed["C_mm"] == measured["C_mm"]
            and a_seed["h_mm"] == report["h_mm"] and state["x"][-1] == a.chord_coordinate
            and a_seed["parent"]["state_sha256"] == measured["field_and_force"]["G3"]["state_sha256"]
            and measured["parent"] == wall["measured"]["same_amplitude"]["G5_response"]["checkpoint"]
            and abs(audit["replay"]["dr_dh_N_per_mm"] - expected["dr_dh_N_per_mm"]) < 1e-9
            and abs(audit["replay"]["relaxed_radial_force_N"] - recorded["relaxed_force_N"]) < 1e-9
            and np.max(abs(off + controls @ state["x"] - [measured["C_mm"],0.])) < 1e-8,
            "Original flank controls, force or common parent changed")
    initial = dict(source=state["member"], checkpoint=state["sha"], field=plan["seed_field"],
                   common_parent=measured["parent"], h_mm=a_seed["h_mm"], C_mm=a_seed["C_mm"],
                   recovered_full_tangent=audits["adaptive_flank"], previous_wall_response=expected,
                   physical_chord_offset=a.chord_coordinate, allowed_fixed_CS_directions=fixed.shape[1],
                   positive_wall_sides_validated=False, adjacent_displacement_space_validated=False,
                   lower_connected_root_required_for_pair_classification=True,
                   source_hessian_recomputed=False)
    a.a60_fold_seed = state, (w,vh,audit), initial
    radial.save(a.out / "original_affine_source.json", initial)
    return setup, info


def actual_seed(a, plan, temporary, setup):
    value = a.a60_fold_seed
    del a.a60_fold_seed
    return value


def make_solver():
    measured = branch.bound(traced.connected.make_section_solver, adequate_section_read=center.section_read)
    solver = branch.bound(inputs.solver, connected=proxy(traced.connected, make_section_solver=measured))()
    def solve(a, setup, source, contract, role, order, mode, incoming, target):
        state = solver(a, setup, source, contract, role, order, mode, incoming, target)
        if "m" in state:
            require(state["m"]["angle_deg"] == 60 and state["x"][-1] == a.chord_coordinate,
                    "Corrected section changed its source angle or affine offset")
        return state
    return solve


def at_wall(a, model, h, identity):
    return traced.wall.sampled_wall(a, model, h, identity, "fold")


def main():
    source = inspect.getsource(center.run)
    replacements = {
        "K=65,M=9,angle_deg=90,native_grid=raw": "K=65,M=9,angle_deg=a.angle,native_grid=raw",
        "source_pair=p['pair']": "source_branch=p['branch_receipt'],path_scope='resolved 60-degree affine branch'",
        "original_pair_directional_rank_unresolved": "original_section_directional_rank_unresolved",
        "solve=branch.bound(roots.make_section_solver,adequate_section_read=section_read)()": "solve=make_solver()",
    }
    for old, new in replacements.items():
        require(source.count(old) == 1, "Registered fold interface changed: " + old)
        source = source.replace(old, new)
    env = dict(center.run.__globals__, __file__=__file__, branch=branch, frame=source_frame,
               seed=actual_seed, make_solver=make_solver, at_wall=at_wall)
    exec(compile(source, __file__ + "::actual_sixty_fold", "exec"), env)
    branch.bound(branch.main, __file__=__file__, run=env["run"])()


if __name__ == "__main__":
    main()
