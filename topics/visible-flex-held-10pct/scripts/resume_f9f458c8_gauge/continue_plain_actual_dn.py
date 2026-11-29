#!/usr/bin/env python3
"""Attach the original full native DN to the plain odd-support design.

The physical odd coefficient sum stays fixed during this design solve. Delta
remains the original additive boundary-value unknown. An accepted return
defines the frozen profile for the subsequent fixed-metric refinements.
"""
import hashlib
import importlib.util
import inspect
import math
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
MANAGER = HERE.parent / "resume_20261126/continue_original_actual_dn_chord.py"
MANAGER_SHA256 = "7a1ce40d5141c08f4d76b2bc201f3113b04d02f12f60c06809a9053ba03321cc"
TARGET = 142959706 / 1000000000
SCALE = .012


def physical_gauge(record):
    settings = record["core_settings"]
    core = record["raw_return"]["core_summary"]
    coefficients = core["coefficients"]
    if (core["core_kind"] != "plain_planar_support_in_odd_sum_gauge"
            or settings["homotopy"] != 0 or settings["gauge_design"] != TARGET
            or settings["q_scale"] != SCALE or core["q_scale"] != SCALE
            or core["gauge_argument"] != SCALE or record["gauge_q"] != SCALE
            or core["gauge_design"] != TARGET or core["gauge_current"] != TARGET
            or len(coefficients) != record["modes"] or not coefficients
            or not (1.e-7 < core["gauge_argument"] < .124 and 1.e-7 < coefficients[0] < .124)
            or not all(map(math.isfinite, coefficients))):
        raise ValueError("Actual field has a different plain support gauge or incomplete physical modes")
    signed_sum = math.fsum(coefficients[::2])
    roundoff = 8 * math.ulp(max(1., math.fsum(map(abs, coefficients))))
    if (core["physical_odd_coefficient_sum"] != signed_sum or abs(signed_sum - TARGET) > roundoff):
        raise ValueError("Actual physical odd coefficient sum differs from the prescribed G")
    return dict(gauge_design=TARGET, q_scale=SCALE, gauge_argument=core["gauge_argument"],
                physical_a1=coefficients[0], physical_odd_sum=signed_sum,
                physical_normal_support_coefficients=coefficients)


def freeze_return(record, result, state, out, api):
    gauge = physical_gauge(result)
    base = result["physical_profile"]
    physical = result["frozen_profile"]
    p0 = result["raw_return"]["parameters"][0]
    if not math.isfinite(p0) or physical != dict(base, delta=base["delta"] + p0):
        raise ValueError("Actual returned delta disagrees with the additive design parameter")
    binding = dict(source_family="plain_planar_support_in_odd_sum_gauge",
                   linear_port_delta=record["frozen_profile"]["delta"],
                   true_dn_delta=physical["delta"], frozen_profile=physical,
                   physical_tail_parameters=result["physical_tail_parameters"],
                   physical_tail_cut=result["physical_tail_cut"],
                   port=state["input"]["port"], baseline_tail_config=state["input"]["baseline_tail_config"],
                   angular_chart=result["angular_chart"], warp_reference=result["warp_reference"],
                   core_settings=result["core_settings"], odd_support_coordinates=gauge,
                   linear_port_source=state["input"]["source_run"],
                   true_dn_run=api.reference(out / "actual/run.json"), native_manifest=state["native"]["manifest"],
                   true_dn_height_binding=state["result"]["full_height_binding"],
                   full_height_packet=state["result"]["full_height_packet"],
                   fixed_metric_refinement=False,
                   refinement_contract="Freeze the returned physical metric. Recompute the physical odd sum for each refinement.")
    path = out / "plain-gauge-frozen-design.json"
    api.write(path, binding)
    state["result"].update(signed_odd_support_sum=gauge["physical_odd_sum"],
                           linear_port_delta=binding["linear_port_delta"],
                           true_dn_delta=binding["true_dn_delta"], frozen_design=api.reference(path))


def main():
    if hashlib.sha256(MANAGER.read_bytes()).hexdigest() != MANAGER_SHA256:
        raise ValueError("Reviewed native4/chord3/eight-outer coordinator source changed")
    spec = importlib.util.spec_from_file_location("gauge_chord_native_manager", MANAGER)
    api = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(api)
    body = inspect.getsource(api.main)
    start = body.index("        if preliminary.get('core_settings', {}).get('homotopy') != 1:")
    finish = body.index("        command = list(record['command'])", start)
    reader = """        if preliminary.get('model_kind') is not None or not 1 <= preliminary['modes'] <= 64:
            raise ValueError('Require a portable design in the native physical mode range')
        gate_file = GAUGE_HERE/'accepted.py'
        gate = module('actual_plain_gauge_input', gate_file)
        record, source_arrays = gate.accepted_gauge(source_run, repo, GAUGE_TARGET)
        del source_arrays
        family = 'plain_planar_support_in_odd_sum_gauge'
        state['design_gauge'] = read_physical_gauge(record)
        state['linear_port_delta'] = record['frozen_profile']['delta']
"""
    body = body[:start] + reader + body[finish:]
    changes = [
        ("status='checking_real_lambda_one_source'", "status='checking_actual_plain_gauge_design'"),
        ("files = [Path(__file__), gate_file, portable,",
         "files = [Path(__file__), GAUGE_HERE/'continue_plain_actual_dn.py', GAUGE_HERE/'material_support_factory.py', gate_file, portable,"),
        ("        state['result']['accepted']=original_gate",
         "        if original_gate:\n            bind_frozen(record, result, state, out, original_api)\n"
         "        state['result']['accepted']=original_gate"),
    ]
    for before, after in changes:
        if body.count(before) != 1:
            raise ValueError("Native manager source boundary changed")
        body = body.replace(before, after)
    namespace = dict(vars(api), __doc__=__doc__, GAUGE_HERE=HERE, GAUGE_TARGET=TARGET,
                     read_physical_gauge=physical_gauge, bind_frozen=freeze_return, original_api=api)
    exec(compile(body, str(MANAGER) + " [plain gauge entry]", "exec"), namespace)
    if "--original-prefix-driver" not in sys.argv and "--streamed-rhs-block" not in sys.argv:
        sys.argv.extend(["--streamed-rhs-block", "8"])
    return namespace["main"]()


if __name__ == "__main__":
    sys.exit(main())
