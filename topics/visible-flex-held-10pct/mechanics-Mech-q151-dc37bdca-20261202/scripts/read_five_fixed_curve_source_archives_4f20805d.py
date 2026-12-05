"""Preserve 625 registered amplitude states and their stored same-field forces, without solving."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

import numpy as np

from amplitude_H060_fixed_curve_archived_source_fields_4f20805d import (
    OriginalCase, archive_download, array_digest, content, field, file_digest, require)
from amplitude_fixed_curve_registered_source_gradients_4f20805d import registered_force


def write_json(path, value):
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def pinned(base, path, sha):
    p = base / path
    require(file_digest(p) == sha, "Different registered source " + path)
    return p


def locate_rows(base, plan, routes):
    reader = next(p for p in plan["source_readers"] if p.endswith(".mjs"))
    rows = defaultdict(list)
    for curve in routes["curves"]:
        for degree in routes["controls"]["angles_deg"]:
            raw = subprocess.check_output(["node", str(base / reader), curve["body"], str(degree)], cwd=base)
            group = json.loads(raw)
            require(len(group) == 25 and [r["i"] for r in group] == list(range(25)),
                    "Incomplete fixed-amplitude route")
            for row in group:
                require(row["body"] == curve["body"] and row["degree"] == degree, "Wrong routed curve")
                row.update(h_mm=curve["h_mm"], case_size=curve["case_size"], C0_mm=curve["C0_mm"])
                row["label"] = f"{curve['case_size']}_h{round(100*curve['h_mm']):03d}-a{degree}-i{row['i']:02d}"
                rows[row["artifact_id"]].append(row)
    return rows


def original_manifest(base, spec, recovery):
    case_dir = Path("results/runs") / str(spec["run"]) / ("extension-1-" + spec["case"])
    name = (case_dir / "run.json").as_posix()
    path = base / name
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    oid = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\x00" + raw).hexdigest()
    if name in recovery:
        item = recovery[name]
        require((sha, oid, len(raw)) == (item["sha256"], item["git_blob"], item["bytes"]),
                "Wrong recovered producer manifest")
    else:
        record = subprocess.check_output(["git", "ls-files", "--stage", "--", name], cwd=base, text=True)
        require(record.startswith("100644 " + oid + " "), "Original producer manifest missing from Git")
    if "manifest_sha256" in spec:
        require(sha == spec["manifest_sha256"], "Original full-endpoint producer differs")
    manifest = json.loads(raw)
    require(isinstance(manifest.get("outputs"), dict), "Producer has no numerical output registration")
    return manifest, sha


def select_point(case, row):
    i = row["i"]
    member = (f"points/a{row['degree']}/connection.json" if i == 24
              else f"points/{row['label']}/point_result.json")
    point = json.loads(content(case, member, row["source_document_sha256"]))
    if i == 24:
        require(point["degree"] == row["degree"] and point["dual_source_stationarity"]
                and point["original_i23"]["x_sha256"] == row["preceding_csv_x_sha256"]
                and point["state_storage_producer"] == "current signed run artifact",
                "Wrong terminal point or its original i23 predecessor")
        state, contract = point["actual_corrected_state"], point["state_storage_contract"]
    else:
        require(point["index"] == i and point["degree"] == row["degree"] and point["size"] == row["case_size"]
                and point["h_mm"] == row["h_mm"] and point["source_stationarity_both"]
                and point["chain_source_qualified"] and point["label"] == row["label"],
                "Wrong positive field control or source status")
        if i > 0:
            require(point["actual_previous_parent"]["field"]["x_sha256"] == row["preceding_csv_x_sha256"],
                    "Changed previous field at " + row["label"])
        state, contract = point["field"], point["node_contract"]
    require(state["x_sha256"] == row["x_sha256"],
            "Wrong numerical field at " + member)
    x = field(case, state["member"], state["npz_sha256"], row["x_sha256"], contract, 2985)
    return point, x, dict(body=row["body"], degree=row["degree"], i=i, C_mm=row["C_mm"],
                          preceding_csv_x_sha256=row["preceding_csv_x_sha256"], x_sha256=row["x_sha256"],
                          point_member=member, point_sha256=row["source_document_sha256"], contract=contract,
                          state_member=state["member"], state_member_sha256=state["npz_sha256"])


def save_shard(out, stem, rows, xs, forces):
    if not xs:
        return None
    arrays = dict(x=np.stack(xs), field_sha256=np.array([r["x_sha256"] for r in rows]),
                  body=np.array([r["body"] for r in rows]), degree=np.array([r["degree"] for r in rows]),
                  control_index=np.array([r["i"] for r in rows]))
    for tag, values in forces.items():
        arrays[tag + "_indices"] = np.array([i for i, _ in values], dtype=np.int64)
        arrays[tag + "_gradients"] = np.stack([v for _, v in values]) if values else np.empty((0, 2985))
    binary = out / "numerical" / (stem + ".npz")
    binary.parent.mkdir(exist_ok=True)
    temp = binary.with_suffix(".pending")
    with temp.open("wb") as stream:
        np.savez_compressed(stream, **arrays)
    temp.replace(binary)
    grouped = defaultdict(list)
    for number, item in enumerate(rows):
        grouped[(item["body"], item["degree"])].append(dict(shard_row=number, **item))
    indices = []
    for (body, degree), evidence in grouped.items():
        index = binary.with_name(stem + "_" + body + "_a" + str(degree) + ".json")
        write_json(index, evidence)
        indices.append(dict(body=body, degree=degree, fields=len(evidence),
                            path=index.relative_to(out).as_posix(), bytes=index.stat().st_size,
                            sha256=file_digest(index)))
    return dict(numerical=binary.relative_to(out).as_posix(), bytes=binary.stat().st_size,
                sha256=file_digest(binary), source_indices=indices, fields=len(xs),
                stored_complete_gradients={k:len(v) for k,v in forces.items()})


def run(a):
    plan = json.loads(pinned(a.base, a.plan, a.plan_sha).read_bytes())
    require(plan["schema"] == "q151-fixed-amplitude-owned-field-preservation-v1", "Wrong preservation request")
    routes = json.loads(pinned(a.base, plan["routes"]["path"], plan["routes"]["sha256"]).read_bytes())
    for filename, sha in plan["source_readers"].items():
        pinned(a.base, filename, sha)
    rules = {tag:json.loads(pinned(a.base, *pair).read_bytes())["source_rule"]
             for tag,pair in plan["rule_records"].items()}
    inputs = {p["archive_id"]:p for p in plan["producers"]}
    rows = locate_rows(a.base, plan, routes)
    require(len(rows[None]) == 5 and len(inputs) == len(routes["archives"]) == 23
            and sum(map(len, rows.values())) == 625, "Original route coverage differs")
    registry = a.base / "results/source_receipts/archived_run_manifest_bodies_4f20805d.json"
    recovered = {v["path"]:v for v in json.loads(registry.read_bytes())["files"]} if registry.is_file() else {}
    a.out.mkdir(parents=True, exist_ok=True)
    natural = np.zeros(2985)
    xs, desc = [], []
    for r in rows[None]:
        require((r["degree"], r["i"]) == (0,0) and array_digest(natural) == r["x_sha256"],
                "Natural coefficient origin differs")
        xs.append(natural)
        desc.append(dict(body=r["body"], degree=0, i=0, C_mm=r["C_mm"], x_sha256=r["x_sha256"],
                         provenance="analytic natural A, zero coefficients", original_csv_document=r["source_document_sha256"]))
    stats = dict(schema="q151-actual-source-archive-preservation-v1", complete=False, original_routes=625,
                 new_integrations=0, new_equilibria=0, analytic=save_shard(a.out, "natural_A", desc, xs, {}),
                 archives=[], issues=[])
    report = a.out / "preservation_summary.json"
    write_json(report, stats)
    layouts = {}
    with tempfile.TemporaryDirectory(prefix="registered-fixed-amplitude-") as tmp:
        for spec in routes["archives"]:
            aid = spec["artifact"]
            owner = inputs[aid]
            require((owner["archive_bytes"],owner["archive_sha256"],owner["run_id"]) ==
                    (spec["bytes"],spec["sha256"],spec["run"]), "Different registered artifact")
            path = Path(tmp) / (str(aid) + ".zip")
            context = dict(archive=aid, run=spec["run"], case=spec["case"],
                           original_zip_sha256=spec["sha256"], expected_fields=len(rows[aid]))
            stats["archives"].append(context)
            fields, evidence, forces = [], [], {"G3":[], "G5":[]}
            try:
                archive_download(owner, path)
                manifest, manifest_sha = original_manifest(a.base, spec, recovered)
                context["original_manifest_sha256"] = manifest_sha
                with zipfile.ZipFile(path) as archive:
                    case = OriginalCase(archive, a.base, dict(run=spec["run"], case=spec["case"],
                                                             manifest_sha256=manifest_sha))
                    case.outputs = manifest["outputs"]
                    raw = content(case, "source.json", spec.get("source_contract_document_sha256"))
                    src = json.loads(raw)
                    context["source_sha256"] = hashlib.sha256(raw).hexdigest()
                    for r in rows[aid]:
                        name = r["label"]
                        try:
                            if "source_layout" in src:
                                layouts[r["body"]] = src["source_layout"]
                            point, x, meta = select_point(case, r)
                            j = len(fields)
                            fields.append(x)
                            evidence.append(meta)
                            for tag in ("G5", "G3"):
                                record = registered_force(case, r, point, src, layouts.get(r["body"]),
                                                          rules, rows[aid], tag)
                                if record is None:
                                    meta[tag] = None
                                    if tag == "G5":
                                        stats["issues"].append(dict(field=name, source=tag,
                                              reason="Complete same-field original G5 block was not located"))
                                else:
                                    gradient, meta[tag] = record
                                    forces[tag].append((j, gradient))
                        except (ValueError, KeyError, OSError, RuntimeError, AssertionError) as exc:
                            stats["issues"].append(dict(field=name, type=type(exc).__name__, reason=str(exc)[:220]))
            except (ValueError, KeyError, OSError, RuntimeError, AssertionError) as exc:
                stats["issues"].append(dict(archive=aid, type=type(exc).__name__, reason=str(exc)[:220]))
            finally:
                path.unlink(missing_ok=True)
                context["shard"] = save_shard(a.out, "original_" + str(aid), evidence, fields, forces)
                write_json(report, stats)
    stats["actual_fields"] = 5 + sum(v["shard"]["fields"] for v in stats["archives"] if v["shard"])
    stats["complete"] = stats["actual_fields"] == 625 and not stats["issues"]
    write_json(report, stats)
    require(stats["complete"], "Inspect preserved original arrays and the per-source findings; no missing force was estimated")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--plan", required=True)
    p.add_argument("--plan-sha", required=True)
    p.add_argument("--out", required=True, type=Path)
    run(p.parse_args())
