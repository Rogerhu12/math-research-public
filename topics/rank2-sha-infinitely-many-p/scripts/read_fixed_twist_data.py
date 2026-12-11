#!/usr/bin/env python3
"""Read the four fixed quadratic twists from Cremona's source data by git."""
from __future__ import annotations
import ast
import pathlib
import re
import subprocess
import tempfile

URL = "https://github.com/JohnCremona/ecdata.git"
WANTED = {(0, 0, 0, 0, 225), (0, 0, 0, 0, -225),
          (0, 0, 0, 0, 1800), (0, 0, 0, 0, -1800)}
CONDUCTORS = {24300, 97200, 388800}

def run(*args, cwd=None):
    proc = subprocess.run(args, cwd=cwd, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=240)
    if proc.returncode:
        raise RuntimeError("source git command failed\n" + proc.stderr)
    return proc.stdout

with tempfile.TemporaryDirectory(prefix="rank2-fixed-twists-") as directory:
    checkout = pathlib.Path(directory) / "ecdata"
    run("git", "clone", "--filter=blob:none", "--no-checkout", "--depth=1",
        URL, str(checkout))
    revision = run("git", "rev-parse", "HEAD", cwd=checkout).strip()
    print("CREMONA_SOURCE", URL, revision, flush=True)
    names = run("git", "ls-tree", "-r", "--name-only", "HEAD", "allcurves",
                cwd=checkout).splitlines()
    selected = []
    for name in names:
        match = re.fullmatch(r"allcurves/allcurves\.(\d+)-(\d+)", name)
        if match and any(int(match[1]) <= conductor <= int(match[2])
                         for conductor in CONDUCTORS):
            selected.append(name)
    if not selected:
        raise RuntimeError("no source partitions matched the fixed conductors")
    found = {}
    for name in selected:
        text = run("git", "show", "HEAD:" + name, cwd=checkout)
        for line in text.splitlines():
            if not line or line.startswith("#"):
                continue
            bracket = re.search(r"\[[^\]]+\]", line)
            if not bracket:
                continue
            coefficients = tuple(ast.literal_eval(bracket[0]))
            if coefficients in WANTED:
                if coefficients in found:
                    raise RuntimeError("duplicate fixed curve in source data")
                found[coefficients] = line
                print("CREMONA_FIXED_CURVE", name, line, flush=True)
    missing = WANTED - found.keys()
    if missing:
        raise RuntimeError("fixed short models absent from source data: " + repr(sorted(missing)))
    print("CREMONA_FIXED_CURVES_COMPLETE", len(found), flush=True)
