#!/usr/bin/env python3
"""Measure two endpoint STL files, or compare two published labelled animations."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile

import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import vtk
from vtk.util.numpy_support import vtk_to_numpy


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read_surface(path):
    reader = vtk.vtkSTLReader()
    reader.SetFileName(str(path))
    reader.MergingOn()
    reader.Update()
    mesh = reader.GetOutput()
    if mesh.GetNumberOfCells() == 0 or mesh.GetNumberOfPoints() == 0:
        raise ValueError(f"No vertices or triangles in {path}")
    vertices = vtk_to_numpy(mesh.GetPoints().GetData()).astype(np.float64)
    return mesh, vertices


def vertex_to_surface(points, surface):
    locator = vtk.vtkStaticCellLocator()
    locator.SetDataSet(surface)
    locator.BuildLocator()
    cell, subcell, distance2 = vtk.reference(0), vtk.reference(0), vtk.reference(0.)
    closest = [0., 0., 0.]
    best_squared = -1.
    for point in points:
        locator.FindClosestPoint(point, closest, cell, subcell, distance2)
        if distance2.get() > best_squared:
            best_squared = distance2.get()
            witness = point.tolist()
            nearest = closest.copy()
    return dict(distance=float(np.sqrt(best_squared)), point=witness, nearest=nearest)


def endpoints(directory):
    files = [directory / "t0.stl", directory / "t1.stl"]
    digests = list(map(sha256, files))
    report = json.loads((directory / "render-report.json").read_bytes())
    if digests != [row["sha256"] for row in report["stl"]]:
        raise ValueError("The serialized frames differ from the render report")
    (initial, v0), (final, v1) = map(read_surface, files)
    hull = v0[ConvexHull(v0).vertices]
    # Maxima of the Euclidean distance occur at vertices of the convex hull.
    diameter = float(max(cdist(hull[i:i+256], hull).max() for i in range(0, len(hull), 256)))
    outbound = vertex_to_surface(v0, final)
    inbound = vertex_to_surface(v1, initial)
    return dict(file0=files[0].name, file1=files[1].name, sha0=digests[0], sha1=digests[1],
        vertices0=len(v0), vertices1=len(v1), hull0=len(hull), diameter0=diameter,
        initial_to_final=outbound, final_to_initial=inbound,
        endpoint_polyhedral_hausdorff_over_initial_polyhedral_diameter_lower=
            max(outbound["distance"], inbound["distance"]) / diameter,
        schema="registered-polyhedral-endpoint-distance-v1",
        method=("Read both binary STL files using their original coordinates. For each direction query "
                "every unique source vertex against the complete target triangle mesh with vtkStaticCellLocator. "
                "Compute the initial polyhedron's diameter over all pairs of its convex hull vertices using float64. "
                "Divide the larger directed witness distance by this initial polyhedron diameter."),
        scope=("The endpoint witness is a numerical lower estimate of the polygonal surfaces' Hausdorff "
               "distance. Ordinary floating point is used. Its domain is the two serialized STL surfaces."),
        vtk_version=vtk.vtkVersion().GetVTKVersion(),
        reproduce="python ../mesh_diagnostics.py endpoints . --output mesh-diagnostic.json")


def compare(first, second):
    decoder_path = Path(__file__).resolve().parents[1] / "refresh_render.py"
    spec = importlib.util.spec_from_file_location("registered_surface_decoder", decoder_path)
    decoder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(decoder)
    with tempfile.TemporaryDirectory() as temp:
        # recover() checks each endpoint STL against the corresponding labelled animation frame.
        outputs = [decoder.recover(directory, Path(temp)/f"decoded-{i}.npz")
                   for i, directory in enumerate((first, second))]
        with np.load(outputs[0]) as a, np.load(outputs[1]) as b:
            for key in ("faces", "hold_mask", "times"):
                if not np.array_equal(a[key], b[key]):
                    raise ValueError("Material comparison domains differ in " + key)
            left, right = a["positions"], b["positions"]
            if left.shape != right.shape or not np.isfinite(left).all() or not np.isfinite(right).all():
                raise ValueError("Invalid material coordinates")
            component = left.astype(np.float64) - right.astype(np.float64)
            distance = np.linalg.norm(component, axis=-1)
            frame, vertex = map(int, np.unravel_index(distance.argmax(), distance.shape))
            fields = [json.loads((path/"provenance.json").read_bytes())["field"] for path in (first, second)]
            return dict(schema="registered-material-position-comparison-v1",
                method="Euclidean differences of float32 positions with the same material vertex and time label in the common holding frame",
                fields=fields, frames=distance.shape[0], vertices_per_frame=distance.shape[1],
                max_euclidean=float(distance[frame,vertex]), rms_euclidean=float(np.sqrt(np.mean(distance**2))),
                max_abs_coordinate_component=float(np.abs(component).max()),
                rms_coordinate_component=float(np.sqrt(np.mean(component**2))),
                max_frame=frame, max_t=float(a["times"][frame]), max_vertex=vertex,
                held_max_euclidean=float(distance[:,a["hold_mask"]].max()),
                initial_max_euclidean=float(distance[0].max()), final_max_euclidean=float(distance[-1].max()),
                different_time_vertex_samples=int(np.count_nonzero(distance)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    endpoint = commands.add_parser("endpoints", help="Read both STL files in one branch directory")
    endpoint.add_argument("directory", type=Path)
    pair = commands.add_parser("compare", help="Compare every labelled position in two branch directories")
    pair.add_argument("first", type=Path)
    pair.add_argument("second", type=Path)
    for command in (endpoint, pair):
        command.add_argument("--output", type=Path, help="Write JSON here; default is stdout")
    args = parser.parse_args()
    report = endpoints(args.directory) if args.command == "endpoints" else compare(args.first, args.second)
    text = json.dumps(report, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()

