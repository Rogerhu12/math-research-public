"""Restore an original q151 publication status using its permanent proof in Git."""
import argparse
import hashlib
import json
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def restore(status_path, project):
    compact = json.loads(status_path.read_bytes())
    proof = compact.pop("shared_unchanged_proof")
    source = (project / proof["path"]).resolve()
    source.relative_to((project / "results" / "runs").resolve())
    data = source.read_bytes()
    if digest(data) != proof["sha256"]:
        raise ValueError(f"Shared publication status differs: {source}")
    original_source = json.loads(data)
    for key in ("verified_receipt_sha256", "identical_keys"):
        compact[key] = original_source[key]
        if len(compact[key]) != proof["counts"][key]:
            raise ValueError(f"Shared proof has an unexpected count for {key}")
    if set(proof["original_keys"]) != set(compact):
        raise ValueError("Publication fields differ from the original record")
    original = {key: compact[key] for key in proof["original_keys"]}
    data = (json.dumps(original, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    if len(data) != proof["original_bytes"] or digest(data) != proof["original_sha256"]:
        raise ValueError("Restored publication bytes differ from the original")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("status", type=Path)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, help="Write the verified original JSON to a new file")
    args = parser.parse_args()
    data = restore(args.status, args.project.resolve())
    if args.out is not None:
        with args.out.open("xb") as output:
            output.write(data)
    print(f"{len(data)} bytes  {digest(data)}  {args.status}")


if __name__ == "__main__":
    main()
