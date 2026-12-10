"""Run the unchanged H060 F51 numerical worker with bounded runtime visibility.

This wrapper only prints periodic process statistics and Python stack traces.
It does not replace a numerical function, inspect array values or alter the
original plan, input bytes, continuation state, limits or acceptance gates.
"""
import argparse
from datetime import datetime, timezone
import faulthandler
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import resource
import sys
import threading
import time
import traceback
from types import FunctionType

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
DELEGATE = ["scripts/contact_H060_F51_mobile_field_in_the_measured_six_pose_rows_4f20805d.py",
            "afa8bfb617a427c22063792e0adc435882f4398bd14a33018be1af08dae41bfa"]
NUMERICAL_PLAN = ["parameters/contact_H060_F51_move_the_545_field_from_the_verified_84_batch_M28_matrix_4f20805d.json",
                  "be5827d48d15b2799f045443174f66050d4ac189ff4b73f40818d17156dcf7d2"]
PROFILE_ENTRY = ["scripts/contact_H060_fixed_free80_finish_the_independent_rules_on_the_committed_8192_field_4f20805d.py",
                 "b1cdb0aa6f95121a0f68495584ec9bb3c408b9a92555bb7f7e0135850113e8e1"]
CASE = "H060-free80-F51-move-545-field-from-verified-84-batch-M28"
SCHEMA = "q151-original-H060-F51-worker-runtime-observability-v1"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def run(args):
    spec_path = args.trace_plan.resolve()
    require(spec_path.is_relative_to(BASE), "Runtime plan leaves the engineering directory")
    require(digest(spec_path) == args.trace_plan_sha256, "Different runtime observation plan")
    spec = json.loads(spec_path.read_bytes())
    require(spec["schema"] == SCHEMA and
            spec["entry"] == [HERE.relative_to(BASE).as_posix(), digest(HERE)] and
            spec["delegate"] == DELEGATE and spec["numerical_plan"] == NUMERICAL_PLAN and
            spec["profile_entry"] == PROFILE_ENTRY and spec["profile_before_observation"] is True and
            spec["case"] == CASE and spec["heartbeat_seconds"] == 30 and
            spec["stack_trace_seconds"] == 240 and spec["changes_numerical_functions"] is False and
            spec["changes_numerical_plan"] is False,
            "Different original-worker runtime contract")
    require(args.plan.resolve() == BASE / NUMERICAL_PLAN[0] and
            args.plan_sha256 == NUMERICAL_PLAN[1] and digest(args.plan) == NUMERICAL_PLAN[1] and
            args.minutes == 270.0 and os.environ.get("CASE") == CASE,
            "Different actual H060 numerical invocation")
    source = BASE / DELEGATE[0]
    require(digest(source) == DELEGATE[1], "Different original numerical worker")
    original_job = BASE / NUMERICAL_PLAN[0].replace(".json", "_job.json")
    job = json.loads(original_job.read_bytes())
    require(job["name"] == CASE and job["script"] == Path(DELEGATE[0]).name and
            job["args"] == ["--plan", "{task}/" + NUMERICAL_PLAN[0],
                            "--plan-sha256", NUMERICAL_PLAN[1],
                            "--cache", "{cache}", "--grid-dir", "{grid}",
                            "--out", "{out}", "--minutes", "270"],
            "Different original numerical job")
    # The original profile may execve. Re-enter this same wrapper with every
    # trace argument before any observer starts, then the unchanged delegate
    # finds the already-matched original numerical environment.
    profile_path = BASE / PROFILE_ENTRY[0]
    require(digest(profile_path) == PROFILE_ENTRY[1], "Different original numerical profile")
    profile_spec = importlib.util.spec_from_file_location("_q151_original_H060_profile", profile_path)
    require(profile_spec is not None and profile_spec.loader is not None, "No original profile loader")
    profile_module = importlib.util.module_from_spec(profile_spec)
    sys.modules[profile_spec.name] = profile_module
    profile_spec.loader.exec_module(profile_module)
    FunctionType(profile_module.profile.__code__,
                 dict(profile_module.profile.__globals__, HERE=HERE))()
    beginning = time.monotonic()
    stopped = threading.Event()
    phase = ["loading_original_worker"]

    def observation(event):
        usage = resource.getrusage(resource.RUSAGE_SELF)
        value = dict(schema=SCHEMA, event=event, phase=phase[0],
                     observed_utc=datetime.now(timezone.utc).isoformat(),
                     elapsed_seconds=time.monotonic() - beginning,
                     max_rss_kib=usage.ru_maxrss,
                     cpu_user_seconds=usage.ru_utime,
                     cpu_system_seconds=usage.ru_stime,
                     run_id=os.environ.get("GITHUB_RUN_ID"),
                     source_commit=os.environ.get("GITHUB_SHA"),
                     wrapper=spec["entry"], delegate=DELEGATE,
                     numerical_plan=NUMERICAL_PLAN)
        print(json.dumps(value, sort_keys=True, separators=(",", ":")), flush=True)

    def heartbeat():
        while not stopped.wait(30):
            observation("runtime_heartbeat")

    observation("original_worker_started")
    monitor = threading.Thread(target=heartbeat, daemon=True, name="q151-runtime-heartbeat")
    monitor.start()
    faulthandler.enable(file=sys.stderr, all_threads=True)
    faulthandler.dump_traceback_later(240, repeat=True, file=sys.stderr)
    original = None
    try:
        module_spec = importlib.util.spec_from_file_location("_q151_original_H060_F51_runtime", source)
        require(module_spec is not None and module_spec.loader is not None, "No original Python loader")
        original = importlib.util.module_from_spec(module_spec)
        sys.modules[module_spec.name] = original
        module_spec.loader.exec_module(original)
        require(original.HERE == source and original.io.digest(source) == DELEGATE[1],
                "Different loaded original numerical source")
        phase[0] = "running_unchanged_original_worker"
        observation("original_worker_loaded")
        result = original.run(args)
        phase[0] = "original_worker_returned"
        observation("original_worker_returned")
        return result
    except Exception as error:
        phase[0] = "original_worker_exception"
        observation("original_worker_exception")
        writer = getattr(getattr(original, "io", None), "save", None)
        if writer is not None:
            try:
                writer(args.out / "H060_mobile_F51_stop.json",
                       dict(type=type(error).__name__, error=str(error),
                            trace=traceback.format_exc()[-4500:]))
            except Exception as delivery_error:
                print(json.dumps(dict(stop_record_write_failed=type(delivery_error).__name__)),
                      file=sys.stderr, flush=True)
        raise
    finally:
        faulthandler.cancel_dump_traceback_later()
        stopped.set()
        monitor.join(timeout=1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("plan", "cache", "grid-dir", "out", "trace-plan"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--trace-plan-sha256", required=True)
    parser.add_argument("--minutes", type=float, required=True)
    raise SystemExit(run(parser.parse_args()))
