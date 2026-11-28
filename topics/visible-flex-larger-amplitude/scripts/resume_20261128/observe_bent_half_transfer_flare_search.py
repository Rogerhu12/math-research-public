#!/usr/bin/env python3
"""Publish the three R793 closed fields, all original stages, physical transfer tables and terminal reports."""
import argparse
from pathlib import Path

import observe_run48_readme_publications as observer


original_documents = observer.scientific_documents


def transfer_documents(value, note):
    records, documents = original_documents(value, note)
    output_root = Path(value["command"][-1])
    for path in sorted(output_root.glob("stage-*-transfer.json")):
        file_identity, data = observer.scalar_packet(path)
        key = path.stem
        records[key] = {"file": file_identity}
        if data is not None:
            public_path = note[:-5] + "-" + path.name
            records[key]["public_path"] = public_path
            documents[public_path] = data
        else:
            records[key]["scope"] = "Whole runner transfer identity above public text limit."
    for directory in ("free-rims", "spatial-rings"):
        index = output_root / directory / "closed-geometry-index.json"
        if not index.is_file():
            continue
        file_identity, data = observer.scalar_packet(index)
        key = directory + "-geometry"
        records[key] = {"file": file_identity}
        if data is None:
            records[key]["scope"] = "Whole runner index identity with all separate original stage documents retained."
        else:
            public_path = note[:-5] + "-" + key + ".json"
            records[key]["public_path"] = public_path
            documents[public_path] = data
    return records, documents


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--setup-conclusion", required=True)
    args = parser.parse_args()
    observer.scientific_documents = transfer_documents
    return observer.supervise(args.request, args.setup_conclusion)


if __name__ == "__main__":
    raise SystemExit(main())
