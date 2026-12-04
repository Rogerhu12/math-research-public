"""Restore a q151 publication status from the named, permanent Git proof."""

import argparse
import hashlib
import json
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_signed(base, item):
    path = (base / item["path"]).resolve()
    path.relative_to(base.resolve())
    data = path.read_bytes()
    if sha(data) != item["sha256"]:
        raise ValueError(f"Different permanent publication proof at {path}")
    return json.loads(data)


def restore(project, file):
    status = json.loads(file.read_bytes())
    proof = status.pop("historical_publication_proof")
    roster = read_signed(project, proof["roster"])
    common = read_signed(project, roster["full_publication"])
    receipts = [name for row in roster["receipt_additions"] if row["count_after"] <= proof["receipt_count"]
                for name in row["new_receipt_names"]]
    if len(receipts) != proof["receipt_count"] or len(set(receipts)) != len(receipts):
        raise ValueError("Different verified receipt inventory")
    verified = {name: common["verified_receipt_sha256"][name] for name in sorted(receipts)}
    for name, checksum in proof.get("historical_receipt_hashes", {}).items():
        if name not in verified:
            raise ValueError("Historical receipt is absent from the verified inventory")
        verified[name] = checksum
    status["verified_receipt_sha256"] = verified
    status["identical_keys"] = common["identical_keys"][:proof["identical_key_count"]]
    order = roster["original_status_key_order"]
    if set(order) != set(status):
        raise ValueError("Original publication fields do not match")
    result = (json.dumps({key: status[key] for key in order}, indent=2, ensure_ascii=False) + "\n").encode()
    if len(result) != proof["original_bytes"] or sha(result) != proof["original_sha256"]:
        raise ValueError("Restored publication status differs from the signed original")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("status", type=Path)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, help="Write the verified JSON to a new file")
    args = parser.parse_args()
    data = restore(args.project, args.status)
    if args.out:
        with args.out.open("xb") as output:
            output.write(data)
    print(len(data), sha(data))
