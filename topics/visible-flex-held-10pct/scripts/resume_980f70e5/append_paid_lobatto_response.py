"""Append selected original raw columns at the exact paid Lobatto field.

The old field and old complete response remain immutable. Original local stage
matrices are reused through their full field/source/cell keys; this program
never calls the original nonlinear solver.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import numpy as np


FIELD = "2db4044bf3adf377c165927c6de4465e62cd8089b0df93fc5f9ca22e5d651d7a"
EDGE = "e46d0950f873896ae38707d0a6f7b02b7d416cbf89c9ecebf584be0db80d6d37"
RESPONSE = "33354837e8fa727c8a229a4ea15f1231d9859673768924658e007fdc16ca3c5a"
SPACE = "20387c3c6eb362de85569077fde5d088a2c6cea6b64557bc32ac56a398e16e75"
RAW = "bf82dfa13aeb5c98ed43c79d464851bf73ae382b8a8295984ac458965c3ce65e"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_bytes())


def save(p, value):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    q = p.with_suffix(p.suffix + ".partial")
    q.write_text(json.dumps(value, indent=2) + "\n")
    q.replace(p)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ["scripts", "paid", "out"]:
        p.add_argument("--" + k, type=Path, required=True)
    p.add_argument("--modes", default=",".join(map(str, range(74, 129, 2))))
    a = p.parse_args()
    s, paid, out = a.scripts.resolve(), a.paid.resolve(), a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    field = paid / "bf48-completed-checkpoint/checkpoint.json"
    edge = paid / "actual-cartesian/edge.json"
    old = paid / "response/response.json"
    old_space = paid / "response/cartesian-response.npz"
    for path, wanted in [(field, FIELD), (edge, EDGE), (old, RESPONSE), (old_space, SPACE)]:
        if sha(path) != wanted:
            raise ValueError("Different original paid object: " + str(path))
    prior = load(old)
    if prior["binding"]["raw"] != RAW:
        raise ValueError("Foreign paid original point")
    for name, wanted in prior["sources"].items():
        if sha(s / name) != wanted:
            raise ValueError("Different original component: " + name)
    joint = s / "parameters/common-full-space-r256/keep-shared-shoulder/joint-full72-axis-return.json"
    if sha(joint) != prior["joint_sha256"]:
        raise ValueError("Different exact original shared control word")
    cache = paid / "local-matrices"
    if not cache.is_dir():
        raise ValueError("Missing completed original stage cache")
    modes = [int(x) for x in a.modes.split(",")]
    cols = [[kind, m] for kind in ["z", "p"] for m in modes]
    if modes != sorted(set(modes)) or any(c in prior["columns"] for c in cols):
        raise ValueError("The new package must contain only distinct unpaid modes")
    response = out / "response"
    ledger = dict(
        original_raw=RAW, field=FIELD, edge=EDGE,
        parent_response=RESPONSE, parent_spatial_response=SPACE,
        parent_joint=prior["joint_sha256"],
        modes=modes, raw_columns=cols,
        original_sources=prior["sources"],
        source=sha(Path(__file__)),
        exporter=sha(s / "export_lobatto_shoulder_tangent.cjs"),
        cartesian=sha(s / "lobatto_full_shoulder_endpoint_tangent.py"),
        stage="before original appended columns",
        scope="Only appended original linear directions at the same bf82 field; no new primal or renamed new-point Jacobian")

    def checkpoint():
        save(out / "append-ledger.json", ledger)

    def command(label, args):
        print(json.dumps(dict(stage=label, state="start")), flush=True)
        result = subprocess.run([str(x) for x in args], cwd=s)
        if result.returncode:
            raise subprocess.CalledProcessError(result.returncode, args)
        ledger["stage"] = label + " complete"
        checkpoint()

    checkpoint()
    command("only new original shoulder columns", [
        "node", "--max-old-space-size=2048", s / "export_lobatto_shoulder_tangent.cjs",
        s, joint, field, edge, response, cache, a.modes])
    command("only new full Cartesian directions", [
        sys.executable, "-u", s / "lobatto_full_shoulder_endpoint_tangent.py", response])
    new = load(response / "response.json")
    manifest = load(response / "cartesian-response.json")
    if new["columns"] != cols or new["field_sha256"] != FIELD or new["edge_sha256"] != EDGE:
        raise ValueError("Changed appended response identities")
    for key in ["binding", "K", "count", "sub", "sources"]:
        if new[key] != prior[key]:
            raise ValueError("Changed original response state: " + key)
    if new["endpoint"]["base"] != prior["endpoint"]["base"] or new["cone"]["base"] != prior["cone"]["base"]:
        raise ValueError("An appended direction changed the original full nonlinear ports")
    with np.load(old_space) as base, np.load(response / "cartesian-response.npz") as added:
        for key in ["base", "target", "u"]:
            if not np.array_equal(base[key], added[key]):
                raise ValueError("An appended direction changed the original full Cartesian " + key)
        if added["jacobian"].shape[-1] != len(cols):
            raise ValueError("Incomplete appended full-space columns")
    ledger.update(
        stage="complete same-point appended original response",
        base_word_checks="Original endpoint, cone, full Cartesian baseline/reference and material clock are exactly unchanged",
        actual_scaled_global_equations=manifest["original_scaled_equations"],
        actual_maximum_scaled_stage_row=manifest["maximum_scaled_stage_row"],
        original_replay_maximum_by_jet=manifest["original_replay_maximum_by_jet"],
        result_sha256={name: sha(response / name) for name in [
            "response.json", "cartesian-response.json", "cartesian-response.npz",
            "directions.f64.gz", "port-directions.f64.gz", "state.json.gz"]})
    checkpoint()
    compressed = {}
    for path in out.rglob("*.json"):
        data = path.read_bytes()
        if len(data) <= 1000000:
            continue
        zipped = gzip.compress(data, mtime=0)
        if gzip.decompress(zipped) != data:
            raise ValueError("Lossless compression failed")
        path.with_name(path.name + ".gz").write_bytes(zipped)
        compressed[str(path.relative_to(out))] = dict(sha256=hashlib.sha256(data).hexdigest(),
            gzip_sha256=hashlib.sha256(zipped).hexdigest(), original_bytes=len(data))
        path.unlink()
    save(out / "compressed-files.json", compressed)
    print(json.dumps(ledger), flush=True)


if __name__ == "__main__":
    main()
