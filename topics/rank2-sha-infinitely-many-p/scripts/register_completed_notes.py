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
reviewed = request["reviewed_commit"]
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

def ledger(head, when):
    run = os.environ.get("GITHUB_RUN_ID")
    executor = "Actions run " + run if run else "原生终端"
    return ("\n实际同步：" + when + "，" + executor
            + " 在部分克隆中实际执行 git pull --rebase origin main；"
            + "本次已读 origin/main **" + head + "**；相对前次已读提交，"
            + "根 README 与本课题 README diff 均为空。\n")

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


def rotate_handoff(number, head, staged):
    h = TOPIC / "HANDOFF.md"
    if len(h.read_bytes()) < 6500:
        return
    name = "notes/2026-12-08-handoff-before-R" + str(number) + "-" + head[:12] + ".md"
    archive = TOPIC / name
    old = h.read_bytes()
    if archive.exists() and archive.read_bytes() != old:
        raise RuntimeError("handoff archive name collision")
    archive.write_bytes(old)
    compact = (
        "# 持续交接 — " + session + "\n\n"
        "**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，"
        "在无穷多个不同素数处有整个通常 Sha 主部有限。\n\n"
        "此前完整交接与每次实际拉取回执逐字保存在 [" + name.split("/")[-1]
        + "](" + name + ")；沿其归档链读取更早记录。并读 [open](open.md)、"
        "[GAPS](GAPS.md) 与 [结果索引](results.md)。\n\n"
        "固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，"
        "$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；"
        "$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。"
        "最新已证构造与尚缺的横向非零命题"
        "见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。\n\n"
        "终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。"
        "此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。\n\n"
        "## 本次继续登记\n"
    )
    write_checked(h, compact)
    staged.append(str(archive.relative_to(ROOT)))

def publish_with_rebase(label, handoff):
    attempts = 0
    while True:
        pushed = git("push", "origin", "HEAD:main", check=False)
        print(pushed.stdout, flush=True)
        if pushed.returncode == 0:
            print("PUBLISHED", label, git("rev-parse", "HEAD").stdout.strip(), flush=True)
            break
        attempts += 1
        new_head, new_when = pull()
        staged_after = []
        rotate_handoff(label, new_head, staged_after)
        write_checked(handoff, handoff.read_text() + ledger(new_head, new_when))
        git("add", "--", str(handoff.relative_to(ROOT)), *staged_after)
        git("commit", "-m", "Record synchronization after rebase for " + str(label))
        if "non-fast-forward" not in pushed.stdout and "fetch first" not in pushed.stdout:
            time.sleep(min(5 * attempts, 30))


def persist_pull_receipt(label, head, when):
    handoff = TOPIC / "HANDOFF.md"
    staged = []
    rotate_handoff(label, head, staged)
    write_checked(handoff, handoff.read_text() + ledger(head, when))
    if len(handoff.read_bytes()) >= 10000:
        raise RuntimeError("HANDOFF exceeds 10 KB")
    git("add", "--", *staged, str(handoff.relative_to(ROOT)))
    git("commit", "-m", "Record synchronization for " + str(label))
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
        persist_pull_receipt("link-repair", head, when)
        return
    if "expected_repairs" in request and total != request["expected_repairs"]:
        print(ledger(head, when), flush=True)
        raise RuntimeError("repair count differs from the request; no files written")
    staged = []
    handoff = TOPIC / "HANDOFF.md"
    rotate_handoff("link-repair", head, staged)
    for path, content in changed:
        write_checked(path, content)
        staged.append(str(path.relative_to(ROOT)))
    write_checked(handoff, handoff.read_text() + ledger(head, when))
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
    persist_pull_receipt("hourly-sync", head, when)
    raise SystemExit(0)

for supplement in request.get("supplements", []):
    number = int(supplement["number"])
    head, when = pull()
    source = supplement["source"]
    if not source.startswith("notes/") or ".." in pathlib.PurePosixPath(source).parts:
        raise ValueError("supplement source must be a topic note")
    src = TOPIC / source
    actual = git("hash-object", str(src.relative_to(ROOT))).stdout.strip()
    if actual != supplement["source_blob"]:
        raise RuntimeError("supplement source changed: " + source)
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
        persist_pull_receipt("R" + str(number) + "-supplement", head, when)
        continue
    if len((original + body).encode("utf-8")) >= 100000:
        raise RuntimeError("supplement requires a separate result volume")
    staged = []
    handoff = TOPIC / "HANDOFF.md"
    rotate_handoff(str(number) + "-supplement", head, staged)
    write_checked(dst, original + body)
    log = TOPIC / "log.md"
    summary = supplement["summary"]
    write_checked(log, log.read_text() + "\n" + when + "｜" + session
                  + "｜R" + str(number) + "补证：" + supplement["title"] + "。"
                  + summary + "完整源稿已逐字收录正式证明。\n")
    write_checked(handoff, handoff.read_text()
                  + "\n### R" + str(number) + "补证：" + supplement["title"] + "\n\n"
                  + summary + "[完整证明](" + supplement["result"] + ")。\n"
                  + ledger(head, when))
    if len(handoff.read_bytes()) >= 10000:
        raise RuntimeError("HANDOFF exceeds 10 KB")
    staged += [str(p.relative_to(ROOT)) for p in (dst, log, handoff)]
    git("add", "--", *staged)
    git("commit", "-m", "Complete R" + str(number) + ": " + supplement["title"])
    publish_with_rebase("R" + str(number) + "-supplement", handoff)


for item in request.get("entries", []):
    number = int(item["number"])
    head, when = pull()
    source = item["source"]
    if not source.startswith("notes/") or ".." in pathlib.PurePosixPath(source).parts:
        raise ValueError("source must be a topic note")
    src = TOPIC / source
    expected = item.get("source_blob")
    actual = git("hash-object", str(src.relative_to(ROOT))).stdout.strip()
    if expected and actual != expected:
        raise RuntimeError("source changed for R" + str(number) + ": " + actual)
    dst = TOPIC / item["result"]
    if dst.parent != TOPIC / "results" or not dst.name.startswith("R" + str(number) + "-"):
        raise ValueError("invalid result destination")
    body = adjust_links(src.read_text(), source)
    content = ("# R" + str(number) + " — " + item["title"] + "\n\n"
               "**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**\n\n"
               "完整原稿见 [来源笔记](../" + source + ")。以下保留全部证明正文。\n\n"
               + body)
    if dst.exists():
        if dst.read_text() != content:
            raise RuntimeError("existing result differs; do not overwrite R" + str(number))
        print("ALREADY_REGISTERED", number, flush=True)
        persist_pull_receipt("R" + str(number), head, when)
        continue
    staged = []
    rotate_handoff(number, head, staged)
    write_checked(dst, content)
    staged.append(str(dst.relative_to(ROOT)))
    index = TOPIC / "results.md"
    index_text = index.read_text()
    marker = re.search(r"^## 新增结论[^\n]*\n", index_text, re.M)
    if not marker:
        raise RuntimeError("results index heading missing")
    row = ("\n- **R" + str(number) + "（" + item["title"] + "）**。"
           + item["summary"] + "[完整证明](" + item["result"] + ")。\n")
    write_checked(index, index_text[:marker.end()] + row + index_text[marker.end():])
    log = TOPIC / "log.md"
    origin = ("由稀疏 Git 工作流登记完整源稿。" if os.environ.get("GITHUB_RUN_ID")
              else "由恢复后的原生部分克隆登记完整源稿。")
    line = ("\n" + when + "｜" + session + "｜R" + str(number) + "。"
            + item["summary"] + origin + "\n")
    if item is request["entries"][0] and os.environ.get("GITHUB_RUN_ID"):
        line += ("\n" + when + "｜" + session
                 + "｜使用 .github/workflows/rank2-sha-register-notes.yml，"
                   "以实际部分克隆与正常推送接续终端中断期间的已证结论登记。\n")
    write_checked(log, log.read_text() + line)
    handoff = TOPIC / "HANDOFF.md"
    add = ("\n### R" + str(number) + "：" + item["title"] + "\n\n"
           + item["summary"] + "[完整证明](" + item["result"] + ")。\n"
           + ledger(head, when))
    write_checked(handoff, handoff.read_text() + add)
    if len(handoff.read_bytes()) >= 10000:
        raise RuntimeError("HANDOFF exceeds 10 KB")
    staged += [str(p.relative_to(ROOT)) for p in (index, log, handoff)]
    git("add", "--", *staged)
    git("commit", "-m", "Register R" + str(number) + ": " + item["title"])
    publish_with_rebase(number, handoff)
