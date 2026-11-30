"""Keep one actual physical producer and the optimizer in the same process and worktree."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

OPTIMIZER_STEP = "Optimize the exact recovered Run137 parent"
BASE = Path(os.environ["RUNNER_TEMP"]) / "run140-host"
STATE = BASE / "handover"


def emit(event, **data):
    print(json.dumps({"event": event, **data}, sort_keys=True, allow_nan=False), flush=True)


def output(key, value):
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf8") as handle:
        print(f"{key}={value}", file=handle)


def write_state(name, data):
    dest = STATE / name
    tmp = dest.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, allow_nan=False) + "\n", encoding="utf8")
    os.replace(tmp, dest)


def existing_optimizer(final=False):
    repo = os.environ["GITHUB_REPOSITORY"]
    run = os.environ["GITHUB_RUN_ID"]
    attempt = os.environ["GITHUB_RUN_ATTEMPT"]
    path = f"repos/{repo}/actions/runs/{run}/attempts/{attempt}/jobs?per_page=100"
    jobs = json.loads(subprocess.check_output(["gh", "api", path]))["jobs"]
    actual = []
    interrupted = []
    for job in jobs:
        for step in job.get("steps", []):
            if step.get("name") != OPTIMIZER_STEP:
                continue
            if step.get("conclusion") == "cancelled" and step.get("started_at"):
                interrupted.append({"job": job["id"], "step": step["number"], "started_at": step["started_at"]})
            if step["status"] == "in_progress" or step.get("conclusion") in ("success", "failure", "timed_out"):
                actual.append({"job": job["id"], "name": job["name"], "step": step["number"],
                               "status": step["status"], "conclusion": step.get("conclusion"),
                               "started_at": step.get("started_at"), "completed_at": step.get("completed_at")})
    emit("Run140-actual-optimizer-step-account", run=run, attempt=attempt, jobs=actual)
    if interrupted:
        raise RuntimeError(f"An optimizer step was cancelled with an actual start timestamp; no second solve: {interrupted}")
    if len(actual) > 1:
        raise RuntimeError("More than one original optimizer actually entered")
    if final:
        if not actual:
            incomplete = [j["id"] for j in jobs if j.get("name", "").startswith("Production host ")
                          and j.get("conclusion") != "success"]
            if incomplete:
                raise RuntimeError(f"No optimizer returned; original worker failures or cancellations {incomplete}")
            raise RuntimeError("Original host allocations exhausted without reproducing the exact parent")
        if actual[0]["conclusion"] != "success":
            raise RuntimeError("Original optimizer has a non-success terminal status")
    else:
        output("needed", str(not actual).lower())


def supervisor():
    # The original host keeps its token exclusively for its own ordinary rule-read
    # publications. Scientific stdout and result fields stay on this worker.
    output_file = STATE / "host-outputs"
    env = dict(os.environ, GITHUB_OUTPUT=str(output_file), RUN140_HANDOVER=str(STATE))
    code = subprocess.call([sys.executable, "-u", str(BASE / "host.py")], cwd=BASE, env=env)
    write_state("done.json", {"returncode": code})
    return code


def stream(handle, complete=False):
    while True:
        pos = handle.tell()
        line = handle.readline()
        if not line:
            break
        if not line.endswith(b"\n") and not complete:
            handle.seek(pos)
            break
        sys.stdout.buffer.write(line)
    sys.stdout.buffer.flush()


def wait_for_stage(recover):
    if recover:
        STATE.mkdir()
        logfile = STATE / "whole-process.stdout"
        with logfile.open("xb") as sink:
            daemon = subprocess.Popen([sys.executable, "-u", __file__, "supervise"], cwd=BASE,
                                      stdin=subprocess.DEVNULL, stdout=sink, stderr=subprocess.STDOUT,
                                      start_new_session=True)
        emit("Run140-on-worker-supervisor", pid=daemon.pid, family_slot=os.environ["RUN140_SLOT"])
        offset = 0
    else:
        ready = json.loads((STATE / "ready.json").read_text(encoding="utf8"))
        write_state("release.json", {"pid": ready["pid"], "run": os.environ["GITHUB_RUN_ID"]})
        offset = int((STATE / "log-offset").read_text())
    with (STATE / "whole-process.stdout").open("rb") as log:
        log.seek(offset)
        while True:
            stream(log)
            if (STATE / "done.json").exists():
                stream(log, complete=True)
                code = int(json.loads((STATE / "done.json").read_text())["returncode"])
                if recover and code == 78 and (STATE / "incompatible.json").exists():
                    output("exact", "false")
                    emit("Run140-allocation-returned-actual-different-family",
                         slot=os.environ["RUN140_SLOT"],
                         original=json.loads((STATE / "incompatible.json").read_text()))
                    return 0
                if recover and code == 0:
                    raise RuntimeError("Production ended without handing over the exact parent")
                host_outputs = STATE / "host-outputs"
                if not recover and host_outputs.exists():
                    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf8") as dest:
                        dest.write(host_outputs.read_text(encoding="utf8"))
                return code if code >= 0 else 128-code
            if recover and (STATE / "ready.json").exists():
                (STATE / "log-offset").write_text(str(log.tell()), encoding="ascii")
                emit("Run140-official-parent-restoration-step-returned",
                     restored=json.loads((STATE / "ready.json").read_text(encoding="utf8")))
                output("exact", "true")
                return 0
            if recover and daemon.poll() is not None and not (STATE / "done.json").exists():
                raise RuntimeError(f"Original worker supervisor exited early {daemon.returncode}")
            time.sleep(1)


if __name__ == "__main__":
    action = argparse.ArgumentParser()
    action.add_argument("task", choices=["allocation", "prepare", "optimize", "supervise", "account"])
    task = action.parse_args().task
    if task in ("allocation", "account"):
        existing_optimizer(task == "account")
    elif task == "supervise":
        sys.exit(supervisor())
    else:
        sys.exit(wait_for_stage(task == "prepare"))
