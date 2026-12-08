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

request = json.loads((TOPIC / "notes/registration-request.json").read_text())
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
    run = os.environ.get("GITHUB_RUN_ID", "unknown")
    return ("\n实际同步：" + when + "，Actions run " + run
            + " 在部分克隆中实际执行 git pull --rebase origin main；"
            + "本次已读 origin/main **" + head + "**；相对前次已读提交，"
            + "根 README 与本课题 README diff 均为空。\n")

def write_checked(path, text):
    data = text.encode("utf-8")
    if len(data) >= 100000:
        raise ValueError(str(path) + " would exceed 100 KB")
    path.write_bytes(data)

def adjust_links(text, source):
    def replace(m):
        target = m.group(2)
        if (re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target)
                or target.startswith(("#", "/")) or any(c.isspace() for c in target)):
            return m.group(0)
        file, mark, anchor = target.partition("#")
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), file))
        new = posixpath.relpath(resolved, "results")
        return "[" + m.group(1) + "](" + new + (mark + anchor if mark else "") + ")"
    return re.sub(r"\[([^\]\n]*)\]\(([^)\n]*)\)", replace, text)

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
        "原固定 E24/E−648 与参考 E−8、E−72 的 Heegner 比，在普通与惰素处"
        "都已接到通常主部；未闭的是同一原一阶导数在无穷素数处非零。"
        "固定 K=Q(√−7) 的 ±506 曲线族仍保留原整阈值，不能用被抵消的首位代替。"
        "高斯固定曲线 C34 的原二维类及其首反循环判据已由 R1350 明确；"
        "同一原首导数在无穷素数处非零仍须证明。\n\n"
        "本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把"
        "指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。"
        "R1315 的八件完整本地备份尚待恢复后提交，不能用摘要重造。"
        "恢复时须把最新远程索引、日志与所有实际同步回执合入原待提交稿，"
        "不可用旧备份覆盖后续登记。持久 Git 元数据为 "
        "/workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git；"
        "rank2-sha-active 工作树待窄范围稀疏重建。八件原件目录为 "
        "/workspace/scratch/6b80cebbbeaf/global-pending/R1315-publish/。"
        "完整备份为 old-checkout-recovery/active-through-r1314-with-pending-20261208.tgz，"
        "31992583 字节，SHA256 "
        "8f4bfe70819f20c29430ced6ee2d19cbae5e25a806566135928e296996375e30。"
        "原源稿、脚本和归档逐字恢复；共享索引与日志只合并新增行。\n\n"
        "## 本次继续登记\n"
    )
    write_checked(h, compact)
    staged.append(str(archive.relative_to(ROOT)))

for item in request["entries"]:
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
    line = ("\n" + when + "｜" + session + "｜R" + str(number) + "。"
            + item["summary"] + "终端中断期间由稀疏 Git 工作流登记完整源稿。\n")
    if item is request["entries"][0]:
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
    attempts = 0
    while True:
        pushed = git("push", "origin", "HEAD:main", check=False)
        print(pushed.stdout, flush=True)
        if pushed.returncode == 0:
            print("PUBLISHED", number, git("rev-parse", "HEAD").stdout.strip(), flush=True)
            break
        attempts += 1
        new_head, new_when = pull()
        staged_after = []
        rotate_handoff(number, new_head, staged_after)
        write_checked(handoff, handoff.read_text() + ledger(new_head, new_when))
        git("add", "--", str(handoff.relative_to(ROOT)), *staged_after)
        git("commit", "--amend", "--no-edit")
        if attempts >= 20:
            raise RuntimeError("Push still blocked after rebase retries; preserve runner log")
        if "non-fast-forward" not in pushed.stdout and "fetch first" not in pushed.stdout:
            time.sleep(min(5 * attempts, 30))
