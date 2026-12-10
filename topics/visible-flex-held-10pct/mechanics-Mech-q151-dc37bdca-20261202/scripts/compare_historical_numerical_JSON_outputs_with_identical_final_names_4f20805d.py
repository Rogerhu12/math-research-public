"""Read-only census of byte-identical historical output JSON bodies.

No scientific value is parsed or reported. Every selected alias and its retained
canonical body must match the checked-out Git blob and be byte-identical.
This produces candidates only; it does not install an alias restoration format.
"""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from hashlib import sha1, sha256
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
CASE = "match-complete-same-name-outputs-of-prior-shell-steps"
SCHEMA = "q151-same-leaf-completed-output-candidates-v1"
SESSION = "Mech-q151-4f20805d-20261202"
PATTERN = re.compile("results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-[A-Za-z0-9._-]+/output/(?:[A-Za-z0-9._-]+/){0,14}[A-Za-z0-9._-]+\\.json")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encoded(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode()


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout


def path_order(path):
    return int(PurePosixPath(path).parts[2]), path


def pack(groups):
    prefixes, tails, by_prefix, by_tail = [], [], {}, {}
    def coordinate(path):
        parts = PurePosixPath(path).parts
        prefix, tail = "/".join(parts[:-3]), "/".join(parts[-3:])
        if prefix not in by_prefix:
            by_prefix[prefix] = len(prefixes)
            prefixes.append(prefix)
        if tail not in by_tail:
            by_tail[tail] = len(tails)
            tails.append(tail)
        return [by_prefix[prefix], by_tail[tail]]
    rows = []
    for group, aliases in groups:
        row = {key: group[key] for key in ("bytes", "git_blob", "sha256")}
        row["canonical"] = coordinate(group["canonical"])
        row["aliases"] = [coordinate(path) for path in aliases]
        rows.append(row)
    return {"directory_prefixes": prefixes, "material_tails": tails, "groups": rows,
            "path_rule": "For coordinate [i,j], the exact relative path is directory_prefixes[i]+'/'+material_tails[j].",
            "body_data_present": False}


def run(args):
    raw_plan = args.plan.read_bytes()
    require(sha256(raw_plan).hexdigest() == args.plan_sha256, "Changed inspection plan")
    plan = json.loads(raw_plan)
    require(plan["schema"] == SCHEMA and plan["case"] == CASE and
            plan["session"] == SESSION and
            plan["entry"] == ["scripts/" + HERE.name, sha256(HERE.read_bytes()).hexdigest()],
            "Different registered duplicate-body inspection")
    require(plan["maximum_run_id_inclusive"] == 48570000000 and
            plan["minimum_body_bytes_exclusive"] == 1800 and
            plan["maximum_body_bytes_exclusive"] == 100000 and
            plan["target_duplicate_bytes"] == 8000000 and
            plan["maximum_selected_aliases"] == 4000 and
            plan["report_maximum_bytes_exclusive"] == 95000 and
            plan["path_pattern"] == PATTERN.pattern,
            "Different bounded historical material scope")
    repo = Path(os.fsdecode(git(BASE, "rev-parse", "--show-toplevel")).strip()).resolve()
    relative_base = BASE.relative_to(repo).as_posix()
    head = git(repo, "rev-parse", "HEAD").decode("ascii").strip()
    if os.environ.get("GITHUB_SHA"):
        require(os.environ["GITHUB_SHA"] == head, "Checkout differs from actual Actions source")
    command = ["ls-tree", "-r", "-z", "--full-tree", head, "--", relative_base + "/"]
    by_blob = defaultdict(list)
    counts = Counter()
    errors = []
    for entry in git(repo, *command).split(b"\0"):
        if not entry:
            continue
        metadata, path_bytes = entry.split(b"\t", 1)
        mode, kind, blob = metadata.decode("ascii").split()
        path = PurePosixPath(os.fsdecode(path_bytes))
        require(not path.is_absolute() and ".." not in path.parts, "Invalid tracked path")
        rel = path.relative_to(relative_base).as_posix()
        match = PATTERN.fullmatch(rel)
        if not match or kind != "blob" or mode != "100644":
            continue
        parts = PurePosixPath(rel).parts
        require(6<=len(parts)<=20 and all(k not in ('.','..') for k in parts),'Unexpected output path')
        if 'material_fields' in parts and parts[-1].endswith('_measured.json'):
            continue  # exclude the entire earlier alias class, including canonical members
        if int(match.group(1)) > plan["maximum_run_id_inclusive"]:
            counts["newer_run_excluded"] += 1
            continue
        counts["historical_matching_paths"] += 1
        full = BASE / rel
        try:
            info = full.lstat()
        except FileNotFoundError:
            counts["missing_checkout_body"] += 1
            continue
        if not stat.S_ISREG(info.st_mode) or not full.resolve().is_relative_to(repo):
            counts["nonregular_or_external_body"] += 1
            continue
        if not 1800 < info.st_size < 100000:
            counts["body_outside_complete_size_window"] += 1
            continue
        by_blob[(blob,parts[-1])].append((rel, info.st_size))
    groups = []
    for (blob,leaf), entries in by_blob.items():
        if len(entries) < 2:
            counts["unique_blob_bodies_not_read"] += len(entries)
            continue
        canonical_raw = None
        group = None
        for rel, size in sorted(entries, key=lambda row: path_order(row[0])):
            try:
                raw = (BASE / rel).read_bytes()
                require(len(raw) == size, "Body size changed during inspection")
                actual_blob = sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
                require(actual_blob == blob, "Body differs from the tracked Git object")
                digest = sha256(raw).hexdigest()
                counts["complete_bodies_hashed"] += 1
                if canonical_raw is None:
                    canonical_raw = raw
                    group = dict(canonical=rel, bytes=len(raw), git_blob=blob,
                                 sha256=digest, aliases=[])
                else:
                    require(raw == canonical_raw and digest == group["sha256"] and
                            len(raw) == group["bytes"], "Same-blob bodies are not byte-identical")
                    group["aliases"].append(rel)
                    counts["exact_alias_byte_comparisons"] += 1
            except (OSError, ValueError) as exc:
                counts["body_validation_error"] += 1
                if len(errors) < 12:
                    errors.append([rel, type(exc).__name__, str(exc)[:180]])
        if group and group["aliases"]:
            groups.append(group)
    groups.sort(key=lambda group: (-group["bytes"], -len(group["aliases"]),
                                   path_order(group["canonical"])))
    available_aliases = sum(len(group["aliases"]) for group in groups)
    available_bytes = sum(group["bytes"] * len(group["aliases"]) for group in groups)
    selected = []
    selected_count = selected_bytes = 0
    for group in groups:
        chosen = []
        for alias in group["aliases"]:
            if selected_bytes >= plan["target_duplicate_bytes"] or selected_count >= plan["maximum_selected_aliases"]:
                break
            chosen.append(alias)
            selected_count += 1
            selected_bytes += group["bytes"]
        if chosen:
            selected.append((group, chosen))
        if selected_bytes >= plan["target_duplicate_bytes"] or selected_count >= plan["maximum_selected_aliases"]:
            break
    header = dict(schema=SCHEMA + "/result", session=SESSION, case=CASE,
        observed_utc=datetime.now(timezone.utc).isoformat(),
        run_id=os.environ.get("GITHUB_RUN_ID"), source_commit=head,
        base_relative_to_repository=relative_base, entry=plan["entry"],
        plan=[args.plan.resolve().relative_to(BASE).as_posix(), args.plan_sha256],
        enumeration=dict(git_arguments=command, git_object_sizes_requested=False,
                         path_pattern=PATTERN.pattern, allowed_path_lengths=[6,20],
                         git_mode="100644", maximum_run_id_inclusive=48570000000,
                         all_attempts_in_scope=True, workflow_completion_inferred=False),
        available=dict(verified_duplicate_groups=len(groups),
                       verified_aliases=available_aliases, repeated_body_bytes=available_bytes),
        validation_counts=dict(counts), diagnostics=errors,
        target_duplicate_bytes=8000000, maximum_selected_aliases=4000,
        canonical_bodies_retained=True, alias_chains_proposed=False,
        numerical_values_parsed=False, numerical_values_reported=False,
        scientific_imports=[], scientific_acceptance_changed=False,
        new_integrations=0, new_equilibria=0, tracked_file_mutations_performed=[],
        scope="Historical published-body candidates only. A run-number cutoff does not prove workflow completion. Full source bytes are checked, not numerical validity. Only byte-identical, equal-basename, regular numerical output candidates. No body is serialized into this report. Any later alias restoration needs a separate exact grammar and actual net-capacity calculation.")
    while True:
        result = dict(header)
        result["selection"] = pack(selected)
        result["selection"].update(
            selected_groups=len(selected),
            selected_aliases=sum(len(aliases) for _, aliases in selected),
            repeated_body_bytes=sum(group["bytes"] * len(aliases) for group, aliases in selected),
            prospective_net_released_bytes=None,
            net_capacity_gate="Not assessed: actual pointer, registry and helper sizes are not yet available.")
        payload = encoded(result)
        if len(payload) < plan["report_maximum_bytes_exclusive"]:
            break
        require(selected, "Inspection header exceeds the registered report limit")
        selected[-1][1].pop()
        if not selected[-1][1]:
            selected.pop()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(payload)
    print(json.dumps(dict(case=CASE, report_bytes=len(payload),
        report_sha256=sha256(payload).hexdigest(),
        available_repeated_body_bytes=available_bytes,
        selected_aliases=result["selection"]["selected_aliases"],
        selected_repeated_body_bytes=result["selection"]["repeated_body_bytes"],
        mutations=0), sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--out", type=Path, required=True)
    run(parser.parse_args())
