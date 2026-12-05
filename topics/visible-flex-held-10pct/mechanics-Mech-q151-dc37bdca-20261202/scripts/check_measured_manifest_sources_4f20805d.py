"""Verify each registered source receipt before publishing its manifest pointers."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    data = args.receipt.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != args.receipt_sha256:
        raise ValueError("Manifest receipt differs from the registered request")
    receipt = json.loads(data)
    task = Path(__file__).resolve().parents[1]
    group = receipt["source_manifest_pending_merge"]["extension_4f20805d"]
    if len(group) != 1:
        raise ValueError("Expected one manifest entry in this receipt")
    pointers = next(iter(group.values()))
    for item in pointers.values():
        source = (task / item["receipt"]).read_bytes()
        if len(source) != item["bytes"] or hashlib.sha256(source).hexdigest() != item["sha256"]:
            raise ValueError("Changed registered source receipt: " + item["receipt"])

    output = {"source_receipt_sha256": digest, "verified_pointers": list(pointers),
              "stage": "verified inputs for the workflow manifest publisher"}
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "manifest_receipt_check.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
