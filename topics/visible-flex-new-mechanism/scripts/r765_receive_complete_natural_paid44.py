"""Index the complete R765 paid-44 ZIP directory and preserve the exact natural state and all cost events."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import struct
import time
import zipfile

from r754_ranged_zip import RangedArchive, REPO, api


SPEC = dict(label="r765-paid44", run_id=46221359101, job_id=141216562572,
            head_sha="d580aec280d7edd6198b476bd4d04c1a861f8c3e",
            naturally_completed_at="2026-11-29T05:00:40Z", expected_conclusion="success",
            artifact_id=15296531287, artifact_bytes=56175801386,
            artifact_sha256="146655c4f46ec4edaaccaa5946164e9faf21504cc94cd0c50c14cb8abcc51ad2")
ROOTS = ("terminal.json", "continuation.json", "input-identity.json", "source-identity.json", "cost.jsonl")
PARENT_BYTES = 16981951
PARENT_SHA = "7891f221f6f29fb8cabe5360e1cddadb8543eb68ac5482936db272b8b6498f19"
FINAL_SHA = "f2fbdcc9df55f71acaf981c433da1584aca5c76b4c7168a6c3d83d28263ce29a"
Q_SHA = "e63bf5a07c68f8fa6e22573d76ac9ba79ab426cd63f721f70a2e66da417e754c"
PHYSICAL_SHA = "1c0e34f3f57131f9c2618a4ec1a5aacc4d66fc79e5bed0901b01bf51616fbd0f"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def plain(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def api_json(path):
    with api(path) as stream:
        return json.load(stream)


def closed():
    n = SPEC["run_id"]
    run = api_json(f"/actions/runs/{n}")
    jobs = api_json(f"/actions/runs/{n}/jobs?per_page=100")["jobs"]
    job, = (j for j in jobs if j["id"] == SPEC["job_id"])
    check(run["id"] == n and run["run_attempt"] == 1 and job["run_id"] == n, "Wrong allocation.")
    for obj in (run, job):
        check(obj["status"] == "completed" and obj["conclusion"] == "success"
              and obj["head_sha"] == SPEC["head_sha"], "Source is not the pinned naturally successful allocation.")
    check(job["completed_at"] == SPEC["naturally_completed_at"], "Wrong job endpoint.")
    return {"natural_job_completed_at": job["completed_at"], "natural_run_updated_at": run["updated_at"]}


def q_id(values):
    check(len(values) == 1832, "Incomplete paired parameter vector.")
    return sha(b"".join(struct.pack("<d", x) for x in values))


def state(terminal_raw, continuation_raw, input_raw, source_raw):
    term, cur, inp, source = map(json.loads, (terminal_raw, continuation_raw, input_raw, source_raw))
    check(terminal_raw.endswith(b"\n") and len(terminal_raw) == 107365
          and sha(terminal_raw[:-1]) == FINAL_SHA, "Native terminal differs from the original published literal.")
    check(sha(plain(inp).encode()) == term["input_identity"] == "9b2ffd51964a7d518767407659168150a9d7fb9d43b72cfe292bb41564e6a605",
          "Native input identity mismatch.")
    check(source == term["seed_identity"] and term["run"] == "46221359101-1" and term["error"] is None,
          "Different physical material or allocation.")
    paired = term["retained_paired_field"]
    check([cur[k] for k in ("accepted", "phase_index", "degree", "iteration", "line")] == [44, 5, 5, 8, 0]
          and cur["current"] == paired and len(cur["records"]) == term["finished_phase_records"] == 5,
          "Different actual continuation or retained paired field.")
    check(cur["q"] == term["warm_q_for_next_operation"] and cur["current_q"] == term["retained_q_values"]
          and q_id(cur["current_q"]) == paired["q"]["sha256"] == Q_SHA,
          "Different retained or warm actual controls.")
    op = term["active_operation"]
    check(op == {"run": term["run"], "kind": "r765_original_probe_channels", "key": [
        0.2, 5, 1, {"dtype": "<f8", "shape": [1752], "sha256": PHYSICAL_SHA}]},
        "Different first unpaid probe.")
    return dict(accepted=term["accepted"], next_operation=op,
                retained_pair=paired["q"], warm_pair_f64le_sha256=q_id(cur["q"]),
                retained_phase=paired["phase"], iteration=paired["iteration"],
                train_max=paired["train"]["max"], validation_max=paired["validation"]["max"],
                all_archived_cost=term["all_archived_cost"], this_allocation_counts=term["this_allocation_counts"],
                this_allocation_wall_seconds=term["this_allocation_wall_seconds"],
                this_allocation_archive_seconds=term["this_allocation_archive_seconds"],
                complete_physical=term["terminal_physical"]["status"],
                certified_all_phase_or_global_reach=term["certified_all_phase_or_global_reach"],
                completed_pose_index=term["completed_pose_index"])


def cost_rows(raw):
    prefix = raw[:PARENT_BYTES]
    check(len(raw) > PARENT_BYTES and sha(prefix) == PARENT_SHA and prefix.endswith(b"\n")
          and prefix.count(b"\n") == 42686, "Literal paid-35 cumulative cost prefix mismatch.")
    groups = {}
    event_counts = {}
    rows = 0
    for line in raw.splitlines():
        event = json.loads(line)
        run_name = str(event.get("run", event.get("run_id", "unspecified")))
        kind = str(event.get("kind", event.get("unit", "unspecified")))
        name = str(event["event"])
        item = groups.setdefault(run_name, {}).setdefault(kind, {}).setdefault(name, {"rows": 0, "totals": {}})
        item["rows"] += 1
        event_counts[name] = event_counts.get(name, 0) + 1
        for k, v in event.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool) and any(
                    word in k.lower() for word in ("seconds", "duration", "bytes", "wall")):
                item["totals"][k] = item["totals"].get(k, 0) + v
        rows += 1
    return dict(rows=rows, events=event_counts, by_original_run_kind_event=groups,
                paid35_prefix=dict(bytes=PARENT_BYTES, sha256=PARENT_SHA, rows=42686),
                new_rows_after_prefix=rows-42686, raw_cost_sha256=sha(raw))


def main():
    check(os.environ.get("GITHUB_ACTIONS") == "true" and os.environ.get("GITHUB_REPOSITORY", "").lower() == REPO.lower(),
          "Public completed-artifact access only.")
    started = time.monotonic()
    out = Path(os.environ["RUNNER_TEMP"]) / "r765-paid44-metadata"
    out.mkdir()
    receipt = dict(source=SPEC, scientific_evaluations=0, old_log_requests=0, complete=False,
                   full_zip_sha256_recomputed=False, documents={})
    try:
        receipt.update(closed())
        with RangedArchive(SPEC, authenticated=True) as rd, zipfile.ZipFile(rd) as ar:
            infos = ar.infolist()
            names = [i.filename for i in infos]
            check(len(names) == len(set(names)) and set(ROOTS) <= set(names), "Incomplete or ambiguous directory.")
            idx = out / "complete-original-member-index.jsonl"
            with idx.open("xb") as fp:
                for i in infos:
                    path = PurePosixPath(i.filename)
                    check(not path.is_absolute() and ".." not in path.parts and "\\" not in i.filename
                          and not stat.S_ISLNK(i.external_attr >> 16), "Unsafe original member.")
                    fp.write((plain(dict(name=i.filename, bytes=i.file_size, compressed_bytes=i.compress_size,
                                         crc32=i.CRC, local_header_offset=i.header_offset,
                                         compression=i.compress_type, flags=i.flag_bits)) + "\n").encode())
            receipt.update(provider_digest_verified=True, provider=rd.provider,
                           archive_members=len(infos), uncompressed_bytes=sum(i.file_size for i in infos),
                           complete_original_member_index_sha256=sha(plain(names).encode()),
                           original_index_file=dict(name=idx.name, bytes=idx.stat().st_size, sha256=sha(idx.read_bytes())),
                           archive_root_science_documents=[n for n in names if "/" not in n and n.endswith((".json", ".jsonl"))])
            raw = {}
            for name in ROOTS:
                check(ar.getinfo(name).file_size < 512*2**20, "Unexpected metadata member size.")
                data = ar.read(name)
                raw[name] = data
                (out / name).write_bytes(data)
                receipt["documents"][name] = dict(member=name, bytes=len(data), sha256=sha(data))
            receipt.update(strong_etag=rd.etag, range_requests=rd.ranges, range_bytes=rd.bytes_received)
        receipt["actual_state"] = state(*(raw[n] for n in ROOTS[:4]))
        costs = cost_rows(raw["cost.jsonl"])
        details = out / "complete-original-cost-groups.json"
        details.write_text(plain(costs) + "\n")
        receipt["all_original_events"] = costs["events"]
        receipt["complete_original_rows"] = costs["rows"]
        receipt["paid35_cost_prefix"] = costs["paid35_prefix"]
        receipt["cost_group_file"] = dict(name=details.name, bytes=details.stat().st_size, sha256=sha(details.read_bytes()))
        receipt["complete"] = True
    except Exception as exc:
        receipt["error_type"] = type(exc).__name__
        raise
    finally:
        receipt["administrative_seconds"] = time.monotonic() - started
        (out / "metadata-receipt.json").write_text(plain(receipt) + "\n")
        print("R765_PAID44_ORIGINAL_METADATA", plain(receipt), flush=True)


if __name__ == "__main__":
    main()
