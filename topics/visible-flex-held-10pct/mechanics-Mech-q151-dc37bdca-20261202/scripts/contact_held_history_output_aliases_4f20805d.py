"""Keep byte-identical held-history JSON mirrors readable at their original paths."""

import hashlib
import json
import os
import re
import stat
from pathlib import Path


START = "contact_source_path_from_actual_penalty_4f20805d.py"
HANDOFF = "contact_H060_actual_5deg_source_path_4f20805d.py"
PHASE = "contact_H060_phase_event_history_4f20805d.py"
SUCCESSOR = "contact_H060_first_cycle_from_measured_candidate_4f20805d.py"
MEASURED_CONTINUATIONS = (
    "contact_H060_phase_chronology_from_true_25_current_4f20805d.py",
    "contact_H060_first_return_after_30_current_products_4f20805d.py",
    "contact_H060_first_return_current_products_disk_4f20805d.py",
)
REGISTERED_SUCCESSORS = (SUCCESSOR, *MEASURED_CONTINUATIONS)
POINTER = "source_path_progress.json"
HASH = re.compile(r"[0-9a-f]{64}")
MEMBER = re.compile(r"[0-9a-f]{64}[.]json")
CASE = re.compile(r"extension-([0-9]+)-([A-Za-z0-9][A-Za-z0-9_-]{0,79})")


def argument(args, flag):
    if args.count(flag) != 1:
        raise ValueError("Missing or ambiguous held-history option")
    return args[args.index(flag) + 1]


def checked_document(path, digest):
    if not HASH.fullmatch(digest):
        raise ValueError("Invalid document hash")
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Different signed held-history document")
    return json.loads(data)


def parameter(task, args, flag):
    name = argument(args, flag)
    if not re.fullmatch(r"[{]task[}]/parameters/[\w.-]+[.]json", name):
        raise ValueError("Expected an in-project parameter file")
    digest = argument(args, flag + "-sha256")
    return checked_document(task / name.removeprefix("{task}/"), digest), digest


def pointer_objects(pointer):
    nodes = pointer["nodes"]
    candidates = pointer["candidates"]
    roles = {}
    for key, node in nodes.items():
        if not re.fullmatch(r"0|[1-9][0-9]{0,2}", key):
            raise ValueError("Invalid held-history node")
        for field in ("detail", "summary"):
            roles[("node", key, field)] = node[field]
    for key, candidate in candidates.items():
        if candidate["completed"]:
            roles[("candidate", key)] = candidate["entry"]
    if not all(MEMBER.fullmatch(name) for name in roles.values()):
        raise ValueError("Held-history object is not content addressed")
    return roles


def prior_manifest(task, dest, job, args, current):
    script = job["script"]
    if script == HANDOFF:
        registration, _ = parameter(task, args, "--handoff")
        if (registration["original_path_sha256"] != current["request_sha256"]
                or str(registration["original_artifact_id"]) != argument(args, "--resume-artifact-id")
                or registration["original_zip_sha256"] != argument(args, "--resume-zip-sha256")):
            raise ValueError("Different original path or archive")
        path = registration["original_receipt"]
        receipt_hash = registration["original_receipt_sha256"]
        pointer_hash = argument(args, "--resume-pointer-sha256")
        source = registration["original_source_sha"]
        driver = registration["original_driver_sha256"]
    else:
        registration, _ = parameter(task, args, "--resume")
        if ((script in REGISTERED_SUCCESSORS and (registration["physical_plan_sha256"] != current["request_sha256"]
                                      or registration["physical_model"] != current["physical_model"]))
                or not HASH.fullmatch(registration["zip_sha256"]) or int(registration["artifact_id"]) < 1):
            raise ValueError("Different prior physical model, plan or archive")
        path = registration["receipt_path"]
        receipt_hash = registration["receipt_sha256"]
        pointer_hash = registration["pointer_sha256"]
        source = registration["source_sha"]
        driver = (registration["previous_driver_sha256"] if script in REGISTERED_SUCCESSORS else
                  hashlib.sha256((task / "scripts" / script).read_bytes()).hexdigest())
    relative = Path(path)
    if (len(relative.parts) != 5 or relative.parts[:2] != ("results", "runs")
            or not relative.parts[2].isdigit() or not CASE.fullmatch(relative.parts[3])
            or relative.parts[4] != "run.json"):
        raise ValueError("Invalid prior run path")
    prior = task / relative
    if prior.resolve(strict=True) != task.resolve() / relative or prior.parent.resolve() == dest.resolve():
        raise ValueError("Invalid prior run location")
    old = checked_document(prior, receipt_hash)
    run, folder = relative.parts[2:4]
    attempt, case = CASE.fullmatch(folder).groups()
    identity = (run, attempt, case, source, driver)
    if tuple(old[k] for k in ("run_id", "attempt", "case", "source_sha", "script_sha256")) != identity:
        raise ValueError("Different producer identity")
    if script in MEASURED_CONTINUATIONS and old["job"]["script"] != registration["previous_driver"]:
        raise ValueError("Different registered predecessor driver")
    old_plan_flag = "--path-plan-sha256" if script == HANDOFF else "--plan-sha256"
    if argument(old["job"]["args"], old_plan_flag) != current["request_sha256"]:
        raise ValueError("Different prior job plan")
    if script != HANDOFF and (str(registration["run"]), registration["case"]) != (run, case):
        raise ValueError("Different registered parent")
    info = old["outputs"][POINTER]
    old_out = prior.parent / "output"
    ptr = old_out / POINTER
    if info["sha256"] != pointer_hash or ptr.stat().st_size != info["bytes"]:
        raise ValueError("Different original pointer")
    previous = checked_document(ptr, pointer_hash)
    if any(previous[k] != current[k] for k in ("schema", "physical_model", "request_sha256")):
        raise ValueError("Different held history")
    return old_out, old["outputs"], previous


def held_replay_candidates(task, output, dest, job, archive_id):
    """Map eligible future mirror paths to an existing copy in the same signed history."""
    try:
        script, args = job["script"], job["args"]
        if (script not in (START, HANDOFF, PHASE, *REGISTERED_SUCCESSORS) or not archive_id.isdigit()
                or int(archive_id) <= 0 or not (output / POINTER).is_file()):
            return {}
        current = json.loads((output / POINTER).read_bytes())
        flag = "--path-plan" if script in (START, HANDOFF) else "--plan"
        _, plan_hash = parameter(task, args, flag)
        if (current["schema"] != "q151-held-source-path-progress-v1"
                or current["request_sha256"] != plan_hash or not HASH.fullmatch(current["physical_model"])):
            return {}
        roles = pointer_objects(current)
        candidates = {}
        # The sorted collector copies path_objects before the corresponding source_step file.
        for key, node in current["nodes"].items():
            step = "source_step_%03d.json" % int(key)
            obj = node["summary"]
            candidates[step] = (dest / "output" / "path_objects" / obj, obj[:-5], None)
            if script in MEASURED_CONTINUATIONS:
                candidate = current["candidates"].get(key + "/source_predecessor")
                if (candidate and candidate["completed"] and candidate["index"] == int(key)
                        and candidate["name"] == "source_predecessor"):
                    field = "-".join(candidate[k] for k in ("operator_identity", "x_sha256", "d_sha256"))
                    face = current.get("physical_field_reads", {}).get(field)
                    if face and MEMBER.fullmatch(face):
                        name = "source_faces_%03d_source_predecessor.json" % int(key)
                        candidates[name] = (dest / "output" / "path_objects" / face, face[:-5], None)
        if script == START or (script == PHASE and "--resume" not in args):
            return candidates
        old_out, inventory, previous = prior_manifest(task, dest, job, args, current)
        old_roles = pointer_objects(previous)
        for role, obj in roles.items():
            if old_roles.get(role) != obj:
                continue
            name = "path_objects/" + obj
            info = inventory[name]
            if info["sha256"] == obj[:-5]:
                candidates[name] = (old_out / name, info["sha256"], info["bytes"])
        return candidates
    except (KeyError, IndexError, AttributeError, ValueError, TypeError, RuntimeError, OSError):
        return {}


def link_held_replay(source, target, identity, candidate, runs):
    if candidate is None:
        return False
    try:
        original, digest, size = candidate
        regular = original.resolve(strict=True)
        parts = regular.relative_to(runs.resolve(strict=True)).parts
        if (len(parts) != 5 or not parts[0].isdigit() or not CASE.fullmatch(parts[1])
                or parts[2:4] != ("output", "path_objects") or parts[4] != digest + ".json"
                or not stat.S_ISREG(regular.lstat().st_mode) or os.path.lexists(target)
                or identity["sha256"] != digest or regular.stat().st_size != identity["bytes"]
                or (size is not None and size != identity["bytes"])):
            return False
        data = regular.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest or source.read_bytes() != data:
            return False
        target.symlink_to(os.path.relpath(regular, target.parent))
        return True
    except (KeyError, ValueError, TypeError, RuntimeError, OSError):
        return False
