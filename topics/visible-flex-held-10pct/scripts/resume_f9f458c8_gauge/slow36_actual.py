#!/usr/bin/env python3
"""Solve the full native DN and frozen-metric refinement for the slow36 R119-B profile."""
import hashlib
import json
from pathlib import Path
import sys

import continue_plain_actual_dn as design


ENTRY = Path(__file__).resolve()
SCRIPTS = ENTRY.parent.parent
PROFILE = SCRIPTS / "geometry_f9f458c8_cap_slow36_profile.json"
NUCLEI = SCRIPTS.parent / "notes/2026-11-29-f9f458c8-math-compact-gap-cores.json"
TARGET = 1422 / 10000


def main(profile_path=PROFILE,entry=ENTRY,receipt_key="slow36_input"):
    profile = json.loads(profile_path.read_text())
    nuclei = json.loads(NUCLEI.read_text())["exact_inputs"]
    [nucleus] = [n for n in nuclei if n["name"] == "near_G_M24"]
    nums = [int(v) for v in nucleus["integer_normal_support_numerators"]]
    den = int(nucleus["common_denominator"])
    if (sum(nums[::2])*10000 != 1422*den or nums[0]*10000 != 1238*den
            or len(nums) != 24 or profile["vu"] != .36 or profile["delta"] != .0645):
        raise ValueError("The slow36 radial profile or the R119-B exact nucleus changed")

    # The original manager uses a prescribed design G and an additive free delta.
    # Bind its readback to the actual profile and to this distinct physical target.
    design.TARGET = TARGET
    read_gauge = design.physical_gauge
    def checked_gauge(run):
        if run["physical_profile"] != profile:
            raise ValueError("The accepted design has a different base radial profile")
        return read_gauge(run)
    design.physical_gauge = checked_gauge

    if "--coupling-summary" not in sys.argv and "--native-source" not in sys.argv:
        original_freeze = design.freeze_return
        def freeze(run, result, state, out, api):
            original_freeze(run, result, state, out, api)
            if receipt_key=="slow36_input":
                state[receipt_key] = dict(profile=api.reference(profile_path),nucleus=api.reference(NUCLEI),
                                          name=nucleus["name"],target_gauge=TARGET)
            else:
                state[receipt_key] = dict(actual_profile=api.reference(profile_path),
                                          target_gauge_reference=api.reference(NUCLEI),
                                          target_reference_label=nucleus["name"],target_gauge=TARGET)
            for source in (ENTRY,entry):
                state["source_hashes"][str(source)] = hashlib.sha256(source.read_bytes()).hexdigest()
        design.freeze_return = freeze
        return design.main()

    # The shared fixed solver runs itself again with --native-source. Use this
    # entry in that exact argv so the new target survives process replacement.
    import first_fixed_actual as fixed
    common_entry = fixed.SELF
    resource_sources = fixed.step.resources.sources
    def all_sources():
        return {**resource_sources(), str(common_entry): fixed.model.sha(common_entry), str(ENTRY): fixed.model.sha(ENTRY)}
    fixed.step.resources.sources = all_sources
    fixed.SELF = entry
    real_anchor = fixed.anchor
    def anchor(*args, **kwargs):
        ctx = real_anchor(*args, **kwargs)
        ctx["anchor_gate"] = fixed.model.ref(entry)
        return ctx
    fixed.anchor = anchor
    for name, expected in fixed.PINS.items():
        if fixed.model.sha(fixed.ANALYTIC / name) != expected:
            raise ValueError("Fixed numerical source changed: " + name)
    if "--native-source" in sys.argv:
        return fixed.scientific_main()
    return fixed.resolve()


if __name__ == "__main__":
    sys.exit(main())
