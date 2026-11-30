#!/usr/bin/env python3
"""Read one original job-log object only after complete HEAD metadata permits it.
Administrative observation only: never change or cancel the scientific run.
"""
from __future__ import annotations
import argparse, base64, datetime, hashlib, json, os, re, subprocess
import sys, tempfile, urllib.error, urllib.parse, urllib.request
from pathlib import Path

CONFIG = ".github/administrative/visible-larger-run156-log-observation/parameters.json"
SOURCE = ".github/administrative/visible-larger-run156-log-observation/observe.py"
WORKFLOW = ".github/workflows/visible-larger-run156-log-observation.yml"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
def identity(raw, path=None):
    result = {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
              "git_blob_sha": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}
    if path is not None:
        result["path"] = str(path)
    return result
def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_bytes(raw)
    temporary.replace(path)
    return identity(raw, path)
def url_record(url):
    parsed = urllib.parse.urlsplit(url)
    return {"scheme": parsed.scheme, "hostname": parsed.hostname, "path": parsed.path,
            "query_present_but_not_recorded": bool(parsed.query),
            "whole_url_sha256": hashlib.sha256(url.encode()).hexdigest()}
class GitFailure(RuntimeError):
    pass
def git(repo, arguments, check=True):
    header = "AUTHORIZATION: basic " + base64.b64encode(("x-access-token:" + TOKEN).encode()).decode()
    result = subprocess.run(["git", "-c", "http.https://github.com/.extraheader=" + header,
                             *arguments], cwd=str(repo) if repo else None,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=180)
    if check and result.returncode:
        raise GitFailure("Git command " + arguments[0] + " returned " + str(result.returncode))
    return result
def git_sha(repo, expression):
    value = git(repo, ["rev-parse", expression]).stdout.decode("ascii").strip()
    if not re.fullmatch("[0-9a-f]{40}", value):
        raise GitFailure("Unexpected Git identity")
    return value
def git_outcome(result):
    return {"returncode": result.returncode,
            "stdout": identity(result.stdout), "stderr": identity(result.stderr)}
def rules(repo, cfg):
    branch_head = git_sha(repo, "HEAD")
    git(repo, ["fetch", "--filter=blob:none", "--depth=1", "origin", "main"])
    main_head = git_sha(repo, "FETCH_HEAD")
    rows = {}
    for path, expected in cfg["expected_readmes"].items():
        on_branch = git_sha(repo, "HEAD:" + path)
        on_main = git_sha(repo, "FETCH_HEAD:" + path)
        rows[path] = {"expected": expected, "control_checkout": on_branch, "current_main": on_main,
                      "unchanged": on_branch == expected and on_main == expected}
    return {"utc": utc(), "control_head": branch_head, "current_main_fetch_head": main_head,
            "main_was_fetched_not_pulled": True, "readmes": rows,
            "all_unchanged": all(row["unchanged"] for row in rows.values()),
            "changed_rule_action": "Do not retrieve the job log; root must read the actual rule diff."}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, message, headers, newurl):
        return None
OPENER = urllib.request.build_opener(NoRedirect())
SAFE_HEADERS = ("date", "content-length", "content-type", "content-encoding", "transfer-encoding",
                "etag", "last-modified", "accept-ranges", "x-github-request-id",
                "x-ms-request-id", "x-ms-version", "x-ms-blob-type")
def permitted_url(url, cfg):
    parsed = urllib.parse.urlsplit(url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme != "https" or parsed.username or parsed.password or parsed.port not in (None, 443):
        return False
    return host in cfg["allowed_exact_hosts"] or any(host.endswith(suffix)
             for suffix in cfg["allowed_redirect_host_suffixes"])
def request_once(url, method, auth, extra=None):
    headers = {"User-Agent": "Astra-larger-administrative-job-log-observation",
               "Accept-Encoding": "identity",
               "Accept": "application/vnd.github+json" if urllib.parse.urlsplit(url).hostname == "api.github.com" else "text/plain"}
    if auth:
        headers["Authorization"] = "Bearer " + TOKEN
        headers["X-GitHub-Api-Version"] = "2026-03-10"
    headers.update(extra or {})
    request = urllib.request.Request(url, headers=headers, method=method)
    try:
        return OPENER.open(request, timeout=30)
    except urllib.error.HTTPError as error:
        return error
def metadata(response):
    return {"http_status": response.status,
            "headers": {name: response.headers.get_all(name, []) for name in SAFE_HEADERS}}
def one_header(meta, name):
    values = meta["headers"].get(name, [])
    return values[0].strip() if len(values) == 1 else None
def eligibility(meta, cfg):
    reasons = []
    length_text = one_header(meta, "content-length")
    length = int(length_text) if length_text is not None and length_text.isdecimal() else None
    ctype = one_header(meta, "content-type")
    mime = ctype.split(";", 1)[0].strip().lower() if ctype else None
    encoding_values = meta["headers"].get("content-encoding", [])
    encoding = encoding_values[0].strip().lower() if len(encoding_values) == 1 else None
    if meta["http_status"] != 200:
        reasons.append("Response is not HTTP 200.")
    if length is None or not 0 <= length < cfg["exclusive_original_byte_limit"]:
        reasons.append("No unambiguous whole Content-Length strictly below the original byte limit.")
    if mime not in cfg["allowed_text_mime_types"]:
        reasons.append("No explicit permitted text MIME type.")
    if ctype and "charset=" in ctype.lower():
        charset = ctype.lower().split("charset=", 1)[1].split(";", 1)[0].strip().strip('"')
        if charset not in ("utf-8", "utf8", "us-ascii", "ascii"):
            reasons.append("The declared charset is not UTF-8 or ASCII.")
    if len(encoding_values) > 1 or (encoding_values and encoding != "identity"):
        reasons.append("Content-Encoding is not absent or explicitly identity.")
    if meta["headers"].get("transfer-encoding"):
        reasons.append("Transfer-Encoding prevents the required whole-object length evidence.")
    return {"eligible": not reasons, "whole_content_length": length, "mime": mime, "reasons": reasons}

def head_chain(initial, cfg, result):
    url = initial
    auth = True
    seen = set()
    result["head_hops"] = []
    for hop in range(cfg["maximum_head_requests"]):
        if not permitted_url(url, cfg):
            result["decision"] = "redirect_host_or_transport_not_permitted"
            result["blocked_target"] = url_record(url)
            return None
        marker = hashlib.sha256(url.encode()).hexdigest()
        if marker in seen:
            result["decision"] = "redirect_loop_without_body_read"
            return None
        seen.add(marker)
        with request_once(url, "HEAD", auth) as response:
            meta = metadata(response)
            row = {"index": hop, "method": "HEAD", "utc": utc(),
                   "request": url_record(url), "authorization_present": auth, **meta}
            result["head_hops"].append(row)
            if response.status not in (301, 302, 303, 307, 308):
                return url, auth, meta
            locations = response.headers.get_all("location", [])
            if len(locations) != 1:
                result["decision"] = "ambiguous_redirect_without_body_read"
                return None
            next_url = urllib.parse.urljoin(url, locations[0])
            next_url = urllib.parse.urldefrag(next_url)[0]
            row["redirect_target"] = url_record(next_url)
            if urllib.parse.urlsplit(next_url).hostname != urllib.parse.urlsplit(url).hostname:
                auth = False
                row["authorization_stripped_on_cross_host"] = True
            url = next_url
    result["decision"] = "head_redirect_limit_without_body_read"
    return None

def credential_risks(text):
    checks = [
        ("github_token_pattern", r"(?:github_pat_[A-Za-z0-9_]{12,}|gh[pousr]_[A-Za-z0-9_]{20,})"),
        ("unmasked_authorization_value", r"(?i)authorization\s*[:=]\s*(?:basic|bearer)\s+(?!\*{3})[A-Za-z0-9_+/=.-]{12,}"),
        ("unmasked_secret_assignment", r"""(?i)(?:password|api[_-]?key|access[_-]?token|client[_-]?secret)\s*[:=]\s*["']?(?!\*{3}|redacted)[A-Za-z0-9_+/=.-]{16,}"""),
        ("signed_url_query", r"(?i)[?&](?:sig|signature|access_token|x-amz-signature|x-goog-signature)=(?!\*{3})(?:%[0-9a-f]{2}|[A-Za-z0-9_+/.=-]){8,}"),
        ("private_key_header", r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----"),
    ]
    reasons = [name for name, pattern in checks if re.search(pattern, text)]
    if TOKEN and (TOKEN in text or base64.b64encode(("x-access-token:" + TOKEN).encode()).decode() in text):
        reasons.append("current_observer_credential")
    return reasons

def observe(cfg, out):
    original_url = "https://api.github.com/repos/" + cfg["repository"] + "/actions/jobs/" + str(cfg["job_id"]) + "/logs"
    result = {"schema": "whole-original-job-log-metadata-observation-v1",
              "scope": "Administrative HTTP observation only; no science, run cancellation, source or parameter change.",
              "started_utc": utc(), "observer_run": os.environ["GITHUB_RUN_ID"],
              "observer_attempt": os.environ.get("GITHUB_RUN_ATTEMPT", "1"),
              "observer_source_commit": os.environ["GITHUB_SHA"],
              "observed_scientific_run": cfg["run_id"], "observed_job": cfg["job_id"],
              "observed_scientific_source_commit": cfg["scientific_source_commit"],
              "original_api_url": original_url, "original_get_requests": 0,
              "original_body_read": False, "topic_completion_claimed": False,
              "runtime": {"python_version": sys.version},
              "complete_configuration": cfg,
              "complete_source_identities": [identity(Path(path).read_bytes(), path)
                                             for path in (SOURCE, CONFIG, WORKFLOW)]}
    try:
        result["initial_rule_metadata"] = rules(Path.cwd(), cfg)
        if not result["initial_rule_metadata"]["all_unchanged"]:
            result["decision"] = "readme_changed_root_must_read_diff"
            return result
        final = head_chain(original_url, cfg, result)
        if final is None:
            return result
        url, auth, meta = final
        allowed = eligibility(meta, cfg)
        result["head_whole_object_eligibility"] = allowed
        if not allowed["eligible"]:
            result["decision"] = "metadata_only_no_original_GET"
            return result
        etag = one_header(meta, "etag")
        extra = {"If-Match": etag} if etag and not etag.lower().startswith("w/") else {}
        result["original_get_requests"] = 1
        with request_once(url, "GET", auth, extra) as response:
            actual = metadata(response)
            result["single_GET"] = {"utc": utc(), "request": url_record(url),
                                    "authorization_present": auth, "if_match_used": bool(extra), **actual}
            get_allowed = eligibility(actual, cfg)
            result["single_GET"]["whole_object_eligibility"] = get_allowed
            same = (get_allowed["eligible"]
                    and get_allowed["whole_content_length"] == allowed["whole_content_length"]
                    and one_header(actual, "content-type") == one_header(meta, "content-type")
                    and (etag is None or one_header(actual, "etag") == etag))
            if not same:
                result["decision"] = "GET_headers_changed_no_body_read"
                return result
            # One complete original read only. No Range, read(n), chunking, decompression or truncation.
            raw = response.read()
            if len(raw) != allowed["whole_content_length"]:
                result["decision"] = "original_read_length_mismatch_not_a_complete_original"
                result["received_identity_not_published_as_original"] = identity(raw)
                return result
        result["original_body_read"] = True
        result["complete_whole_original"] = identity(raw)
        try:
            text = raw.decode("utf-8")
            utf8_text = "\0" not in text
        except UnicodeDecodeError:
            text = None
            utf8_text = False
        result["complete_whole_original"]["verified_utf8_text_without_nul"] = utf8_text
        filename = "complete-original-job-log.txt" if utf8_text else "complete-original-job-log.bin"
        (out / filename).write_bytes(raw)
        result["original_artifact_relative_path"] = filename
        risks = credential_risks(text) if utf8_text else ["actual_content_not_verified_utf8_text"]
        result["whole_original_control_publication"] = {
            "eligible": utf8_text and not risks, "credential_risk_markers": risks,
            "screen_is_not_a_proof_of_absence_of_every_secret": True,
            "no_redaction_or_excerpt_performed": True}
        result["decision"] = "complete_original_received" if utf8_text else "metadata_text_claim_failed_actual_nontext_preserved_only_in_artifact"
        return result
    except Exception as error:
        result["decision"] = "actual_observation_exception_without_inferred_scientific_failure"
        result["exception"] = {"type": type(error).__name__}
        if isinstance(error, urllib.error.URLError):
            result["exception"]["reason_type"] = type(error.reason).__name__
        return result
    finally:
        result["finished_utc"] = utc()
        write_json(out / "status.json", result)

def publish(cfg, out):
    report_path = out / "status.json"
    result = json.loads(report_path.read_text())
    branch = cfg["observation_branch"]
    if branch in ("main", "visible-larger-root-recovery") or os.environ.get("GITHUB_REF_NAME") != branch:
        raise RuntimeError("Only the dedicated observation control branch may be written")
    repo = Path(tempfile.mkdtemp(prefix="run156-log-observer-publication-"))
    run, attempt = os.environ["GITHUB_RUN_ID"], os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    base = cfg["report_directory"]
    status_rel = base + "/status-" + run + "-" + attempt + ".json"
    log_rel = base + "/whole-job-log-" + run + "-" + attempt + ".txt"
    git(None, ["clone", "--filter=blob:none", "--depth=1", "--single-branch", "--branch", branch,
               "--no-checkout", "https://github.com/" + cfg["repository"] + ".git", str(repo)])
    git(repo, ["sparse-checkout", "set", "--no-cone", "/README.md",
               "/topics/visible-flex-larger-amplitude/README.md", "/" + status_rel, "/" + log_rel])
    git(repo, ["checkout", branch])
    git(repo, ["config", "user.name", "Astra-larger-e4e2a2bf-20261126"])
    git(repo, ["config", "user.email", "math-research-astra@users.noreply.github.com"])
    pulls, pushes = [], []
    result["actual_original_artifact"] = {
        "id": os.environ.get("OBSERVATION_ARTIFACT_ID") or None,
        "digest": os.environ.get("OBSERVATION_ARTIFACT_DIGEST") or None,
        "url": os.environ.get("OBSERVATION_ARTIFACT_URL") or None}
    def pulled(rebase_result):
        check = rules(repo, cfg)
        item = {"actual_pull_utc": utc(), "control_branch": branch,
                "git_pull_result": git_outcome(rebase_result), "rule_metadata": check}
        pulls.append(item)
        write_json(out / "publication" / "actual-pulls.json", pulls)
        if not check["all_unchanged"]:
            result["requires_root_actual_rule_diff_read"] = True
        return item
    while True:
        rebase = git(repo, ["pull", "--rebase", "origin", branch], False)
        pulled(rebase)
        if rebase.returncode:
            git(repo, ["rebase", "--abort"], False)
            git(repo, ["fetch", "--filter=blob:none", "origin", branch])
            git(repo, ["reset", "--hard", "origin/" + branch])
            rebase = git(repo, ["pull", "--rebase", "origin", branch])
            pulled(rebase)
        result["actual_control_pull_history"] = pulls
        result["previous_actual_push_attempts"] = pushes
        result["control_publication"] = {"branch": branch, "status_path": status_rel,
                                          "ordinary_cli_only": True, "main_untouched": True}
        paths = [status_rel]
        eligibility_record = result.get("whole_original_control_publication", {})
        if eligibility_record.get("eligible"):
            raw_path = out / result["original_artifact_relative_path"]
            raw = raw_path.read_bytes()
            if identity(raw) != {k: result["complete_whole_original"][k]
                                  for k in ("bytes", "sha256", "git_blob_sha")}:
                raise RuntimeError("Original whole log bytes changed before publication")
            target = repo / log_rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
            # Preserve the original blob bytes even if repository text attributes normalize line endings.
            stored = git(repo, ["hash-object", "-w", "--no-filters", "--", str(target)]).stdout.decode("ascii").strip()
            if stored != identity(raw)["git_blob_sha"]:
                raise RuntimeError("Original whole log Git object differs")
            git(repo, ["update-index", "--add", "--cacheinfo", "100644," + stored + "," + log_rel])
            eligibility_record["exact_original_control_file"] = identity(raw, log_rel)
        target = repo / status_rel
        body = (json.dumps(result, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()
        if len(body) >= 100000:
            raise RuntimeError("Complete administrative status exceeds the allowed small-text size")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body)
        git(repo, ["add", "--sparse", "--", *paths])
        if git(repo, ["diff", "--cached", "--quiet"], False).returncode == 0:
            receipt = {"utc": utc(), "unchanged": True, "branch": branch,
                       "head": git_sha(repo, "HEAD"), "status_identity": identity(body, status_rel)}
            write_json(out / "publication" / "actual-final-receipt.json", receipt)
            return receipt
        git(repo, ["commit", "-m", "Record complete administrative HEAD evidence for original Run156 job logs"])
        candidate = git_sha(repo, "HEAD")
        pushed = git(repo, ["push", "origin", "HEAD:refs/heads/" + branch], False)
        event = {"utc": utc(), "candidate_commit": candidate, "branch": branch, **git_outcome(pushed)}
        if pushed.returncode == 0:
            pushes.append(event)
            write_json(out / "publication" / "actual-pushes.json", pushes)
            receipt = {"utc": utc(), "candidate_commit": candidate, "push_returncode": 0,
                       "branch": branch, "status_identity": identity(body, status_rel)}
            write_json(out / "publication" / "actual-final-receipt.json", receipt)
            return receipt
        stderr = pushed.stderr.decode("utf-8", "replace").lower()
        nff = any(word in stderr for word in ("non-fast-forward", "fetch first", "remote contains"))
        if not nff:
            pushes.append(event)
            write_json(out / "publication" / "actual-pushes.json", pushes)
            raise GitFailure("Control publication failed for a reason other than non-fast-forward")
        # The next external operation after NFF is the required immediate ordinary rebase.
        rebased = git(repo, ["pull", "--rebase", "origin", branch], False)
        pulled(rebased)
        pushes.append(event)
        write_json(out / "publication" / "actual-pushes.json", pushes)
        if rebased.returncode:
            git(repo, ["rebase", "--abort"], False)
            git(repo, ["fetch", "--filter=blob:none", "origin", branch])
            git(repo, ["reset", "--hard", "origin/" + branch])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("observe", "publish"))
    parser.add_argument("--output", default="run156-log-observation-output")
    args = parser.parse_args()
    cfg = json.loads(Path(CONFIG).read_text())
    out = Path(args.output).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if not TOKEN:
        raise RuntimeError("Runtime GitHub token is required and is never persisted")
    if os.environ.get("GITHUB_REPOSITORY") != cfg["repository"]:
        raise RuntimeError("Wrong repository")
    if args.mode == "observe":
        result = observe(cfg, out)
        print(json.dumps({"decision": result["decision"], "status_identity": identity((out / "status.json").read_bytes())}))
        return 0
    try:
        receipt = publish(cfg, out)
        print(json.dumps(receipt))
        return 0
    except Exception as error:
        write_json(out / "publication" / "actual-publication-exception.json",
                   {"utc": utc(), "type": type(error).__name__, "main_untouched": True})
        print(json.dumps({"publication_exception_type": type(error).__name__}))
        return 1

if __name__ == "__main__":
    sys.exit(main())
