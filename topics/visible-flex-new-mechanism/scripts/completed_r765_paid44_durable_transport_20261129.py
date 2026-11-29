"""Resume the natural R765 paid-44 checkpoint using all three immutable ZIP archives."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import time
import zipfile

import completed_r760_paid64_transport_ranges_20261129 as ranges
import completed_r760_paid64_ranges_to_original_state_20261129 as local
from completed_artifact_prefetch_20261128 import REPO,emit,plain,require,utc,verified_metadata
from completed_exact_paid_endpoint_prefetch_20261128 import file_sha,verify


OLD = Path("topics/visible-flex-new-mechanism/computations/r765-original-paid35-exact-checkpoint-20261129.json")
PROVIDER_SHA = "52b19fa36983a5119610d3f386543c6f2d702ebeea56dd58b95993aa244b4b8f"
ARCHIVES = ((15296531287,56175801386,"146655c4f46ec4edaaccaa5946164e9faf21504cc94cd0c50c14cb8abcc51ad2"),
            (15278898865,8513569761,"320747e22403835169f091197d208edcf827da0dc63c680d6f80fcc37a61d2d5"),
            (15276188258,7114742915,"49762b330eaf3dc254caf9002b50ab1b730b85ba0aea7c324f37911b8001c38e"))
Q = "e63bf5a07c68f8fa6e22573d76ac9ba79ab426cd63f721f70a2e66da417e754c"


def items(path):
    raw = Path(path).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == PROVIDER_SHA, "Different original paid-44 metadata.")
    original = json.loads(raw)["original"]
    old = json.loads(OLD.read_bytes())
    current = original["actual_state"]
    first = original["source"]
    require(original["complete"] and original["scientific_evaluations"] == original["old_log_requests"] == 0
            and (first["run_id"], first["job_id"], first["head_sha"], first["naturally_completed_at"])
            == (46221359101,141216562572,"d580aec280d7edd6198b476bd4d04c1a861f8c3e","2026-11-29T05:00:40Z"),
            "Different original R765 natural allocation.")
    spec = dict(first, endpoint="R765-paid44", strong_etag=original["strong_etag"],
                member_count=original["archive_members"], uncompressed_bytes=original["uncompressed_bytes"],
                directory_file=original["original_index_file"],
                ordered_names_sha256=original["complete_original_member_index_sha256"],
                original_documents=original["documents"], expected_events=original["all_original_events"],
                complete_original_rows=original["complete_original_rows"], active_operation=current["next_operation"],
                state_frontier=[44,5,8,0,5], finished_phase_records=5, retained_q=current["retained_pair"])
    for key in ("input_identity", "scientific_source_count", "external_donors", "external_R760_receipt",
                "nested_first_R765", "science_reserve_bytes"):
        spec[key] = old[key]
    require(spec["retained_q"]["sha256"] == current["warm_pair_f64le_sha256"] == Q
            and current["accepted"] == 44 and spec["member_count"] == 24867
            and spec["complete_original_rows"] == 50572, "Native continuation differs.")
    sources = [spec] + [json.loads(Path(d["metadata"]).read_bytes()) for d in spec["external_donors"]]
    rows = []
    for k, (source, pin) in enumerate(zip(sources, ARCHIVES, strict=True)):
        require((source["artifact_id"], source["artifact_bytes"], source["artifact_sha256"]) == pin,
                "Different immutable original ZIP.")
        for lo in range(0,pin[1],ranges.SPAN):
            rows.append((k,source,lo,min(lo+ranges.SPAN,pin[1])))
    require(len(rows) == 35, "Different original segment count.")
    return spec,sources,rows


def source_directory(spec, parts):
    # The metadata job used these exact central-directory fields and the original directory order.
    with local.LocalRanges(parts) as rd, zipfile.ZipFile(rd) as ar:
        infos = ar.infolist()
        names = [i.filename for i in infos]
        dig = hashlib.sha256()
        size = 0
        for i in infos:
            row = dict(name=i.filename, bytes=i.file_size, compressed_bytes=i.compress_size, crc32=i.CRC,
                       local_header_offset=i.header_offset, compression=i.compress_type, flags=i.flag_bits)
            data = (plain(row)+"\n").encode()
            dig.update(data)
            size += len(data)
        pin = spec["directory_file"]
        require(size == pin["bytes"] and dig.hexdigest() == pin["sha256"]
                and hashlib.sha256(plain(names).encode()).hexdigest() == spec["ordered_names_sha256"],
                "Complete original 24,867-member inventory differs.")
        spec["input_identity_members"] = [n for n in names if n == "input-identity.json" or n.endswith("/input-identity.json")]


def restore(args):
    tick = time.monotonic()
    spec,sources,rows = items(args.metadata)
    root = Path(args.state)
    tmp = root.with_name(root.name+".restoring")
    require(not root.exists() and not tmp.exists(), "Scientific destination already exists.")
    providers = [ranges.retry("reconfirm completed original source",lambda s=s: verified_metadata(s)) for s in sources]
    parts, proofs = local.open_sources(Path("range-full"),sources,rows)
    source_directory(spec,parts[0])
    local.donors_on_disk(spec,parts[1:])
    reception = local.restore(tmp,spec,parts[0])
    checked = verify(tmp,spec)
    with (tmp/"cost.jsonl").open("rb") as stream:
        events = Counter(json.loads(line)["event"] for line in stream)
    require(dict(events) == spec["expected_events"] and events == {"start":25286,"saved":25285,"failed":1},
            "Original cumulative fees differ.")
    prior = tmp/"transport"/"paid44-original-documents"
    prior.mkdir()
    for name,pin in spec["original_documents"].items():
        dest = prior/("paid44-"+name)
        shutil.copyfile(tmp/name,dest)
        require(dest.stat().st_size == pin["bytes"] and file_sha(dest) == pin["sha256"], "Original receipt changed.")
    raw = (tmp/"transport"/"immutable-R760-donor.json").read_bytes()
    identity = json.loads((tmp/"input-identity.json").read_bytes())
    require(json.loads(raw) == identity["settings"]["paired_R760_donor"], "Different external R760 material.")
    with Path(spec["external_R760_receipt"]).open("xb") as f:
        f.write(raw)
    sid = os.environ["GITHUB_RUN_ID"]+"-"+os.environ["GITHUB_RUN_ATTEMPT"]
    report = dict(consumer_run=sid,source_run=spec["run_id"],completed_at=utc(),providers=providers,
                  full_original_zip_sha256=[s["artifact_sha256"] for s in sources], checkpoints=proofs,
                  complete_directory=spec["directory_file"], exact_native_verification=checked,
                  complete_cost_events=dict(events),received=reception,scientific_evaluations=0,old_log_requests=0,
                  administrative_seconds=time.monotonic()-tick,transport_complete=True)
    ranges.atomic(tmp/"transport"/(sid+"-paid44-original-ranges.json"),report)
    tmp.replace(root)
    emit(dict(consumer=sid,verified_members=spec["member_count"],cost_events=dict(events),ranges=len(rows),
              administrative_seconds=report["administrative_seconds"],transport_complete=True,scientific_evaluations=0))


def main():
    require(os.environ.get("GITHUB_ACTIONS") == "true" and os.environ.get("GITHUB_REPOSITORY","").lower() == REPO.lower(),
            "Public completed-input transport only.")
    mode = sys.argv.pop(1)
    if mode == "segment":
        # The frozen byte receiver has two allocation-specific module callbacks.
        # Rebind them for this administrative process, preserving its page/ETag/retry/resume implementation.
        ranges.items = items
        ranges.name = lambda index: "r76544-full-"+os.environ["GITHUB_RUN_ID"]+"-"+str(index)
        ranges.main()
        return
    require(mode == "restore", "Unknown transport operation.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--metadata", required=True)
    parser.add_argument("--state", required=True)
    restore(parser.parse_args())


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        emit(dict(transport_complete=False, scientific_evaluations=0, error_type=type(exc).__name__,
                  safe_reason=str(exc) if type(exc) in (ValueError,OSError) else "original byte transport interrupted"))
        raise SystemExit(2) from None
