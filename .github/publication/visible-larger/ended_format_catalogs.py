"""Verify an in-place formatting catalog migration against both historical byte representations."""
import json
import os
from pathlib import Path
import subprocess
import tempfile


def verify(repo, item, head, publisher):
    spec_desc = item["verify_ended_format_catalogs"]
    spec = json.loads(publisher.source(spec_desc))
    rows = spec["rows"]
    current = {v["path"]: v for v in item["files"]}
    for old, new in [(spec["old_reader"], spec["new_reader"]), *((r["old_note"], r["new_note"]) for r in rows)]:
        staged = current[new["path"]]
        if staged["git_blob_sha"] != new["git_blob_sha"] or staged["expected_sha"] != old["git_blob_sha"]:
            raise ValueError("Historical catalog operation and ordinary replacement differ: " + new["path"])
        if publisher.file_at(repo, head, old["path"]) not in (old["git_blob_sha"], new["git_blob_sha"]):
            raise ValueError("Historical catalog path has an intervening update: " + old["path"])
    if item.get("_verified_format_catalog") == spec_desc["git_blob_sha"]:
        return
    results = []
    with tempfile.TemporaryDirectory(dir=os.environ.get("RUNNER_TEMP")) as tmp:
        root = Path(tmp)
        (root / "restore.mjs").write_bytes(publisher.source(spec["new_reader"]))
        runner = root / "read.mjs"
        runner.write_text(
            "import {readFile,writeFile} from 'node:fs/promises';\n"
            "import {historicalFormatBytes} from './restore.mjs';\n"
            "const [input, prior, earliest] = process.argv.slice(2);\n"
            "const first = await historicalFormatBytes(await readFile(input), true);\n"
            "await writeFile(prior, first);\n"
            "await writeFile(earliest, await historicalFormatBytes(first));\n", encoding="utf-8")
        env = dict(os.environ, GITHUB_TOKEN=publisher.api_token)
        for i, row in enumerate(rows):
            new = row["new_note"]
            original = row["original_pre_format_catalog"]
            incoming, first, earliest = (root / (str(i) + ext) for ext in (".json", ".previous", ".original"))
            incoming.write_bytes(publisher.source(new))
            subprocess.run(["node", str(runner), str(incoming), str(first), str(earliest)],
                           check=True, env=env, cwd=tmp)
            for output, target in ((first, row["old_note"]), (earliest, original)):
                raw = output.read_bytes()
                publisher.identity(raw, target)
                if raw != publisher.source(target):
                    raise ValueError("Recovered text differs from the independent complete catalog: " + new["name"])
            results.append({"path": new["path"], "pairs": row["verified_tree_pairs"],
                            "reconstructed_previous": row["old_note"]["git_blob_sha"],
                            "reconstructed_original": original["git_blob_sha"]})
    publisher.emit("ended_format_catalog_original_pairs_and_both_whole_catalogs",
                   current_head=head, catalog_spec=spec_desc["git_blob_sha"], records=results)
    item["_verified_format_catalog"] = spec_desc["git_blob_sha"]
