"""Use the rejected cc15 period trial as a new physical input with its own fixed initial metric."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np


FIELD = "cc15b6f994ac04dff33669dd4b37aa593c59e9992e564e23ed704943477455eb"
ARCHIVE = "feb2d04eef7179b06e0079f9535a17130946449f160903540a41beeb0ced17e1"
NATIVE = "c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78"
PARENT = "ef48d964f823a5ab22e252dae91a61c5276d323ba16087e64e5c46e45ef05922"
DIRECTION = "829dadf427a98b686845f0f856f0ba283274c641717a5cdc6f79fbd268042c6f"
OLD_UNITS = "53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d"


def load_family(native_factory, candidate, native_parent, old_reference):
    candidate = Path(candidate)
    if hashlib.sha256(candidate.read_bytes()).hexdigest() != ARCHIVE:
        raise ValueError("expected the original archived cc15 period trial")
    with np.load(candidate, allow_pickle=False) as z:
        controls = z["c"]
        if controls.dtype != np.float64 or not np.isfinite(controls).all():
            raise ValueError("expected finite binary64 physical controls")
        physical_digest = hashlib.sha256(np.ascontiguousarray(controls, dtype="<f8").tobytes()).hexdigest()
        dims = tuple(int(z[k].item()) for k in ("spans", "modes", "time_degree"))
        if physical_digest != FIELD or dims != (24, 5, 3) or controls.size != 3168:
            raise ValueError("different cc15 control tensor or basis")
        if (str(z["period_trial_parent"].item()) != PARENT
                or str(z["period_trial_direction"].item()) != DIRECTION
                or float(z["period_trial_fraction"].item()) != 1.):
            raise ValueError("period-trial ancestry differs")
        if float(z["basis_rotation_rate"].item()) != 1.:
            raise ValueError("different physical angular registration")

    path = Path(__file__).with_name("3f95_r262_frozen_discovery_family.py")
    spec = importlib.util.spec_from_file_location("cc15_exact_initial_family", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    physical = module.load_family(native_factory, candidate, old_reference, native_parent,
                                  native_parent, old_reference)
    original = physical.space.parent
    if (original.original.field_id != NATIVE or original.original.metric_id != OLD_UNITS
            or physical.original.definition["source_archive_sha256"] != ARCHIVE
            or physical.original.definition["full_c_sha256"] != FIELD
            or physical.controls.flags.writeable):
        raise ValueError("native ancestry or frozen initial metric differs")
    return physical


def inspect(args):
    # The installed basis reads its output directory while rebuilding the
    # original registered field. The input controls are read only.
    previous = sys.argv
    try:
        sys.argv = [previous[0], "--out", str(args.out)]
        field = load_family(args.native_factory, args.candidate, args.native_parent, args.old_reference)
    finally:
        sys.argv = previous
    if bool(args.period_parent) != bool(args.period_direction):
        raise ValueError("provide both source tensors for the optional arithmetic replay")
    if args.period_parent:
        with np.load(args.period_parent, allow_pickle=False) as p, np.load(args.period_direction, allow_pickle=False) as d:
            parent, direction = p["c"], d["direction"]
            for tensor, expected in ((parent, PARENT), (direction, DIRECTION)):
                if (tensor.shape != field.controls.shape or tensor.dtype != np.float64
                        or hashlib.sha256(np.ascontiguousarray(tensor, dtype="<f8").tobytes()).hexdigest() != expected):
                    raise ValueError("different period parent or direction")
            replay = np.ascontiguousarray(parent + direction, dtype="<f8").tobytes()
            if hashlib.sha256(replay).hexdigest() != FIELD:
                raise ValueError("full period step does not reconstruct cc15")
    low = float("inf")
    largest = 0.
    x = np.array([.17, .51, .89])
    u = np.array([.23, 1.47, 2.86, 4.31])
    for j in range(6):
        jets = field.six(j, x, u, 0.)
        metric, _, _ = field.original.geometry(j, x, u)
        first = np.stack((jets[1], jets[2]), axis=-2)
        if not np.array_equal(metric, first @ first.swapaxes(-1, -2)):
            raise ValueError("initial six jets and fixed reference disagree")
        roots = np.linalg.eigvalsh(metric)
        if not np.isfinite(roots).all() or np.min(roots) <= 0:
            raise ArithmeticError("nonpositive sampled initial metric")
        low = min(low, float(np.min(roots)))
        # Evaluate later fields at the same original material labels.
        L = np.linalg.cholesky(metric)
        for fraction in (.29, .67, 1.):
            later = field.six(j, x, u, fraction * field.space.time_endpoint)
            tangents = np.linalg.solve(L, np.stack((later[1], later[2]), axis=-2))
            residual = tangents @ tangents.swapaxes(-1, -2) - np.eye(2)
            eigenvalues = np.linalg.eigvalsh(residual)
            if not np.isfinite(eigenvalues).all():
                raise ArithmeticError("nonfinite later physical Gram comparison")
            largest = max(largest, float(np.max(np.abs(eigenvalues))))
    print(json.dumps(dict(field=FIELD, archive=ARCHIVE, native=NATIVE, whitening_in_discovery=OLD_UNITS,
        fixed_initial_metric=field.original.metric_id, complete_physical=field.physical,
        exact_initial_expansion=field.original.definition["exact_phase_zero_expansion"],
        source_time_endpoint=field.space.time_endpoint, rotation_rate=field.rate, charts=6,
        sampled_initial_points=72, sampled_positive_time_points=216, sampled_initial_minimum_eigenvalue=low,
        sampled_relative_spectral_error=largest, accepted_in_old_discovery=False,
        fixed_solver_steps=0, parent_plus_direction_replayed=bool(args.period_parent),
        whole_metric_or_tube_proved=False), allow_nan=False), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for option in ("native-factory", "candidate", "native-parent", "old-reference", "out"):
        parser.add_argument("--" + option, required=True, type=Path)
    parser.add_argument("--period-parent", type=Path)
    parser.add_argument("--period-direction", type=Path)
    inspect(parser.parse_args())
