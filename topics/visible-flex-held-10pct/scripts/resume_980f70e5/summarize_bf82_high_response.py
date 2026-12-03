"""Read compact receipts from a completed original bf82 high response; never solve."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--paid", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    paid, out = a.paid.resolve(), a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    ledger = load(paid / "recovery-ledger.json")
    if not ledger["complete_original_response"]:
        raise ValueError("Incomplete original high response artifact")
    for name, wanted in ledger["outputs"].items():
        if sha(paid / name) != wanted:
            raise ValueError("Changed paid original output: " + name)
    field_name = ledger["restored"]["bf48"]["file"]
    field = load(paid / field_name)
    linear = load(paid / "response/response.json")
    spatial = load(paid / "response/cartesian-response.json")
    signed = load(paid / "signed-readback.json")
    original = load(paid / "actual-cartesian/readback.json")
    stage = load(paid / "response/stage-direction-checks.json")
    local = load(paid / "local-original-stage-check.json")
    if field["binding"]["raw"] != ledger["raw"] or linear["field_sha256"] != sha(paid / field_name):
        raise ValueError("Different paid point")
    if spatial["response_sha256"] != sha(paid / "response/cartesian-response.npz"):
        raise ValueError("Changed complete Cartesian response")
    cells = stage["cells"]
    if len(cells) != len(field["field"]["grid"]) - 1 or any(q is None for q in cells):
        raise ValueError("Incomplete original stage checks")
    summary = dict(
        raw=ledger["raw"], recovery_status=ledger["status"], restored=ledger["restored"],
        original_order=field["field"]["K"], original_nodes=len(field["field"]["grid"]),
        original_radial_rule=field["field"]["radial_rule"],
        original_residual=field["field"]["final"]["f"],
        original_endpoint_l2=original["endpoint_l2"],
        original_field=sha(paid / field_name),
        full_columns=linear["columns"], units=linear["units"],
        endpoint_order=linear["endpoint"]["order"], endpoint_interior=linear["endpoint"]["interior"],
        dense_words_exact=linear["dense_words_exact"],
        scaled_equations=spatial["original_scaled_equations"],
        maximum_scaled_stage_row=spatial["maximum_scaled_stage_row"],
        stage_count=len(cells),
        original_replay_maximum_by_jet=spatial["original_replay_maximum_by_jet"],
        original_base_peak_by_jet=spatial["original_base_peak_by_jet"],
        actual_signed=signed["numerical"], local_stage_check=local,
        outputs=ledger["outputs"], source=sha(Path(__file__)),
        full_response_sources=linear["sources"],
        scope="Exact restoration plus new finite original Lobatto and full Cartesian response; no continuous certificate")
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    mapping = {
        field_name: "field.json",
        "actual-cartesian/edge.json": "actual-cartesian/edge.json",
        "actual-cartesian/readback.json": "actual-cartesian/readback.json",
        "signed-readback.json": "signed-readback.json",
        "response/response.json": "response/response.json",
        "response/cartesian-response.json": "response/cartesian-response.json",
        "response/cartesian-response.npz": "response/cartesian-response.npz",
        "response/state.json.gz": "response/state.json.gz",
        "response/stage-direction-checks.json": "response/stage-direction-checks.json",
        "local-original-stage-check.json": "local-original-stage-check.json",
        "recovery-ledger.json": "recovery-ledger.json",
    }
    manifest = {}
    for source, target in mapping.items():
        src = paid / source
        data = src.read_bytes()
        compressed = len(data) > 1000000 and not target.endswith((".gz", ".npz"))
        dst = out / (target + ".gz" if compressed else target)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if compressed:
            dst.write_bytes(gzip.compress(data, mtime=0))
        else:
            shutil.copyfile(src, dst)
        manifest[str(dst.relative_to(out))] = dict(
            original_source=source, original_sha256=hashlib.sha256(data).hexdigest(),
            stored_sha256=sha(dst), bytes=dst.stat().st_size, gzip=compressed)
    (out / "consumer-files.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
