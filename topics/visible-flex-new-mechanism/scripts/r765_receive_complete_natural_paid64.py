"""Index the complete R765 paid-64 ZIP directory and preserve the exact natural state and all cost events."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import struct
import time
import zipfile

from r754_ranged_zip import RangedArchive, REPO, api


SPEC = dict(label="r765-paid64", run_id=46242627796, job_id=141287337706,
            head_sha="c28f6e36382eefbd060b15448b0b7dfac5601087",
            naturally_completed_at="2026-11-29T10:16:36Z", expected_conclusion="success",
            artifact_id=15306332523, artifact_bytes=86146728146,
            artifact_sha256="0d77f937ffc1c99ae3a5256ad15b120f0063ced55dc1a7f9119dc5be1b039df0")
ROOTS = ("terminal.json", "continuation.json", "input-identity.json", "source-identity.json", "cost.jsonl")
PARENT_BYTES = 16981951
PARENT_SHA = "7891f221f6f29fb8cabe5360e1cddadb8543eb68ac5482936db272b8b6498f19"
FINAL_SHA = "6f8c714bfe42bae1029d94968627b25cf4077c5f037500063d27096d6f86b4c7"
Q_SHA = "906593e41ee63408e7c82ad236a712d2c6b7aa34ca8e0586f6ef0a077fc6a49b"
PAID44_BYTES = 20086052
PAID44_SHA = "75668cca8b0d853d940f5ebf9a29a90bea9d48cff859ff6dddd456e60d5f899d"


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
    check(terminal_raw.endswith(b"\n") and len(terminal_raw[:-1]) == 109105
          and sha(terminal_raw[:-1]) == FINAL_SHA, "Native terminal differs from the original published literal.")
    check(sha(plain(inp).encode()) == term["input_identity"] == "9b2ffd51964a7d518767407659168150a9d7fb9d43b72cfe292bb41564e6a605",
          "Native input identity mismatch.")
    check(source == term["seed_identity"] and term["run"] == "46242627796-1" and term["error"] is None,
          "Different physical material or allocation.")
    paired = term["retained_paired_field"]
    check([cur[k] for k in ("accepted", "phase_index", "degree", "iteration", "line")] == [64, 8, 5, 4, term["next_backtrack"]]
          and cur["current"] == paired and len(cur["records"]) == term["finished_phase_records"] == 8,
          "Different actual continuation or retained paired field.")
    check(term["accepted"]==64 and term["phase_index"]==8 and term["next_iteration"]==4 and
          term["reason"]=="next unpaid scientific operation deferred at the requested wall clock",
          "Different natural endpoint category or continuation index.")
    check(cur["q"] == term["warm_q_for_next_operation"] and cur["current_q"] == term["retained_q_values"]
          and q_id(cur["current_q"]) == paired["q"]["sha256"] == Q_SHA,
          "Different retained or warm actual controls.")
    op = term["active_operation"]
    check(op == {"run": term["run"], "kind": "tsqr_leaf", "key": [
        0.85, 5, 1, {"dtype": "<f8", "shape": [1832], "sha256": Q_SHA}, 271284, 278616]},
        "Different first unpaid full Householder leaf.")
    acc=term["all_archived_cost"]
    check(acc["r765_complete_augmented_operator"]["saved"]>=62 and acc["tsqr_svd"]["saved"]>=61
          and acc["original_R760_operators"]["summed_full_physical_columns"]>=98052
          and acc["full_sparse_jacobian"]["saved"]>=59, "Different retained complete operators or spectra.")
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
    newer=raw[:PAID44_BYTES]
    check(len(raw)>PAID44_BYTES and sha(newer)==PAID44_SHA and newer.endswith(b"\n")
          and newer.count(b"\n")==50572, "Literal complete paid-44 fee prefix mismatch.")
    paid53 = raw[:23772672]
    check(len(raw) > len(paid53) and paid53.endswith(b"\n") and paid53.count(b"\n") == 60000
          and sha(paid53) == "ce462582ba128403f60f5e3b46ed7eb4ff7384ec3c2d76956dca751a7dd8c4e0", "Literal complete original paid-53 full fee prefix mismatch.")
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
                paid44_prefix=dict(bytes=PAID44_BYTES,sha256=PAID44_SHA,rows=50572),
                paid53_prefix=dict(bytes=23772672,sha256="ce462582ba128403f60f5e3b46ed7eb4ff7384ec3c2d76956dca751a7dd8c4e0",rows=60000),
                new_rows_after_prefix=rows-60000, raw_cost_sha256=sha(raw))


def main():
    check(os.environ.get("GITHUB_ACTIONS") == "true" and os.environ.get("GITHUB_REPOSITORY", "").lower() == REPO.lower(),
          "Public completed-artifact access only.")
    started = time.monotonic()
    out = Path(os.environ["RUNNER_TEMP"]) / "r765-paid64-metadata"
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
        receipt["paid44_cost_prefix"] = costs["paid44_prefix"]
        receipt["paid53_cost_prefix"] = costs["paid53_prefix"]
        receipt["cost_group_file"] = dict(name=details.name, bytes=details.stat().st_size, sha256=sha(details.read_bytes()))
        receipt["complete"] = True
    except Exception as exc:
        receipt["error_type"] = type(exc).__name__
        raise
    finally:
        receipt["administrative_seconds"] = time.monotonic() - started
        (out / "metadata-receipt.json").write_text(plain(receipt) + "\n")
        print("R765_PAID64_ORIGINAL_METADATA", plain(receipt), flush=True)


if __name__ == "__main__":
    main()
