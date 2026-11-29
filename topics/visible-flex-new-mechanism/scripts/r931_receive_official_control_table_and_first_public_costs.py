"""Receive the first official exact R931 control table and its costs, without recalculating its operands."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import receive, require


def sha(data):
    return hashlib.sha256(data).hexdigest()


def literal(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":"))+"\n").encode()


def read_parent(request):
    full = json.loads(request.read_bytes())
    pins = full["scope"]["public_R931_control_evaluation"]
    runspec = pins["whole"]
    destination = Path("r931-alternating-arch-whole-state") / "original-90-control-proof"
    destination.mkdir(parents=True, exist_ok=True)
    archive = destination / "first-complete-public-evaluation.zip"
    if archive.exists():
        require(archive.stat().st_size == runspec["artifact_bytes"] and sha(archive.read_bytes()) == runspec["artifact_sha256"],
                "existing control archive differs from signed full original")
    else:
        receive(runspec, archive)
    old_request = Path(pins["request_path"])
    exact_config = Path(pins["input_path"])
    exact_print = Path(pins["endpoint_path"])
    for src in (old_request, exact_config, exact_print):
        require(sha(src.read_bytes()) == full["source_sha256"][str(src)], "an original bound source changed")
    with ZipFile(archive) as z:
        names = [v.filename for v in z.infolist() if not v.is_dir()]
        require(len(names) == len(set(names)) and z.testzip() is None, "failed independent original CRC or inventory")
        native_names = [v for v in names if v == "native.json" or v.endswith("/native.json")]
        require(len(native_names) == 1, "ambiguous official control result")
        prefix = native_names[0][:-len("native.json")]
        load = lambda name: z.read(prefix + name)
        native = load("native.json")
        require(native == exact_print.read_bytes(), "stored original FINAL literal disagrees with official member")
        require(load("original-input.json") == exact_config.read_bytes() and load("public-request.json") == old_request.read_bytes(),
                "different original rational input or request")
        result = json.loads(native)
        original_request = json.loads(old_request.read_bytes())
        run = result["action"]
        require(run["repository"].lower() == full["repository"].lower() and
                int(run["run"]) == runspec["run_id"] and run["commit"] == runspec["head_sha"],
                "different public science identity")
        source = json.loads(load("public-source.json"))
        require(source["action"] == run and source["original_sources"] == original_request["source_sha256"] and
                result["identity"] == source["identity"] == sha(literal(result["source"])) and
                sha(load("original-input.json")) == result["source"]["input_sha256"] and
                sha(old_request.read_bytes()) == result["original_request_sha256"] == source["request_sha256"] and
                source["kernel_sha256"] == original_request["source_sha256"][original_request["entry_point"]],
                "original receipt does not bind these sources")
        controls_bytes = load("all-ninety-controls.json")
        controls = json.loads(controls_bytes)
        ledger = load("cost.jsonl")
        events = [json.loads(row) for row in ledger.splitlines()]
        paid = result["operands"]
        require(len(paid)==20 and len(events)==40 and sha(ledger)==result["ledger_sha256"] and
                sha(controls_bytes)==result["control_output_sha256"] and len(controls_bytes)==result["control_output_bytes"],
                "incomplete public costs or control table")
        require(sorted(n[len(prefix):] for n in names if n.startswith(prefix + "operands/")) ==
                [f"operands/{j:03d}.json" for j in range(20)], "unknown or absent public operands")
        joined = []
        for j, receipt in enumerate(paid):
            starts, saved = events[2*j:2*j+2]
            key = ["original_power_coefficients"] if j==0 else (
                ["minimum_and_signed_verdicts"] if j==19 else ["five_exact_control_comparisons", j-1])
            head = dict(identity=result["identity"], ordinal=j, key=key)
            require(starts==dict(head,event="start") and
                    saved==receipt and all(saved[k]==v for k,v in head.items()) and
                    saved["event"]=="saved" and saved["member"]==f"operands/{j:03d}.json" and
                    isinstance(saved["elapsed_ns"],int) and saved["elapsed_ns"]>=0, "missing original expense")
            data = load(saved["member"])
            require(len(data)==saved["bytes"] and sha(data)==saved["sha256"], "different paid rational operand")
            row = json.loads(data)
            require(all(row[k]==v for k,v in head.items()), "different original index")
            value = row["value"]
            if 1<=j<=18:
                require(value["cell"]==j-1 and [a["control_index"] for a in value["controls"]]==list(range(5)) and
                        all(a["cell"]==j-1 for a in value["controls"]), "incomplete signed control indices")
                joined.extend(value["controls"])
            elif j==19:
                require(all(result[k]==v for k,v in value.items()), "different minimum or signed verdict")
        require(joined==controls and len(joined)==90==result["checked"]==result["passing"]
                and result["complete"] and result["failed_indices"]==[] and all(r["strict_pass"] and r["sign"]==1 for r in joined)
                and sum(r["elapsed_ns"] for r in paid)==result["exclusive_scientific_ns"],
                "official control comparison did not complete successfully")
        for name, data in (("original-cost.jsonl",ledger),("all-ninety-controls.json",controls_bytes),("native.json",native)):
            (destination/name).write_bytes(data)
        record = dict(original=runspec,public_run=run,identity=result["identity"],original_operand_count=len(paid),
                      original_exclusive_ns=result["exclusive_scientific_ns"],control_table_sha256=sha(controls_bytes),
                      signed_count=len(controls),original_input_sha256=sha(exact_config.read_bytes()),
                      native_sha256=sha(native),minimum_signed_gap=result["minimum_signed_gap"],
                      minimum_control=result["value"],whole_shell_claim=False,geometry_remeasured=False,
                      independent_scientific_evaluations_here=0)
        (destination/"received.json").write_bytes(literal(record))


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--request", type=Path, required=True)
    read_parent(parser.parse_args().request)
