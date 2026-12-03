"""Continue the paid fixed bf5e M128 cap with the complete original Jacobian."""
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


def save(p, value):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".partial")
    tmp.write_text(json.dumps(value, indent=2) + "\n")
    tmp.replace(p)


def restore(root, names):
    table = load(root / "compressed-files.json")
    for name in names:
        p = root / name
        if name not in table:
            if not p.exists():
                raise ValueError("Missing paid plaintext " + name)
            continue
        info = table[name]
        packed = p.with_name(p.name + ".gz")
        if sha(packed) != info["gzip_sha256"]:
            raise ValueError("Changed paid compressed bytes")
        data = gzip.decompress(packed.read_bytes())
        if hashlib.sha256(data).hexdigest() != info["sha256"]:
            raise ValueError("Changed paid original bytes")
        if p.exists() and p.read_bytes() != data:
            raise ValueError("Different existing paid plaintext")
        if not p.exists():
            p.write_bytes(data)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ["scripts", "original", "refined", "out", "deno"]:
        p.add_argument("--" + name, type=Path, required=True)
    a = p.parse_args()
    s, original, refined, out, deno = [getattr(a, k).resolve()
        for k in ["scripts", "original", "refined", "out", "deno"]]
    out.mkdir(parents=True, exist_ok=True)
    restore(original, ["full/cap/quintic.json"])
    restore(refined, ["double-grid-M128-N512/quintic.json"])
    parent = original / "full/cap"
    field = refined / "double-grid-M128-N512/quintic.json"
    source = field.parent
    if sha(parent / "quintic.json") != "47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a":
        raise ValueError("Different original 626 parent")
    if sha(field) != "4818682c2e09e178c9f7b4d2321898b4a5be0ea093122ca917678aab9e7f0ad4":
        raise ValueError("Different paid M128 original return")
    control = original / "full/parameters/keep-shared-cap/joint-full72-axis-return-cap.json"
    shared = original / "full/parameters/keep-shared-shoulder/joint-full72-axis-return.json"
    if sha(control) != "a3f0ee771648562b31154627b905a6fd99854cd1a44c475243546fb87d9dfe89" or sha(shared) != "d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28":
        raise ValueError("Different exact common controls")
    shutil.copytree(original / "full/parameters", out / "parameters", dirs_exist_ok=True)
    target = out / "annulus"
    target.mkdir(exist_ok=True)
    edge_names = ["height-edge.json"] + ["cartesian-edge-" + str(j) + ".json" for j in range(3)]
    for name in edge_names + ["refinement-binding.json"]:
        data = (source / name).read_bytes()
        dest = target / name
        if dest.exists() and dest.read_bytes() != data:
            raise ValueError("Different existing continuation identity")
        if not dest.exists():
            dest.write_bytes(data)
    binding = load(target / "refinement-binding.json")
    if any(sha(parent / name) != sha(target / name) or
           sha(target / name) != binding["edge_files"][name] for name in edge_names):
        raise ValueError("A fixed full Cauchy edge changed")
    for name, wanted in binding["sources"].items():
        if sha(s / name) != wanted:
            raise ValueError("The frozen original source differs: " + name)
    raw = s / "parameters/keep-shared-cap/raw-100.json"
    geo = s / "parameters/null-original-returns/keep/annulus-final.json"
    runtime = [deno, "run", "--allow-all", "--v8-flags=--max-old-space-size=1536,--expose-gc"]
    report = dict(
        source=sha(Path(__file__)), parent_field=sha(field),
        original_parent=sha(parent / "quintic.json"), control=sha(control), shared=sha(shared),
        exact_solver=sha(s / "continue_original_cap_full_newton.cjs"),
        original_sources=binding["sources"], status="prepared continuation only")
    save(out / "continuation-summary.json", report)

    def command(name, args):
        print(json.dumps(dict(stage=name, status="start")), flush=True)
        log = out / (name + ".log")
        with log.open("a") as stream:
            run = subprocess.run([str(x) for x in args], cwd=s, stdout=stream, stderr=subprocess.STDOUT)
        if run.returncode:
            print(log.read_text(errors="replace")[-24000:], flush=True)
            raise subprocess.CalledProcessError(run.returncode, args)
        print(json.dumps(dict(stage=name, status="complete")), flush=True)

    error = None
    try:
        command("complete-original-J-newton", runtime + [
            s / "continue_original_cap_full_newton.cjs", raw, geo, control, field,
            report["parent_field"], target, "6"])
        newton = load(target / "full-newton-ledger.json")
        report["newton"] = newton
        report["field"] = sha(target / "quintic.json")
        if newton["geometrical_field_changed"]:
            command("own-continuous-refined-cap", runtime + [
                s / "refine_common_cap_quintic.cjs", "verify", raw, geo, control, parent,
                target, "4", "128", "512"])
            command("own-complete-cartesian", runtime + [
                s / "read_refined_common_cap_cartesian.cjs", raw, geo, control, target,
                target / "cartesian.json", "1024", "2"])
            report["continuous"] = load(target / "continuous-spatial.json")
            space = load(target / "cartesian.json")
            report["space_maximum"] = {side: space["sides"][side]["maximum"]
                for side in ["inner", "outer"]}
            report["space_sha256"] = sha(target / "cartesian.json")
            report["status"] = "accepted same-equation continuation with its own verification"
        else:
            report["status"] = "no geometric field change; original positive full-angle acceptance retained"
        if any(sha(target / name) != binding["edge_files"][name] for name in edge_names):
            raise ValueError("A continuation changed an original Cauchy reference")
    except Exception as exc:
        error = exc
        report["status"] = "failed continuation stage with all completed checkpoints retained"
        report["error"] = repr(exc)
    finally:
        save(out / "continuation-summary.json", report)
        compressed = {}
        for file in out.rglob("*.json"):
            data = file.read_bytes()
            if len(data) <= 1000000:
                continue
            zipped = gzip.compress(data, mtime=0)
            if gzip.decompress(zipped) != data:
                raise ValueError("Lossless continuation compression failed")
            file.with_name(file.name + ".gz").write_bytes(zipped)
            compressed[str(file.relative_to(out))] = dict(
                sha256=hashlib.sha256(data).hexdigest(),
                gzip_sha256=hashlib.sha256(zipped).hexdigest(), original_bytes=len(data))
            file.unlink()
        save(out / "compressed-files.json", compressed)
        print(json.dumps(report), flush=True)
    if error is not None:
        raise error


if __name__ == "__main__":
    main()
