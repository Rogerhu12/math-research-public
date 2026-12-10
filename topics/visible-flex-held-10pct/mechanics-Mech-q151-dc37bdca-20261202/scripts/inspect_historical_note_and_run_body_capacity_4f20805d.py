"""Read-only whole-tree storage census and exact historical-body candidates.

This inspects storage identity only. No numerical module is imported, no
scientific JSON value is interpreted, and no tracked file is changed.
Candidates require a later narrow restoration category and actual net budget.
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
CASE = "inspect-historical-note-and-run-body-capacity"
SCHEMA = "q151-historical-note-and-run-body-capacity-v1"
SESSION = "Mech-q151-4f20805d-20261202"
NOTE = re.compile(r"notes/batch([1-9][0-9]*)[A-Za-z0-9_.-]*_4f20805d\.(?:json|md)")
RUN = re.compile(r"results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-[A-Za-z0-9._-]+/output/(?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.json")
COLUMNS = ["path_relative_to_engineering_base", "bytes", "git_blob_sha1", "sha256"]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encoded(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode()


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout


def run(args):
    plan_body = args.plan.read_bytes()
    require(sha256(plan_body).hexdigest() == args.plan_sha256, "Changed inspection plan")
    plan = json.loads(plan_body)
    require(plan["schema"] == SCHEMA and plan["case"] == CASE and
            plan["session"] == SESSION and
            plan["entry"] == ["scripts/" + HERE.name, sha256(HERE.read_bytes()).hexdigest()],
            "Different inspection entry")
    require(plan["maximum_note_batch_inclusive"] == 590 and
            plan["maximum_run_id_inclusive"] == 48319388235 and
            plan["minimum_body_bytes_exclusive"] == 2000 and
            plan["maximum_body_bytes_exclusive"] == 100000 and
            plan["target_bytes_per_family"] == 8000000 and
            plan["maximum_files_per_family"] == 200 and
            plan["report_maximum_bytes_exclusive"] == 95000 and
            plan["note_pattern"] == NOTE.pattern and plan["run_pattern"] == RUN.pattern,
            "Different bounded historical scope")
    repo = Path(os.fsdecode(git(BASE, "rev-parse", "--show-toplevel")).strip()).resolve()
    relative_base = BASE.relative_to(repo).as_posix()
    head = git(repo, "rev-parse", "HEAD").decode("ascii").strip()
    if os.environ.get("GITHUB_SHA"):
        require(head == os.environ["GITHUB_SHA"], "Checkout differs from actual source")
    command = ["ls-tree", "-r", "-z", "--full-tree", head, "--", relative_base + "/"]
    mode_counts, mode_bytes, suffix_counts, suffix_bytes = Counter(), Counter(), Counter(), Counter()
    directory_counts, directory_bytes = Counter(), Counter()
    errors, top = [], []
    families = {"historical_batch_notes": [], "historical_run_output_json": []}
    census_complete = True
    tracked = 0
    for entry in git(repo, *command).split(b"\0"):
        if not entry:
            continue
        metadata, path_bytes = entry.split(b"\t", 1)
        mode, kind, blob = metadata.decode("ascii").split()
        path = PurePosixPath(os.fsdecode(path_bytes))
        require(not path.is_absolute() and ".." not in path.parts, "Invalid tracked path")
        rel = path.relative_to(relative_base).as_posix()
        tracked += 1
        mode_counts[mode] += 1
        try:
            info = (BASE / rel).lstat()
        except OSError as exc:
            census_complete = False
            if len(errors) < 20:
                errors.append([rel, type(exc).__name__, str(exc)[:160]])
            continue
        regular = kind == "blob" and mode in ("100644", "100755") and stat.S_ISREG(info.st_mode)
        symbolic = kind == "blob" and mode == "120000" and stat.S_ISLNK(info.st_mode)
        if not (regular or symbolic):
            census_complete = False
            if len(errors) < 20:
                errors.append([rel, "mode_mismatch", mode, stat.S_IFMT(info.st_mode)])
            continue
        if symbolic:
            size = len(os.fsencode(os.readlink(BASE / rel)))
        else:
            size = info.st_size
        mode_bytes[mode] += size
        suffix = PurePosixPath(rel).suffix or "[none]"
        suffix_counts[suffix] += 1
        suffix_bytes[suffix] += size
        parts = PurePosixPath(rel).parts
        category = "/".join(parts[:2]) if len(parts) > 1 else parts[0]
        if parts[:2] == ("results", "runs"):
            category = "results/runs"
        directory_counts[category] += 1
        directory_bytes[category] += size
        top.append([rel, size, mode])
        if not regular or mode != "100644" or not 2000 < size < 100000:
            continue
        note, output = NOTE.fullmatch(rel), RUN.fullmatch(rel)
        if note and int(note.group(1)) <= 590:
            families["historical_batch_notes"].append([rel, size, blob])
        elif output and int(output.group(1)) <= 48319388235:
            families["historical_run_output_json"].append([rel, size, blob])
    results = {}
    for name, entries in families.items():
        basename_counts, basename_bytes = Counter(), Counter()
        for rel, size, _ in entries:
            basename = PurePosixPath(rel).name
            basename_counts[basename] += 1
            basename_bytes[basename] += size
        entries.sort(key=lambda row: (-row[1], row[0]))
        selected, gross = [], 0
        for rel, size, blob in entries:
            if len(selected) >= 200 or gross >= 8000000:
                break
            try:
                full = BASE / rel
                require(full.resolve().is_relative_to(repo), "External candidate")
                raw = full.read_bytes()
                require(len(raw) == size, "Candidate size changed")
                require(sha1(b"blob " + str(size).encode("ascii") + b"\0" + raw).hexdigest() == blob,
                        "Candidate differs from tracked Git blob")
                raw.decode("utf-8")
                selected.append([rel, size, blob, sha256(raw).hexdigest()])
                gross += size
            except (OSError, ValueError, UnicodeError) as exc:
                if len(errors) < 20:
                    errors.append([rel, type(exc).__name__, str(exc)[:160]])
        results[name] = dict(eligible_regular_files=len(entries),
                            eligible_body_bytes=sum(row[1] for row in entries),
                            basename_columns=["basename", "eligible_regular_files", "eligible_body_bytes"],
                            largest_basename_classes=[[key, basename_counts[key], basename_bytes[key]]
                                for key in sorted(basename_bytes, key=lambda item: (-basename_bytes[item], item))][:30],
                            pre_report_budget_selected_files=len(selected),
                            pre_report_budget_selected_gross_bytes=gross,
                            columns=COLUMNS, rows=selected)
    header = dict(schema=SCHEMA + "/result", session=SESSION, case=CASE,
        observed_utc=datetime.now(timezone.utc).isoformat(), run_id=os.environ.get("GITHUB_RUN_ID"),
        source_commit=head, base_relative_to_repository=relative_base,
        entry=plan["entry"],
        plan=[args.plan.resolve().relative_to(BASE).as_posix(), args.plan_sha256],
        enumeration=dict(git_arguments=command, git_object_sizes_requested=False,
                         tracked_entries=tracked, checkout_size_census_complete=census_complete,
                         observed_checkout_blob_bytes=sum(mode_bytes.values()),
                         mode_columns=["mode", "tracked_entries", "observed_bytes"],
                         modes=[[key, mode_counts[key], mode_bytes[key]] for key in sorted(mode_counts)],
                         directory_columns=["directory_category", "observed_entries", "observed_bytes"],
                         directories=[[key, directory_counts[key], directory_bytes[key]]
                                      for key in sorted(directory_bytes, key=lambda item: (-directory_bytes[item], item))][:40],
                         suffix_columns=["suffix", "observed_entries", "observed_bytes"],
                         suffixes=[[key, suffix_counts[key], suffix_bytes[key]]
                                   for key in sorted(suffix_bytes, key=lambda item: (-suffix_bytes[item], item))][:30],
                         largest_observed_files=sorted(top, key=lambda row: (-row[1], row[0]))[:25]),
        selection_scope=dict(note_pattern=NOTE.pattern, run_pattern=RUN.pattern,
                             maximum_note_batch_inclusive=590,
                             maximum_run_id_inclusive=48319388235,
                             workflow_completion_inferred=False,
                             minimum_body_bytes_exclusive=2000,
                             maximum_body_bytes_exclusive=100000,
                             target_bytes_per_family=8000000, maximum_files_per_family=200),
        diagnostics=errors, new_integrations=0, new_equilibria=0,
        scientific_values_parsed=False, scientific_values_reported=False,
        scientific_acceptance_changed=False, tracked_file_mutations_performed=[],
        protected_categories=["scripts", "parameters", "results/source_receipts",
                              "REPORT.md", "REPRODUCE.md", "RUN_LOG.md", "HANDOFF.md",
                              "SOURCE_MANIFEST.json", "notes/global_4f20805d"],
        scope="Storage metadata and complete-body identities only. No source, parameter, registry, figure or scientific field is changed. The run cutoff does not prove completion. Candidates require explicit later preservation and restoration; gross bytes do not establish net available capacity.")
    while True:
        result = dict(header)
        result["families"] = results
        for family in results.values():
            family["selected_files"] = len(family["rows"])
            family["selected_gross_bytes"] = sum(row[1] for row in family["rows"])
            family["omitted_for_report_budget_files"] = family["pre_report_budget_selected_files"] - family["selected_files"]
            family["omitted_for_report_budget_bytes"] = family["pre_report_budget_selected_gross_bytes"] - family["selected_gross_bytes"]
            family["prospective_net_released_bytes"] = None
        payload = encoded(result)
        if len(payload) < 95000:
            break
        # Prefer retaining the own-session provenance-note census. These rows
        # are only path and digest metadata, not encoded or split file bodies.
        name = ("historical_run_output_json" if results["historical_run_output_json"]["rows"]
                else "historical_batch_notes")
        require(results[name]["rows"], "Inspection header exceeds report budget")
        results[name]["rows"].pop()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(payload)
    print(json.dumps(dict(case=CASE, report_bytes=len(payload),
                          report_sha256=sha256(payload).hexdigest(),
                          selected={key: {"files": val["selected_files"],
                                          "gross_bytes": val["selected_gross_bytes"]}
                                    for key, val in results.items()},
                          mutations=0), sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--out", type=Path, required=True)
    run(parser.parse_args())
