"""Resume the natural R765 paid-64 checkpoint using all three immutable ZIP archives."""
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
from completed_artifact_prefetch_20261128 import REPO,emit,plain,receive,require,utc,verified_metadata
from completed_exact_paid_endpoint_prefetch_20261128 import file_sha,verify


OLD = Path("topics/visible-flex-new-mechanism/computations/r765-original-paid35-exact-checkpoint-20261129.json")
COMPUTATIONS = OLD.parent
REQUEST = COMPUTATIONS / "request-r765-paid64-durable-ranges-resume-20261129.json"
PROVIDER = COMPUTATIONS / "r765-paid64-complete-original-metadata-receipt-20261129.json"
SOURCE_RUN = 46242627796
SOURCE_HEAD = "c28f6e36382eefbd060b15448b0b7dfac5601087"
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
ARCHIVES = ((15306332523,86146728146,"0d77f937ffc1c99ae3a5256ad15b120f0063ced55dc1a7f9119dc5be1b039df0"),
            (15278898865,8513569761,"320747e22403835169f091197d208edcf827da0dc63c680d6f80fcc37a61d2d5"),
            (15276188258,7114742915,"49762b330eaf3dc254caf9002b50ab1b730b85ba0aea7c324f37911b8001c38e"))
Q = "906593e41ee63408e7c82ad236a712d2c6b7aa34ca8e0586f6ef0a077fc6a49b"


def items(path):
    raw = Path(path).read_bytes()
    manifest = json.loads(REQUEST.read_bytes())["source_sha256"]
    require(Path(path) == PROVIDER and hashlib.sha256(raw).hexdigest() == manifest[PROVIDER.as_posix()],
            "Different original paid-64 metadata.")
    original = json.loads(raw)["original"]
    old = json.loads(OLD.read_bytes())
    current = original["actual_state"]
    first = original["source"]
    require(original["complete"] and original["scientific_evaluations"] == original["old_log_requests"] == 0
            and (first["run_id"], first["job_id"], first["head_sha"], first["naturally_completed_at"])
            == (SOURCE_RUN,141287337706,SOURCE_HEAD,"2026-11-29T10:16:36Z"),
            "Different original R765 natural allocation.")
    spec = dict(first, endpoint="R765-paid64", strong_etag=original["strong_etag"],
                member_count=original["archive_members"], uncompressed_bytes=original["uncompressed_bytes"],
                directory_file=original["original_index_file"],
                ordered_names_sha256=original["complete_original_member_index_sha256"],
                original_documents=original["documents"], expected_events=original["all_original_events"],
                complete_original_rows=original["complete_original_rows"], active_operation=current["next_operation"],
                finished_phase_records=8, retained_q=current["retained_pair"])
    for key in ("input_identity", "scientific_source_count", "external_donors", "external_R760_receipt",
                "nested_first_R765", "science_reserve_bytes"):
        spec[key] = old[key]
    require(spec["retained_q"]["sha256"] == current["warm_pair_f64le_sha256"] == Q
            and current["accepted"] == 64 and original["paid53_cost_prefix"] == dict(bytes=23772672, sha256="ce462582ba128403f60f5e3b46ed7eb4ff7384ec3c2d76956dca751a7dd8c4e0", rows=60000)
            and current["iteration"] == 4 and current["retained_phase"] == .85 and spec["complete_original_rows"] > 60000
            and current["next_operation"] == {"run": str(SOURCE_RUN)+"-1", "kind": "tsqr_leaf",
                "key": [.85,5,1,{"dtype":"<f8","sha256":Q,"shape":[1832]},271284,278616]}, "Native continuation differs.")
    sources = [spec] + [json.loads(Path(d["metadata"]).read_bytes()) for d in spec["external_donors"]]
    rows = []
    for k, (source, pin) in enumerate(zip(sources, ARCHIVES, strict=True)):
        require((source["artifact_id"], source["artifact_bytes"], source["artifact_sha256"]) == pin,
                "Different immutable original ZIP.")
        for lo in range(0,pin[1],ranges.SPAN):
            rows.append((k,source,lo,min(lo+ranges.SPAN,pin[1])))
    require(len(rows) == 49 and all(v[0] == 0 for v in rows[:41]), "Different original segment count.")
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
                "Complete original 64-acceptance member inventory differs.")
        spec["input_identity_members"] = [n for n in names if n == "input-identity.json" or n.endswith("/input-identity.json")]


def reuse_donor_ranges(rows):
    """Move eight immutable old donor parts into their new positions in the byte stream."""
    with api("/actions/runs/"+str(RELAY_RUN)+"/artifacts?per_page=100") as response:
        collection = json.load(response)
    inventory = {a["id"]: a for a in collection["artifacts"]}
    activated = []
    root = Path("range-full")
    for new_index, (old_index, artifact_id, size, digest) in enumerate(PRIOR_PARTS, start=41):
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
        if old_data.stat().st_dev == root.stat().st_dev:
            old_data.replace(data)
        else:
            data.symlink_to(old_data.resolve())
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
    workspace = Path(os.environ["GITHUB_WORKSPACE"]).resolve()
    secondary = Path("/mnt")
    separate = (secondary.is_dir() and secondary.stat().st_dev != workspace.stat().st_dev
                and not secondary.is_symlink() and shutil.disk_usage(secondary).free >= donors + 5*2**30)
    hard = max(compressed,after) + 8*2**30 - (donors if separate else 0)
    target = hard + 10*2**30
    def free():
        return shutil.disk_usage(workspace).free

    before = free()
    released = []
    protected = [workspace, Path(os.environ["RUNNER_TEMP"]).resolve(), Path(sys.executable).resolve()]
    for label in ("/usr/local/lib/android/sdk", "/usr/share/dotnet", "/opt/ghc", "/usr/share/swift", "/opt/hostedtoolcache/CodeQL",
                  "/usr/local/.ghcup", "/usr/local/share/chromium", "/opt/google/chrome"):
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
    donor_path = workspace / "donor-parts"
    if separate:
        donor_path = secondary / ("r765-original-donors-" + os.environ["GITHUB_RUN_ID"] + "-" + os.environ["GITHUB_RUN_ATTEMPT"])
        require(not donor_path.exists() and not donor_path.is_symlink(), "Ambiguous new secondary donor directory.")
        if os.access(secondary,os.W_OK):
            donor_path.mkdir(mode=0o700,exist_ok=False)
        else:
            subprocess.run(["sudo","-n","/usr/bin/install","-d","-m","0700","-o",str(os.getuid()),
                            "-g",str(os.getgid()),"--",str(donor_path)],check=True)
        require(donor_path.stat().st_uid == os.getuid() and donor_path.resolve() == donor_path,
                "Unexpected temporary mounted donor workspace.")
        (workspace / "donor-parts").symlink_to(donor_path,target_is_directory=True)
    receipt = dict(before=before,actual_free=free(),minimum=hard,preferred=target,original_three_zip_bytes=compressed,
                   separate_donor_volume=separate,donor_directory=str(donor_path),
                   separate_free_bytes=shutil.disk_usage(donor_path).free if separate else None,
                   extracted_main_and_two_donor_bytes=after,released=released,scientific_evaluations=0)
    ranges.atomic(Path(os.environ["RUNNER_TEMP"])/"r76564-disk.json",receipt)
    emit(receipt)
    require(receipt["actual_free"] >= hard, "Insufficient space for all original paid data and six GiB scientific reserve.")


def actual_metadata_member(path):
    doc=json.loads(Path(path).read_bytes())
    source=doc['metadata_source']
    zip_path=Path(os.environ['RUNNER_TEMP'])/'r76564-complete-original-metadata.zip'
    transport=receive(source,zip_path)
    with zipfile.ZipFile(zip_path) as archive:
        names=[n for n in archive.namelist() if n.rsplit('/',1)[-1]=='metadata-receipt.json']
        require(len(names)==1,'Missing or ambiguous natural metadata receipt.')
        raw=archive.read(names[0])
    require(len(raw)==17931 and hashlib.sha256(raw).hexdigest()=='cad149f38dc52d04fbf265bd230abe9f556c99b13934877bef8c54e3736a64a2'
            and raw.endswith(b'\n') and json.loads(raw)==doc['original'],
            'Different actual paid-64 metadata receipt or its original fields.')
    return raw,transport


def restore(args):
    tick = time.monotonic()
    spec,sources,rows = items(args.metadata)
    root = Path(args.state)
    tmp = root.with_name(root.name+".restoring")
    require(not root.exists() and not tmp.exists(), "Scientific destination already exists.")
    actual_doc,metadata_debit = actual_metadata_member(args.metadata)
    providers = [ranges.retry("reconfirm completed original source",lambda s=s: verified_metadata(s)) for s in sources]
    relays = reuse_donor_ranges(rows)
    parts, proofs = local.open_sources(Path("range-full"),sources,rows)
    source_directory(spec,parts[0])
    layout = json.loads((Path(os.environ["RUNNER_TEMP"])/"r76564-disk.json").read_bytes())
    if layout["separate_donor_volume"]:
        auxiliary = Path(layout["donor_directory"])
        relocated = []
        outputs = []
        for donor in spec["external_donors"]:
            original = Path(donor["destination"])
            require(not original.exists() and not original.is_symlink(), "Different existing scientific donor.")
            dest = auxiliary / original.name
            relocated.append(dict(donor, destination=str(dest)))
            outputs.append((original,dest))
        physical_parts = [[(a,b,path.resolve(strict=True)) for a,b,path in group] for group in parts[1:]]
        local.donors_on_disk(dict(spec,external_donors=relocated),physical_parts)
        for original,dest in outputs:
            original.symlink_to(dest)
    else:
        local.donors_on_disk(spec,parts[1:])
    reception = local.restore(tmp,spec,parts[0])
    # The pinned original continuation SHA authenticates its line index as well.
    native = (tmp/"continuation.json").read_bytes()
    require(hashlib.sha256(native).hexdigest() == spec["original_documents"]["continuation.json"]["sha256"],
            "Different original control-flow document.")
    frontier = json.loads(native)
    spec["state_frontier"] = [64,8,4,frontier["line"],5]
    checked = verify(tmp,spec)
    with (tmp/"cost.jsonl").open("rb") as stream:
        events = Counter(json.loads(line)["event"] for line in stream)
    require(dict(events) == spec["expected_events"] and sum(events.values()) == spec["complete_original_rows"] and events["failed"] >= 1,
            "Original cumulative fees differ.")
    prior = tmp/"transport"/"paid64-original-documents"
    prior.mkdir()
    (prior/"official-metadata-receipt.json").write_bytes(actual_doc)
    ranges.atomic(prior/"complete-metadata-ZIP-transport.json",metadata_debit)
    for name,pin in spec["original_documents"].items():
        dest = prior/("paid64-"+name)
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
                  runner_disk=json.loads((Path(os.environ["RUNNER_TEMP"])/"r76564-disk.json").read_bytes()),
                  exact_native_verification=checked,
                  complete_cost_events=dict(events),received=reception,scientific_evaluations=0,old_log_requests=0,
                  administrative_seconds=time.monotonic()-tick,transport_complete=True)
    ranges.atomic(tmp/"transport"/(sid+"-paid64-original-ranges.json"),report)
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
        ranges.name = lambda index: "r76564-full-"+os.environ["GITHUB_RUN_ID"]+"-"+str(index)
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
