#!/usr/bin/env python3
"""Run the original finite reference lift with bounded material and radial batches."""
import argparse
import importlib.util
import inspect
from pathlib import Path
import sys


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--scripts", required=True, type=Path)
    args, forwarded = cli.parse_known_args()
    original = args.scripts.resolve()
    sys.path.insert(0, str(original / "resume_20261128/analytic"))
    from material_core_integral_row_batches import install as integrals
    from material_support_dead_array_release import install as release

    filename = original / "resume_m3/prepare_lifted_mode_restart.py"
    spec = importlib.util.spec_from_file_location("original_mode_lift", filename)
    lift = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lift)
    load = lift.module

    def bounded_material(name, path):
        module = load(name, path)
        if name == "resize_core":
            material = sys.modules[module.MaterialFlattenedSupportCore.__module__]
            integrals(material, position_rows=32, weighted_rows=32)
            release(material)
        return module

    lift.module = bounded_material
    source = inspect.getsource(lift.main)
    for before, after in [("range(0,len(sample),16)", "range(0,len(sample),2)"),
                          ("z=sample[start:start+16]", "z=sample[start:start+2]")]:
        if source.count(before) != 1:
            raise ValueError("Original radial audit loop changed " + before)
        source = source.replace(before, after)
    exec(compile(source, str(filename), "exec"), lift.__dict__)
    sys.argv = [str(filename), *forwarded]
    lift.main()


if __name__ == "__main__":
    main()
