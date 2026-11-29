"""Resume the natural R765 paid-53 checkpoint using all three immutable ZIP archives."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import zipfile

from r754_ranged_zip import api
import completed_r760_paid64_transport_ranges_20261129 as ranges
import completed_r760_paid64_ranges_to_original_state_20261129 as local
from completed_artifact_prefetch_20261128 import REPO,emit,plain,require,utc,verified_metadata
from completed_exact_paid_endpoint_prefetch_20261128 import file_sha,verify


OLD = Path("topics/visible-flex-new-mechanism/computations/r765-original-paid35-exact-checkpoint-20261129.json")
COMPUTATIONS = OLD.parent
REQUEST = COMPUTATIONS / "request-r765-paid53-durable-ranges-resume-20261129.json"
PROVIDER = COMPUTATIONS / "r765-paid53-complete-original-metadata-receipt-20261129.json"
RELAY_RUN = 46230233804
RELAY_HEAD = "0186d7e53e5f49f47e69e4cc5ba7572c7896aa97"
PRIOR_PARTS = (
    (27, 15298751222, 2147493236, "1c3e59319669855143974a1384a816f3a89e1d7cc93264dec54e7356d289cd4a"),
    (28, 15298516266, 2147493245, "89681c9deaef82c03e2c37dea10ad65273567596e59f36c1a3aaf73477d0da63"),
    (29, 15297868667, 2147493245, "92ea911da338d50f50437d5ca5cff6ac1ca3b5bb18d5a9e7f1cd2dbcaacde44a"),
    (30, 15297822432, 2071128146, "22311cbc71b24928fde6abeb97f39b7f1ddd0ea40ce4be91b9f2c80657ddcc1d"),
    (31, 15298910987, 2147493236, "b6c63a875a4d7470e5ab94a36d8f245c29fdfe8595b0add1ad354c81ce79537c"),
    (32, 15298232493, 2147493245, "9072a18624496b65c36b10f6db41795487a1d780d958202dbbd0fe023d696973"),
    (33, 15298106830, 2147493245, "49b720252d08e3bfe994ef5d6e0889530c4bf20e6478acd2b66eb55e5721a783"),
    (34, 15297759435, 672295738, "df9bc0e6f0c1f357e8b1cc37c3ab32b0ae254bd1479219da130d37c53354b110"),
)
ARCHIVES = ((15299909298,70983511492,"92b979199d31b5651eab6f69e34b9f28b81e4109976f9f4d27591575ea758797"),
            (15278898865,8513569761,"320747e22403835169f091197d208edcf827da0dc63c680d6f80fcc37a61d2d5"),
            (15276188258,7114742915,"49762b330eaf3dc254caf9002b50ab1b730b85ba0aea7c324f37911b8001c38e"))
Q = "f980fcab83bc46ba62aa0500a43660db643bd0d0d150de8ffe27174ce0ca729b"


def items(path):
    raw = Path(path).read_bytes()
    manifest = json.loads(REQUEST.read_bytes())["source_sha256"]
    require(Path(path) == PROVIDER and hashlib.sha256(raw).hexdigest() == manifest[PROVIDER.as_posix()],
            "Different original paid-53 metadata.")
    original = json.loads(raw)["original"]
    old = json.loads(OLD.read_bytes())
    current = original["actual_state"]
    first = original["source"]
    require(original["complete"] and original["scientific_evaluations"] == original["old_log_requests"] == 0
            and (first["run_id"], first["job_id"], first["head_sha"], first["naturally_completed_at"])
            == (RELAY_RUN,141251038220,RELAY_HEAD,"2026-11-29T07:29:58Z"),
            "Different original R765 natural allocation.")
    spec = dict(first, endpoint="R765-paid53", strong_etag=original["strong_etag"],
                member_count=original["archive_members"], uncompressed_bytes=original["uncompressed_bytes"],
                directory_file=original["original_index_file"],
                ordered_names_sha256=original["complete_original_member_index_sha256"],
                original_documents=original["documents"], expected_events=original["all_original_events"],
                complete_original_rows=original["complete_original_rows"], active_operation=current["next_operation"],
                state_frontier=[53,7,1,0,5], finished_phase_records=7, retained_q=current["retained_pair"])
    for key in ("input_identity", "scientific_source_count", "external_donors", "external_R760_receipt",
                "nested_first_R765", "science_reserve_bytes"):
        spec[key] = old[key]
    require(spec["retained_q"]["sha256"] == current["warm_pair_f64le_sha256"] == Q
            and current["accepted"] == 53 and spec["complete_original_rows"] == 60000
            and current["next_operation"] == {"run": str(RELAY_RUN)+"-1", "kind": "tsqr_leaf",
                "key": [.65,5,1,{"dtype":"<f8","sha256":Q,"shape":[1832]},109980,117312]}, "Native continuation differs.")
    sources = [spec] + [json.loads(Path(d["metadata"]).read_bytes()) for d in spec["external_donors"]]
    rows = []
    for k, (source, pin) in enumerate(zip(sources, ARCHIVES, strict=True)):
        require((source["artifact_id"], source["artifact_bytes"], source["artifact_sha256"]) == pin,
                "Different immutable original ZIP.")
        for lo in range(0,pin[1],ranges.SPAN):
            rows.append((k,source,lo,min(lo+ranges.SPAN,pin[1])))
    require(len(rows) == 42 and all(v[0] == 0 for v in rows[:34]), "Different original segment count.")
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
                "Complete original 53-acceptance member inventory differs.")
        spec["input_identity_members"] = [n for n in names if n == "input-identity.json" or n.endswith("/input-identity.json")]


def reuse_donor_ranges(rows):
    """Move eight immutable old donor parts into their new positions in the byte stream."""
    with api("/actions/runs/"+str(RELAY_RUN)+"/artifacts?per_page=100") as response:
        collection = json.load(response)
    inventory = {a["id"]: a for a in collection["artifacts"]}
    activated = []
    root = Path("range-full")
    for new_index, (old_index, artifact_id, size, digest) in enumerate(PRIOR_PARTS, start=34):
        source_index, source, start, stop = rows[new_index]
        entry = inventory[artifact_id]
        name = "r76544-full-"+str(RELAY_RUN)+"-"+str(old_index)
        require(source_index in (1,2) and entry["name"] == name and not entry["expired"]
                and entry["size_in_bytes"] == size and entry["digest"] == "sha256:"+digest
                and entry["workflow_run"]["id"] == RELAY_RUN and entry["workflow_run"]["head_sha"] == RELAY_HEAD,
                "Different original donor relay.")
        old_data, old_metadata = ranges.paths(Path("donor-parts")/name, old_index)
        old_pin = ranges.identity(old_index,source,start,stop)
        old_doc, _, count = ranges.validate(old_data,old_metadata,old_pin,source.get("strong_etag"),complete=True)
        data, metadata = ranges.paths(root,new_index)
        require(not data.exists() and not metadata.exists(), "Duplicate donor relay.")
        new_pin = ranges.identity(new_index,source,start,stop)
        proof = dict(original_run=RELAY_RUN, previous_range=old_index, current_range=new_index,
                     prior_artifact=artifact_id, provider_zip_sha256=digest, provider_zip_bytes=size,
                     original_source=old_pin, downloaded_data_bytes=count,
                     verified_original_range_sha256=old_doc["committed_sha256"])
        # All original page digests, ETag and bytes survive the change in stream index.
        doc = dict(old_doc, source=new_pin, paid44_relay=proof)
        old_data.replace(data)
        ranges.atomic(metadata,doc)
        activated.append(proof)
    return activated


def reserve_on_runner(metadata):
    spec, sources, _ = items(metadata)
    require(os.environ.get("R765_RUNNER_ENVIRONMENT") == "github-hosted" and
            os.environ.get("RUNNER_OS") == "Linux", "This disk layout requires a disposable hosted Linux runner.")
    compressed = sum(s["artifact_bytes"] for s in sources)
    donors = sum(s["artifact_bytes"] for s in sources[1:])
    after = spec["uncompressed_bytes"] + donors
    hard = max(compressed,after) + 8*2**30
    target = hard + 10*2**30
    workspace = Path(os.environ["GITHUB_WORKSPACE"]).resolve()
    def free():
        return shutil.disk_usage(workspace).free

    before = free()
    released = []
    protected = [workspace, Path(os.environ["RUNNER_TEMP"]).resolve(), Path(sys.executable).resolve()]
    for label in ("/usr/local/lib/android/sdk", "/usr/share/dotnet", "/opt/ghc", "/usr/share/swift"):
        if free() >= target:
            break
        path = Path(label)
        if not path.is_dir() or path.is_symlink() or path.resolve() != path:
            continue
        require(all(path != a and path not in a.parents and a not in path.parents for a in protected),
                "Runner tool path overlaps scientific checkout or runtime.")
        prior = free()
        subprocess.run(["sudo","-n","/usr/bin/rm","-r","--one-file-system","--",label],check=True)
        released.append(dict(hosted_image_package=label,previous_free=prior,remaining_free=free()))
    receipt = dict(before=before,actual_free=free(),minimum=hard,preferred=target,original_three_zip_bytes=compressed,
                   extracted_main_and_two_donor_bytes=after,released=released,scientific_evaluations=0)
    ranges.atomic(Path(os.environ["RUNNER_TEMP"])/"r76553-disk.json",receipt)
    emit(receipt)
    require(receipt["actual_free"] >= hard, "Insufficient space for all original paid data and six GiB scientific reserve.")


def restore(args):
    tick = time.monotonic()
    spec,sources,rows = items(args.metadata)
    root = Path(args.state)
    tmp = root.with_name(root.name+".restoring")
    require(not root.exists() and not tmp.exists(), "Scientific destination already exists.")
    providers = [ranges.retry("reconfirm completed original source",lambda s=s: verified_metadata(s)) for s in sources]
    relays = reuse_donor_ranges(rows)
    parts, proofs = local.open_sources(Path("range-full"),sources,rows)
    source_directory(spec,parts[0])
    local.donors_on_disk(spec,parts[1:])
    reception = local.restore(tmp,spec,parts[0])
    checked = verify(tmp,spec)
    with (tmp/"cost.jsonl").open("rb") as stream:
        events = Counter(json.loads(line)["event"] for line in stream)
    require(dict(events) == spec["expected_events"] and events == {"start":30000,"saved":29999,"failed":1},
            "Original cumulative fees differ.")
    prior = tmp/"transport"/"paid53-original-documents"
    prior.mkdir()
    for name,pin in spec["original_documents"].items():
        dest = prior/("paid53-"+name)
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
                  complete_directory=spec["directory_file"], prior_durable_donor_artifacts=relays,
                  runner_disk=json.loads((Path(os.environ["RUNNER_TEMP"])/"r76553-disk.json").read_bytes()),
                  exact_native_verification=checked,
                  complete_cost_events=dict(events),received=reception,scientific_evaluations=0,old_log_requests=0,
                  administrative_seconds=time.monotonic()-tick,transport_complete=True)
    ranges.atomic(tmp/"transport"/(sid+"-paid53-original-ranges.json"),report)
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
        ranges.name = lambda index: "r76553-full-"+os.environ["GITHUB_RUN_ID"]+"-"+str(index)
        ranges.main()
        return
    if mode == "room":
        parser = argparse.ArgumentParser()
        parser.add_argument("--metadata", required=True)
        reserve_on_runner(parser.parse_args().metadata)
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
