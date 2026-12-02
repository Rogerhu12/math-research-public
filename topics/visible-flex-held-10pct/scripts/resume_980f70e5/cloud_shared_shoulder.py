"""Resume actual Fourier/radial refinements of one fixed shared spatial boundary.

Saved fields use the same raw curve, support and physical metric. These are
open-shoulder numerical diagnostics, not closed-surface certificates.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def write(path, value):
    tmp = path.with_suffix(path.suffix + ".partial")
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    tmp.replace(path)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scripts", type=Path, required=True)
    p.add_argument("--joint", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--through", type=int, choices=(16, 24, 32, 48, 64), required=True)
    p.add_argument("--equator", choices=("fixed", "free"), default="fixed")
    p.add_argument("--linear-solver", choices=("band", "structured"), default="band")
    a = p.parse_args()
    s = a.scripts.resolve()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    joint = a.joint.resolve()
    sources = {name: sha(s / name) for name in (
        "shared_raw_shoulder.cjs", "cloud_shared_shoulder.py",
        "free_equator_geometry.cjs", "structured_shoulder_linear.cjs",
        "parameters/keep-shared-shoulder/joint-cap-shoulder-support.json")}
    inputs = dict(support=s / "parameters/keep-shared-shoulder/equator-support.json",
                  raw=s / "parameters/keep-shared-cap/raw-100.json",
                  fixed=s / "parameters/keep-shoulder/fixed-target.json",
                  physical=s / "parameters/keep-shoulder/physical.json")
    parameters = read(joint)
    for key, path in inputs.items():
        if sha(path) != parameters["inputs"][key]:
            raise ValueError("Original input mismatch: " + key)
    identity = dict(joint_file=sha(joint), curve=parameters["canonical_sha256"],
                    inputs={k: sha(v) for k, v in inputs.items()}, sources=sources,
                    equator=a.equator, linear_solver=a.linear_solver)
    manifest = out / "manifest.json"
    if manifest.exists():
        record = read(manifest)
        if record["identity"] != identity:
            raise ValueError("Checkpoint curve, target, controls or source version changed")
    else:
        record = dict(identity=identity, stages=[], commit=os.environ.get("GITHUB_SHA"),
                      node=subprocess.check_output(["node", "--version"], text=True).strip(),
                      closed_surface_complete=False, continuous_certificate=False)
        write(manifest, record)
    common = ["node", "--max-old-space-size=6144", str(s / "shared_raw_shoulder.cjs")]
    for key, path in inputs.items():
        common.extend(["--" + key, str(path)])
    common.extend(["--joint", str(joint), "--equator", a.equator,
                   "--linear-solver", a.linear_solver])
    previous = None
    for order, radial, rays, sub in ((16, 200, 512, 3), (24, 300, 1024, 3),
                                       (32, 440, 1024, 3), (48, 660, 2048, 4),
                                       (64, 900, 2048, 4)):
        if order > a.through:
            break
        name = f"order-{order}"
        field = out / (name + "-field.json")
        check = out / (name + "-check.json")
        checkpoint = out / (name + "-checkpoint.json")
        old = next((x for x in record["stages"] if x["order"] == order), None)
        if old is not None:
            if (old["radial"], old["frame_rays"], old["minimum_substeps"]) != (radial, rays, sub):
                raise ValueError("Completed stage uses another actual grid")
            for key, path in (("field", field), ("check", check)):
                if sha(path) != old[key + "_sha256"]:
                    raise ValueError("Corrupted completed stage: " + key)
            previous = field
            print(json.dumps(dict(reused_order=order, field_sha256=old["field_sha256"])), flush=True)
            continue
        seed = checkpoint if checkpoint.exists() else previous
        command = common + ["--order", str(order), "--radial", str(radial),
                            "--rays", str(rays), "--sub", str(sub),
                            "--checkpoint", str(checkpoint), "--field", str(field), "--out", str(check)]
        if seed is not None:
            command.extend(["--seed", str(seed)])
        print(json.dumps(dict(start_order=order, radial=radial, rays=rays,
                              seed=sha(seed) if seed else None)), flush=True)
        subprocess.run(command, check=True)
        result = read(check)
        binding = read(field)["binding"]
        if (binding != result["binding"] or binding["raw"] != identity["curve"]
                or result["order"] != order or result["radial"] != radial
                or binding.get("equator", "fixed") != a.equator):
            raise ValueError("Returned field identity differs")
        if not result["endpoint"]["f"] < 1e-10:
            raise ValueError("The original finite interior equations are incomplete")
        stage = dict(order=order, radial=radial, frame_rays=rays, minimum_substeps=sub,
                     field_sha256=sha(field), check_sha256=sha(check),
                     original_interior_max=result["endpoint"]["f"], endpoint_l2=result["endpoint_l2"],
                     actual_axis_gap=result["endpoint"]["gap"], frame=result["frame"])
        record["stages"].append(stage)
        write(manifest, record)
        previous = field
        print(json.dumps(dict(completed=stage)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
