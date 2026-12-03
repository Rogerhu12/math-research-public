"""New original Lobatto shoulder levels, reusing the paid shared-curve fields.

All generated fields, edge jets and reports stay in the requested artifact directory.
The signed readbacks are numerical trials, not continuous certificates.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def write(path, value):
    temp = path.with_suffix(path.suffix + ".partial")
    temp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scripts", type=Path, required=True)
    parser.add_argument("--paid", type=Path, required=True)
    parser.add_argument("--sixth-paid", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--levels", default="48:145,48:290,64:145,64:290")
    parser.add_argument("--runtime", choices=("node", "deno"), default="node")
    parser.add_argument("--executable")
    parser.add_argument("--heap", type=int, default=1536)
    parser.add_argument("--read-paid-only", action="store_true")
    args = parser.parse_args()
    scripts, paid, out = (p.resolve() for p in (args.scripts, args.paid, args.out))
    out.mkdir(parents=True, exist_ok=True)
    joint = scripts / "parameters/keep-shared-shoulder/joint-cbb-free-equator-axes.json"
    control = read(joint)
    manifest = read(paid / "manifest.json")
    if control["canonical_sha256"] != "988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278":
        raise ValueError("This run is bound to the original shared 988d curve")
    if manifest["commit"] != "2903730d0a01282646481afa188600f783c8e01c":
        raise ValueError("Unexpected paid source run")
    if manifest["identity"]["curve"] != control["canonical_sha256"]:
        raise ValueError("Paid curve changed")
    inputs = dict(support=scripts / "parameters/keep-shared-shoulder/equator-support.json",
                  raw=scripts / "parameters/keep-shared-cap/raw-100.json",
                  fixed=scripts / "parameters/keep-shoulder/fixed-target.json",
                  physical=scripts / "parameters/keep-shoulder/physical.json")
    for key, path in inputs.items():
        if sha(path) != control["inputs"][key]:
            raise ValueError("Original metric input changed: " + key)
    sources = {name: sha(scripts / name) for name in (
        "shared_raw_shoulder.cjs", "lobatto6_shoulder_cell.cjs", "structured_shoulder_linear.cjs",
        "free_equator_geometry.cjs", "fixed_chart_signed_body.cjs", "read_signed_shoulder_body.cjs",
        "refine_signed_shoulder.py")}
    identity = dict(curve=control["canonical_sha256"], joint_sha256=sha(joint),
                    inputs=control["inputs"], sources=sources, runtime=args.runtime,
                    runtime_version=subprocess.check_output([args.executable or args.runtime, "--version"], text=True).strip())
    book = out / "signed-refinement-manifest.json"
    record = read(book) if book.exists() else dict(identity=identity, stages=[],
        source_commit=os.environ.get("GITHUB_SHA"), continuous_certificate=False,
        closed_surface_complete=False)
    if record["identity"] != identity:
        raise ValueError("Existing checkpoint belongs to different source or inputs")
    if not book.exists():
        write(book, record)
    runtime = [args.executable or args.runtime]
    if args.runtime == "deno":
        runtime += ["run", "--allow-read", "--allow-write", f"--v8-flags=--max-old-space-size={args.heap}"]
    else:
        runtime += [f"--max-old-space-size={args.heap}"]
    common = []
    for key, path in inputs.items():
        common += ["--" + key, str(path)]
    common += ["--joint", str(joint)]
    paid_fields = {}
    for stage in manifest["stages"]:
        order = stage["order"]
        for key, suffix in (("field", "field"), ("check", "check"), ("edge_jets", "edge-jets")):
            if sha(paid / f"order-{order}-{suffix}.json") != stage[key + "_sha256"]:
                raise ValueError("Corrupt paid field/check/edge")
        paid_fields[order] = paid / f"order-{order}-field.json"
    if args.read_paid_only:
        stages = [(f"paid-cubic-{k}", k, 0) for k in paid_fields]
    else:
        pairs = [tuple(map(int, part.split(":"))) for part in args.levels.split(",")]
        if any(k not in paid_fields or n < 16 for k, n in pairs):
            raise ValueError("Each new level needs a paid angular warm start and a positive grid")
        stages = [(f"lobatto{k}-r{n}", k, n) for k, n in pairs]
    previous = {}
    for name, order, radial in stages:
        old = next((x for x in record["stages"] if x["name"] == name), None)
        if old:
            for filename, expected in old["outputs"].items():
                if sha(out / filename) != expected:
                    raise ValueError("Corrupt accepted output: " + filename)
            previous[order] = paid_fields[order] if args.read_paid_only else out / f"{name}-field.json"
            print(json.dumps(dict(reused=name, field_sha256=old["field_sha256"])), flush=True)
            continue
        print(json.dumps(dict(start=name, original_curve=identity["curve"])), flush=True)
        field = paid_fields[order] if args.read_paid_only else out / f"{name}-field.json"
        outputs = {}
        check = None
        recovered = False
        if not args.read_paid_only:
            checkpoint = out / f"{name}-checkpoint.json"
            command = runtime + [str(scripts / "shared_raw_shoulder.cjs")] + common + [
                "--equator", "free", "--radial-rule", "lobatto6", "--linear-solver", "structured",
                "--order", str(order), "--radial", str(radial), "--rays", "2048", "--sub", "4",
                "--checkpoint", str(checkpoint), "--field", str(field), "--out", str(out / f"{name}-check.json"),
                "--edge-jets", str(out / f"{name}-edge-jets.json")]
            if checkpoint.exists():
                command += ["--seed", str(checkpoint)]
            else:
                command += ["--warm-field", str(previous.get(order, paid_fields[order]))]
            if args.sixth_paid and name == "lobatto48-r145":
                earned = {
                    "field": "4f64abbead180b9f7491244145dc0e90cc45500383201240adf383136a0cdf75",
                    "check": "675db550ffab5ed21057a9b493804e73721633d45d49f8a6e053660504ddefc2",
                    "edge-jets": "fb73aec8697a09453c351d7d7106da2a86b3cf85f83d6cbfd56ccc50f9326301",
                }
                for suffix, expected in earned.items():
                    source = args.sixth_paid / f"{name}-{suffix}.json"
                    if sha(source) != expected:
                        raise ValueError("Paid original Lobatto artifact differs: " + suffix)
                    shutil.copyfile(source, out / source.name)
                recovered = True
                print(json.dumps(dict(recovered=name, artifact=15679520606,
                                      run=47015539114, original_field_sha256=earned["field"])), flush=True)
            else:
                with (out / f"{name}-solve.log").open("w") as log:
                    subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True)
            check = read(out / f"{name}-check.json")
            saved = read(field)
            if (saved["binding"]["raw"] != identity["curve"] or
                    saved["binding"]["inputs"] != identity["inputs"] or
                    saved["binding"]["radial_rule"] != "lobatto6" or
                    saved["field"]["K"] != order or check["radial"] != radial or
                    not saved["field"]["final"]["f"] < 1e-10):
                raise ValueError("Returned original field failed its identity or equation guard")
            for suffix in ("field", "check", "edge-jets"):
                filename = f"{name}-{suffix}.json"
                outputs[filename] = sha(out / filename)
        body = []
        for rays, step in ((512, ".0005"), (1024, ".00025")):
            filename = f"{name}-body{rays}.json"
            command = runtime + [str(scripts / "read_signed_shoulder_body.cjs")] + common + [
                "--field", str(field), "--field-sha256", sha(field), "--rays", str(rays),
                "--step", step, "--sub", "4", "--out", str(out / filename)]
            with (out / f"{name}-body{rays}.log").open("w") as log:
                subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True)
            outputs[filename] = sha(out / filename)
            body.append(read(out / filename)["numerical"])
        result = dict(name=name, order=order, radial=radial, field_sha256=sha(field), outputs=outputs,
                      original_f=read(field)["field"]["final"]["f"], signed_body=body)
        if recovered:
            result["recovered_original_artifact"] = dict(run=47015539114, artifact=15679520606)
        if check:
            result.update(endpoint_l2=check["endpoint_l2"], frame=check["frame"])
        record["stages"].append(result)
        write(book, record)
        print(json.dumps(result), flush=True)
        previous[order] = field


if __name__ == "__main__":
    main()
