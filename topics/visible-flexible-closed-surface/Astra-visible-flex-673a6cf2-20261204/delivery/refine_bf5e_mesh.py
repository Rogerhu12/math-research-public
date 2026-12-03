"""Sample compact Cartesian deep corrections on the five registered bf5e meshes.

The parent finite samples, their material labels, and their faces are reused.
This is a preview generator: the continuous C2, error, and reach statements
come from the accompanying mathematical result and directed certificates.
No claim that floating preview vertices are exact continuous positions is made.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline

METRIC = "d3a09c9372479e1ea423ce2f647cf41e2a902ae5687df14bf31cd7a702f8c971"
PARENT_MESH = "f9618f74f95a0c28ac16489f9fa7dd9535628b0c5f3274249d1c565a38405476"
R0 = 1e-5


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Correction:
    def __init__(self, path):
        data = np.load(path, allow_pickle=False)
        self.modes = int(data["modes"])
        self.knots = np.asarray(data["knots"])
        c = data["c"].reshape(3, -1, self.modes + 1).transpose(1, 0, 2)
        c = np.pad(c, ((3, 3), (0, 0), (0, 0)))
        if len(self.knots) != len(c) + 6:
            raise ValueError("unexpected quintic coefficient count")
        self.spline = BSpline(self.knots, c, 5, extrapolate=False)
        self.record = dict(file=path.name, sha256=sha(path),
                           coefficient_sha256=hashlib.sha256(
                               data["c"].astype("<f8").tobytes()).hexdigest(),
                           modes=self.modes, log_interval=[float(self.knots[0]),
                                                          float(self.knots[-1])])
        self.inner = None
        if "inner_c" in data:
            modes = int(data["inner_modes"])
            c = data["inner_c"].reshape(3, -1, modes+1).transpose(1, 0, 2)
            c = np.pad(c, ((3, 3), (0, 0), (0, 0)))
            radius = 5314247560297185 / 18014398509481984
            flat = -6651308478187641903 / 10**17 + np.log((radius-float(.245))/radius)
            length = float(data["inner_upper_s"]) - flat
            self.inner = (BSpline(data["inner_knots"], c, 5, extrapolate=False),
                          modes, flat, length)
            self.record["inner"] = dict(modes=modes, log_interval=[flat, flat+length],
                coefficient_sha256=hashlib.sha256(data["inner_c"].astype("<f8").tobytes()).hexdigest())

    def value(self, radius, angle):
        s = np.log(radius / R0)
        mask = (s > self.knots[0]) & (s < self.knots[-1])
        value = np.zeros((len(radius), 3))
        if np.any(mask):
            c = self.spline(s[mask])
            u = angle[mask, None]
            j = np.arange(self.modes + 1)[None, :]
            basis = [np.cos((2*j+1)*u), np.sin((2*j+1)*u), np.cos(2*j*u)]
            for axis, power in enumerate([3, 3, 2]):
                value[mask, axis] = radius[mask]**power * (c[:, axis]*basis[axis]).sum(axis=1)
        if self.inner is not None:
            spline, modes, flat, length = self.inner
            y = (s-flat)/length
            mask = (y > 0) & (y < 1)
            if np.any(mask):
                c = spline(y[mask]); u = angle[mask, None]
                j = np.arange(modes+1)[None, :]
                basis = [np.cos((2*j+1)*u), np.sin((2*j+1)*u), np.cos(2*j*u)]
                for axis, power in enumerate([3, 3, 2]):
                    value[mask, axis] += radius[mask]**power * (c[:, axis]*basis[axis]).sum(axis=1)
        return value


def read_mesh(path):
    with path.open() as stream:
        header = []
        while True:
            row = stream.readline().rstrip("\n")
            if row == "end_header":
                break
            if not row:
                raise ValueError("truncated PLY header")
            header.append(row)
        nv = int(next(x for x in header if x.startswith("element vertex ")).split()[-1])
        nf = int(next(x for x in header if x.startswith("element face ")).split()[-1])
        vertices = [stream.readline().split() for _ in range(nv)]
        faces = [stream.readline().rstrip("\n") for _ in range(nf)]
        if stream.read().strip():
            raise ValueError("unexpected material after faces")
    if (nv, nf) != (14018, 28032) or any(len(v) != 11 for v in vertices):
        raise ValueError("parent material schema changed")
    return vertices, faces


def exact_outward(a, b, c):
    # Scalar triple product. The original proof uses positive radial support.
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0])) > 0


def main(args):
    parent = args.parent.resolve()
    if sha(parent / "mesh/mesh.json") != PARENT_MESH:
        raise ValueError("wrong R300 parent finite-mesh manifest")
    recipe = json.loads((parent / "family-recipe.json").read_text())
    if recipe["marked_metric_sha256"] != METRIC:
        raise ValueError("wrong fixed marked metric")
    fields = [Correction(path) for path in args.field]
    args.output.mkdir(parents=True, exist_ok=True)
    record = dict(schema="VF-INDEPENDENT-DEEP-PREVIEW-v1", fixed_metric_sha256=METRIC,
                  parent_manifest_sha256=PARENT_MESH, fields=[f.record for f in fields],
                  formula="R_alpha (Y+sum DeltaX)(P_-alpha p) plus original fixed markers",
                  unchanged="parent material labels, face indices, original split base coordinates and markers",
                  scope="finite previews; inherited base evaluation errors are not declared zero",
                  files=[])
    for time in range(5):
        source = parent / "mesh" / f"t-{time}-of-4.ply"
        vertices, faces = read_mesh(source)
        chart = np.array([int(v[6]) for v in vertices])
        radius = np.array([float(v[7]) for v in vertices])
        index = np.array([int(v[8]) for v in vertices])
        cap = np.abs(chart) == 1
        alpha = np.pi * time / 8
        change = np.zeros((len(vertices), 3))
        for field in fields:
            change[cap] += field.value(radius[cap], 2*np.pi*index[cap]/64 - alpha)
        change[:, 2] *= np.where(chart < 0, -1, 1)
        x, y = change[:, 0].copy(), change[:, 1].copy()
        change[:, 0] = np.cos(alpha)*x - np.sin(alpha)*y
        change[:, 1] = np.sin(alpha)*x + np.cos(alpha)*y
        changed = np.any(change != 0, axis=1)
        exact = {}

        def point(i):
            if i not in exact:
                v = vertices[i]
                # Each stored component is interpreted as its binary64 value,
                # just as in the inherited parent split-coordinate check.
                xyz = [Fraction(float(v[0])), Fraction(float(v[1])),
                       Fraction(float(v[3])) + Fraction(float(v[4]))]
                exact[i] = [v + Fraction(float(d)) for v, d in zip(xyz, change[i])]
            return exact[i]

        affected = 0
        for face in faces:
            row = [int(s) for s in face.split()]
            if row[0] != 3 or len(row) != 4:
                raise ValueError("unexpected non-triangular parent face")
            ids = row[1:]
            if any(changed[i] for i in ids):
                affected += 1
                if not exact_outward(*(point(i) for i in ids)):
                    raise ArithmeticError("modified preview has a nonpositive face")

        output = args.output / source.name
        with output.open("w") as stream:
            print("ply\nformat ascii 1.0", file=stream)
            print(f"comment independent deep XYZ correction; t={time}/4", file=stream)
            print("comment exact displayed split position is (x_base,y_base,z_base)+(deep_dx,deep_dy,deep_dz+marker_z_offset)", file=stream)
            print(f"comment fixed marked metric sha256 {METRIC}", file=stream)
            print(f"element vertex {len(vertices)}", file=stream)
            for name in ["x", "y", "z", "x_base", "y_base", "z_base", "marker_z_offset", "deep_dx", "deep_dy", "deep_dz"]:
                print("property double " + name, file=stream)
            for typ, name in [("uint", "material_id"), ("char", "chart"),
                              ("double", "material_coordinate"), ("short", "angular_index"),
                              ("uchar", "marker_id"), ("uchar", "axis_id")]:
                print(f"property {typ} {name}", file=stream)
            print(f"element face {len(faces)}\nproperty list uchar int vertex_indices\nend_header", file=stream)
            for v, delta in zip(vertices, change):
                merged = [float(v[0])+delta[0], float(v[1])+delta[1],
                          float(v[3])+delta[2]+float(v[4])]
                row = [format(float(x), ".17g") for x in merged]
                row += [v[0], v[1], v[3], v[4]]
                row += [format(float(x), ".17g") for x in delta]
                row += v[5:]
                print(" ".join(row), file=stream)
            stream.write("\n".join(faces) + "\n")
        if output.stat().st_size >= 5_000_000:
            raise ValueError("mesh exceeds the 5 MB requirement")
        record["files"].append(dict(time=f"{time}/4", name=output.name,
                                    bytes=output.stat().st_size, sha256=sha(output),
                                    source_sha256=sha(source), changed_vertices=int(changed.sum()),
                                    exact_positive_affected_faces=affected))
    (args.output / "delivery.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--parent", type=Path, required=True)
    parser.add_argument("--field", type=Path, action="append", required=True)
    parser.add_argument("--output", type=Path, required=True)
    main(parser.parse_args())
