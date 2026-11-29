"""Read-only CI owner for the first whole NP septic raw physical-component envelopes in moving phi."""
from contextlib import contextmanager
from hashlib import sha1, sha256
from importlib.metadata import version
import importlib.util
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory
import threading
import time

import fourfold_codazzi_nonlinear_finite_nu_trial_envelopes as science


TOP = "topics/visible-flex-exact-nearby"
WORKER = TOP + "/scripts/fourfold_codazzi_nonlinear_finite_nu_trial_envelopes_ci.py"
SCIENCE = TOP + "/scripts/fourfold_codazzi_nonlinear_finite_nu_trial_envelopes.py"
WORKFLOW = ".github/workflows/visible-exact-r150-nonlinear-nu-trial-envelopes.yml"
MANIFEST = TOP + "/notes/2026-11-27-strict-nu-phase-complete-inputs.json"
MANIFEST_SHA = "bb9b080191f018f9b615d89a78bcd7e00e5e728c5df02a90c505dc7376542100"
SCIENCE_SHA = "70f8569bc38eb9ef02a203aa9f29f17dc73b22a39965d79d7086c01f6bb7b406"
RULES = ["README.md", TOP+"/README.md"]
RULE_BLOBS = ["99c5ad8d06e939e6cfbbab1afdeffa5463f15f18", "7e2b93d66ee7dc61b0962cd6f2545dceb01daf12"]
FROZEN = RULES + [MANIFEST, WORKER, SCIENCE, WORKFLOW]
NP_ROLES = ("manifest", "actual", "execution", "trial_math", "nu_math", "nu_proposal",
            "proposal_math", "inputs_math", "candidate_reader", "repair_source",
            "box_math", "fft_math", "old_body_manifest")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(cwd, *args):
    return subprocess.check_output(["git", *args], cwd=cwd, timeout=300)


def sha(raw):
    return sha256(raw).hexdigest()


def git_oid(raw):
    return sha1(b"blob " + str(len(raw)).encode() + b"\x00" + raw).hexdigest()


def atomic(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".partial")
    temporary.write_bytes(raw)
    temporary.replace(path)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def emit(label, data):
    print(label, science.canonical(data).decode().rstrip(), flush=True)


@contextmanager
def rule_monitor(root, event):
    if subprocess.run(["git", "cat-file", "-e", event+"^{commit}"], cwd=root,
                      capture_output=True).returncode:
        git(root, "fetch", "--no-tags", "--depth=1", "--filter=blob:none", "origin", event)
    frozen = [git(root, "rev-parse", event+":"+path).decode().strip() for path in FROZEN]
    require(frozen[:2] == RULE_BLOBS, "event root and topic rule identities")
    done = threading.Event()
    errors = []
    lock = threading.Lock()
    last = 0.

    def check(force=False):
        nonlocal last
        with lock:
            if errors:
                raise RuntimeError(errors[0])
            if not force and time.monotonic()-last < 1800:
                return
            try:
                git(root, "pull", "--rebase", "--no-tags", "origin", "main")
                head = git(root, "rev-parse", "HEAD").decode().strip()
                current = [git(root, "rev-parse", head+":"+path).decode().strip() for path in FROZEN]
                current_raw = [(root/path).read_bytes() for path in FROZEN]
                require(list(map(git_oid,current_raw)) == current,
                        "entire post-pull materialized rules, frozen inputs and sources")
                if current != frozen:
                    for path in RULES:
                        print(git(root,"diff",event,head,"--",path).decode(),flush=True)
                    raise ValueError("root/topic rule or scientific entry changed after pull")
                for path, raw in zip(RULES,current_raw):
                    raw.decode("utf-8")
                    print("RULE_REVIEW",head,path,sha(raw),flush=True)
                last = time.monotonic()
            except BaseException as exc:
                errors.append(str(exc))
                raise

    check(force=True)
    def watcher():
        while not done.wait(max(1.,1800-(time.monotonic()-last))):
            try:
                check()
            except Exception:
                return
    worker = threading.Thread(target=watcher,daemon=True)
    worker.start()
    try:
        yield check
        check(force=True)
    finally:
        done.set()
        worker.join()


def source_inputs(root, private, event, metadata, check):
    current = {item["role"]:item for item in metadata["files"]}
    needed = [current["NP_"+role] for role in NP_ROLES] + [current["trial_restore"]]
    history = [item for item in metadata["historical_inputs"]
               if item["role"].startswith(("NP_original_rows_", "NP_base_"))]
    require(len(history) == 46 and len({item["path"] for item in needed+history}) == 60,
            "40 full original row parts, five candidate shards and index, 14 current objects")
    remote = git(root,"remote","get-url","origin").decode().strip()
    independent = private/"originals.git"
    git(private,"init","--bare",str(independent))
    git(independent,"remote","add","origin",remote)
    refs = sorted({item.get("commit",event) for item in needed+history})
    git(independent,"fetch","--quiet","--no-tags","--depth=1","--filter=blob:none","origin",*refs)
    raws, paths = {}, {}
    for item in needed+history:
        check()
        path = item["path"]
        require(path.startswith(TOP+"/") and ".." not in Path(path).parts, "original topic path")
        commit = item.get("commit",event)
        raw = git(independent,"show",commit+":"+path)
        require((len(raw),sha(raw),git_oid(raw)) ==
                (item["bytes"],item["sha256"],item["git_blob_sha"]), "complete immutable "+path)
        file = private/"inputs"/path
        atomic(file,raw)
        raws[path], paths[path] = raw, file
    emit("IMMUTABLE_INPUTS", [{"role":x["role"],"commit":x.get("commit",event),
                              "bytes":x["bytes"],"sha256":x["sha256"]} for x in needed+history])
    return raws, paths


def run(root, event, private, check):
    import numpy as np
    import flint

    require(sha((root/MANIFEST).read_bytes()) == MANIFEST_SHA
            and sha((root/SCIENCE).read_bytes()) == SCIENCE_SHA, "frozen data closure and scalar code")
    metadata = json.loads((root/MANIFEST).read_bytes())
    runtime = {"python":platform.python_version(),
               "packages":{name:version(name) for name in ("numpy","python-flint")}}
    require(runtime == metadata["runtime"], "original runtime and package versions")
    flint.ctx.prec = 320
    raws, paths = source_inputs(root,private,event,metadata,check)
    npm, actual, execution = [json.loads(raws[metadata["roles"]["NP_"+key]])
                              for key in ("manifest","actual","execution")]
    nr = npm["roles"]
    require(actual["complete"] is actual["proved"] is execution["complete"] is True
            and actual["failure"] is execution["failure"] is None
            and actual["actual_returncode"] == execution["actual_child_returncode"] == 0
            and actual["identity"]["run_id"] == execution["run_id"] == "45893562391"
            and actual["identity"]["run_attempt"] == execution["run_attempt"] == "1"
            and actual["identity"]["manifest_sha256"] == sha(raws[metadata["roles"]["NP_manifest"]])
            and execution["scientific_files"] == [{"path":metadata["roles"]["NP_actual"],
                "bytes":len(raws[metadata["roles"]["NP_actual"]]),"sha256":sha(raws[metadata["roles"]["NP_actual"]])}],
            "completed same original NP choice and original run receipt")
    historical = [item for item in npm["historical_inputs"] if item["role"].startswith("original_rows_")]
    part_receipts = [{"indices":list(map(int,item["role"].split("_")[-2:])),
                      "bytes":item["bytes"],"sha256":item["sha256"]} for item in historical]
    require(len(historical)==40, "complete row part list")
    helper = load(paths[nr["inputs_math"]],"_finite_nu_original_row_admission")
    rows, checked_parts = helper.admit_all_rows([paths[item["path"]] for item in historical], {
        "old_body_manifest":json.loads(raws[nr["old_body_manifest"]]),
        "NW":{"difference":{"original_part_receipts":part_receipts}}})
    require(sha(science.canonical(checked_parts)) == actual["trial_definition"]["original_full_part_receipts_sha256"],
            "reconstructed natural-part receipt is the exact saved NP receipt")
    restore = load(paths[metadata["roles"]["trial_restore"]],"_finite_nu_original_recipe")
    def progress(label, detail):
        check()
        emit("RESTORE", {"label":label,"detail":detail})
    _,_,receipt = restore.restore(np,flint,npm,actual,raws,paths,helper,rows,checked_parts,
                                  private,progress,atomic)
    require(receipt["complete_original_array_receipts"] == actual["trial_receipts"]["complete_arrays"]
            and receipt["all_four_complete_arrays_read_back"] is True, "original endpoint arrays")
    emit("INPUT_TRIAL",receipt)
    def output(label, data):
        check()
        emit(label,data)
    summary = science.consume(private,receipt["complete_original_array_receipts"],output)
    emit("COMPLETE",{"cells":summary["cells"],"summary_sha256":sha(science.canonical(summary)),
                     "old_residual_pairing_or_norm_targets":0,"new_proposal_selections":0})


def main():
    root = Path.cwd()
    event = os.environ["GITHUB_SHA"]
    require(os.environ.get("GITHUB_REPOSITORY") == "Rogerhu12/math-research-public"
            and os.environ.get("GITHUB_RUN_ATTEMPT") == "1", "single original event attempt")
    with rule_monitor(root,event) as check, TemporaryDirectory(prefix="r150-nu-envelopes-") as tmp:
        run(root,event,Path(tmp),check)


if __name__ == "__main__":
    main()
