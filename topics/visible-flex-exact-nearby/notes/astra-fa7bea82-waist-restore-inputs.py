"""Restore the original public R200 inputs by read-only Git and authenticated donor bytes supplied as local files.

No numerical target is run. Call with --stage git before the two complete log files arrive.
"""
import argparse
import base64
import gzip
import hashlib
import json
import re
import subprocess
from pathlib import Path

TOP = "topics/visible-flex-exact-nearby/"
PIN = "35c012f749d84448a64ddfa8ac15a34e3fa7cd20"
PARENT = TOP + "notes/2026-11-28-true-root-trial-complete2677-inputs.json"
OWNER = TOP + "notes/2026-11-28-negative-signed-waists-inputs.json"
PARENT_SHA = "6b82d09170ed4ec780eccd0910cb69df98615390ef2f73237ed324d1e3f2c692"
OWNER_SHA = "1f6734a0decbaa7eabe8236723a0b3929908176811854cabba5b189b0e73f04c"
NATIVE_SHA = "fb71ca0c35f5a69148a635f7990328f7df61e27643418def8b6d2aca5ae520a2"
GRAPH_SHA = "9639a88473373dd1e670fa2541af7a1d0bf2c29f5ff769ef14864ebcdd425eac"
GRAPH_TERM = "ca88bfb6f3dfe464ac4bc7d31577a4435c2bcad7f4148b997d2c1e493a9381b0"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                       allow_nan=False) + "\n").encode()


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_file() and path.read_bytes() == data:
        return
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def manifest(repo, name, digest):
    data = git(repo, "show", PIN + ":" + name)
    check(sha(data) == digest, "whole input manifest " + name)
    return json.loads(data)


def receive_git(repo, dest, parent, owner):
    def receive(spec, commit, path):
        observed = git(repo, "rev-parse", commit + ":" + spec["path"]).decode().strip()
        check(observed == spec.get("git_blob_sha", observed), "original path at its pinned revision " + spec["path"])
        if path.is_file():
            data = path.read_bytes()
        else:
            data = git(repo, "cat-file", "blob", observed)
        header = ("blob %d\0" % len(data)).encode()
        check(len(data) == spec["bytes"] and sha(data) == spec["sha256"] and
              hashlib.sha1(header + data).hexdigest() == observed, "original Git bytes " + spec["path"])
        save(path, data)

    ordinary = list(parent["files"]) + [x for x in parent["historical_inputs"] if not x.get("reconstruct_only")] + list(owner["files"])
    for item in ordinary:
        receive(item, item.get("commit", PIN), dest/item["path"])
    plan = parent["input_restoration"]
    rows, receipts = [], []
    for item in plan["original_rows"]:
        first, last = item["indices"]
        rel = "original-natural-row-parts/original-%d-%d.json.gz" % (first, last)
        receive(item, item["commit"], dest/rel)
        receipt = {key: item[key] for key in ("indices", "bytes", "sha256")}
        receipts.append(receipt)
        rows.append(dict(receipt, file=rel))
    check(len(rows) == 40, "complete private original row index")
    role = parent["roles"]["old_body_manifest"]
    spec = next(s for s in parent["files"] + parent["historical_inputs"] if s["path"] == role)
    index = dict(kind="TC_restored_complete_original_40_parts_v1",
                 original_manifest_sha256=spec["sha256"], parts=rows, part_receipts=receipts)
    save(dest/"original-row-parts-index.json", canonical(index))
    print("Verified input manifests and 40 original parts.", flush=True)


def receive_native(dest, path, parent):
    pattern = re.compile(rb"R150_NATIVE_INPUT_(HEADER|CHUNK|TERMINAL) (.+?)\r?\n?$")
    items = parent["input_restoration"]["generated_direction_inputs"]
    digest = hashlib.sha256()
    count = size = 0
    chunks = head = None
    terminal = None
    with path.open("rb") as stream:
        for line in stream:
            digest.update(line)
            size += len(line)
            match = pattern.search(line)
            if not match:
                continue
            tag, data = match.groups()
            if tag == b"HEADER":
                check(head is None and count < len(items), "uninterrupted ordered native header")
                head = json.loads(data)
                item = items[count]
                check(head["index"] == count and all(head[k] == item[k] for k in ("role","path","bytes","sha256")),
                      "native item linked to original manifest")
                chunks = []
            elif tag == b"CHUNK":
                i, k, n, packet = data.split(b" ",3)
                check(head is not None and (int(i), int(k), int(n)) == (count, len(chunks), head["chunks"]),
                      "original consecutive native payload")
                chunks.append(base64.b64decode(packet, validate=True))
                if len(chunks) == int(n):
                    raw = b"".join(chunks)
                    check(len(raw) == head["bytes"] and sha(raw) == head["sha256"], "complete original native item")
                    save(dest/head["path"], raw)
                    head = chunks = None
                    count += 1
            else:
                record = json.loads(data)
                terminal = sha(canonical(record["actual"]))
                check(terminal == record["actual_sha256"], "actual native terminal")
    check(digest.hexdigest() == NATIVE_SHA and size == 49301286 and count == len(items) == 14
          and head is None and terminal == "ff41b6f8af42f939de1ad9bdc4f119d578c28b9c09422bee5566bbff0d943d8d",
          "complete immutable native donor")
    print("Verified all 14 original native inputs.", flush=True)


def receive_graph(dest, path):
    prefix = re.compile(rb"R150_(CAYLEY_ARRAY_(?:HEADER|CHUNK)|COMPLETE192_TERMINAL) (.+?)\r?\n?$")
    digest = hashlib.sha256()
    size = count = 0
    head = chunks = term = None
    counts = {}
    anchors = {}
    for_role = {"negative_state_192", "positive_state_192", "positive_chart_192", "forward_link_192"}
    with path.open("rb") as stream:
        for line in stream:
            digest.update(line)
            size += len(line)
            match = prefix.search(line)
            if not match:
                continue
            tag, data = match.groups()
            if tag == b"CAYLEY_ARRAY_HEADER":
                check(head is None, "uninterrupted graph packets")
                head = json.loads(data)
                chunks = []
            elif tag == b"CAYLEY_ARRAY_CHUNK":
                role, i, k, n, part = data.split(b" ",4)
                key = role.decode()
                check(head is not None and (key, int(i), int(k), int(n)) ==
                      (head["role"], head["index"], len(chunks), head["chunks"]), "original graph chunk")
                chunks.append(part)
                if len(chunks) == int(n):
                    compressed = base64.b64decode(b"".join(chunks), validate=True)
                    raw = gzip.decompress(compressed)
                    check(sha(compressed) == head["gzip_sha256"] and len(compressed) == head["gzip_bytes"]
                          and sha(raw) == head["raw_sha256"] and len(raw) == head["bytes"], "complete graph array")
                    if key in for_role:
                        save(dest/"anchors"/key/(str(int(i))+".bin"), raw)
                        anchors.setdefault(key, {})[str(int(i))] = head["raw_sha256"]
                    counts[key] = counts.get(key, 0) + 1
                    count += 1
                    head = chunks = None
            else:
                record = json.loads(data)
                term = sha(canonical(record["actual"]))
                check(term == record["actual_sha256"], "real R200 terminal")
    check(size == 385060616 and digest.hexdigest() == GRAPH_SHA and head is None and count == 865
          and term == GRAPH_TERM, "complete authenticated R200 archive")
    save(dest/"anchors/index.json", canonical(anchors))
    print("Verified R200 arrays.", counts, flush=True)


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--repo", type=Path, required=True)
    args.add_argument("--work", type=Path, required=True)
    args.add_argument("--stage", choices=["git", "native", "graph"], required=True)
    a = args.parse_args()
    if a.stage == "graph":
        receive_graph(a.work, a.work/"complete192.log")
        return
    parent = manifest(a.repo, PARENT, PARENT_SHA)
    if a.stage == "native":
        receive_native(a.work/"source", a.work/"native.log", parent)
    else:
        receive_git(a.repo, a.work/"source", parent, manifest(a.repo, OWNER, OWNER_SHA))


if __name__ == "__main__":
    main()
