"""Prepare the exact saved inputs for the three measured batch588 continuations.

The original preservation modules own every ZIP and consumer-path check.
Only the token-enabled source stage downloads; installation requires those
same local bytes after the ordinary Git-text restoration.
"""
from datetime import datetime, timezone
from hashlib import file_digest
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
from types import FunctionType

REGISTRY = ["parameters/retained_inputs_for_the_three_measured_588_continuations_4f20805d.json",
            "720b3330d2efdc5d9f1158c4a218a26c69fc7f50be6c4d38a3e819b53e1e74d2"]
SCHEMA = "q151-retained-inputs-for-measured-588-continuations-v1"


def module(ref, local, check):
    path, _ = local(ref)
    spec = importlib.util.spec_from_file_location("_q151_retained_588_" + path.stem, path)
    check(spec is not None and spec.loader is not None, "Cannot load registered input helper")
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def digest_file(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def run(stage, cache_arg, base, selector, local, geometry_capture, save, digest, check, storage):
    check(stage in ("prepare", "install") and Path(os.environ["TASK"]).resolve() == base,
          "Different retained-input stage or task")
    config = json.loads(local(REGISTRY)[1])
    check(config["schema"] == SCHEMA, "Different retained-input registration")
    case = os.environ.get("CASE")
    rows = [row for row in config["cases"] if row["case"] == case]
    check(len(rows) == 1, "No unique registered continuation input")
    row = rows[0]
    name = os.environ.get("REQUEST", "extension_jobs_4f20805d.json")
    check(Path(name).name == name and name.endswith(".json"), "Different workflow request name")
    master = base / "parameters" / name
    body = master.read_bytes()
    selected = [job for job in json.loads(body)["jobs"] if job["name"] == case]
    job = json.loads(local(row["job"])[1])
    plan = json.loads(local(row["request"])[1])
    check(selected == [job] and job["script"] == Path(row["worker"][0]).name
          and plan["entry"] == row["worker"], "Different continuation job, request or worker")
    local(row["worker"])
    helper = module(row["materializer"], local, check)
    if row["kind"] == "original_return310_geometry":
        # Reuse the whole original function with only the actual case,
        # job and continuation-plan bindings changed. The physical worker,
        # geometry registry, checks, source paths and arithmetic are original.
        check(helper.PHYSICAL == row["worker"] and row["worker"][1] ==
              "ca8b2100029d1345f4fc9ffc1014f5e015082059e8d7a5aa92636cf17ddc6d20",
              "Different original return310 worker")
        original = helper.run
        scope = dict(original.__globals__, CASE=case, JOB=row["job"], REQUEST=row["request"])
        unchanged = FunctionType(original.__code__, scope, original.__name__,
                                 original.__defaults__, original.__closure__)
        unchanged.__kwdefaults__ = original.__kwdefaults__
        return unchanged(stage, cache_arg, base, selector, local,
                         geometry_capture, save, digest, check, storage)
    check(row["kind"] == "original_pressure_sources", "Unknown original-input delivery kind")
    args = job["args"]
    for key, value in (("--plan", "{task}/" + row["request"][0]),
                       ("--plan-sha256", row["request"][1]), ("--cache", "{cache}"),
                       ("--grid-dir", "{grid}"), ("--out", "{out}")):
        check(args.count(key) == 1 and args.index(key) + 1 < len(args) and
              args[args.index(key) + 1] == value, "Different continuation argument " + key)
    tmp = Path(os.environ["RUNNER_TEMP"]).resolve()
    cache, out, grid = tmp / "q151-cache", tmp / "q151-output", tmp / "q151-grid"
    part = PurePosixPath(row["work_folder"])
    check(len(part.parts) == 1 and part.name not in (".", "..") and not part.is_absolute(),
          "Different retained-input cache folder")
    work = cache / storage / part.name
    prepared_name = part.name + "_prepared.json"
    delivered_name = part.name + "_delivered.json"
    preparation = out / prepared_name
    binding = dict(registration=REGISTRY, selector=selector, case=case,
                   worker=row["worker"], request=row["request"], job=row["job"],
                   workflow_request=[str(master.relative_to(base)), digest(body)],
                   materializer=row["materializer"], work_folder=part.name)
    if stage == "prepare":
        check(Path(cache_arg).expanduser().resolve() == cache,
              "Different workflow source-cache location")
        actual = helper.prepare(work)
        archive, filename = actual["archive"], actual["filename"]
        check(PurePosixPath(filename).name == filename and
              filename == "backup_" + str(archive["archive_id"]) + ".zip",
              "Different prepared preservation ZIP name")
        packed = work / filename
        check(packed.is_file() and packed.stat().st_size == archive["archive_bytes"]
              and digest_file(packed) == archive["archive_sha256"]
              and actual["bytes"] == archive["archive_bytes"]
              and actual["sha256"] == archive["archive_sha256"],
              "Different prepared preservation ZIP bytes")
        save(preparation, dict(schema=SCHEMA, binding=binding, preparation=actual,
             storage_verified=True, original_zips_materialized=False,
             new_material_integrations=0, new_equilibria=0,
             finished_utc=datetime.now(timezone.utc).isoformat()))
        return
    raw = preparation.read_bytes()
    prepared = json.loads(raw)
    check(prepared["schema"] == SCHEMA and prepared["binding"] == binding and
          prepared["storage_verified"] is True and prepared["original_zips_materialized"] is False,
          "Different retained-input preparation")
    actual = prepared["preparation"]
    archive, filename = actual["archive"], actual["filename"]
    check(PurePosixPath(filename).name == filename and
          filename == "backup_" + str(archive["archive_id"]) + ".zip",
          "Different prepared preservation ZIP name")
    packed = work / filename
    check(packed.is_file() and packed.stat().st_size == archive["archive_bytes"]
          and digest_file(packed) == archive["archive_sha256"],
          "Missing or different local preservation ZIP; source stage must supply it")
    # The original helper also checks the prepared file before materializing.
    # Its independently signed original ZIPs are restored at their consumer paths.
    delivery = helper.install(grid, work)
    save(out / delivered_name, dict(schema=SCHEMA, binding=binding,
         preparation=[prepared_name, len(raw), digest(raw)], materialization=delivery,
         original_reader_paths_preserved=True, new_material_integrations=0, new_equilibria=0))
