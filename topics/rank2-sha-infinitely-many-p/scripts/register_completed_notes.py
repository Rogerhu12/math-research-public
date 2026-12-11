#!/usr/bin/env python3
"""Register completed rank-two proofs through an ordinary sparse git checkout."""
from __future__ import annotations
import base64
import datetime as dt
import json
import os
import pathlib
import posixpath
import re
import subprocess
import time

ROOT = pathlib.Path(__file__).resolve().parents[3]
TOPIC = ROOT / "topics/rank2-sha-infinitely-many-p"
env = os.environ.copy()
token = env.get("RANK2_ACTION_TOKEN", "")
if token:
    env["GIT_CONFIG_COUNT"] = "1"
    env["GIT_CONFIG_KEY_0"] = "http.https://github.com/.extraheader"
    env["GIT_CONFIG_VALUE_0"] = "AUTHORIZATION: basic " + base64.b64encode(
        ("x-access-token:" + token).encode()
    ).decode()
env["GIT_TERMINAL_PROMPT"] = "0"

def git(*args, check=True):
    p = subprocess.run(["git", *args], cwd=ROOT, env=env, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode and check:
        raise RuntimeError("git " + args[0] + " failed:\n" + p.stdout)
    return p

def utc():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

request_path = pathlib.Path(os.environ.get(
    "RANK2_REGISTER_REQUEST", str(TOPIC / "notes/registration-request.json")
))
request = json.loads(request_path.read_text())
session = request["session"]
revision_line = re.compile(r"^最近读过的提交：([0-9a-f]{40})$", re.M)
reviewed = revision_line.search((TOPIC / "HANDOFF.md").read_text())[1]
if git("--no-lazy-fetch", "cat-file", "-e", reviewed + "^{commit}", check=False).returncode:
    git("fetch", "--filter=blob:none", "--depth=1", "origin", reviewed)
if not re.fullmatch(r"[0-9a-f]{40}", reviewed):
    raise ValueError("invalid reviewed commit")
git("config", "user.name", "rank2-sha research")
git("config", "user.email", "rank2-sha-research@users.noreply.github.com")

def pull():
    global reviewed
    p = git("pull", "--rebase", "origin", "main")
    print(p.stdout, flush=True)
    head = git("rev-parse", "origin/main").stdout.strip()
    diff = git("diff", "--no-ext-diff", reviewed, head, "--", "README.md",
               "topics/rank2-sha-infinitely-many-p/README.md").stdout
    print("ACTUAL_PULL", utc(), head, flush=True)
    if diff:
        print("RULE_DIFF_REQUIRES_READING\n" + diff, flush=True)
        raise RuntimeError("Read changed rule files before continuing registration")
    reviewed = head
    return head, utc()

def update_handoff(handoff, head, section=""):
    content = revision_line.sub("最近读过的提交：" + head, handoff.read_text())
    marker = "## 新增数学结论"
    base, _, rest = content.partition(marker)
    rows = [x for x in rest.split("\n### ") if x.strip()]
    if section:
        rows.append(section.split("### ", 1)[1])
    body = base + marker + "\n"
    for row in reversed(rows):
        part = "\n### " + row.strip() + "\n"
        if len((body + part).encode()) > 9600:
            break
        body += part
    # Keep the newest entries last. The result index contains the whole list.
    chosen = body.split("\n### ")
    write_checked(handoff, chosen[0] + "".join("\n### " + r for r in reversed(chosen[1:])))

def write_checked(path, text):
    data = text.encode("utf-8")
    if len(data) >= 100000:
        raise ValueError(str(path) + " would exceed 100 KB")
    path.write_bytes(data)

LINK = re.compile(r"\[([^\]\n]*)\]\(([^)\n]*)\)")
OPENING = re.compile(
    r"(?m)^ {0,3}(?P<fence>`{3,}|~{3,})(?P<info>[^\n]*)(?:\n|$)"
    r"|(?P<ticks>`+)|(?P<tex>\\[\[(])|(?P<dollars>\${1,2})"
)
PREFIX = "../notes/"


def escaped(text, offset):
    start = offset
    while start and text[start - 1] == "\\":
        start -= 1
    return (offset - start) % 2 == 1


def protected_spans(text):
    """Return disjoint half-open math and code intervals in source order."""
    spans = []
    offset = 0
    while opening := OPENING.search(text, offset):
        start, offset = opening.span()
        fence = opening["fence"]
        if fence:
            if fence.startswith("`") and "`" in opening["info"]:
                offset = opening.end("fence")
                continue
            end_fence = re.compile(
                r"(?m)^ {0,3}" + re.escape(fence[0]) + "{"
                + str(len(fence)) + r",}[ \t]*(?:\n|$)"
            ).search(text, offset)
            offset = end_fence.end() if end_fence else len(text)
        elif escaped(text, start):
            continue
        elif ticks := opening["ticks"]:
            closing = re.compile(r"(?<!`)" + ticks + r"(?!`)").search(text, offset)
            if not closing:
                continue
            offset = closing.end()
        else:
            delimiter = opening.group()
            stop = {"\\(": "\\)", "\\[": "\\]"}.get(delimiter, delimiter)
            # A single opening dollar touches its math on the right. An
            # escaped terminator is data. Double dollars may span paragraphs.
            if delimiter == "$" and (offset == len(text) or text[offset].isspace()):
                continue
            end = text.find(stop, offset)
            while end >= 0:
                valid = not escaped(text, end)
                if delimiter == "$":
                    valid = (valid and end > offset and not text[end - 1].isspace()
                             and text[end - 1] != "$" and not text.startswith("$$", end))
                if valid:
                    break
                end = text.find(stop, end + len(stop))
            if end < 0:
                continue
            offset = end + len(stop)
        spans.append((start, offset))
    return spans


def span_checker(text):
    spans = iter(protected_spans(text))
    current = next(spans, None)

    def contains(position):
        nonlocal current
        while current and position >= current[1]:
            current = next(spans, None)
        return current is not None and current[0] <= position

    return contains


def rebase_link(match, source):
    target = match.group(2)
    if (re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target)
            or target.startswith(("#", "/")) or any(c.isspace() for c in target)):
        return match.group()
    file, mark, anchor = target.partition("#")
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), file))
    new = posixpath.relpath(resolved, "results")
    return "[" + match.group(1) + "](" + new + mark + anchor + ")"


def adjust_links(text, source):
    protected = span_checker(text)
    return LINK.sub(lambda m: m.group() if protected(m.start()) else rebase_link(m, source), text)


def check_link_formatter():
    source = "notes/example.md"
    for original, expected in [
        (r"$[t](A)$ $$[n](B)$$ \([q](C)\) \[[r](D)\]",
         r"$[t](A)$ $$[n](B)$$ \([q](C)\) \[[r](D)\]"),
        ("[proof](proof.md#result)", "[proof](../notes/proof.md#result)"),
        (r"[the $p$-adic and \(q\) tests](companion.md)",
         r"[the $p$-adic and \(q\) tests](../notes/companion.md)"),
        ("`[x](a)`\n~~~text\n[x](b)\n~~~\n```\n[x](c)\n```\n",
         "`[x](a)`\n~~~text\n[x](b)\n~~~\n```\n[x](c)\n```\n"),
    ]:
        if adjust_links(original, source) != expected:
            raise AssertionError("link formatter failed for " + repr(original))


def confirmed_repair(text, source_text, source):
    """Remove legacy prefixes only on complete lines replayed from this source."""
    legacy = LINK.sub(lambda m: rebase_link(m, source), source_text)
    fixed = adjust_links(source_text, source)
    versions = {}
    for before, after in zip(legacy.splitlines(True), fixed.splitlines(True), strict=True):
        # Identical lines can occur in different math/code contexts.
        versions.setdefault(before, set()).add(after)
    protected = span_checker(text)
    output = []
    count = 0
    position = 0
    for line in text.splitlines(True):
        choices = versions.get(line, set())
        wanted = next(iter(choices)) if len(choices) == 1 else line
        trial = line
        if wanted != line:
            edits = [
                old.start(2)
                for old, new in zip(LINK.finditer(line), LINK.finditer(wanted))
                if old[1] == new[1] and old[2] == PREFIX + new[2]
                and protected(position + old.start())
            ]
            for at in reversed(edits):
                trial = trial[:at] + trial[at + len(PREFIX):]
            if trial == wanted:
                count += len(edits)
            else:
                trial = line
        output.append(trial)
        position += len(line)
    return "".join(output), count


def publish_with_rebase(label, handoff):
    attempts = 0
    while True:
        changes = git("diff", "--no-renames", "--name-status",
                      "origin/main...HEAD").stdout
        print("CHANGED_PATHS", changes, flush=True)
        if git("rev-list", "--count", "origin/main..HEAD").stdout.strip() != "1":
            raise RuntimeError("inspect the unpublished commits before pushing")
        for row in changes.splitlines():
            mode, name = row.split("\t", 1)
            if mode not in {"A", "M"} or not name.startswith(str(TOPIC.relative_to(ROOT)) + "/"):
                raise RuntimeError("inspect changes outside this registration")
        pushed = git("push", "origin", "HEAD:main", check=False)
        print(pushed.stdout, flush=True)
        if pushed.returncode == 0:
            print("PUBLISHED", label, git("rev-parse", "HEAD").stdout.strip(), flush=True)
            break
        attempts += 1
        new_head, new_when = pull()
        staged_after = []
        update_handoff(handoff, new_head)
        git("add", "--", str(handoff.relative_to(ROOT)), *staged_after)
        if git("rev-list", "--count", "origin/main..HEAD").stdout.strip() == "0":
            return
        git("commit", "--amend", "--no-edit")
        if "non-fast-forward" not in pushed.stdout and "fetch first" not in pushed.stdout:
            time.sleep(min(5 * attempts, 30))


def save_latest_revision(label, head, when):
    handoff = TOPIC / "HANDOFF.md"
    staged = []
    update_handoff(handoff, head)
    if len(handoff.read_bytes()) >= 10000:
        raise RuntimeError("HANDOFF exceeds 10 KB")
    git("add", "--", *staged, str(handoff.relative_to(ROOT)))
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        return
    git("commit", "-m", "Refresh the current handoff")
    publish_with_rebase(label, handoff)


def repair_math_links():
    head, when = pull()
    changed = []
    total = 0
    for result in sorted((TOPIC / "results").glob("R*.md")):
        original = result.read_bytes().decode("utf-8")
        if "](" + PREFIX not in original:
            continue
        protected = span_checker(original)
        if not any(protected(m.start()) and m[2].startswith(PREFIX)
                   for m in LINK.finditer(original)):
            continue
        source_match = re.search(r"^完整原稿见 \[来源笔记\]\(\.\./(notes/[^)\n]+)\)", original, re.M)
        if not source_match:
            continue
        source = source_match[1]
        if ".." in pathlib.PurePosixPath(source).parts:
            raise ValueError("invalid source link in " + result.name)
        source_text = (TOPIC / source).read_bytes().decode("utf-8")
        corrected, count = confirmed_repair(original, source_text, source)
        if count:
            print("SOURCE_CONFIRMED_REPAIR", result.name, count, source, flush=True)
            changed.append((result, corrected))
            total += count

    print("REPAIR_TOTAL", total, "FILES", len(changed), flush=True)
    if not changed:
        save_latest_revision("link-repair", head, when)
        return
    if "expected_repairs" in request and total != request["expected_repairs"]:
        raise RuntimeError("repair count differs from the request; no files written")
    staged = []
    handoff = TOPIC / "HANDOFF.md"
    for path, content in changed:
        write_checked(path, content)
        staged.append(str(path.relative_to(ROOT)))
    update_handoff(handoff, head)
    if len(handoff.read_bytes()) >= 10000:
        raise RuntimeError("HANDOFF exceeds 10 KB")
    git("add", "--", *staged, str(handoff.relative_to(ROOT)))
    git("commit", "-m", "Restore source-confirmed mathematical notation in registered proofs")
    publish_with_rebase("link-repair", handoff)


check_link_formatter()
if request.get("repair_math_links") is True:
    repair_math_links()
    raise SystemExit(0)



if request.get("sync_only") is True:
    head, when = pull()
    save_latest_revision("hourly-sync", head, when)
    raise SystemExit(0)

for supplement in request.get("supplements", []):
    number = int(supplement["number"])
    head, when = pull()
    source = supplement["source"]
    if not source.startswith("notes/") or ".." in pathlib.PurePosixPath(source).parts:
        raise ValueError("supplement source must be a topic note")
    src = TOPIC / source
    dst = TOPIC / supplement["result"]
    if dst.parent != TOPIC / "results" or not dst.name.startswith("R" + str(number) + "-"):
        raise ValueError("invalid supplement destination")
    original = dst.read_text()
    marker = "## 补证：" + supplement["title"]
    body = ("\n\n" + marker + "\n\n完整补证原稿见 [来源笔记](../" + source
            + ")。以下保留全部证明正文。\n\n" + adjust_links(src.read_text(), source))
    if marker in original:
        if body not in original:
            raise RuntimeError("existing supplement differs; do not overwrite")
        save_latest_revision("R" + str(number) + "-supplement", head, when)
        continue
    if len((original + body).encode("utf-8")) >= 100000:
        raise RuntimeError("supplement requires a separate result volume")
    staged = []
    handoff = TOPIC / "HANDOFF.md"
    write_checked(dst, original + body)
    log = TOPIC / "log.md"
    summary = supplement["summary"]
    write_checked(log, log.read_text() + "\n" + when + "｜" + session
                  + "｜R" + str(number) + "补证：" + supplement["title"] + "。"
                  + summary + "\n")
    update_handoff(handoff, head, "\n### R" + str(number) + "补证：" + supplement["title"] + "\n\n"
                  + summary + "[完整证明](" + supplement["result"] + ")。\n")
    if len(handoff.read_bytes()) >= 10000:
        raise RuntimeError("HANDOFF exceeds 10 KB")
    staged += [str(p.relative_to(ROOT)) for p in (dst, log, handoff)]
    git("add", "--", *staged)
    git("commit", "-m", "Complete R" + str(number) + ": " + supplement["title"])
    publish_with_rebase("R" + str(number) + "-supplement", handoff)


def current_page(path, number, when, staged):
    # Preserve the previous volume verbatim. Log archives are in log/ and
    # the old entries continue to use the topic root for relative links.
    old = path.read_text()
    if len(old.encode()) < 94000:
        return old
    last = str(number - 1)
    date = when[:10].replace("-", "")
    if path.name == "results.md":
        if not re.search(r"(?m)^- \*\*R" + last + r"\b", old):
            raise RuntimeError("previous result missing before index rotation")
        target = "results-through-r" + last + "-" + date + ".md"
        fresh = ("# 结论与未闭门记录\n\n[截至 R" + last + " 的完整索引](" + target
                 + ") 保存全部先前条目和更早归档链。主目标尚未完成。\n\n"
                 + "## 新增结论（" + session + "）\n")
    elif path.name == "log.md":
        target = "log/log-through-r" + last + "-" + date + "-" + when[11:16].replace(":", "") + ".md"
        fresh = ("# 研究日志\n\n[截至 R" + last + " 的完整日志](" + target
                 + ") 保存全部先前条目和归档链。归档中的相对路径以课题根目录为基准。\n")
    else:
        raise ValueError("unexpected rotation target")
    archive = TOPIC / target
    if archive.exists() or archive.is_symlink() or archive.parent.is_symlink():
        raise FileExistsError(target)
    archive.parent.mkdir(exist_ok=True)
    with archive.open("xb") as f:
        f.write(path.read_bytes())
    staged.append(str(archive.relative_to(ROOT)))
    return fresh



# Apply reviewed literal corrections to paired source and result volumes.
# These edits retain the proof and its scope; each group is a separate git commit.
for repair in request.get("literal_repairs", []):
    head, when = pull()
    paths = []
    planned = []
    for relative in repair["paths"]:
        if (not re.fullmatch(r"(?:notes/\d{4}-\d{2}-\d{2}-[a-z0-9-]+|results/R\d+-[a-z0-9-]+)\.md", relative)
                or ".." in pathlib.PurePosixPath(relative).parts):
            raise ValueError("invalid literal repair target")
        path = TOPIC / relative
        if path.is_symlink() or not path.is_file():
            raise ValueError("missing regular proof target")
        text = path.read_text()
        original = text
        for change in repair["changes"]:
            before, after, count = change["before"], change["after"], int(change["count"])
            if not before or not after or before == after or count < 1:
                raise ValueError("invalid reviewed replacement")
            found = text.count(before)
            if found == 0 and text.count(after) >= count:
                continue
            if found != count:
                raise ValueError("reviewed literal count changed in " + relative)
            text = text.replace(before, after)
        if text != original:
            planned.append((path, text))
    if not planned:
        save_latest_revision("literal-repair", head, when)
        continue
    for path, content in planned:
        write_checked(path, content)
        paths.append(str(path.relative_to(ROOT)))
    handoff = TOPIC / "HANDOFF.md"
    log = TOPIC / "log.md"
    write_checked(log, log.read_text() + "\n" + when + "｜" + session
                  + "｜文献校正。" + repair["summary"] + "\n")
    update_handoff(handoff, head)
    if len(handoff.read_bytes()) >= 10000:
        raise RuntimeError("HANDOFF exceeds 10 KB")
    git("add", "--sparse", "--", *paths, str(log.relative_to(ROOT)),
        str(handoff.relative_to(ROOT)))
    git("commit", "-m", repair["message"])
    publish_with_rebase("literal-repair", handoff)

# Update the current research entry without accumulating superseded open items.
frontier = request.get("frontier")
if frontier:
    import hashlib
    head, when = pull()
    handoff = TOPIC / "HANDOFF.md"
    old = handoff.read_text()
    start = "## 当前直接入口\n"
    end = "## 新增数学结论\n"
    if old.count(start) != 1 or old.count(end) != 1:
        raise ValueError("unexpected handoff headings")
    before, remainder = old.split(start)
    body, after = remainder.split(end)
    raw = body.strip().encode()
    digest = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    if digest != frontier["previous_blob"]:
        raise ValueError("research overview changed; retain the other researcher's text")
    fresh = before + start + "\n" + frontier["overview"].strip() + "\n\n"
    if len(fresh.encode()) > 8250 or revision_line.search(frontier["overview"]):
        raise ValueError("invalid research overview")
    problems = TOPIC / "open.md"
    opened = problems.read_text()
    previous = frontier["previous_problem"].strip()
    replacement = frontier["problem"].strip()
    if opened.count(previous) != 1 or not replacement.startswith("## "):
        raise ValueError("current open item changed")
    revised = opened.replace(previous, replacement, 1)
    if len(revised.encode()) >= 30000:
        raise ValueError("open page too long")
    write_checked(handoff, fresh + end + after)
    write_checked(problems, revised)
    log = TOPIC / "log.md"
    write_checked(log, log.read_text() + "\n" + when + "｜" + session
                  + "｜更新当前直接入口及待证条件。" + frontier["summary"] + "\n")
    update_handoff(handoff, head)
    staged = [str(p.relative_to(ROOT)) for p in (handoff, problems, log)]
    git("add", "--sparse", "--", *staged)
    git("commit", "-m", "Update the current exact criterion and open arithmetic test")
    publish_with_rebase("current-criterion", handoff)


# Run the independent finite-field check only inside this Actions job.
if request.get("check_lang_identity") is True:
    head, when = pull()
    check_path = TOPIC / "scripts/check_lang_identity.py"
    tracked = git("cat-file", "-t", "HEAD:" + str(check_path.relative_to(ROOT))).stdout.strip()
    if tracked != "blob" or check_path.is_symlink():
        raise ValueError("expected the tracked Lang identity check")
    checked = subprocess.run(["python3", str(check_path)], cwd=ROOT, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             timeout=600)
    print("LANG_VERIFICATION_BEGIN", flush=True)
    print(checked.stdout, flush=True)
    print("LANG_VERIFICATION_END", flush=True)
    checked.check_returncode()
    save_latest_revision("lang-identity-check", head, when)

# Check the complete Jacobi symbols only inside this Actions job.
if request.get("check_marked_theta_jet_overlap") is True:
    import hashlib
    head, when = pull()
    check_path = TOPIC / "scripts/check_marked_theta_jet_overlap.py"
    for dependency in (check_path, check_path.with_name("check_original_fixed_prime_euler_budgets.py")):
        tracked = git("cat-file", "-t", "HEAD:" + str(dependency.relative_to(ROOT))).stdout.strip()
        if tracked != "blob" or dependency.is_symlink():
            raise ValueError("expected tracked theta coefficient checks")
    checked = subprocess.run(["python3", str(check_path)], cwd=ROOT,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             timeout=600)
    print("MARKED_THETA_VERIFICATION_BEGIN", flush=True)
    print(checked.stdout.decode(), flush=True)
    print("MARKED_THETA_VERIFICATION_SHA256", hashlib.sha256(checked.stdout).hexdigest(), flush=True)
    print("MARKED_THETA_VERIFICATION_END", flush=True)
    checked.check_returncode()
    save_latest_revision("marked-theta-jet-overlap", head, when)

if request.get("check_jacobi_lang") is True:
    head, when = pull()
    check_path = TOPIC / "scripts/check_jacobi_lang.py"
    tracked = git("cat-file", "-t", "HEAD:" + str(check_path.relative_to(ROOT))).stdout.strip()
    if tracked != "blob" or check_path.is_symlink():
        raise ValueError("expected the tracked Jacobi and Lang check")
    checked = subprocess.run(["python3", str(check_path)], cwd=ROOT, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             timeout=600)
    print("JACOBI_LANG_VERIFICATION_BEGIN", flush=True)
    print(checked.stdout, flush=True)
    print("JACOBI_LANG_VERIFICATION_END", flush=True)
    checked.check_returncode()
    save_latest_revision("jacobi-lang-check", head, when)

# Read the fixed twist source data only in this Actions job.
if request.get("read_fixed_twist_data") is True:
    head, when = pull()
    check_path = TOPIC / "scripts/read_fixed_twist_data.py"
    tracked = git("cat-file", "-t", "HEAD:" + str(check_path.relative_to(ROOT))).stdout.strip()
    if tracked != "blob" or check_path.is_symlink():
        raise ValueError("expected the tracked fixed-twist source reader")
    checked = subprocess.run(["python3", str(check_path)], cwd=ROOT, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             timeout=900)
    print("FIXED_TWIST_SOURCE_BEGIN", flush=True)
    print(checked.stdout, flush=True)
    print("FIXED_TWIST_SOURCE_END", flush=True)
    checked.check_returncode()
    save_latest_revision("fixed-twist-source-read", head, when)


# Locate prior proofs of the fixed half-integral theta identities.
if request.get("locate_half_integral_theta") is True:
    head, when = pull()
    print("HALF_THETA_START", flush=True)
    pattern = re.compile(
        r"rankin.{0,5}cohen|unary theta|theta cycle|theta-cycle|coval?riant derivative"
        r"|half.integral weight|normalized derivatives?|corrected derivative"
        r"|cohen bracket|bol.s identity|一元.{0,5}theta|半整数权", re.I
    )
    count = 0
    for filename in sorted((TOPIC / "notes").glob("*.md")):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md", filename.name):
            continue
        if filename.is_symlink() or not filename.is_file():
            continue
        matches = []
        for number, line in enumerate(filename.read_text().splitlines(), 1):
            found = pattern.search(line)
            if found:
                matches.append((number, line[max(0,found.start()-95):found.end()+150]))
        if not matches:
            continue
        print("HALF_THETA_NOTE", filename.name, len(matches))
        for number, content in matches[:2]:
            print("HALF_THETA_LINE", number, content)
        count += len(matches)
    print("HALF_THETA_END", count, flush=True)
    save_latest_revision("half-theta-reading", head, when)

if request.get("locate_inert_weight_one") is True:
    head, when = pull()
    print("INERT_WT1_START", flush=True)
    pattern = re.compile(
        r"weight[- ]one.{0,45}(inert|tangent|derivative|deform|stabili|Hida|slope)"
        r"|(?:inert|derivative|Hida|deform).{0,45}weight[- ]one|overconvergent generalized"
        r"|Bella[iï]che.{0,20}Dimitrov|Darmon.{0,12}Lauder|Darmon.{0,14}Rotger"
        r"|anti.{0,14}(?:theta|weight.one).{0,32}derivative|anti.{0,14}logarithm.{0,30}theta"
        r"|权一.{0,30}(?:变形|导数|非普通|切向|超收敛)|(?:变形|导数|超收敛).{0,30}权一", re.I
    )
    count = 0
    for filename in sorted((TOPIC / "notes").glob("*.md")):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md", filename.name):
            continue
        if filename.is_symlink() or not filename.is_file():
            continue
        matches = []
        for number, line in enumerate(filename.read_text().splitlines(), 1):
            found = pattern.search(line)
            if found:
                matches.append((number, line[max(0,found.start()-95):found.end()+150]))
        if not matches:
            continue
        print("INERT_WT1_NOTE", filename.name, len(matches))
        for number, content in matches[:2]:
            print("INERT_WT1_LINE", number, content)
        count += len(matches)
    print("INERT_WT1_END", count, flush=True)
    save_latest_revision("inert-weight-one-reading", head, when)

if request.get("locate_precision_bound") is True:
    head, when = pull()
    print("PRECISION_TEST_START", flush=True)
    pattern = re.compile(
        r"linear.{0,22}precision|precision.{0,23}linear|quadratic.{0,25}(?:index|window|precision)"
        r"|(?:precision|depth|higher).{0,25}(?:index bound|sturm bound|fourier window)"
        r"|(?:sturm bound|index bound|fourier window).{0,35}(?:digit|precision|depth)"
        r"|all[- ]depth.{0,35}(?:hankel|supersingular pairing|divided harmonic|finite window)"
        r"|(?:索引|下标|线性|二次).{0,10}(?:精度|任意深度|傅里叶界)|(?:精度|任意深度).{0,10}(?:下标|索引|线性|窗口)", re.I
    )
    count = 0
    for filename in sorted((TOPIC / "notes").glob("*.md")):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md", filename.name):
            continue
        if filename.is_symlink() or not filename.is_file():
            continue
        matches = []
        for number, line in enumerate(filename.read_text().splitlines(), 1):
            found = pattern.search(line)
            if found:
                matches.append((number, line[max(0,found.start()-95):found.end()+150]))
        if not matches:
            continue
        print("PRECISION_TEST_NOTE", filename.name, len(matches))
        for number, content in matches[:2]:
            print("PRECISION_TEST_LINE", number, content)
        count += len(matches)
    print("PRECISION_TEST_END", count, flush=True)
    save_latest_revision("precision-bound-reading", head, when)

if request.get("locate_repeated_derivatives") is True:
    head, when = pull()
    print("REPEATED_TEST_START", flush=True)
    pattern = re.compile(
        r"(?:repeated|higher.order|successive|iterated|second|third|binomial).{0,36}(?:kolyvagin|inert derivative|heegner derivative|auxiliary derivative)"
        r"|(?:kolyvagin|heegner|auxiliary).{0,36}(?:repeated|higher.order|iterated|binomial derivative|same prime)"
        r"|repeated (?:auxiliary|prime|support|derivative)|one.prime.{0,16}derivative tower"
        r"|(?:复用|重复|同一|同一个|单个).{0,7}(?:辅助素|辅助位|辅素|辅助导数|高阶导数|科利瓦金)"
        r"|(?:高阶|反复).{0,6}(?:Kolyvagin|Heegner|科利瓦金|辅助素|辅助导数|角矩)"
        r"|(?:primitive|marked|angular|composite).{0,26}(?:composite (?:conductor|shell|product)|simultaneous conic)"
        r"|(?:conic|primitive).{0,29}(?:many|several|multiple) inert (?:primes|factors)", re.I
    )
    count = 0
    for filename in sorted((TOPIC / "notes").glob("*.md")):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md", filename.name):
            continue
        if filename.is_symlink() or not filename.is_file():
            continue
        matches = []
        for number, line in enumerate(filename.read_text().splitlines(), 1):
            found = pattern.search(line)
            if found:
                matches.append((number, line[max(0,found.start()-95):found.end()+150]))
        if not matches:
            continue
        print("REPEATED_TEST_NOTE", filename.name, len(matches))
        for number, content in matches[:2]:
            print("REPEATED_TEST_LINE", number, content)
        count += len(matches)
    print("REPEATED_TEST_END", count, flush=True)
    save_latest_revision("repeated-derivative-reading", head, when)

for item in request.get("entries", []):
    number = int(item["number"])
    head, when = pull()
    source = item["source"]
    if not source.startswith("notes/") or ".." in pathlib.PurePosixPath(source).parts:
        raise ValueError("source must be a topic note")
    src = TOPIC / source
    dst = TOPIC / item["result"]
    if dst.parent != TOPIC / "results" or not dst.name.startswith("R" + str(number) + "-"):
        raise ValueError("invalid result destination")
    # An optional manuscript travels in the same request as its index entry.
    # Only new dated Markdown notes can be supplied. A replay must agree exactly.
    manuscript = item.get("source_text")
    if manuscript is not None:
        if (not isinstance(manuscript, str)
                or not re.fullmatch(r"notes/\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md", source)
                or not manuscript.startswith("# " + item["title"] + "\n")
                or src.is_symlink() or src.resolve().parent != (TOPIC / "notes").resolve()
                or src.parent.is_symlink()):
            raise ValueError("invalid inline proof manuscript")
        if src.exists():
            if src.read_text() != manuscript:
                raise RuntimeError("existing source differs; do not overwrite " + source)
        else:
            if dst.exists():
                raise RuntimeError("missing source of existing result " + str(number))
            write_checked(src, manuscript)
    body = adjust_links(src.read_text(), source)
    content = ("# R" + str(number) + " — " + item["title"] + "\n\n"
               "**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**\n\n"
               "完整原稿见 [来源笔记](../" + source + ")。以下保留全部证明正文。\n\n"
               + body)
    if dst.exists():
        if dst.read_text() != content:
            raise RuntimeError("existing result differs; do not overwrite R" + str(number))
        print("ALREADY_REGISTERED", number, flush=True)
        save_latest_revision("R" + str(number), head, when)
        continue
    staged = []
    if manuscript is not None:
        staged.append(str(src.relative_to(ROOT)))
    write_checked(dst, content)
    staged.append(str(dst.relative_to(ROOT)))
    index = TOPIC / "results.md"
    index_text = current_page(index, number, when, staged)
    marker = re.search(r"^## 新增结论[^\n]*\n", index_text, re.M)
    if not marker:
        raise RuntimeError("results index heading missing")
    row = ("\n- **R" + str(number) + "（" + item["title"] + "）**。"
           + item["summary"] + "[完整证明](" + item["result"] + ")。\n")
    write_checked(index, index_text[:marker.end()] + row + index_text[marker.end():])
    log = TOPIC / "log.md"
    line = ("\n" + when + "｜" + session + "｜R" + str(number) + "。"
            + item["summary"] + "\n")
    write_checked(log, current_page(log, number, when, staged) + line)
    handoff = TOPIC / "HANDOFF.md"
    add = ("\n### R" + str(number) + "：" + item["title"] + "\n\n"
           + item["summary"] + "[完整证明](" + item["result"] + ")。\n")
    focus = item.get("research_focus")
    if focus:
        # Keep the single reviewed line and recent registrations intact.
        # The optional revision is limited to the existing research overview.
        overview = handoff.read_text()
        start = "## 当前直接入口\n"
        end = "## 新增数学结论\n"
        if overview.count(start) != 1 or overview.count(end) != 1:
            raise ValueError("unexpected handoff headings")
        before, body = overview.split(start)
        body, after = body.split(end)
        import hashlib
        raw = body.strip().encode()
        digest = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if focus["previous_blob"] != digest:
            raise ValueError("handoff overview changed; retain the other researcher's text")
        fresh = before + start + "\n" + focus["overview"].strip() + "\n\n"
        if len(fresh.encode()) > 8250 or revision_line.search(focus["overview"]):
            raise ValueError("invalid handoff overview")
        write_checked(handoff, fresh + end + after)
        problems = TOPIC / "open.md"
        old = problems.read_text()
        first = old.find("\n## ", old.index("\n## ") + 1)
        if first < 0 or not focus["problem"].startswith("## "):
            raise ValueError("unexpected open page")
        revised = old[:first] + "\n" + focus["problem"].strip() + "\n" + old[first:]
        if len(revised.encode()) >= 30000:
            raise ValueError("open page too long")
        write_checked(problems, revised)
        staged.append(str(problems.relative_to(ROOT)))
    update_handoff(handoff, head, add)
    if len(handoff.read_bytes()) >= 10000:
        raise RuntimeError("HANDOFF exceeds 10 KB")
    staged += [str(p.relative_to(ROOT)) for p in (index, log, handoff)]
    git("add", "--sparse", "--", *staged)
    git("commit", "-m", "Register R" + str(number) + ": " + item["title"])
    publish_with_rebase(number, handoff)


# Inspect the public result volumes in the same partial clone as the update.
# Only numbered, tracked mathematical results are eligible for a reading.
for filename in ("HANDOFF.md", "results.md", "log.md", "open.md"):
    print("TOPIC_BYTES", filename, (TOPIC / filename).stat().st_size, flush=True)
reading = request.get("read_results", [])
if isinstance(reading, list) and 0 < len(reading) <= 6:
    for index in reading:
        if type(index) is not int or not 1 <= index <= 99999:
            continue
        for volume in sorted((TOPIC / "results").glob("R" + str(index) + "-*.md")):
            if not re.fullmatch(r"R\d+-[a-z0-9-]+\.md", volume.name):
                continue
            if volume.is_symlink() or volume.resolve().parent != TOPIC / "results":
                continue
            path = str(volume.relative_to(ROOT))
            if git("cat-file", "-t", "HEAD:" + path, check=False).stdout.strip() != "blob":
                continue
            body = git("show", "HEAD:" + path).stdout
            print("READ_VOLUME", volume.name, flush=True)
            for line in body.splitlines():
                print("RESULT_TEXT", line)
            print("END_VOLUME", volume.name, flush=True)


# Read specifically requested tracked source notes in the same git checkout.
note_reading = request.get("read_note_paths", [])
if isinstance(note_reading, list) and 0 < len(note_reading) <= 6:
    for relative in note_reading:
        if not isinstance(relative, str) or not re.fullmatch(
                r"notes/\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md", relative):
            raise ValueError("invalid source-note read path")
        volume = TOPIC / relative
        if volume.is_symlink() or volume.resolve().parent != (TOPIC / "notes").resolve():
            raise ValueError("invalid source-note read target")
        path = str(volume.relative_to(ROOT))
        if git("cat-file", "-t", "HEAD:" + path, check=False).stdout.strip() != "blob":
            raise ValueError("source note is not tracked")
        body = git("show", "HEAD:" + path).stdout
        print("READ_SOURCE", relative, flush=True)
        for line in body.splitlines():
            print("SOURCE_TEXT", line)
        print("END_SOURCE", relative, flush=True)
