"""Consume completed original response packets, assemble them, and select trials.

No original primal or Jacobian is solved here. The compact output keeps all
assembled full-space columns and the unchanged original nonlinear seeds.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

from assemble_common_response_packets import assemble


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


def require(ok, text):
    if not ok:
        raise ValueError(text)


def restore_compact(folder):
    for directory, anchor in [(folder / "shoulder", folder / "shoulder"), (folder / "cap", folder)]:
        for name, info in load(directory / "consumer-files.json").items():
            path = anchor / name
            require(sha(path) == info["stored_sha256"], "Changed paid compact object: " + name)
            if info["gzip"]:
                data = gzip.decompress(path.read_bytes())
                require(hashlib.sha256(data).hexdigest() == info["original_sha256"],
                        "Changed original compact object: " + name)
                plain = path.with_suffix("")
                if plain.exists():
                    require(plain.read_bytes() == data, "Different existing compact plaintext")
                else:
                    plain.write_bytes(data)


def restore_appended(folder):
    manifest = folder / "compressed-files.json"
    if manifest.exists():
        for name, info in load(manifest).items():
            plain = folder / name
            zipped = plain.with_name(plain.name + ".gz")
            require(sha(zipped) == info["gzip_sha256"], "Changed appended compressed object")
            data = gzip.decompress(zipped.read_bytes())
            require(hashlib.sha256(data).hexdigest() == info["sha256"],
                    "Changed appended original object")
            if plain.exists():
                require(plain.read_bytes() == data, "Different appended plaintext")
            else:
                plain.parent.mkdir(parents=True, exist_ok=True)
                plain.write_bytes(data)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ["scripts", "paid", "shoulder_append", "cap_append", "out"]:
        p.add_argument("--" + k.replace("_", "-"), type=Path, required=True)
    for k in ["cap_response_sha", "cap_space_sha", "cap_inputs_sha"]:
        p.add_argument("--" + k.replace("_", "-"), required=True)
    a = p.parse_args()
    s, paid, sa, ca, out = [getattr(a, k).resolve() for k in
        ["scripts", "paid", "shoulder_append", "cap_append", "out"]]
    out.mkdir(parents=True, exist_ok=True)
    restore_compact(paid)
    restore_appended(sa)
    restore_appended(ca)
    require(sha(paid / "common-model.json") ==
            "0508edc25e1d691ed871fc70eee4146f23e16f04dcc13fb2b11901acdeb80b30",
            "Changed original paid common model")
    require(sha(sa / "response/response.json") ==
            "687709ba818e1cd2837c84d91ef24e2c4586351a203c4d5954ff898769e4710b",
            "Different completed original shoulder append")
    require(sha(sa / "response/cartesian-response.npz") ==
            "889205dc715fec54ef7dfb34d70f6584a30d5e94492036053729ae433466d46e",
            "Different completed complete shoulder append")
    for name, wanted in [("response/response.json", a.cap_response_sha),
                         ("spatial/response.json", a.cap_space_sha),
                         ("inputs/inputs.json", a.cap_inputs_sha)]:
        require(sha(ca / name) == wanted, "Different completed original cap append: " + name)
    paths = dict(
        cap=paid / "cap/quintic-response.json",
        cap_space=paid / "cap/spatial-response.json",
        shoulder=paid / "shoulder/response/response.json",
        shoulder_space=paid / "shoulder/response/cartesian-response.npz",
        append_cap=ca / "response/response.json",
        append_cap_space=ca / "spatial/response.json",
        append_inputs=ca / "inputs/inputs.json",
        append_shoulder=sa / "response/response.json",
        append_shoulder_space=sa / "response/cartesian-response.npz")
    temporary = out.parent / (out.name + "-assembly-working")
    receipt = assemble(paths, temporary)
    # Preserve the established compact layout used by both nonlinear readers.
    # Old state is copied only to retain its identical original grid; no old
    # stage-path entry is used as a new response or a new-point Jacobian.
    shutil.copytree(paid / "shoulder", out / "shoulder", dirs_exist_ok=True)
    shutil.copytree(paid / "cap", out / "cap", dirs_exist_ok=True)
    for name in ["response.json", "cartesian-response.json", "cartesian-response.npz"]:
        target = out / "shoulder/response" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(temporary / "shoulder" / name, target)
    for name in ["quintic-response.json", "spatial-response.json"]:
        shutil.copyfile(temporary / "cap" / name, out / "cap" / name)
    shutil.copyfile(temporary / "assembly.json", out / "assembly.json")
    model_path = out / "common-model.json"
    command = [sys.executable, "-u", s / "fit_common_continuous_space.py",
        "--cap", out / "cap/quintic-response.json",
        "--cap-space", out / "cap/spatial-response.json",
        "--shoulder", out / "shoulder/response/response.json",
        "--shoulder-space", out / "shoulder/response/cartesian-response.npz",
        "--out", model_path, "--radii", "16,64,256,1024,4096"]
    result = subprocess.run([str(x) for x in command], cwd=s)
    if result.returncode:
        raise subprocess.CalledProcessError(result.returncode, command)
    model = load(model_path)
    model["assembly_sha256"] = sha(out / "assembly.json")
    model["assembly_scope"] = receipt["operation"] + "; all responses remain at " + receipt["canonical"]
    save(model_path, model)
    selected = [k for k in model["group_scales"]
        if "_jet0_" in k or k.endswith("_jet1_tangent") or k.endswith("_jet2_tangent") or
        k in ["cap_inner_dn", "cap_outer_dn", "material_gap_change"]]
    report = dict(
        source=sha(Path(__file__)), assembly=sha(out / "assembly.json"),
        raw=model["raw"], shoulder_field=model["shoulder_field"], cap_field=model["cap_field"],
        complete_shape_columns=len(model["units"]), complete_variables=len(model["units"]) + 6,
        common_model_sha256=sha(model_path),
        candidates=[dict(index=i, norm=q["norm"], radius=q["radius"],
                         pressure=q["position_pressure"], weighted_norm=q["weighted_norm"],
                         groups={k: q["groups"][k] for k in selected})
                    for i, q in enumerate(model["candidates"])],
        scope="New finite directions selected from completed same-point full original packets; all actual acceptance values require original returns")
    save(out / "common-model-summary.json", report)
    # Replace only disposable duplicate compressed copies after writing the new
    # assembled plaintext. Keep every large generated object in this artifact.
    manifests = {"shoulder": {}, "cap": {}}
    for section, anchor in [("shoulder", out / "shoulder"), ("cap", out)]:
        root = out / section
        old_manifest = root / "consumer-files.json"
        if old_manifest.exists():
            old_manifest.unlink()
        for path in list(root.rglob("*.json")):
            data = path.read_bytes()
            zipped = path.with_name(path.name + ".gz")
            if len(data) > 1000000:
                encoded = gzip.compress(data, mtime=0)
                require(gzip.decompress(encoded) == data, "Failed lossless assembled compression")
                zipped.write_bytes(encoded)
                original = hashlib.sha256(data).hexdigest()
                path.unlink()
                manifests[section][str(zipped.relative_to(anchor))] = dict(
                    gzip=True, original_sha256=original, stored_sha256=sha(zipped))
            else:
                if zipped.exists():
                    zipped.unlink()
                manifests[section][str(path.relative_to(anchor))] = dict(
                    gzip=False, original_sha256=sha(path), stored_sha256=sha(path))
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            key = str(path.relative_to(anchor))
            if key not in manifests[section]:
                manifests[section][key] = dict(gzip=False, original_sha256=sha(path), stored_sha256=sha(path))
        save(root / "consumer-files.json", manifests[section])
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
