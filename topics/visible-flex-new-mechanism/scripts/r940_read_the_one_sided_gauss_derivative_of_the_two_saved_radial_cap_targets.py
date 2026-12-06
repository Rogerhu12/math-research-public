"""Read just the frozen radial coefficients of the two archived cap targets."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx

ctx.prec = 150


def binary(value):
    numerator, denominator = float(value).as_integer_ratio()
    return arb(numerator) / denominator


def check(path):
    with np.load(path) as data:
        radial = [binary(a) for a in data["radial_coefficients"]]
        length = binary(data["material_length"].item())
        radius = binary(data["flat_radius"].item())
        outer_radius = binary(data["fixed_radial_target"][0])
        assert len(radial) == int(data["radial_degree"].item()) + 1
    # d^3 H_i/dt^3 at t=1 is (-60,-24,-3,60,-36,9).
    # All seven 64*t^3*(1-t)^3*P_j(2*t-1) have third derivative -384.
    d = arb(1) / 25
    v = arb(3) / 10
    outer_derivative = d * (d*v).tanh() * outer_radius
    outer_second = d*d*outer_radius
    third = (-60*outer_radius - 24*length*outer_derivative -
             3*length**2*outer_second + 60*radius + 36*length -
             384*sum(radial, arb(0)))
    # Archived binary assembly used binary endpoints and libm cosh/sinh.
    # The aggregate allowance below also encloses perturbations of 1e-12
    # in *each* of the three hard radial endpoint data, before scaling.
    delta = arb(1) / 10**12
    error = delta * (60 + 24*length + 3*length**2)
    k_derivative = (third + arb(0, error)) / (length**3 * radius)
    assert not k_derivative.contains(arb(0))
    print(json.dumps({
        "source": path.name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "length": str(length), "radius": str(radius),
        "target_radius_at_belt": str(outer_radius),
        "coefficients_binary": [str(x) for x in radial],
        "oriented_out_of_flat_disk_K_derivative": str(k_derivative),
        "seam_sign": 1 if k_derivative > 0 else -1,
    }), flush=True)


if __name__ == "__main__":
    arg = argparse.ArgumentParser()
    arg.add_argument("archive", type=Path)
    args = arg.parse_args()
    files = sorted(args.archive.rglob("entire-radial-cap-*.npz"))
    assert len(files) == 2, files
    for file in files:
        check(file)
