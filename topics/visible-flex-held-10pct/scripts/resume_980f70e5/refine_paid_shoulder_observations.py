"""Refine only Cartesian integration of one fixed completed shoulder field.

No nonlinear field or Jacobian is recomputed. All complete original six jets
and their actual finite substep differences are retained without filtering.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_bytes())


def save(p, x):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    q = p.with_suffix(p.suffix + ".partial")
    q.write_text(json.dumps(x, indent=2) + "\n")
    q.replace(p)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def residual(edge):
    value = np.asarray(edge["final"]).transpose(1, 0, 2) - np.asarray(edge["target"]).transpose(1, 0, 2)
    value[0, :, 2] -= edge["dz"]
    return value


def peak(value):
    return np.linalg.norm(value, axis=2).max(axis=1).tolist()


def position(value, target):
    n = np.cross(target[1], target[2])
    n /= np.linalg.norm(n, axis=1)[:, None]
    normal = np.einsum("nc,nc->n", value[0], n)
    tangent = value[0] - normal[:, None] * n
    return dict(
        normal_rms=float(np.sqrt(np.mean(normal**2))), normal_peak=float(abs(normal).max()),
        tangent_rms=float(np.sqrt(np.mean(np.sum(tangent**2, axis=1)))),
        tangent_peak=float(np.linalg.norm(tangent, axis=1).max()))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ["scripts", "trial", "out"]:
        p.add_argument("--" + k, type=Path, required=True)
    p.add_argument("--leg", choices=["full", "half"], default="full")
    p.add_argument("--field-sha", required=True)
    p.add_argument("--canonical", required=True)
    p.add_argument("--shared-sha", required=True)
    a = p.parse_args()
    s, trial, out = [getattr(a, k).resolve() for k in ["scripts", "trial", "out"]]
    for name, info in load(trial / "compressed-files.json").items():
        if name not in [a.leg + "/shoulder/field.json", a.leg + "/shoulder/edge.json"]:
            continue
        plain = trial / name
        zipped = plain.with_name(plain.name + ".gz")
        require(sha(zipped) == info["gzip_sha256"], "Changed compressed original shoulder")
        data = gzip.decompress(zipped.read_bytes())
        require(hashlib.sha256(data).hexdigest() == info["sha256"], "Changed original shoulder bytes")
        if plain.exists():
            require(plain.read_bytes() == data, "Different restored shoulder plaintext")
        else:
            plain.write_bytes(data)
    root = trial / a.leg
    field = root / "shoulder/field.json"
    shared = root / "parameters/keep-shared-shoulder/joint-full72-axis-return.json"
    edge_path = root / "shoulder/edge.json"
    require(sha(field) == a.field_sha and sha(shared) == a.shared_sha,
            "Different complete nonlinear field or shared original words")
    old = load(edge_path)
    old_readback = load(root / "shoulder/readback.json")
    require(old["field_sha256"] == a.field_sha and old["binding"]["raw"] == a.canonical and
            old["rays"] == 1024 and old_readback["minimum_RK4_substeps"] == 6 and
            old_readback["frame_rays"] == 1024 and old_readback["binding"] == old["binding"] and
            old_readback["case"] == a.canonical and old_readback["order"] == old["order"] and
            old_readback["radial"] == old["radial"],
            "Not the original recorded 1024-ray/sub6 baseline")
    sources = {
        "shared_raw_shoulder.cjs": "e3302927e33b080dbf3ed539213f090c469b01171202c22edcb5be7a0f309dfe",
        "free_equator_geometry.cjs": "b47085f94bcd1bb9523a69865171a92e0ce839d8c9ebace83e33d6db85f9ab84"}
    require(all(sha(s / k) == v for k, v in sources.items()), "Changed original Cartesian definition")
    out.mkdir(parents=True, exist_ok=True)
    reference = np.asarray(old["target"]).transpose(1, 0, 2)
    base = residual(old)
    report = dict(
        canonical=a.canonical, field=a.field_sha, shared=a.shared_sha,
        baseline_edge=sha(edge_path), baseline_readback=sha(root / "shoulder/readback.json"),
        source=sha(Path(__file__)),
        reader=sha(s / "read_paid_shoulder_cartesian.cjs"), original_sources=sources,
        baseline=dict(sub=6, full_six_peak=peak(base), position=position(base, reference)),
        levels={}, scope="Only finite integration refinement of the identical original shoulder field; differences are not rigorous error upper bounds")
    previous = base
    for sub in [12, 24]:
        folder = out / ("sub" + str(sub))
        command = ["node", "--max-old-space-size=1536", s / "read_paid_shoulder_cartesian.cjs",
                   s, shared, field, str(old["radial"]), "1024", str(sub), folder]
        log = out / ("sub" + str(sub) + ".log")
        with log.open("a") as stream:
            run = subprocess.run([str(x) for x in command], cwd=s,
                                 stdout=stream, stderr=subprocess.STDOUT)
        if run.returncode:
            print(log.read_text(errors="replace")[-16000:], flush=True)
            raise subprocess.CalledProcessError(run.returncode, command)
        now = load(folder / "edge.json")
        now_readback = load(folder / "readback.json")
        require(now["binding"] == old["binding"] and now["field_sha256"] == a.field_sha and
                now["target"] == old["target"] and now["rays"] == 1024 and
                now_readback["binding"] == old["binding"] and
                now_readback["minimum_RK4_substeps"] == sub and now_readback["frame_rays"] == 1024,
                "The observation refinement changed the original physical comparison")
        value = residual(now)
        row = dict(sub=sub, edge_sha256=sha(folder / "edge.json"),
            readback_sha256=sha(folder / "readback.json"),
            full_six_peak=peak(value), position=position(value, reference),
            change_from_sub6_peak=peak(value - base),
            change_from_previous_peak=peak(value - previous),
            vertical_shift=now["dz"])
        report["levels"][str(sub)] = row
        save(out / "observation-refinement.json", report)
        print(json.dumps(dict(stage="original_shoulder_integration_refinement", **row)), flush=True)
        previous = value
    compressed = {}
    for path in out.rglob("*.json"):
        data = path.read_bytes()
        if len(data) <= 1000000:
            continue
        packed = gzip.compress(data, mtime=0)
        require(gzip.decompress(packed) == data, "Failed lossless observation compression")
        path.with_name(path.name + ".gz").write_bytes(packed)
        compressed[str(path.relative_to(out))] = dict(sha256=hashlib.sha256(data).hexdigest(),
            gzip_sha256=hashlib.sha256(packed).hexdigest(), original_bytes=len(data))
        path.unlink()
    save(out / "compressed-files.json", compressed)
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
