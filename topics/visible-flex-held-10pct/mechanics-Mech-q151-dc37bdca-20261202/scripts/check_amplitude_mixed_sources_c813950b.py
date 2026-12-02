"""Test retry-source attribution on two copied rows; run no shell calculations."""
import copy
import hashlib
import json
import tempfile
from pathlib import Path

from amplitude_collect import ROOT, digest, load_runs


def main():
    parent = (ROOT / "results/amplitude_c813950b/runs/46932471762"
              / "H150-h060-P-F24-L12x16-a30/H150-h060_P-F24-L12x16_a30_from_A.json")
    raw = json.loads(parent.read_text())
    doc = copy.deepcopy(raw)
    old, new = [r for r in doc["records"] if r["converged"]][:2]
    synthetic_part = hashlib.sha256(b"synthetic partial receipt").hexdigest()
    doc.update(records=[old, new], run_id="synthetic-packaging-run", source_commit="a"*40,
               parent_original_run_id=raw["run_id"], parent_original_source=raw["source_commit"],
               parent_original_sha256=raw["script_sha256"], parent_receipt_sha256=digest(parent),
               script_sha256={"synthetic_retry.py": "1"*64}, per_row_native_sources=True)
    old["native_retry_origin"] = dict(role="reused_original_with_verified_npy_no_new_solve",
                                      parent_state_sha256=old["state"]["sha256"],
                                      source_commit=raw["source_commit"])
    new["native_retry_origin"] = dict(role="corrected_from_original_failed_native_checkpoint",
                                      parent_state_sha256=new["solver_state_before_native_polish"]["sha256"],
                                      source_commit=doc["source_commit"], part_receipt_sha256=synthetic_part)
    with tempfile.TemporaryDirectory() as temp:
        receipt = Path(temp) / "synthetic_source_fixture.json"

        def read(value):
            receipt.write_text(json.dumps(value))
            return load_runs([receipt])

        rows, receipts = read(doc)
        a, b = rows
        assert a["native_state_source_run_id"] == str(raw["run_id"])
        assert a["native_state_source_commit"] == raw["source_commit"]
        assert a["native_state_source_script_sha256"] == raw["script_sha256"]
        assert a["native_state_source_receipt_sha256"] == digest(parent)
        assert b["native_state_source_run_id"] == doc["run_id"]
        assert b["native_state_source_commit"] == doc["source_commit"]
        assert b["native_state_source_script_sha256"] == doc["script_sha256"]
        assert b["native_state_source_receipt_sha256"] == synthetic_part
        assert a["receipt_id"] == b["receipt_id"]
        assert receipts[a["receipt_id"]]["parent_original_source"] == raw["source_commit"]

        for i in (0, 1):
            wrong = copy.deepcopy(doc)
            wrong["records"][i]["native_retry_origin"]["parent_state_sha256"] = "f"*64
            try:
                read(wrong)
            except ValueError as error:
                if "parent" not in str(error):
                    raise
            else:
                raise AssertionError("Wrong predecessor accepted")

        wrong = copy.deepcopy(doc)
        del wrong["per_row_native_sources"]
        try:
            read(wrong)
        except ValueError as error:
            if "declaration" not in str(error):
                raise
        else:
            raise AssertionError("Undeclared mixed source accepted")
    print(json.dumps(dict(status="passed", fixture="synthetic source headers on two existing rows",
                          correctly_attributed=2, rejected_wrong_parent=2, rejected_undeclared=1,
                          parent_receipt_sha256=digest(parent),
                          collector_sha256=digest(Path(__file__).with_name("amplitude_collect.py")),
                          check_sha256=digest(__file__), new_physical_solves=0)))


if __name__ == "__main__":
    main()
