"""Run the Run140 production entry on frozen public source and report primary identities."""
import datetime
import hashlib
import importlib.metadata
import json
import os
import re
from pathlib import Path
import signal
import subprocess
import sys


def event(name, **values):
    print(json.dumps({"event": name, **values}, sort_keys=True, allow_nan=False), flush=True)


def identity(path):
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    return {"bytes": path.stat().st_size, "sha256": digest}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args], text=True, timeout=150).strip()


def verify_blob(repo, source, item, target):
    ref = f"{source}:{item['path']}"
    obj = git(repo, "rev-parse", ref)
    with target.open("wb") as stream:
        subprocess.run(["git", "-C", repo, "cat-file", "blob", obj], stdout=stream, check=True)
    actual = identity(target)
    if obj != item["git_blob_sha"] or any(actual[k] != item[k] for k in actual):
        raise ValueError(f"Frozen input identity mismatch at {ref}")
    return {"commit": source, "path": item["path"], "git_blob_sha": obj, **actual}


class RuleReader:
    marker = "<!--run140-original-rule-reads-->"
    handoff = "topics/visible-flex-larger-amplitude/HANDOFF.md"

    def __init__(self, repo, declaration):
        self.repo = repo
        self.previous = declaration["last_read_commit"]
        self.identities = declaration["readme_blobs"].copy()
        self.records = []
        self.changed = False
        self.last_published_head = None
        self.token = os.environ.pop("RUN140_MAIN_TOKEN", "")
        git(repo, "config", "user.name", "Run140 public science runner")
        git(repo, "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")

    def read(self, stop_science):
        git(self.repo, "pull", "--rebase", "origin", "main")
        head = git(self.repo, "rev-parse", "HEAD")
        current = {path: git(self.repo, "rev-parse", f"{head}:{path}") for path in self.identities}
        changed = [path for path in current if current[path] != self.identities[path]]
        utc = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
        stamp = f"{utc}@{head}"
        if stamp not in self.records:
            self.records.append(stamp)
        event("Run140-actual-public-main-pull", utc=utc, head=head, previous_read=self.previous,
              current_readme_blobs=current, changed=changed)
        if changed:
            self.changed = True
            stop_science()
            print("::error::Repository rules changed. Original production is stopped pending root review.", flush=True)
            for path in changed:
                if subprocess.run(["git", "-C", self.repo, "cat-file", "-e", self.previous],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
                    git(self.repo, "fetch", "--depth=1", "--filter=blob:none", "origin", self.previous)
                subprocess.run(["git", "-C", self.repo, "diff", "--no-ext-diff", self.previous,
                                head, "--", path], check=True)
        self.previous, self.identities = head, current
        return head

    def publish(self, head):
        if not self.token:
            raise RuntimeError("MR_TOKEN is unavailable for the Run140 HANDOFF push")
        path = self.repo / self.handoff
        original = path.read_bytes()
        lines = original.decode("utf-8").splitlines(keepends=True)
        matches = [i for i, line in enumerate(lines) if line.startswith(self.marker)]
        if len(matches) > 1:
            raise ValueError("Run140 HANDOFF marker appears multiple times")
        old = lines[matches[0]] if matches else ""
        past = re.findall(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ@[0-9a-f]{40}", old)
        stamps = list(dict.fromkeys([*past, *self.records]))
        status = " README差异待根处理，原计算已停止。" if self.changed else ""
        label = f"{self.marker} Run140 {os.environ['GITHUB_RUN_ID']}/{os.environ['GITHUB_RUN_ATTEMPT']} 双README实读 "
        line = label + " ".join(stamps) + status + "\n"
        if matches:
            lines[matches[0]] = line
        else:
            if lines and not lines[-1].endswith("\n"):
                lines.append("\n")
            lines.append(line)
        updated = "".join(lines).encode("utf-8")
        if len(updated) >= 10000:
            raise ValueError(f"Run140 HANDOFF update requires {len(updated)} bytes")
        if updated == original:
            self.last_published_head = head
            return True
        # main stays at the upstream read. The temporary detached commit contains this one file.
        git(self.repo, "switch", "--detach", "--quiet", head)
        try:
            path.write_bytes(updated)
            git(self.repo, "add", "--", self.handoff)
            git(self.repo, "commit", "-q", "-m", "Record Run140 actual public rule read", "--", self.handoff)
            commit = git(self.repo, "rev-parse", "HEAD")
        finally:
            git(self.repo, "restore", "--staged", "--worktree", "--", self.handoff)
            git(self.repo, "switch", "--quiet", "main")
        helper = '!f() { printf "username=x-access-token\\npassword=%s\\n" "$RUN140_CLI_TOKEN"; }; f'
        pushed = subprocess.run(["git", "-C", self.repo, "-c", "credential.helper=",
                                 "-c", f"credential.helper={helper}", "push", "origin",
                                 f"{commit}:refs/heads/main"],
                                env={**os.environ, "RUN140_CLI_TOKEN": self.token}, capture_output=True,
                                text=True, timeout=150)
        if pushed.returncode == 0:
            self.last_published_head = head
            event("Run140-HANDOFF-published", read_commit=head, publication=commit, records=len(stamps))
            return True
        reason = (pushed.stdout + pushed.stderr).lower()
        if any(term in reason for term in ("non-fast-forward", "fetch first", "cannot lock ref",
                                           "failed to update ref", "stale info")):
            event("Run140-HANDOFF-non-fast-forward", read_commit=head, candidate=commit)
            return False
        raise RuntimeError(f"Run140 ordinary HANDOFF push failed ({pushed.returncode}): {reason[-500:]}")

    def refresh(self, stop_science):
        while True:
            head = self.read(stop_science)
            if self.publish(head):
                return


def selected_output(work, relative, fields):
    path = work / relative
    if not path.is_file():
        return None
    record = {"path": relative, **identity(path)}
    try:
        with path.open(encoding="utf-8") as stream:
            document = json.load(stream)
        record["values"] = {k: document[k] for k in fields if k in document}
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        record["read_error"] = str(exc)
    return record


def main():
    base = Path(os.environ["RUNNER_TEMP"]) / "run140-host"
    main_repo = base / "main"
    frozen = base / "historical"
    params_path = base / "request.json"
    params = json.loads(params_path.read_text(encoding="utf-8"))
    source = os.environ["GITHUB_SHA"]
    rules = RuleReader(main_repo, params["instructions"])
    pending_record = False
    try:
        rules.refresh(lambda: None)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        event("Run140-initial-rule-administration-error", error=str(exc), read_commit=rules.previous)
        pending_record = True
        if not rules.records:
            raise
    if rules.changed:
        event("Run140-science-not-started-after-rule-change", last_actual_read=rules.previous)
        return 75
    origin = params["script_tree"]
    git(frozen, "init", "-q")
    git(frozen, "remote", "add", "origin", f"https://github.com/{os.environ['GITHUB_REPOSITORY']}.git")
    git(frozen, "config", "remote.origin.promisor", "true")
    git(frozen, "config", "remote.origin.partialclonefilter", "blob:none")
    git(frozen, "fetch", "--depth=1", "--filter=blob:none", "origin", origin["commit"])
    git(frozen, "sparse-checkout", "set", "--no-cone", f"/{origin['path']}/")
    git(frozen, "checkout", "--detach", "-q", origin["commit"])
    tree = git(frozen, "rev-parse", f"HEAD:{origin['path']}")
    if tree != origin["git_tree"]:
        raise ValueError("Frozen historical scripts tree differs from request")
    script = base / Path(params["entry"]["path"]).name
    primary = verify_blob(main_repo, source, params["entry"], script)
    helpers = [verify_blob(main_repo, source, item, base / Path(item["path"]).name)
               for item in params["scientific_modules"]]
    files = {}
    for role in ("legacy", "frame"):
        item = params["historical_files"][role]
        git(frozen, "fetch", "--depth=1", "--filter=blob:none", "origin", item["commit"])
        target = base / f"{role}.py"
        files[role] = verify_blob(frozen, item["commit"], item, target)
    parent_log = base / "predecessor.log"
    work = base / "work"
    work.mkdir()
    if identity(parent_log) != params["predecessor_log_identity"]:
        raise ValueError("The original signed predecessor log differs in whole length or SHA256")
    command = [sys.executable, "-u", str(script), str(frozen / origin["path"]), str(work),
               "--legacy-source", str(base / "legacy.py"), "--frame-source", str(base / "frame.py"),
               "--receipt", str(parent_log), *params["production_arguments"]]
    versions = {k: importlib.metadata.version(k) for k in ("numpy", "scipy", "mpmath")}
    versions.update(python=sys.version.split()[0], node=subprocess.check_output(["node", "--version"], text=True).strip())
    event("Run140-actual-source-and-runtime", run=os.environ["GITHUB_RUN_ID"],
          attempt=os.environ["GITHUB_RUN_ATTEMPT"], source=source, actual_request=identity(params_path),
          primary=primary, scientific_modules=helpers, historical_files=files, historical_scripts={**origin, "actual_tree": tree},
          predecessor={"job": params["predecessor_job"], **identity(parent_log)}, versions=versions,
          threads={k: os.environ[k] for k in params["thread_environment"]}, argv=command)
    child = subprocess.Popen(command, cwd=base, start_new_session=True)
    event("Run140-actual-science-pid", run=os.environ["GITHUB_RUN_ID"], pid=child.pid)
    def stop_for_rules():
        if child.poll() is None:
            try:
                os.killpg(child.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass

    try:
        delay = 60 if pending_record else params["instructions"]["pull_interval_seconds"]
        while True:
            try:
                status = child.wait(timeout=delay)
                break
            except subprocess.TimeoutExpired:
                try:
                    rules.refresh(stop_for_rules)
                except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
                    event("Run140-public-pull-error", error=str(exc), last_successful_read=rules.previous)
                    delay = 60
                else:
                    delay = params["instructions"]["pull_interval_seconds"]
                if rules.changed and child.poll() is None:
                    try:
                        child.wait(timeout=15)
                    except subprocess.TimeoutExpired:
                        try:
                            os.killpg(child.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
    finally:
        if child.poll() is None:
            stop_for_rules()
    if rules.last_published_head != rules.previous:
        try:
            rules.refresh(lambda: None)
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
            event("Run140-final-HANDOFF-error", error=str(exc), last_actual_read=rules.previous)
    selected = selected_output(work, "run140-selected-actual-manifest.json",
                               ["terminal_accepted_count", "terminal_common_grid_peak", "terminal_all_original_grid_peaks", "solver_sources", "physical_sha",
                                "chart_sha", "frozen", "terminal_whole_geometry", "own_source"])
    gram = selected_output(work, "continuous-whole-Gram/correlated-chart-Gram.json",
                           ["whole_domain", "threshold", "remaining", "passed_upper", "true_point_lower",
                            "rigorous_upper", "strict_whole_descent", "bridge_upper_at_most_one_part_per_million"])
    event("Run140-actual-host-return", pid=child.pid, science_returncode=status, selected=selected,
          continuous_gram=gram, last_successful_rules_read=rules.previous,
          last_published_read=rules.last_published_head, stopped_for_rule_change=rules.changed)
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as handle:
        print(f"science_returncode={status}", file=handle)
        print("selected_sha256=" + (selected["sha256"] if selected else "missing"), file=handle)
        print("gram_sha256=" + (gram["sha256"] if gram else "missing"), file=handle)
    return status if status >= 0 else 128 - status


if __name__ == "__main__":
    sys.exit(main())
