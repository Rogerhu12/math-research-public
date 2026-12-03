"""Resume original shoulder equations on one immutable shared spatial curve.

Free equators start from an accepted fixed-equator field of this same metric.
Generated fields, jets and receipts belong only in Actions artifacts.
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
    p.add_argument("--radial-rule", choices=("hermite-simpson", "lobatto6"), default="hermite-simpson")
    a = p.parse_args()
    s = a.scripts.resolve()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    joint = a.joint.resolve()
    sources = {name: sha(s / name) for name in (
        "shared_raw_shoulder.cjs", "cloud_shared_shoulder.py",
        "free_equator_geometry.cjs", "structured_shoulder_linear.cjs",
        "lobatto6_shoulder_cell.cjs", "fixed_chart_signed_body.cjs",
        "signed_gram_body.cjs",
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
                    equator=a.equator, linear_solver=a.linear_solver, radial_rule=a.radial_rule,
                    free_bootstrap=[dict(equator=mode, order=12, radial=145,
                                         radial_rule="hermite-simpson") for mode in ("fixed", "free")]
                    if a.equator == "free" else None)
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
    base = ["node", "--max-old-space-size=6144", str(s / "shared_raw_shoulder.cjs")]
    for key, path in inputs.items():
        base.extend(["--" + key, str(path)])
    base.extend(["--joint", str(joint), "--linear-solver", a.linear_solver])

    def validate(field, check, order, radial, equator, rule):
        result = read(check)
        saved = read(field)
        binding = saved["binding"]
        if (binding != result["binding"] or binding["raw"] != identity["curve"]
                or binding["inputs"] != identity["inputs"]
                or result["order"] != order or result["radial"] != radial
                or binding.get("equator", "fixed") != equator
                or binding.get("radial_rule", "hermite-simpson") != rule):
            raise ValueError("Returned field identity differs")
        if not result["endpoint"]["f"] < 1e-10 or not saved["field"]["final"]["f"] < 1e-10:
            raise ValueError("The original finite interior equations are incomplete")
        if not result["endpoint"]["gap"] > 0.299:
            raise ValueError("The accepted field is on another material-equator branch")
        return result

    bootstrap = None
    if a.equator == "free":
        record.setdefault("bootstrap", {})
        for mode in ("fixed", "free"):
            field = out / ("bootstrap-" + mode + "-field.json")
            check = out / ("bootstrap-" + mode + "-check.json")
            checkpoint = out / ("bootstrap-" + mode + "-checkpoint.json")
            old = record["bootstrap"].get(mode)
            if old is not None:
                for key, path in (("field", field), ("check", check)):
                    if sha(path) != old[key + "_sha256"]:
                        raise ValueError("Corrupted accepted bootstrap: " + key)
                validate(field, check, 12, 145, mode, "hermite-simpson")
                print(json.dumps(dict(reused_bootstrap=mode, accepted=old)), flush=True)
            else:
                command = base + ["--equator", mode, "--radial-rule", "hermite-simpson",
                                  "--order", "12", "--radial", "145", "--rays", "512", "--sub", "3",
                                  "--checkpoint", str(checkpoint), "--field", str(field),
                                  "--out", str(check)]
                if checkpoint.exists():
                    command.extend(["--seed", str(checkpoint)])
                elif bootstrap is not None:
                    command.extend(["--warm-field", str(bootstrap)])
                print(json.dumps(dict(start_bootstrap=mode, order=12, radial=145,
                                      seed_sha256=sha(checkpoint) if checkpoint.exists() else None,
                                      warm_sha256=sha(bootstrap) if bootstrap and not checkpoint.exists() else None)), flush=True)
                subprocess.run(command, check=True)
                result = validate(field, check, 12, 145, mode, "hermite-simpson")
                record["bootstrap"][mode] = dict(field_sha256=sha(field), check_sha256=sha(check),
                                                original_interior_max=result["endpoint"]["f"],
                                                actual_axis_gap=result["endpoint"]["gap"])
                write(manifest, record)
                print(json.dumps(dict(completed_bootstrap=mode, accepted=record["bootstrap"][mode])), flush=True)
            bootstrap = field

    common = base + ["--equator", a.equator, "--radial-rule", a.radial_rule]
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
        jets = out / (name + "-edge-jets.json")
        old = next((x for x in record["stages"] if x["order"] == order), None)
        if old is not None:
            if (old["radial"], old["frame_rays"], old["minimum_substeps"]) != (radial, rays, sub):
                raise ValueError("Completed stage uses another actual grid")
            for key, path in (("field", field), ("check", check), ("edge_jets", jets)):
                if sha(path) != old[key + "_sha256"]:
                    raise ValueError("Corrupted completed stage: " + key)
            validate(field, check, order, radial, a.equator, a.radial_rule)
            previous = field
            print(json.dumps(dict(reused_order=order, field_sha256=old["field_sha256"])), flush=True)
            continue
        seed = checkpoint if checkpoint.exists() else previous
        command = common + ["--order", str(order), "--radial", str(radial),
                            "--rays", str(rays), "--sub", str(sub),
                            "--checkpoint", str(checkpoint), "--field", str(field),
                            "--out", str(check), "--edge-jets", str(jets)]
        if seed is not None:
            command.extend(["--seed", str(seed)])
        elif bootstrap is not None:
            command.extend(["--warm-field", str(bootstrap)])
        print(json.dumps(dict(start_order=order, radial=radial, rays=rays,
                              seed_sha256=sha(seed) if seed else None,
                              bootstrap_sha256=sha(bootstrap) if bootstrap and seed is None else None)), flush=True)
        subprocess.run(command, check=True)
        result = validate(field, check, order, radial, a.equator, a.radial_rule)
        stage = dict(order=order, radial=radial, frame_rays=rays, minimum_substeps=sub,
                     field_sha256=sha(field), check_sha256=sha(check),
                     edge_jets_sha256=sha(jets), original_interior_max=result["endpoint"]["f"],
                     endpoint_l2=result["endpoint_l2"], actual_axis_gap=result["endpoint"]["gap"],
                     frame=result["frame"])
        record["stages"].append(stage)
        write(manifest, record)
        previous = field
        print(json.dumps(dict(completed=stage)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
