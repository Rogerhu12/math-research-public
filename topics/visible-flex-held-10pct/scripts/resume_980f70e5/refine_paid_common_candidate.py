"""Refine one already-returned common candidate without changing its input.

The complete raw/control/mean/boundary words are fixed. The original 626/96/256
field is consumed, never solved again. This first changes only angular
quadrature to 512; an optional independent radial/mode layer is 1252/128/512.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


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


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ["scripts", "trial", "out", "deno"]:
        p.add_argument("--" + k, type=Path, required=True)
    for k in ["canonical", "field_sha", "control_sha", "shared_sha"]:
        p.add_argument("--" + k.replace("_", "-"), required=True)
    p.add_argument("--leg", choices=["full", "half"], default="full")
    p.add_argument("--also-space-refine", action="store_true")
    a = p.parse_args()
    s, trial, out, deno = [getattr(a, k).resolve() for k in ["scripts", "trial", "out", "deno"]]
    folder = trial / a.leg
    manifest = load(trial / "compressed-files.json")
    for name, info in manifest.items():
        if not name.startswith(a.leg + "/cap/"):
            continue
        plain = trial / name
        zipped = plain.with_name(plain.name + ".gz")
        require(sha(zipped) == info["gzip_sha256"], "Changed original candidate compression")
        data = gzip.decompress(zipped.read_bytes())
        require(hashlib.sha256(data).hexdigest() == info["sha256"], "Changed original candidate bytes")
        if plain.exists():
            require(plain.read_bytes() == data, "Different existing original plaintext")
        else:
            plain.write_bytes(data)
    paid = folder / "cap"
    control = folder / "parameters/keep-shared-cap/joint-full72-axis-return-cap.json"
    shared = folder / "parameters/keep-shared-shoulder/joint-full72-axis-return.json"
    field = paid / "quintic.json"
    require(sha(field) == a.field_sha and sha(control) == a.control_sha and sha(shared) == a.shared_sha,
            "Different exact selected nonlinear candidate")
    w, c, q = load(field), load(control), load(shared)
    require(w["canonical"] == c["complete_cartesian_words_sha256"] ==
            q["canonical_sha256"] == a.canonical and w["control"] == a.control_sha and
            w["shared"] == c["shared_definition"]["sha256"] == a.shared_sha,
            "The selected raw, polar and Cartesian input words are inconsistent")
    require(Path(control.parent / c["shared_definition"]["file"]).resolve() == shared,
            "Different shared-control path")
    out.mkdir(parents=True, exist_ok=True)
    shutil.copytree(folder / "parameters", out / "parameters", dirs_exist_ok=True)
    raw = s / "parameters/keep-shared-cap/raw-100.json"
    geo = s / "parameters/null-original-returns/keep/annulus-final.json"
    require(sha(raw) == w["raw"] and sha(geo) == w["geometry"],
            "Different fixed physical material or baseline raw file")
    ledger = dict(
        source=sha(Path(__file__)), canonical=a.canonical,
        parent_field=a.field_sha, control=a.control_sha, shared=a.shared_sha,
        original_collocation=w["collocation"], layers={},
        fixed_height_trace_cutoff=96,
        original_edge_sha256={name: sha(paid / name) for name in
            ["height-edge.json", "cartesian-edge-0.json", "cartesian-edge-1.json", "cartesian-edge-2.json"]},
        scope="Only fixed-input quadrature/radial/mode refinement; no source curve, polar word, material, scalar mean or height trace is adjusted")

    def checkpoint():
        save(out / "fixed-input-refinement-ledger.json", ledger)

    def command(label, args):
        print(json.dumps(dict(stage=label, state="start")), flush=True)
        log = out / (label + ".log")
        with log.open("a") as stream:
            proc = subprocess.run([str(x) for x in args], cwd=s, stdout=stream, stderr=subprocess.STDOUT)
        if proc.returncode:
            print(log.read_text(errors="replace")[-20000:], flush=True)
            raise subprocess.CalledProcessError(proc.returncode, args)
        print(json.dumps(dict(stage=label, state="complete")), flush=True)

    drun = [deno, "run", "--allow-all", "--v8-flags=--max-old-space-size=1536,--expose-gc"]
    levels = [("same-grid-M96-N512", 2, 96, 512)]
    if a.also_space_refine:
        levels.append(("double-grid-M128-N512", 4, 128, 512))
    checkpoint()
    failures = []
    for name, factor, order, angles in levels:
        target = out / name
        row = dict(factor=factor, cosine_order=order, angular_nodes=angles,
                   parent_field=a.field_sha, status="pending own original return")
        ledger["layers"][name] = row
        checkpoint()
        try:
            for action in ["seed", "return", "verify"]:
                args = drun + [s / "refine_common_cap_quintic.cjs", action,
                    raw, geo, control, paid, target, str(factor), str(order), str(angles)]
                if action == "return":
                    args += ["24"]
                command(name + "-" + action, args)
            command(name + "-complete-cartesian", drun + [
                s / "read_refined_common_cap_cartesian.cjs", raw, geo, control, target,
                target / "cartesian.json", "1024", "2"])
            result = load(target / "quintic.json")
            require(result["canonical"] == a.canonical and result["control"] == a.control_sha and
                    result["shared"] == a.shared_sha and result["base"] == w["base"] and
                    result["inner"] == w["inner"] and result["outer"] == w["outer"],
                    "A refinement changed the fixed mathematical input")
            require(all(sha(target / name) == original for name, original in
                        ledger["original_edge_sha256"].items()),
                    "A refinement changed a complete Cartesian Cauchy reference")
            summary = load(target / "return-summary.json")
            continuous = load(target / "continuous-spatial.json")
            space = load(target / "cartesian.json")
            row.update(status="own original fixed-input layer complete",
                field=sha(target / "quintic.json"), binding=sha(target / "refinement-binding.json"),
                original_return=summary, continuous=continuous,
                complete_space_sha256=sha(target / "cartesian.json"),
                space_maximum={side: space["sides"][side]["maximum"] for side in ["inner", "outer"]},
                refinement_finite_differences={side: {key: space["sides"][side][key]
                    for key in ["radial_substep_difference", "angular_node_difference"]}
                    for side in ["inner", "outer"]})
        except Exception as error:
            row.update(status="failed own fixed-input layer", error=repr(error))
            failures.append(name)
        checkpoint()
        print(json.dumps(dict(layer=name, result=row)), flush=True)
    compressed = {}
    for path in out.rglob("*.json"):
        data = path.read_bytes()
        if len(data) <= 1000000:
            continue
        zipped = gzip.compress(data, mtime=0)
        require(gzip.decompress(zipped) == data, "Failed lossless refinement compression")
        path.with_name(path.name + ".gz").write_bytes(zipped)
        compressed[str(path.relative_to(out))] = dict(sha256=hashlib.sha256(data).hexdigest(),
            gzip_sha256=hashlib.sha256(zipped).hexdigest(), original_bytes=len(data))
        path.unlink()
    save(out / "compressed-files.json", compressed)
    print(json.dumps(ledger), flush=True)
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
