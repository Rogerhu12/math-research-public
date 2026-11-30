#!/usr/bin/env python3
"""Read the delivered files back and audit provenance, framing, STL and playback."""
import base64
import gzip
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess

import numpy as np
from PIL import Image

from refresh_render import payload, recover

HERE = Path(__file__).resolve().parent
EXPECTED = {
    "torus/r372-cartesian": ("b33c43c9235996678dcb9ec65edb94814e7c232b6b0075b89bcb52c3a8864b73", 0),
    "torus/37adc-seven-grid": ("3cb0f7ee942db69e29468c0e483865adbc06f182f877ca94915b572260e9f982", 0),
    "strong": ("b02ccbaa1406977ae113346c0a226e5ff16d886ec9f94032d44182392866a0d4", 2),
    "crown": ("97ee90654c9fb86399956ab7e970631eadfc8aa340d5d8247b7eae7e88a61942", 0),
}
METRICS = {
    "torus/r372-cartesian": "62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5",
    "torus/37adc-seven-grid": "37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b",
    "strong": "2d9f977409cb05cb7c4e91ac0dccdb6b7476e13b1af783653e4e46ea27c2938c",
    "crown": "a1b9686566539dd1d595ff96608057b969af516f55af9f0efa0e5b16e7da36e0",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(test, message):
    if not test:
        raise ValueError(message)


def stl_readback(path, expected_vertices, expected_faces, expected_euler):
    raw = path.read_bytes()
    count, = struct.unpack_from("<I", raw, 80)
    require(len(raw) == 84 + 50 * count < 5_000_000, f"Invalid STL byte count: {path}")
    dtype = np.dtype([("normal", "<f4", (3,)), ("p", "<f4", (3, 3)), ("attr", "<u2")])
    triangles = np.frombuffer(raw, dtype=dtype, offset=84)["p"]
    require(np.array_equal(triangles.view("<u4"), expected_vertices[expected_faces].view("<u4")), f"STL differs bitwise from actual animation: {path}")
    # Recover connectivity from serialized coordinates, independently of the
    # producer's vertex indices. This also detects destructive coordinate merges.
    vertices, indices = np.unique(triangles.reshape(-1, 3), axis=0, return_inverse=True)
    faces = indices.reshape(-1, 3)
    edges = np.concatenate((faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]))
    canonical, inverse, counts = np.unique(np.sort(edges, axis=1), axis=0, return_inverse=True, return_counts=True)
    signs = np.where(edges[:, 0] < edges[:, 1], 1, -1)
    require(np.all(counts == 2) and np.all(np.bincount(inverse, weights=signs) == 0), f"Serialized STL is not closed and oriented: {path}")
    euler = len(vertices) - len(canonical) + len(faces)
    require(euler == expected_euler and len(vertices) == len(expected_vertices), f"Unexpected serialized topology: {path}")
    double_area = np.linalg.norm(np.cross(triangles[:, 1].astype(float)-triangles[:, 0], triangles[:, 2].astype(float)-triangles[:, 0]), axis=1)
    require(np.all(double_area > 0), f"Degenerate serialized triangle: {path}")
    return {"vertices_from_serialized_coordinates": len(vertices), "triangles": count,
            "edges": len(canonical), "Euler_characteristic": euler,
            "closed_oriented_after_coordinate_welding": True,
            "minimum_double_triangle_area": float(double_area.min())}


def main():
    camera = json.loads((HERE / "camera.json").read_text())
    publications = json.loads((HERE / "first-publications.json").read_text())
    require(set(publications) == set(EXPECTED), "A requested branch has not yet been published")
    repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    az, el = np.deg2rad([camera["azimuth_degrees"], camera["elevation_degrees"]])
    projection = np.array([[-np.sin(az), np.cos(az), 0],
                           [-np.sin(el)*np.cos(az), -np.sin(el)*np.sin(az), np.cos(el)]])
    results = {}
    for relative, (identity, euler) in EXPECTED.items():
        directory = HERE / relative
        report = json.loads((directory / "render-report.json").read_text())
        source = json.loads((directory / "provenance.json").read_text())
        actual_identity = source.get("field") or source.get("physical_inputs", {}).get("physical") or source.get("increment_archive_sha256")
        require(actual_identity == identity, f"Wrong requested physical identity: {relative}")
        metric = source.get("target") or source.get("physical_inputs", {}).get("frozen") or source.get("target_sha256")
        require(metric == METRICS[relative], f"Wrong frozen reference: {relative}")
        if relative == "crown":
            require(source["base_archive_sha256"] == "c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d", "Missing original complete ascending base")
        require(report["camera"] == camera, f"Different camera: {relative}")
        html = (directory/"animation.html").read_text()
        embedded_camera, _ = json.JSONDecoder().raw_decode(html.split("const camera=",1)[1])
        require(embedded_camera == camera, f"Actual HTML camera differs: {relative}")
        checksum = hashlib.sha256(payload(directory/"animation.html")).hexdigest()
        require(checksum == report["position_payload_sha256"] == source["display_refresh"]["unchanged_position_payload_sha256"], f"Actual time data differs from its provenance: {relative}")
        require(report["original_sampler_geometry_sha256"] == source["render_reconstruction"]["geometry_sha256"] == (source.get("output_sha256") or source.get("series_sha256")), f"Unbound sampler archive: {relative}")
        # The original publication is an immutable Git object, so the current
        # displayed intermediate phases cannot silently substitute new positions.
        commit = publications[relative]
        if subprocess.run(["git","cat-file","-e",commit+"^{commit}"],stderr=subprocess.DEVNULL).returncode:
            subprocess.run(["git","fetch","--no-tags","--filter=blob:none","--depth=1","origin",commit],check=True)
        original_path = str((directory/"animation.html").relative_to(repo))
        original_html = subprocess.check_output(["git","show",commit+":"+original_path],text=True)
        match = re.search(r'<script id="payload" type="application/octet-stream">(.*?)</script>',original_html,re.S)
        require(match is not None, f"Missing original actual payload: {relative}")
        original_payload = gzip.decompress(base64.b64decode(match.group(1)))
        require(original_payload == payload(directory/"animation.html"), f"One or more original time samples changed: {relative}")
        work = directory / "work"
        work.mkdir(exist_ok=True)
        geometry = recover(directory, work / "delivery-readback.npz")
        with np.load(geometry) as z:
            p, f, h, times = z["positions"], z["faces"], z["hold_mask"], z["times"]
        require(np.isfinite(p).all() and np.array_equal(times, np.arange(17)/16), f"Invalid true time samples: {relative}")
        require(h.sum() == 2401 and np.all(p[:, h].view("<u4") == p[0, h].view("<u4")), f"Held material point bytes change: {relative}")
        xy = (p.astype(float) - camera["focal_point"]) @ projection.T
        limits = np.array([xy.min(axis=(0, 1)), xy.max(axis=(0, 1))])
        margin = float(camera["orthographic_half_height"] - np.abs(limits).max())
        require(margin > 0, f"Camera clips a true phase: {relative}")
        depth_direction = np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)])
        depth = (p.astype(float)-camera["focal_point"]) @ depth_direction
        require(np.abs(depth).max() < 20, f"WebGL clips a true phase in depth: {relative}")
        require(Image.open(directory / "surface.png").size == (2220, 850), f"Unexpected static panel size: {relative}")
        readbacks = {}
        for name, frame in (("t0.stl", 0), ("t1.stl", -1)):
            readbacks[name] = stl_readback(directory/name, p[frame], f, euler)
        for item in report["stl"] + [report["viewer"]]:
            require(digest(directory/item["file"]) == item["sha256"], f"Stale published render hash: {relative}/{item['file']}")
        for name in ("surface.png", "preview.png"):
            require(digest(directory/name) == report[name]["sha256"], f"Stale image hash: {relative}/{name}")
        browser = json.loads((directory / "viewer-check.json").read_text())
        require(browser["html_sha256"] == digest(directory/"animation.html"), f"Browser checked an earlier viewer: {relative}")
        require(browser["offline"] and not browser["errors"] and not browser["external_requests"] and browser["frame_count"] == 17 and browser["play_advances"] and browser["pause_holds"], f"Viewer verification failed: {relative}")
        require(digest(directory/"viewer-check.png") == browser["screenshot"]["sha256"], f"Stale browser screenshot: {relative}")
        files = []
        for path in sorted(directory.iterdir()):
            if path.is_file() and path.suffix in (".stl", ".png", ".html", ".json", ".md"):
                require(path.stat().st_size < 5_000_000, f"File exceeds 5 MB: {path}")
                files.append({"path":str(path.relative_to(HERE)),"bytes":path.stat().st_size,"sha256":digest(path)})
        results[relative] = {
            "physical_identity": identity,
            "frozen_reference_identity": metric,
            "original_science_run": source["run"],
            "original_science_commit": source.get("science") or source.get("scientific_commit") or source.get("science_commit"),
            "render_reconstruction": source["render_reconstruction"],
            "original_published_animation_commit":commit,
            "all_original_position_payload_bytes_unchanged":True,
            "provenance_file":str((directory/"provenance.json").relative_to(HERE)),
            "actual_position_payload_sha256":checksum,
            "all_17_H_frames_byte_identical":True,"held_vertices":int(h.sum()),
            "all_phase_projection_bounds_xy":limits.tolist(),"minimum_square_viewport_margin":margin,
            "all_phase_depth_range":[float(depth.min()),float(depth.max())],
            "serialized_STL_readback":readbacks,"current_viewer_checked_offline":True,"files":files}
    final = {"scope":"Actual delivered artifacts read back from disk. Mesh checks are finite numerical checks; physical held/D and full Gram certificates remain those in each README and provenance.json.",
             "auditor_sha256":digest(Path(__file__)),"camera":camera,"entities":results}
    (HERE/"delivery-check.json").write_text(json.dumps(final,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"verified_entities":list(results),"STL_count":8,"actual_animation_count":4,"listed_published_artifacts_below_5MB":True},ensure_ascii=False))


if __name__ == "__main__":
    main()
