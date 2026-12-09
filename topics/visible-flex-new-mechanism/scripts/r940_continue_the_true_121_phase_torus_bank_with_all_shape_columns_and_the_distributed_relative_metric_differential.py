"""Continue the actual E3 field on the union of two already evaluated time registries."""
from fractions import Fraction
from inspect import getsource
from pathlib import Path
import json
import numpy as np

import r940_continue_the_returned_97_phase_torus_at_its_interval_selected_feet_with_exact_endpoint_budgets_and_a_single_comparison_tensor as previous

common = previous.common
OUTPUT = "complete-121-phase-geometry-and-distributed-metric-continuation"
WEIGHT = 0.75


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(("frozen source instruction differs", old))
    return source.replace(old, new)


def load_fields():
    records = json.loads(previous.one("post-interval-contact-torus-continuation.json").read_text())
    if records["parent"] != 48216376570 or not records["complete"] or records["accepted_count"] != 3:
        raise ValueError("a complete three-step parent is required")
    with np.load(previous.one("post-interval-contact-torus-continuation.npz")) as base, np.load(
            previous.one("adaptive-only-new-times-of-the-three-repair-torus.npz")) as added:
        h = base["final_common_two"]
        z = base["material"]
        old = base["phase"]
        if not np.array_equal(old, np.arange(97)/96) or not np.array_equal(h, added["H_two"]) or not np.array_equal(z, added["material"]):
            raise ValueError("inconsistent fixed material or metric registries")
        indices = np.r_[2*np.arange(97), added["phase_numerator_192"]]
        if len(indices) != 121 or len(set(indices)) != 121 or indices.min() != 0 or indices.max() != 192:
            raise ValueError("the two real phase banks must be disjoint and complete")
        order = np.argsort(indices)
        world = np.concatenate((base["final_six"], added["registered_six"]))[order]
    if world.shape != (121, 1612, 6, 3):
        raise ValueError(("wrong native jets", world.shape))
    return world, h, z, indices[order]/192


def quadrature(t, z):
    grid = common.surface.family.chart.grid(49, 31, (.2717, .8179))
    lookup = {tuple(point): i for i, point in enumerate(z)}
    if len(lookup) != len(z):
        raise ValueError("duplicate material labels")
    ids = [lookup[tuple(p)] for p in grid]
    if len(set(ids)) != 49*31:
        raise ValueError("the independently registered material grid differs")
    wt = np.r_[np.diff(t)[0]/2, (t[2:]-t[:-2])/2, np.diff(t)[-1]/2]
    wz = np.zeros(len(z))
    wz[ids] = 1/len(ids)
    if not np.all(wt > 0) or abs(wt.sum()-1) > 1e-14:
        raise ValueError("invalid full-time quadrature")
    return wt[:, None]*wz[None, :]


def rms(logs, weight):
    return float(np.sqrt(np.einsum("tp,tpij,tpij->", weight, logs, logs, optimize=True)/2))


def rms_jet(model, weight):
    value = rms(model.R, weight)
    if value <= 0:
        raise ArithmeticError("the log field already vanishes on the weighted grid")
    gradient = model.vjp(weight[:, :, None, None]*model.R/(2*value))
    rng = np.random.default_rng(6492611)
    diagnostics = []
    for probe in range(2):
        direction = rng.normal(size=model.nvars)
        direction /= np.max(abs(direction))
        predicted = float(gradient @ direction)
        jet = float(np.einsum("tp,tpij,tpij->", weight, model.R, model.jvp(direction), optimize=True)/(2*value))
        step = 2e-6
        plus = model.finite(direction, step)[1]
        minus = model.finite(direction, -step)[1]
        centered = (rms(plus, weight)-rms(minus, weight))/(2*step)
        error = max(abs(predicted-jet), abs(predicted-centered))
        if error > 3e-7*(1+abs(predicted)):
            raise ArithmeticError(("distributed world-and-metric derivative", probe, error))
        diagnostics.append(dict(adjoint=predicted, tangent=jet, centered=centered, absolute_error=error))
    return gradient, diagnostics


def budget_from_parent():
    widths = json.loads(previous.one("continuous-initial-diameters-from-the-adaptive-normal-directions.json").read_text())
    certificates = json.loads(previous.one("all-normal-certificates-of-the-accepted-torus-continuations.json").read_text())
    if [r["stage"] for r in widths] != list(range(4)) or certificates["base_run"] != 48216376570 or certificates["accepted_count"] != 3:
        raise ValueError("inconsistent global geometry certificates")
    old = certificates["steps"][-1]["directed_endpoints"]
    f = Fraction
    diameter = min(f(widths[-1]["actual_initial_diameter_upper"]), f(old["diameter_upper"]))
    start_shift = f(7, 4)*f(33, 20000)
    terminal_shift = f(7, 4)*f(3, 25)
    terminal_relative_move = f(7, 4)*f(1, 50)
    final_diameter = diameter+2*start_shift
    material = f(old["material_motion_lower"])-start_shift-terminal_relative_move/2
    image = (f(old["terminal_diameter_lower"])-2*terminal_shift-final_diameter)/2
    if final_diameter > f(191, 20) or material <= f(573, 200) or image <= 0:
        raise ArithmeticError("the proposed cumulative endpoint boxes are too wide")
    return dict(initial_D_upper=str(final_diameter), material_lower=str(material), image_lower=str(image),
                working_radius="191/200", initial_D_only=True, bounds_relative_to_the_actual_E3_field=True)


def main():
    world, h, z, t = load_fields()
    w = quadrature(t, z)
    budget = budget_from_parent()
    pair_weights = previous.terminal_pair_weights(z)
    common.R, common.D = .955, 9.55
    base_solve = getsource(common.solve)
    base_solve = replace_once(base_solve, "q=np.zeros(N);q[col]=1.",
        "q=np.zeros(N);q[col]=1.\n        if col==-1:q[:n]+=system.distributed_gradient")
    base_solve = replace_once(base_solve, "return x,dict(exact_linearized_epigraph_lower=certified",
        "return x,dict(exact_linearized_objective_lower=certified,objective=('geometry' if col==-2 else 'peak_plus_weighted_RMS_linearization')")
    factory_source = replace_once(getsource(previous.endpoint_cone_solver),
        "original=getsource(common.solve)", "original=distributed_cone_source")
    factory_scope = dict(previous.__dict__, distributed_cone_source=base_solve)
    exec(factory_source, factory_scope)
    factory = factory_scope["endpoint_cone_solver"]
    step_source = replace_once(getsource(common.main), "X,h,z=load_input();t=np.arange(97)/96",
                               "X,h,z,t=actual_input()")
    step_source = replace_once(step_source, "held=97", "held=len(t)")
    step_source = replace_once(step_source, "score=(price[\"geometry_deficit\"],price[\"log\"])",
          'score=(price["geometry_deficit"],price["log"]+WEIGHT*price["distributed_rms"])')
    step_source = replace_once(step_source, "score=(price[\"log\"],price[\"geometry_deficit\"])",
          'score=(price["log"]+WEIGHT*price["distributed_rms"],price["geometry_deficit"])')
    step_source = replace_once(step_source, 'price["log"]<origin["log"]-1.e-7',
          'price["log"]<origin["log"]-1.e-7 and price["log"]+WEIGHT*price["distributed_rms"]<origin["log"]+WEIGHT*origin["distributed_rms"]')
    raw_assess = common.assess
    def assess(m, field, residual):
        measured, contacts = raw_assess(m, field, residual)
        measured["distributed_rms"] = rms(residual, w)
        return measured, contacts
    history, world_controls, metric_controls = [], [], []
    def save(complete):
        metadata = dict(parent=48222779415, new_time_source=48224347181, diameter_source=48225271587,
                complete=complete, accepted_count=len(world_controls), phase_count=len(t), material_count=len(z),
                distributed_grid=[49,31], distributed_weight=WEIGHT, full_geometry_and_sup_stations=len(z),
                cumulative_endpoint_budget=budget, steps=history)
        Path(OUTPUT+".json").write_text(json.dumps(metadata, indent=2))
        np.savez_compressed(OUTPUT+".tmp.npz", phases=t, material=z, final_six=world, final_common_two=h,
                extra_world_layers=np.array(world_controls).reshape(-1,13,135,3),
                extra_common_tensor_layers=np.array(metric_controls).reshape(-1,54,3))
        Path(OUTPUT+".tmp.npz").replace(OUTPUT+".npz")
    save(False)
    for turn in range(3):
        parent, _, pair = previous.endpoint_bounds(world_controls, pair_weights)
        guarded = factory(parent, pair_weights, pair)
        probe_checks = []
        def solve(rows, keys, prices, scale):
            if not hasattr(rows, "distributed_gradient"):
                gradient, checks = rms_jet(rows.m, w)
                rows.distributed_gradient = WEIGHT*gradient
                probe_checks.extend(checks)
            return guarded(rows, keys, prices, scale)
        scope = dict(common.__dict__, actual_input=lambda:(world,h,z,t), WEIGHT=WEIGHT, assess=assess, solve=solve)
        exec(step_source, scope)
        scope["main"]()
        raw = "full-sparse-material-tensor-actual-97-phase-result"
        record = json.loads(Path(raw+".json").read_text())
        if not record["complete"] or record["held"] != len(t) or not probe_checks:
            raise ValueError("the complete all-column update did not return")
        summary = dict(step=turn, rms_checks=probe_checks, origin=record["origin"], best=record["best"],
                       attempts=record["attempts"], physical_row_derivative=record["finite_derivative_error"],
                       metric_curvature_derivative=record["target_curvature_differential"])
        history.append(summary)
        if record["best"]:
            with np.load(raw+".npz") as new:
                world_controls.append(new["physical_material_coefficients"])
                metric_controls.append(new["shared_metric_coefficients"])
                world, h = new["final_six"], new["final_common_two"]
            _, maxima, used_pair = previous.endpoint_bounds(world_controls, pair_weights)
            summary["exact_cumulative_endpoint_component_bounds"] = list(map(str, maxima))
            summary["exact_cumulative_terminal_material_difference"] = str(max(map(abs, used_pair)))
        save(False)
        print("ACTUAL 121-PHASE FULL-WORLD UPDATE",turn,summary["origin"],summary["best"],flush=True)
        if not record["best"]:
            break
    save(True)
    print("RESULT "+json.dumps(dict(accepted=len(world_controls), budgets=budget, origin=history[0]["origin"],
                actual=history[-1]["best"] or history[-1]["origin"]),separators=(",",":")),flush=True)


if __name__ == "__main__":
    main()
