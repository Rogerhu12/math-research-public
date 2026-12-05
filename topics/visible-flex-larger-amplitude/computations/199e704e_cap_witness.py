"""Verify R1322 using the two complete, authenticated R1320 coordinate packets."""
import argparse
import hashlib
import json
import subprocess
from decimal import Decimal
from pathlib import Path

PACKETS = (
    "4462ac696f8d71f9db4d89e51bd0540faf5ab07c1dafe6ad42702f49e812bf9a",
    "d0fdf94a6cbe0ab06286c367dfb39a19d904bb3798e412caa5e2825c0d758de2",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kernel", type=Path)
    parser.add_argument("physical", type=Path)
    parser.add_argument("material", type=Path)
    args = parser.parse_args()
    for path, expected in zip((args.physical, args.material), PACKETS):
        with path.open("rb") as file:
            if hashlib.file_digest(file, "sha256").hexdigest() != expected:
                raise ValueError(f"Unexpected coordinates in {path}")
    proc = subprocess.run(
        [args.kernel.resolve(), args.physical, args.material,
         "4", "point", "984", "163", "0.0625", "163"],
        stdout=subprocess.PIPE, check=True,
    )
    rows = [row.split() for row in proc.stdout.decode("ascii").splitlines()
            if row.startswith("point ")]
    if len(rows) != 1 or rows[0][:3] != ["point", "984", "163"]:
        raise ValueError("Point output is absent or ambiguous")
    numeric = list(map(Decimal, rows[0][3:]))
    if len(numeric) != 32 or not all(v.is_finite() for v in numeric):
        raise ValueError("Incomplete point enclosure")
    intervals = list(zip(numeric[::2], numeric[1::2]))
    if any(lo > hi for lo, hi in intervals):
        raise ValueError("Reversed point enclosure")
    latitude = intervals[0]
    upper_determinant = intervals[13]
    if latitude[0] <= Decimal(".996") or upper_determinant[1] >= 0:
        raise ArithmeticError("Frozen-chart four-ppm violation was not verified")
    print(json.dumps({
        "native_piece": 984, "cell": 163, "local_radius": "1/16",
        "material_latitude": list(map(str, latitude)),
        "upper_four_ppm_determinant": list(map(str, upper_determinant)),
        "kernel_stdout_sha256": hashlib.sha256(proc.stdout).hexdigest(),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
