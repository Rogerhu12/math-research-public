"""Verify exact restoration, idempotence, mutation refusal and publication staging.

This job reads immutable Git JSON bodies in an isolated repository. It imports
no shell model, performs no material integrations and solves no equilibrium.
"""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import subprocess
import tempfile

BASE = Path(__file__).resolve().parents[1]
NAME = "restore_unstationary_H040_return105_scalar_reports_4f20805d"
OUT = "verified_unstationary_H040_scalar_restoration.json"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def signed(ref):
    data = (BASE / ref[0]).read_bytes()
    check(sha(data) == ref[1], "Different signed verification input " + ref[0])
    return data


def command(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, stderr=subprocess.PIPE)


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def save(path, value):
    write(path, (json.dumps(value, separators=(",", ":"), allow_nan=False) + "\n").encode())


def main(a):
    check(sha(a.plan.read_bytes()) == a.plan_sha256, "Different verification plan")
    plan = json.loads(a.plan.read_bytes())
    check(plan["schema"] == "q151-unstationary-scalar-isolated-verification-v1",
          "Different verification scope")
    entry = signed(plan["entry"])
    check((BASE / plan["entry"][0]).resolve() == Path(__file__).resolve(),
          "Different verification entry")
    restore_source = signed(plan["restorer"])
    manifest_source = signed(plan["manifest_restore"])
    workflow_ref = plan["workflow"]
    check(workflow_ref[0] == "../../../.github/workflows/mechanics-q151-extension-4f20805d.yml",
          "Different workflow source path")
    # The recorded checkout is sparse; read the executing commit's exact blob.
    workflow = command(BASE, "show", "HEAD:.github/workflows/mechanics-q151-extension-4f20805d.yml")
    check(sha(workflow) == workflow_ref[1], "Different signed workflow source")
    for name, body in (("verifier", entry), ("restorer", restore_source),
                       ("manifest", manifest_source)):
        compile(body, name, "exec")
    original = manifest_source.decode()
    before = ("    task = Path(__file__).resolve().parents[1]\n"
              "    restored_catalogs = restore_catalog_locations(task)\n")
    after = ("    task = Path(__file__).resolve().parents[1]\n"
             "    from restore_unstationary_H040_return105_scalar_reports_4f20805d import restore as restore_unstationary_scalars\n"
             "    restore_unstationary_scalars(task)\n"
             "    restored_catalogs = restore_catalog_locations(task)\n")
    check(original.count(after) == 1 and
          sha(original.replace(after, before).encode()) == plan["original_manifest_sha256"],
          "Different original manifest restoration body")
    # This signed workflow stages the current receipt and SOURCE_MANIFEST only;
    # old material_fields are outside both of those publication pathspecs.
    w = workflow.decode()
    for expected in ('git add -- "$receipts"', 'git add -- "$manifest"',
                     'git restore --source="$payload" --staged --worktree -- "$receipts"'):
        check(expected in w, "Different publication staging")
    restore = importlib.import_module(NAME)
    value = restore.catalog(BASE)
    rows = value["records"]
    check(sha((BASE / restore.CATALOG).read_bytes()) == plan["catalog"][1] and
          plan["catalog"][0] == restore.CATALOG, "Different catalog binding")
    pure = value["covered_by"]
    body = (BASE / pure["path"]).read_bytes()
    check(restore.identity(body) == (pure["bytes"], pure["sha256"], pure["git_blob"]),
          "Different retained pure readback")
    actual = json.loads(body)
    check(actual["source_read_complete"] is True and actual["accepted_prefix_matches"] is True and
          actual["physical_archive"] == value["physical_archive"] and
          len(actual["accepted_steps"]) == pure["accepted_steps"] and
          {actual["original_x"], actual["current"]["x"]} == restore.EXCLUDED,
          "Different superseding measured readback")
    root = Path(command(BASE, "rev-parse", "--show-toplevel").decode().strip()).resolve()
    restore.ensure_source(root)
    paths = [restore.TASK_PATH + "/" + r["path"] for r in rows]
    tree = command(root, "ls-tree", "-z", restore.SOURCE, "--", *paths).split(b"\0")
    entries = {}
    for item in tree:
        if item:
            fields, name = item.split(b"\t", 1)
            mode, kind, oid = fields.decode().split(" ")
            check(mode == "100644" and kind == "blob", "Different immutable original mode")
            entries[name.decode()] = oid
    check(entries == {p: r["git_blob"] for p, r in zip(paths, rows)},
          "Different immutable source path bindings")
    originals = {}
    for row in rows:
        body = command(root, "cat-file", "blob", row["git_blob"])
        restore.verify_original(body, row)
        originals[row["path"]] = body
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    result = dict(schema="q151-unstationary-scalar-isolated-verification-v1",
                  source_commit=restore.SOURCE, entry=plan["entry"], restorer=plan["restorer"],
                  catalog=plan["catalog"], immutable_originals=len(rows),
                  original_bytes=sum(len(v) for v in originals.values()),
                  primary_residual_range=[min(r["primary_projected_inf"] for r in rows),
                                          max(r["primary_projected_inf"] for r in rows)],
                  excluded_points=sorted(restore.EXCLUDED),
                  original_manifest_body_preserved=True,
                  new_material_integrations=0, new_equilibria=0)
    with tempfile.TemporaryDirectory(prefix="q151-scalar-restoration-", dir=a.grid_dir) as folder:
        isolated = Path(folder).resolve()
        command(isolated, "init", "-q")
        objects = Path(command(root, "rev-parse", "--git-path", "objects").decode().strip())
        if not objects.is_absolute():
            objects = root / objects
        # Only read access to the actual immutable source objects is shared.
        write(isolated / ".git/objects/info/alternates", (str(objects.resolve()) + "\n").encode())
        task = isolated / restore.TASK_PATH
        write(task / restore.CATALOG, (BASE / restore.CATALOG).read_bytes())
        for row in rows:
            write(task / row["path"], restore.location(row))
        command(isolated, "add", "--", restore.TASK_PATH)
        commit_args = ("-c", "user.name=q151 isolated recovery verification",
                       "-c", "user.email=q151-verification@users.noreply.github.com",
                       "-c", "commit.gpgsign=false", "commit", "-q")
        command(isolated, *commit_args, "-m", "Isolated exact location fixtures")
        location_commit = command(isolated, "rev-parse", "HEAD").decode().strip()
        index = command(isolated, "ls-files", "--stage", "-z")
        first = restore.restore(task)
        check(first["restored"] == len(rows) and first["already_original"] == 0,
              "Different initial restoration")
        check(command(isolated, "ls-files", "--stage", "-z") == index,
              "Restoration changed the isolated index")
        for row in rows:
            check((task / row["path"]).read_bytes() == originals[row["path"]],
                  "Restored body is not byte-exact")
        stamps = {r["path"]: ((task/r["path"]).stat().st_ino,
                             (task/r["path"]).stat().st_mtime_ns) for r in rows}
        second = restore.restore(task)
        check(second["restored"] == 0 and second["already_original"] == len(rows) and
              stamps == {r["path"]: ((task/r["path"]).stat().st_ino,
                                    (task/r["path"]).stat().st_mtime_ns) for r in rows},
              "Restoration is not idempotent")
        check(command(isolated, "ls-files", "--stage", "-z") == index,
              "Idempotent restoration changed the index")
        row = rows[-1]
        damaged = task / row["path"]
        rejected = []
        for label, body in (("changed_location", restore.location(row) + b" "),
                            ("changed_original", originals[row["path"]] + b"\n")):
            damaged.write_bytes(body)
            snapshot = {r["path"]: sha((task/r["path"]).read_bytes()) for r in rows}
            try:
                restore.restore(task)
            except ValueError as exc:
                check(str(exc) == "Unexpected changed scalar recovery target",
                      "Unexpected mutation refusal")
            else:
                raise ValueError("Modified scalar recovery target was accepted")
            check(snapshot == {r["path"]: sha((task/r["path"]).read_bytes()) for r in rows} and
                  command(isolated, "ls-files", "--stage", "-z") == index,
                  "Mutation refusal changed another target or staged content")
            rejected.append(label)
            damaged.write_bytes(originals[row["path"]])
        # Exercise the exact narrow git-add behavior used by the signed workflow.
        # This file is an isolated operational fixture, never a physical receipt.
        receipt = isolated / "isolated-publication-fixture/verification.json"
        save(receipt, dict(scope="isolated publication index check", numerical_work=0))
        command(isolated, "add", "--", str(receipt.parent.relative_to(isolated)))
        staged = command(isolated, "diff", "--cached", "--name-only", "-z").split(b"\0")
        check([x.decode() for x in staged if x] == ["isolated-publication-fixture/verification.json"],
              "Historical originals entered publication staging")
        command(isolated, *commit_args, "-m", "Isolated narrow publication fixture")
        published = command(isolated, "rev-parse", "HEAD").decode().strip()
        for path, row in zip(paths, rows):
            check(command(isolated, "show", published + ":" + path) == restore.location(row),
                  "Publication committed a restored scalar original")
        # The source and destination commits differ only in the new receipt.
        # Original bodies must remain unstaged across the publication checkout.
        command(isolated, "switch", "--detach", location_commit)
        command(isolated, "switch", "--detach", published)
        for row in rows:
            check((task / row["path"]).read_bytes() == originals[row["path"]],
                  "Publication checkout changed a restored original")
        result.update(status="verified", initial_restore=first, repeated_restore=second,
                      byte_exact=True, idempotent_without_rewrite=True,
                      rejected_without_writes=rejected, index_unchanged=True,
                      narrow_publication_kept_location_bodies=True,
                      publication_checkout_preserved_unstaged_originals=True)
    save(a.out / OUT, result)
    print(json.dumps(dict(status=result["status"], originals=len(rows),
                         new_material_integrations=0, new_equilibria=0)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plan", "out", "grid-dir"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    main(parser.parse_args())
