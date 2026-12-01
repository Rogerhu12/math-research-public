#!/usr/bin/env python3
"""One whole-p0 marked-octic four-parent rest-factor ordinary S^8 FIRST. No research probe."""
import base64
import datetime
import difflib
import hashlib
from importlib.metadata import version as distribution_version
import json
import os
from pathlib import Path
import resource
import selectors
import signal
import subprocess
import sys
import tempfile
import time
import urllib.request

REPO = "Rogerhu12/math-research-public"
BRANCH = "isp-8542-strictsum2-whole-pzero-octic-three-rest-factor-s8-first-20261201"
INVOCATION = "ISP-8542-20261201-strictsum2-whole-pzero-univariate-three-rest-factor-S8-FIRST"
EXPECTED_RULES = (
    ("README.md", "7995ed481ede27c17bd5bc67b80604612403a328"),
    ("topics/invariant-subspace-problem/README.md", "5fbd905291dd044c88d35bd9c07ac0e586ff795a"),
)
INPUTS = (
    ("source.py", "0f9f4763a950ef475c4f482776904a6f4a909c82",
     "9298469934d9bab5ac747fa205ff6d449d77a4ea954181e61effa550e9f0b94f", 11619),
    ("fixed-input.json", "856a072c05ddfd7b3d91810fc5881da8bd754a93",
     "632ac6a079d4541885a402b39dd0093e434b55c642c2df1d05402e1fe6ecf4b3", 4099),
    ("input-definition.md", "e8dee1b789a5ea8e21931eec944d46d3d98102ae",
     "2e411564e42714c4c34192725e15c619020515a7325a0273e22f829575c2b423", 7073),
)
MATH_SECONDS = 900
MEMORY_BYTES = 6 * 1024 * 1024 * 1024
OUTER_SECONDS = 960.0
EXPECTED_PYTHON = (3, 12, 14)
EXPECTED_FLINT = "0.9.0"
STREAM_LIMIT = 65536
PRE = {
    "invocation": INVOCATION,
    "repository": REPO,
    "workflowRef": os.environ.get("GITHUB_REF"),
    "workflowCommit": os.environ.get("GITHUB_SHA"),
    "runId": os.environ.get("GITHUB_RUN_ID"),
    "runAttempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
    "mathInvocations": 0,
    "mainWritten": False,
    "artifactsUploaded": False,
    "stdinMode": "verified exact bytes of fixed-input.json",
    "mathematicalBudgetSeconds": MATH_SECONDS,
}
TOKEN = os.environ.get("GITHUB_TOKEN", "")
AUTH = "AUTHORIZATION: basic " + base64.b64encode(
    ("x-access-token:" + TOKEN).encode("utf-8")
).decode("ascii")
CHILD_ENV = dict(os.environ)
CHILD_ENV.pop("GITHUB_TOKEN", None)
CHILD_ENV["GIT_TERMINAL_PROMPT"] = "0"
CHILD_ENV["GIT_LFS_SKIP_SMUDGE"] = "1"
CHILD_ENV["GIT_CONFIG_NOSYSTEM"] = "1"
CHILD_ENV["PYTHONUNBUFFERED"] = "1"


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def emit(stage, **fields):
    print(json.dumps({"stage": stage, **fields},
                     ensure_ascii=False, sort_keys=True), flush=True)


def kill_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


class PreflightStop(Exception):
    pass


def git(label, args, cwd=None, input_bytes=None):
    process = subprocess.Popen(
        ["git", "-c", "credential.helper=",
         "-c", "http.https://github.com/.extraheader=" + AUTH, *args],
        cwd=str(cwd) if cwd else None, env=CHILD_ENV,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        start_new_session=True,
    )
    try:
        stdout, stderr = process.communicate(input=input_bytes, timeout=90)
    except subprocess.TimeoutExpired:
        kill_group(process)
        stdout, stderr = process.communicate()
        emit("PREFLIGHT_GIT_TIMEOUT", operation=label, timeoutSeconds=90,
             processGroupKilled=True, stderrSHA256=sha256(stderr),
             mathInvocations=0)
        raise PreflightStop("git timeout before mathematics") from None
    if process.returncode:
        emit("PREFLIGHT_GIT_FAILED", operation=label, returncode=process.returncode,
             stderrSHA256=sha256(stderr), mathInvocations=0)
        raise PreflightStop("git failed before mathematics")
    return stdout


def fixed_blob(blob_sha):
    request = urllib.request.Request(
        "https://api.github.com/repos/" + REPO + "/git/blobs/" + blob_sha,
        headers={"Authorization": "Bearer " + TOKEN,
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "isp-8542-registered-single-first"},
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        payload = response.read(1024 * 1024 + 1)
    if len(payload) > 1024 * 1024:
        raise PreflightStop("fixed blob response too large")
    decoded = json.loads(payload.decode("utf-8"))
    if decoded.get("encoding") != "base64" or decoded.get("sha") != blob_sha:
        raise PreflightStop("fixed blob metadata mismatch")
    data = base64.b64decode(decoded["content"], validate=False)
    git_hash = hashlib.sha1(
        b"blob " + str(len(data)).encode("ascii") + b"\0" + data
    ).hexdigest()
    if git_hash != blob_sha or decoded.get("size") != len(data):
        raise PreflightStop("fixed blob exact git hash mismatch")
    return data


def child_limit():
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_BYTES, MEMORY_BYTES))


def run_math(source_path, runtime_dir, fixed):
    if PRE["mathInvocations"] != 0:
        raise RuntimeError("second mathematical invocation prohibited")
    PRE["sourceProcessLaunchAttempted"] = True
    start_utc = utc()
    start = time.monotonic()
    # A read-only file provides the exact, hash-verified registered JSON bytes.
    with (runtime_dir / "fixed-input.json").open("rb") as input_stream:
        process = subprocess.Popen(
            [sys.executable, str(source_path)], cwd=str(runtime_dir), env=CHILD_ENV,
            stdin=input_stream, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            start_new_session=True, preexec_fn=child_limit,
        )
    PRE["mathInvocations"] = 1
    selector = selectors.DefaultSelector()
    streams = {"stdout": process.stdout, "stderr": process.stderr}
    buffers = {"stdout": bytearray(), "stderr": bytearray()}
    digests = {"stdout": hashlib.sha256(), "stderr": hashlib.sha256()}
    lengths = {"stdout": 0, "stderr": 0}
    for name, stream in streams.items():
        os.set_blocking(stream.fileno(), False)
        selector.register(stream, selectors.EVENT_READ, name)
    stopped = None
    waited = None
    deadline = start + OUTER_SECONDS
    try:
        while waited is None or selector.get_map():
            now = time.monotonic()
            if waited is None and now >= deadline and stopped is None:
                stopped = "outer960-timeout"
                kill_group(process)
            for key, _ in selector.select(timeout=0.05):
                name = key.data
                try:
                    chunk = os.read(key.fileobj.fileno(), 16384)
                except BlockingIOError:
                    continue
                if not chunk:
                    selector.unregister(key.fileobj)
                    key.fileobj.close()
                    continue
                digests[name].update(chunk)
                lengths[name] += len(chunk)
                available = max(0, STREAM_LIMIT - len(buffers[name]))
                buffers[name].extend(chunk[:available])
                if lengths[name] > STREAM_LIMIT and stopped is None:
                    stopped = name + "-65536-byte-limit"
                    kill_group(process)
            if waited is None:
                pid, status, usage = os.wait4(process.pid, os.WNOHANG)
                if pid:
                    waited = (status, usage)
                    process.returncode = os.waitstatus_to_exitcode(status)
    except BaseException:
        kill_group(process)
        if waited is None:
            try:
                _pid, status, usage = os.wait4(process.pid, 0)
                process.returncode = os.waitstatus_to_exitcode(status)
            except ChildProcessError:
                pass
        for stream in streams.values():
            try:
                stream.close()
            except OSError:
                pass
        selector.close()
        raise
    selector.close()
    elapsed = time.monotonic() - start
    status, usage = waited
    out = bytes(buffers["stdout"])
    err = bytes(buffers["stderr"])
    source_final = None
    source_start = None
    source_records = 0
    if lengths["stdout"] <= STREAM_LIMIT:
        for line in out.splitlines():
            try:
                item = json.loads(line.decode("utf-8"))
            except (ValueError, UnicodeError):
                continue
            if isinstance(item, dict) and "stage" in item:
                source_records += 1
                if item["stage"] == "START":
                    source_start = item
                if item["stage"] == "FINAL":
                    source_final = item
    start_matches = (
        source_start is not None
        and source_start.get("parameters") == fixed["parameters"]
        and source_start.get("proofPins") == fixed["proofPins"]
    )
    final_complete = (
        source_final is not None
        and type(source_final.get("targetMember")) is bool
        and source_final.get("target") == "whole p=0 rest-factor canonical S^8"
        and source_final.get("finiteOrdinaryDAGComplete") is True
        and source_final.get("allFourOriginalLabelsBound") is True
        and source_final.get("allActualDenominatorsBound") is True
        and source_final.get("resourceTail") is False
        and source_final.get("fullColumnCount") == source_final.get("fullColumnScanCount") == 24
        and source_final.get("freeRingTerminalVerified") is True
        and source_final.get("residualDimension") == source_final.get("supportEdgeCount")
        and 0 <= source_final.get("residualDimension", -1) <= 8
        and isinstance(source_final.get("certificateSHA256"), str)
    )
    emit("RESEARCH_STDOUT_BEGIN", bytes=lengths["stdout"],
         complete=lengths["stdout"] <= STREAM_LIMIT)
    sys.stdout.flush()
    sys.stdout.buffer.write(out)
    if out and not out.endswith(b"\n"):
        sys.stdout.buffer.write(b"\n")
    sys.stdout.buffer.flush()
    emit("RESEARCH_STDOUT_END")
    # Mathematical stderr contains no authentication environment. It is capped.
    if err:
        emit("RESEARCH_STDERR", bytes=lengths["stderr"],
             complete=lengths["stderr"] <= STREAM_LIMIT,
             text=err.decode("utf-8", errors="replace"))
    receipt = {
        **PRE, "stage": "SINGLE_FIRST_PROCESS_RETURNED",
        "mathStartUTC": start_utc, "mathEndUTC": utc(), "wallSeconds": elapsed,
        "returncode": process.returncode, "peakRSSKiB": usage.ru_maxrss,
        "stdoutBytes": lengths["stdout"], "stderrBytes": lengths["stderr"],
        "stdoutSHA256": digests["stdout"].hexdigest(),
        "stderrSHA256": digests["stderr"].hexdigest(),
        "stdoutComplete": lengths["stdout"] <= STREAM_LIMIT,
        "stderrComplete": lengths["stderr"] <= STREAM_LIMIT,
        "outerStop": stopped, "outerSeconds": OUTER_SECONDS,
        "memoryBytes": MEMORY_BYTES, "sourceRecords": source_records,
        "sourceFinalReturned": source_final is not None,
        "sourceFinalTargetMember": None if source_final is None else source_final.get("targetMember"),
        "sourceVersion": fixed["parameters"]["version"],
        "sourceStartMatchesFixedJSON": start_matches,
        "sourceFinalComplete": final_complete,
        "rerunOrFallback": False,
    }
    print(json.dumps(receipt, ensure_ascii=False, sort_keys=True), flush=True)
    # A fully returned nonmember is a completed necessary-quotient computation,
    # not a proof of emptiness; targetMember remains explicitly false.
    return 0 if (
        process.returncode == 0 and stopped is None
        and start_matches and final_complete
    ) else 1


def main():
    if sys.version_info[:3] != EXPECTED_PYTHON:
        raise PreflightStop("exact Python 3.12.14 required")
    flint_version = distribution_version("python-flint")
    if flint_version != EXPECTED_FLINT:
        raise PreflightStop("exact python-flint 0.9.0 required")
    PRE["pythonVersion"] = ".".join(str(x) for x in sys.version_info[:3])
    PRE["pythonFlintDistributionVersion"] = flint_version
    PRE["researchImportsBeforeFirst"] = 0
    if not TOKEN:
        raise PreflightStop("Actions automatic GITHUB_TOKEN unavailable")
    if os.environ.get("GITHUB_REPOSITORY") != REPO:
        raise PreflightStop("repository mismatch")
    if os.environ.get("GITHUB_REF") != "refs/heads/" + BRANCH:
        raise PreflightStop("unique branch mismatch")
    if os.environ.get("GITHUB_RUN_ATTEMPT") != "1":
        raise PreflightStop("only run attempt 1 is permitted")
    root = Path(tempfile.mkdtemp(prefix="isp-8542-pzero-rest-factor-octic-s8-first-"))
    checkout = root / "read-only-main"
    runtime = root / "single-math"
    runtime.mkdir()
    git("partial-clone-main", [
        "clone", "--filter=blob:none", "--depth=1", "--single-branch",
        "--branch", "main", "--no-checkout", "--sparse",
        "https://github.com/" + REPO + ".git", str(checkout)])
    git("sparse-init", ["sparse-checkout", "init", "--cone", "--sparse-index"], checkout)
    git("sparse-index", ["config", "--worktree", "index.sparse", "true"], checkout)
    git("root-only-sparse", ["sparse-checkout", "set", "--cone", "--sparse-index", "--stdin"],
        checkout, input_bytes=b"")
    git("sparse-reapply", ["sparse-checkout", "reapply", "--sparse-index"], checkout)
    git("checkout-main", ["checkout", "main"], checkout)
    PRE["cloneHead"] = git("clone-head", ["rev-parse", "HEAD"], checkout).decode().strip()
    PRE["pullStartUTC"] = utc()
    git("actual-pull-main", ["pull", "--ff-only", "--no-stat", "origin", "main"], checkout)
    PRE["pullEndUTC"] = utc()
    PRE["readHead"] = git("read-head", ["rev-parse", "HEAD"], checkout).decode().strip()
    PRE["readUTC"] = utc()
    PRE["clean"] = git("clean-main", ["status", "--porcelain=v1", "--untracked-files=normal"],
                       checkout) == b""
    PRE["actualPull"] = ["git", "pull", "--ff-only", "--no-stat", "origin", "main"]
    if not PRE["clean"]:
        raise PreflightStop("read-only main checkout is not clean")
    rule_info = []
    rules_changed = False
    for path, expected in EXPECTED_RULES:
        current = git("rule-blob", ["rev-parse", "HEAD:" + path], checkout).decode().strip()
        current_bytes = git("actual-rule-content", ["show", "HEAD:" + path], checkout)
        rule_info.append({"path": path, "blob": current, "expected": expected,
                          "unchanged": current == expected,
                          "bytes": len(current_bytes), "sha256": sha256(current_bytes)})
        if current != expected:
            rules_changed = True
            old_bytes = fixed_blob(expected)
            difference = "".join(difflib.unified_diff(
                old_bytes.decode("utf-8").splitlines(True),
                current_bytes.decode("utf-8").splitlines(True),
                fromfile=path + "@" + expected, tofile=path + "@" + current))
            emit("RULES_CHANGED_BEFORE_MATHEMATICS", path=path, diff=difference,
                 mathInvocations=0)
    PRE["rules"] = rule_info
    emit("ACTUAL_MAIN_PULL_AND_RULES_RETURNED", **PRE)
    if rules_changed:
        raise PreflightStop("rule change requires root to read the exact diff")
    verified = []
    for filename, blob_sha, expected_sha, expected_size in INPUTS:
        data = fixed_blob(blob_sha)
        if len(data) != expected_size or sha256(data) != expected_sha:
            raise PreflightStop("fixed source/input/proof byte mismatch")
        (runtime / filename).write_bytes(data)
        verified.append({"filename": filename, "blob": blob_sha,
                         "bytes": len(data), "sha256": sha256(data)})
    PRE["verifiedInputs"] = verified
    PRE["sourceSHA256"] = INPUTS[0][2]
    PRE["inputSHA256"] = INPUTS[1][2]
    PRE["proofSHA256"] = INPUTS[2][2]
    fixed = json.loads((runtime / "fixed-input.json").read_text(encoding="utf-8"))
    if fixed.get("source") != {
        "blob": INPUTS[0][1], "bytes": INPUTS[0][3], "newlines": 290,
        "sha256": INPUTS[0][2],
    }:
        raise PreflightStop("fixed JSON source identity mismatch")
    parameters = fixed.get("parameters", {})
    if (parameters.get("seconds") != MATH_SECONDS
            or parameters.get("memoryBytes") != MEMORY_BYTES
            or parameters.get("outerSeconds") != OUTER_SECONDS
            or parameters.get("power") != 8
            or parameters.get("carrierDimension") != 8
            or parameters.get("relativeColumns") != 24
            or parameters.get("rawOrder") != ["H8monic","rest-constant","rest-linear","rest-quadratic"]):
        raise PreflightStop("fixed JSON budget, rows, or target mismatch")
    if (fixed.get("transport", {}).get("stdinRequired") is not True
            or fixed.get("transport", {}).get("exactBytes") is not True):
        raise PreflightStop("fixed JSON stdin transport mismatch")
    if (fixed.get("runtime", {}).get("python") != PRE["pythonVersion"]
            or fixed.get("runtime", {}).get("pythonFlint") != flint_version):
        raise PreflightStop("fixed JSON runtime mismatch")
    PRE["preMathUTC"] = utc()
    emit("ALL_FIXED_BYTES_VERIFIED_NO_IMPORT", **PRE,
         researchImports=0, researchAST=0, researchPilot=0)
    return run_math(runtime / "source.py", runtime, fixed)


try:
    sys.exit(main())
except BaseException as error:
    if isinstance(error, SystemExit):
        raise
    emit("LAUNCHER_STOPPED", **PRE, errorType=type(error).__name__,
         message=str(error) if isinstance(error, PreflightStop) else "details withheld; no argv or credential output",
         utc=utc(), noRetry=True)
    sys.exit(1)
