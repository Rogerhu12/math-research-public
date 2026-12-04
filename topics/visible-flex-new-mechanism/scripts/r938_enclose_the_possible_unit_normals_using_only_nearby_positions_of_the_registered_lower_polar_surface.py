"""Test whether finite positions alone rule out reach >= diameter/10.

Every reported exclusion is verified on integer half spaces. An arbitrary
surface through one perturbed copy of each named point may choose its normal.
The source normals and the working chart are only used for locating a center.
"""
import argparse
import hashlib
import itertools
import json
import math
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.spatial import HalfspaceIntersection, cKDTree

SCALE = 2 ** 27
MICRONS = 10 ** 6


def digest(path):
    with open(path, "rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def integer_chord(start, end):
    """Euclidean distance between this vector/SCALE and the true chord < 1/SCALE."""
    return tuple(round(SCALE * (Fraction(float(b)) - Fraction(float(a))))
                 for a, b in zip(start, end))


def upper_length(vector):
    square = sum(value * value for value in vector)
    root = math.isqrt(square)
    return Fraction(root + (root * root != square) + 1, SCALE)


def radius_floor(points, source, target, delta):
    reflected = points[target].copy()
    reflected[2] *= -1
    vector = integer_chord(points[source], reflected)
    distance = Fraction(math.isqrt(sum(v * v for v in vector)) - 1, SCALE)
    return (distance - 2 * delta) / 10, distance, reflected


def normal_slab(first, second, delta, radius):
    vector = integer_chord(first, second)
    h = 2 * delta + (upper_length(vector) + 2 * delta) ** 2 / (2 * radius)
    return vector, math.ceil(SCALE * h) + 1


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def signed_rows(slabs):
    rows = []
    for vec, cap in slabs:
        for sign in (-1, 1):
            rows.append((tuple(sign*v for v in vec), cap))
    return rows


def integer_vertices(slabs):
    """The six cube faces bound the polytope. Its squared norm peaks at a vertex."""
    rows = signed_rows(slabs)
    best_num, best_den, count = 0, 1, 0
    for (a, x), (b, y), (c, z) in itertools.combinations(rows, 3):
        d1 = cross(b, c)
        determ = dot(a, d1)
        if not determ:
            continue
        d2, d3 = cross(c, a), cross(a, b)
        nums = tuple(x*d1[i] + y*d2[i] + z*d3[i] for i in range(3))
        if determ < 0:
            determ = -determ
            nums = tuple(-v for v in nums)
        if any(dot(row, nums) > cap*determ for row, cap in rows):
            continue
        count += 1
        num, den = dot(nums, nums), determ*determ
        if num * best_den > den * best_num:
            best_num, best_den = num, den
    if not count:
        raise ValueError("bounded polytope must contain vertices")
    return Fraction(best_num, best_den), count


def cloud_diameter_pair(points):
    reflected = points.copy()
    reflected[:, 2] *= -1
    # Pick a real pair, for which an exact lower bound is subsequently checked.
    first = np.argsort(np.linalg.norm(points, axis=1))[-min(len(points), 200):]
    ids = cKDTree(reflected).query(-points[first])[1]
    best = np.argmax(np.linalg.norm(points[first]-reflected[ids], axis=1))
    return int(first[best]), int(ids[best])


def fraction_text(value):
    return [str(value.numerator), str(value.denominator)]


def point_record(points, radial, angle, index):
    return dict(index=index, working=[float(radial[index]), float(angle[index])],
                xyz_hex=[float(v).hex() for v in points[index]])


def certify(points, radial, angle, center, diameter_ids, microns, max_cuts):
    delta = Fraction(microns, MICRONS)
    radius, diameter, reflected = radius_floor(points, *diameter_ids, delta)
    if radius <= 0:
        raise ValueError("nonpositive reach target")
    delta_float = float(delta)
    chords = points - points[center]
    lens = np.linalg.norm(chords, axis=1)
    h = 2*delta_float + (lens+2*delta_float)**2/(2*float(radius))
    weights = np.maximum(lens, .02)
    slabs = [((1, 0, 0), 1), ((0, 1, 0), 1), ((0, 0, 1), 1)]
    selected = []
    for _ in range(max_cuts + 1):
        rows = signed_rows(slabs)
        half = np.array([list(a)+[-b] for a, b in rows], dtype=float)
        half /= np.linalg.norm(half[:, :3], axis=1)[:, None]
        verts = HalfspaceIntersection(half, np.zeros(3)).intersections
        radii = np.linalg.norm(verts, axis=1)
        vertex = verts[np.argmax(radii)]
        if radii.max() < 1 + 1e-11:
            maximum, vertices = integer_vertices(slabs)
            if maximum < 1:
                return dict(excluded=True, microns=microns,
                            radius_lower=fraction_text(radius), archived_diameter_lower=fraction_text(diameter),
                            diameter_sources=[point_record(points, radial, angle, k) for k in diameter_ids],
                            second_diameter_xyz_after_horizontal_reflection=[float(v).hex() for v in reflected],
                            center=point_record(points, radial, angle, center),
                            neighbors=[dict(**point_record(points, radial, angle, k),
                                            slab=[list(a), b]) for k, (a,b) in zip(selected,slabs[3:])],
                            exact_vertex_triples=vertices, exact_maximum_squared_norm=fraction_text(maximum),
                            max_norm_upper_approx=math.sqrt(float(maximum)))
        unit = vertex / np.linalg.norm(vertex)
        violations = (np.abs(chords @ unit)-h) / weights
        violations[center] = -np.inf
        if selected:
            violations[selected] = -np.inf
        nxt = int(np.argmax(violations))
        if violations[nxt] <= 1e-11 or len(selected) == max_cuts:
            return dict(excluded=False, center=center, microns=microns, cuts=len(selected),
                        proposal_max_norm=float(radii.max()), proposal_violation=float(violations[nxt]),
                        unit_hint=unit.tolist())
        slab = normal_slab(points[center], points[nxt], delta, radius)
        if not any(slab[0]):
            raise ValueError("rounded zero chord proposed")
        selected.append(nxt)
        slabs.append(slab)
    raise AssertionError("unreachable")


def run(config, out):
    started = time.perf_counter_ns()
    report = dict(source=config["source_blob"], input_run=config["input_run"], scale=SCALE,
                  microns_per_unit=MICRONS, results=[])
    for item in config["objects"]:
        path = Path(config["input_dir"]) / item["name"]
        if path.stat().st_size != item["bytes"] or digest(path) != item["sha256"]:
            raise ValueError("world source mismatch")
        with np.load(path) as saved:
            points = saved["working_six"][0]
            radial, angle = saved["working_x"], saved["working_u"]
        pair = cloud_diameter_pair(points)
        row = dict(world=item["sha256"], count=len(points), tests=[])
        active = []
        for x,u in item["sites"]:
            index = int(np.argmin((radial-x)**2+np.angle(np.exp(1j*(angle-u)))**2))
            if index not in active:
                active.append(index)
        for microns in config["microns"]:
            survivors = []
            for center in active:
                result = certify(points,radial,angle,center,pair,microns,config["max_cuts"])
                row["tests"].append(result)
                print("POSITIONAL_NORMAL_RESULT", json.dumps(dict(
                    world=item["name"],center=center,microns=microns,excluded=result["excluded"],
                    norm=result.get("max_norm_upper_approx"),cuts=len(result.get("neighbors",[])))),flush=True)
                if result["excluded"]:
                    survivors.append(center)
            active = survivors
            if not active:
                break
        report["results"].append(row)
    report["science_ns"] = time.perf_counter_ns()-started
    out.mkdir(exist_ok=True, parents=True)
    path = out/"reach-certificates-and-all-selected-point-coordinates.json"
    path.write_text(json.dumps(report, indent=2)+"\n")
    print("POSITIONAL_NORMAL_ARCHIVE",path.stat().st_size,digest(path),report["science_ns"],flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(json.loads(args.config.read_text()),args.output)
