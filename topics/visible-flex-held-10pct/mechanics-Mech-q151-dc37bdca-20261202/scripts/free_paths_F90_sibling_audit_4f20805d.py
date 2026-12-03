"""Audit the sibling F90 ZIP against the published local frozen-path JSON.gz."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def max_sample_delta(left, right):
    worst = 0.0
    for l_seg, r_seg in zip(left, right, strict=True):
        for l_row, r_row in zip(l_seg, r_seg, strict=True):
            for x, y in zip(l_row, r_row, strict=True):
                worst = max(worst, abs(x - y))
    return worst


def audit(archive_path, local_path):
    archive_sha = sha_file(archive_path)
    if archive_sha != "77193286bd581f3d6bc83538d0d01cdea8af0e8cf464de0e02cbd1d8dd721640":
        raise ValueError("Unexpected cloud ZIP")
    local_bytes = local_path.read_bytes()
    if local_bytes.startswith(b"\x1f\x8b"):
        local_bytes = gzip.decompress(local_bytes)
    local_sha = sha(local_bytes)
    if local_sha != "8b54ed5c682345e0ce69958634836b221b84222c9744acec9fae6cd5bee2d65b":
        raise ValueError("Unexpected local evaluation")
    local = json.loads(local_bytes)
    rows, checked_names, equal_members = [], set(), 0
    with zipfile.ZipFile(archive_path) as archive:
        cloud_bytes = archive.read("feasible_path.json")
        cloud_sha = sha(cloud_bytes)
        if cloud_sha != "7966fbccf8b3b52b1cf7b0bd0349b6d5ac171e59175ae76a4bf4d8559dc4025d":
            raise ValueError("Unexpected cloud evaluation")
        cloud = json.loads(cloud_bytes)
        for left, right in zip(cloud["levels"], local["levels"], strict=True):
            local_checksums = {entry["path"]: entry["sha256"] for entry in right["area_min_squared_npz"]}
            if left["grid"] != right["grid"]:
                raise ValueError("Different grid")
            for entry in left["area_min_squared_npz"]:
                name = entry["path"]
                if PurePosixPath(name).name != name or name in checked_names:
                    raise ValueError("Invalid or duplicate member " + name)
                checked_names.add(name)
                member_sha = sha(archive.read(name))
                if entry["sha256"] != member_sha:
                    raise ValueError("Invalid cloud area payload " + name)
                equal_members += local_checksums.pop(name) == member_sha
            if local_checksums:
                raise ValueError("Unmatched local area blocks")
            x, y = left["segment_samples"], right["segment_samples"]
            shape = [len(x), len(x[0]), len(x[0][0])]
            if shape != [25, 17, 4]:
                raise ValueError("Unexpected segment grid")
            rows.append({"grid": left["grid"], "segments_nodes_components": shape,
                         "max_abs_sample_difference_J": max_sample_delta(x, y),
                         "temporal_bounds_equal": left["temporal"] == right["temporal"],
                         "M2_bounds_equal": left["absolute_d2E_dt2_bound_J"] == right["absolute_d2E_dt2_bound_J"],
                         "minimum_area_ratios_equal": left["min_area_ratio_per_segment"] == right["min_area_ratio_per_segment"]})
        if set(archive.namelist()) != checked_names | {"feasible_path.json"} or len(archive.namelist()) != len(checked_names) + 1:
            raise ValueError("Unaccounted or duplicate ZIP member")
    keys = ["ordinal", "index", "parent", "npz_sha256", "x_sha256"]
    states = list(zip(cloud["source"]["states"], local["source"]["states"], strict=True))
    same = all(all(l[k] == r[k] for k in keys) for l, r in states)
    if len(states) != 25 or len(checked_names) != 186 or not same:
        raise ValueError("Unexpected parent or area-block identity")
    def worker(item):
        return item["source"]["reader_provenance"]["script_sha256"]["amplitude_feasible_path_4f20805d.py"]
    return {
        "schema": "q151-F90-sibling-fixed-field-audit-v2",
        "cloud_run": 46987557311, "cloud_attempt": 1, "cloud_job": 143871958059,
        "cloud_source_commit": "95d06d11185b4ee47606d0374b18ce6e6ad624c6",
        "cloud_artifact_id": 15667959452, "cloud_artifact_sha256": archive_sha,
        "cloud_json_sha256": cloud_sha, "local_json_sha256": local_sha,
        "cloud_reader_sha256": worker(cloud), "local_reader_sha256": worker(local),
        "source_parent_receipt_sha256": cloud["source"]["source_run_receipt_sha256"],
        "signed_parent_count": len(states), "signed_parent_chain_and_coefficients_equal": same,
        "cloud_area_block_hashes_verified": len(checked_names), "area_blocks_matching_local_manifest": equal_members,
        "comparison_dictionaries_equal": cloud["comparison"] == local["comparison"], "levels": rows,
        "cloud_job_steps": {"solve": "success", "upload": "success", "assemble_receipt": "success", "publish_receipt": "failure"},
        "scope": "Two evaluations of the same 25 saved parents. Compare raw energy and derivative samples and continuous-t bounds; retain the original spatial gates."
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--local", type=Path, required=True, help="F90_fixed_path_4f20805d.json.gz or its uncompressed local JSON")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.write_text(json.dumps(audit(args.archive, args.local), indent=2) + "\n")
