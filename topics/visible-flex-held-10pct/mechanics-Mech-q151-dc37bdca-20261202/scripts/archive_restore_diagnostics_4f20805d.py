"""Report archive restore failures and retry transient Git transfers."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time


# Match only known phrases, so neither command arguments nor server-supplied
# URLs, headers, or body text are written to the diagnostic artifact.
PERMANENT = re.compile(
    r"authentication failed|permission denied|access denied|repository not found|"
    r"could not read username|authorization failed|pathspec|invalid path|"
    r"hash mismatch|checksum mismatch|corrupt object|object file .{1,300}? is empty|"
    r"no space left on device|(?:returned error: |HTTP(?:/\d(?:\.\d)?)?\s+)4\d\d",
    re.I,
)
TRANSIENT = re.compile(
    r"(?:returned error: |HTTP(?:/\d(?:\.\d)?)?\s+)5\d\d|"
    r"operation timed out|connection timed out|connection reset by peer|"
    r"temporary failure in name resolution|remote end hung up unexpectedly|"
    r"empty reply from server|TLS connection was non-properly terminated|"
    r"HTTP/2 stream \d{1,12} was not closed cleanly|"
    r"curl (?:18|28|52|55|56)\b",
    re.I,
)


def git_reason(stderr):
    message = (stderr or b"").decode("utf-8", errors="replace")
    match = PERMANENT.search(message)
    if match:
        # A malformed object name can be embedded in this one diagnostic.
        return False, "empty object file" if match[0].lower().startswith("object file ") else match[0][:96]
    match = TRANSIENT.search(message)
    if match:
        return True, match[0][:96]
    return False, "unclassified Git failure"


def git_transfer(root, *args):
    for attempt in range(1, 4):
        result = subprocess.run(["git", *args], cwd=root, stderr=subprocess.PIPE)
        if result.returncode == 0:
            return
        transient, reason = git_reason(result.stderr)
        if not transient or attempt == 3:
            error = subprocess.CalledProcessError(result.returncode, result.args, stderr=result.stderr)
            error.restore_attempts = attempt
            raise error
        print(f"Retrying Git {args[0]} after {reason} (attempt {attempt})", file=sys.stderr)
        time.sleep(2 ** attempt)


@contextmanager
def record_failure(component):
    try:
        yield
    except Exception as error:
        try:
            runner_temp = os.environ.get("RUNNER_TEMP")
            if runner_temp:
                record = {
                    "component": component, "exception": type(error).__name__,
                    "run_id": os.environ.get("GITHUB_RUN_ID", "")[:32],
                    "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT", "")[:12],
                    "case": re.sub(r"[^A-Za-z0-9_.-]", "_", os.environ.get("CASE", ""))[:128],
                }
                frame = error.__traceback__
                while frame.tb_next:
                    frame = frame.tb_next
                record["step"] = frame.tb_frame.f_code.co_name[:80]
                record["line"] = frame.tb_lineno
                if isinstance(error, subprocess.CalledProcessError):
                    subcommand = error.cmd[1] if isinstance(error.cmd, (list, tuple)) and len(error.cmd) > 1 else ""
                    record.update(step=subcommand if subcommand in ("fetch", "restore", "rev-parse") else "git",
                                  returncode=error.returncode, stderr_excerpt=git_reason(error.stderr)[1],
                                  attempts=getattr(error, "restore_attempts", 1))
                elif isinstance(error, OSError):
                    record["errno"] = error.errno
                elif isinstance(error, ValueError):
                    # Only static validation messages defined by these restorers.
                    reason = str(error).partition(":")[0]
                    if re.fullmatch(r"(?:Out-of-scope|Invalid|Different|Unexpected|Incomplete|Original|Existing|Restoration) [A-Za-z -]{1,96}", reason):
                        record["validation"] = reason
                folder = Path(runner_temp) / "q151-output"
                folder.mkdir(parents=True, exist_ok=True)
                body = json.dumps(record, ensure_ascii=True, sort_keys=True) + "\n"
                (folder / "archive_restore_failure.json").write_text(body, encoding="utf-8")
        except Exception:
            print("Could not write the archive restore diagnostic", file=sys.stderr)
        raise
