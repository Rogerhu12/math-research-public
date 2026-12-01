#!/usr/bin/env python3
"""Recover original Actions outputs to scratch; never store authentication.

The optional HELD10_GH_TOKEN is read only from the command environment.
Authentication is sent only to api.github.com, never to artifact storage.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import time
import urllib.error
import urllib.request
import zipfile

REPO = "Rogerhu12/math-research-public"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def api_request(path: str):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "held10-recovery"}
    token = os.environ.get("HELD10_GH_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    return urllib.request.Request("https://api.github.com/repos/" + REPO + path, headers=headers)


def metadata(path: str):
    with urllib.request.urlopen(api_request(path), timeout=45) as response:
        return json.load(response)


def recover(artifact_id: int, root: Path):
    info = metadata(f"/actions/artifacts/{artifact_id}")
    if info["expired"]:
        raise RuntimeError(f"artifact {artifact_id} expired")
    dest = root / str(artifact_id)
    dest.mkdir(parents=True, exist_ok=True)
    archive = root / (str(artifact_id) + ".zip")
    if not archive.exists():
        opener = urllib.request.build_opener(NoRedirect())
        try:
            response = opener.open(api_request(f"/actions/artifacts/{artifact_id}/zip"), timeout=45)
        except urllib.error.HTTPError as error:
            if error.code not in (301, 302, 303, 307, 308):
                raise
            # Signed storage URLs are not logged and receive no API credential.
            response = urllib.request.urlopen(error.headers["Location"], timeout=60)
        temporary = archive.with_suffix(".partial")
        with response, temporary.open("wb") as output:
            shutil.copyfileobj(response, output, 1024 * 1024)
        temporary.replace(archive)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    files = []
    with zipfile.ZipFile(archive) as z:
        for item in z.infolist():
            target = (dest / item.filename).resolve()
            if not target.is_relative_to(dest.resolve()):
                raise ValueError("unsafe archive path")
            if item.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists() or target.stat().st_size != item.file_size:
                with z.open(item) as source, target.open("wb") as out:
                    shutil.copyfileobj(source, out)
            files.append({"name": item.filename, "bytes": item.file_size})
    result = {"id": artifact_id, "name": info["name"], "run": info.get("workflow_run"),
              "archive_bytes": archive.stat().st_size, "zip_sha256": digest, "files": files}
    (root / (str(artifact_id) + "-manifest.json")).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("artifacts", type=int, nargs="+")
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for artifact_id in args.artifacts:
        for attempt in range(6):
            try:
                recover(artifact_id, args.out)
                break
            except (urllib.error.URLError, TimeoutError) as error:
                if attempt == 5:
                    raise
                # Exception URLs may be signed. Log only the exception class.
                print(json.dumps({"artifact": artifact_id, "retry": attempt + 1,
                                  "error_type": type(error).__name__}), flush=True)
                time.sleep(min(2 ** attempt, 30))


if __name__ == "__main__":
    main()
