#!/usr/bin/env python3
"""Read R296's already paid scalar posterior ledger, without solving a field.

All decompositions below are exact rational reorganizations of the saved
outward recurrence. They do not infer componentwise or signed residual bounds
from a stored norm. Generated reports belong only in Actions artifacts.
"""
from __future__ import annotations
import collections
import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys

S = 1 << 240
EXPECTED = {
    "field": "6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",
    "trial": "ba43bff7cbd1e045c37ac3af378145d0f8845931ec5292e6b212957b420afc43",
    "partition": "c8e780c83e9cb1a6565513068dafbac56257f446acb841e512fd2d9fd80d1409",
    "rows": "c139ec04b8f0d1b484383f17d6ba7b676f8c699b2ef249a7dcbc6fa7ed32f3ab",
    "manifest": "170d754670c131ba1b9456ee396d29ed3068dca22cce389355ebd5e1f444f4ea",
}
SOURCES = {
    "certify_signed_polynomial_trial.cjs": "30c0aac1a7d0ec263975df0a7d4bcfee64347c714475058cba959d7924609410",
    "certified_signed_polynomial.cjs": "4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88",
    "scaled_chart_body_residual.cjs": "e29a497dbe6a452eb83d29b4a643901d3fb7883751f137342e79c9a0d0570202",
}
CUT = F(7182982917234425, 4503599627370496)
FINAL_A = 1324210724354774634137068328802612966534095943132298218265849
FINAL_B = 1597079943591898939224971010187155489589745537020723972136737

def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def find(root, name, sha=None):
    candidates = list(root.rglob(name))
    if sha:
        candidates = [p for p in candidates if digest(p) == sha]
    if len(candidates) != 1:
        raise ValueError(f"Expected one exact {name}, found {len(candidates)}")
    return candidates[0]

def q(x):
    if isinstance(x, list):
        return F(int(x[0]), int(x[1]))
    return F(x)

def rational(x):
    x = F(x)
    return f"{x.numerator}/{x.denominator}"

def value(x):
    x = F(x)
    return {"exact": rational(x), "display": float(x)}

def ceil(x):
    return -((-x.numerator) // x.denominator)

def save(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")

def main(root, out):
    root, out = Path(root), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    manifest = find(root, "certificate-manifest.json", EXPECTED["manifest"])
    rows_file = find(root, "metric.json.rows.jsonl", EXPECTED["rows"])
    metric_file = find(root, "metric.json")
    partition_file = find(root, "true-partition.jsonl.gz", EXPECTED["partition"])
    trial_file = find(root, "original.trial", EXPECTED["trial"])
    field_file = find(root, "original-field.json", EXPECTED["field"])
    metric = json.loads(metric_file.read_text())
    identity = metric["identity"]
    for key in ("field", "trial", "partition"):
        if identity[key + "_sha256"] != EXPECTED[key]:
            raise ValueError("Different paid " + key)
    if identity["source_sha256"] != SOURCES:
        raise ValueError("Different actual residual validator")
    for name, sha in SOURCES.items():
        if digest(Path(__file__).with_name(name)) != sha:
            raise ValueError("Frozen source changed: " + name)
    if metric["rows_sha256"] != EXPECTED["rows"] or metric["completed_cells"] != 1182:
        raise ValueError("Different complete ledger")
    if not metric["complete_original_domain"] or not metric["whole_shoulder_metric_certificate"]:
        raise ValueError("Incomplete original domain")
    if metric["scale_bits"] != 240 or q(metric["physical_end"]) != CUT or q(metric["covered_end"]) != CUT:
        raise ValueError("Different physical end or integer scale")
    with trial_file.open("rb") as f:
        if f.readline().decode().strip() != "HELD10-SIGNED-TRIAL-v1":
            raise ValueError("Different trial format")
        head = json.loads(f.readline())
    if head["field_sha256"] != EXPECTED["field"] or F.from_float(float.fromhex(head["physical_end_hex"])) != CUT:
        raise ValueError("Different trial field or end")
    chart_end = F.from_float(float.fromhex(head["chart_end_hex"]))
    trial_manifest = json.loads(find(root, "original.trial.manifest.json").read_text())
    if trial_manifest["trial_sha256"] != EXPECTED["trial"]:
        raise ValueError("Different finite-trial manifest")
    with gzip.open(partition_file, "rt") as f:
        partition_header = json.loads(next(f))
        partition = [json.loads(line) for line in f if line.strip()]
    rows = [json.loads(line) for line in rows_file.read_text().splitlines() if line.strip()]
    if len(rows) != 1182 or len(partition) != len(rows):
        raise ValueError("Wrong row/partition count")
    A0, B0 = int(metric["initial"]["A"]), int(metric["initial"]["B"])
    A, B, last = A0, B0, F(0)
    totals = collections.defaultdict(F)
    grouped = {name: collections.defaultdict(lambda: collections.defaultdict(F))
               for name in ("kind", "chart", "original_cell")}
    details = []
    row_output = out / "ledger-rows.jsonl"
    with row_output.open("w") as stream:
        for i, (r, p) in enumerate(zip(rows, partition)):
            l, rr = q(r["left"]), q(r["right"])
            h, mid = rr-l, (rr+l)/2
            if r["cell"] != i or r["scale_bits"] != 240 or l != last or h <= 0:
                raise ValueError("Noncontiguous actual row")
            if q(p["left"]) != l or q(p["right"]) != rr or p["original_cell"] != r["original_cell"] or p["trial_subcell"] != r["subcell"]:
                raise ValueError("Row and exact partition differ")
            ee, ev = int(r["eps_e"]), int(r["eps_v"])
            if ee < 0 or ev < 0:
                raise ValueError("Negative norm bound")
            newA = A + ceil(ee*h)
            newB = B + ceil((ev+A)*h) + ceil(ee*h*h/2)
            if newA != int(r["A"]) or newB != int(r["B"]):
                raise ValueError("Saved outward recurrence does not match")
            contributions = {
                "A_from_e": ee*h/S,
                "B_from_v": ev*h/S,
                "B_from_e_transport": ee*h*(CUT-mid)/S,
            }
            contributions["B_from_both"] = contributions["B_from_v"] + contributions["B_from_e_transport"]
            # This extra quantity is an exact integral of the unrounded
            # piecewise-quadratic scalar envelope, not an angular BVP charge.
            contributions["radial_integral_B_from_v"] = ev*h*(CUT-mid)/S
            contributions["radial_integral_B_from_e"] = ee*((CUT-l)**3-(CUT-rr)**3)/(6*S)
            chart = "inactive" if l >= chart_end else "active" if rr <= chart_end else "crosses_chart_end"
            keys = {"kind": str(r["kind"]), "chart": chart, "original_cell": str(r["original_cell"])}
            for k, x in contributions.items():
                totals[k] += x
                for g, key in keys.items():
                    grouped[g][key][k] += x
            detail = {
                "cell": i, "original_cell": r["original_cell"], "subcell": r["subcell"],
                "kind": r["kind"], "chart": chart,
                "left": rational(l), "right": rational(rr),
                "eps_e": value(F(ee,S)), "eps_v": value(F(ev,S)),
                "terminal_contributions": {k: value(x) for k,x in contributions.items()},
                "branch_count": len(p["branches"]),
            }
            stream.write(json.dumps(detail, sort_keys=True) + "\n")
            details.append(detail)
            A, B, last = newA, newB, rr
    if last != CUT or A != FINAL_A or B != FINAL_B or A != int(metric["frame_error_upper"]) or B != int(metric["body_error_upper"]):
        raise ValueError("Different actual final errors")
    exactA = F(A0,S) + totals["A_from_e"]
    exactB = F(B0,S) + CUT*A0/S + totals["B_from_both"]
    roundingA, roundingB = F(A,S)-exactA, F(B,S)-exactB
    if roundingA < 0 or roundingB < 0:
        raise ValueError("Directed recurrence decomposition failed")
    categories = {}
    for name, entries in grouped.items():
        entries = sorted(entries.items(), key=lambda kv: kv[1]["B_from_both"], reverse=True)
        categories[name] = [
            {"group": key, **{k:value(x) for k,x in vals.items()},
             "fraction_of_final_B": float(vals["B_from_both"]/F(B,S))}
            for key,vals in entries
        ]
    ranked = sorted(details, key=lambda x: F(x["terminal_contributions"]["B_from_both"]["exact"]), reverse=True)
    cumulative = {str(k): float(sum((F(d["terminal_contributions"]["B_from_both"]["exact"]) for d in ranked[:k]), F(0))/F(B,S))
                  for k in (1,5,10,20,50,100)}
    answer = {
        "schema": "HELD10-PAID-BODY-LEDGER-DECOMPOSITION-v1",
        "scope": "Exact read-only reorganization of the existing complete R296 norm ledger; no original field, trial, residual, or whole-shoulder certificate was recomputed.",
        "identity": identity, "manifest_sha256": EXPECTED["manifest"],
        "metric_sha256": digest(metric_file), "rows_sha256": EXPECTED["rows"],
        "inspection_source_sha256": digest(Path(__file__)),
        "scale_bits": 240, "cells": len(rows), "physical_end": rational(CUT),
        "initial": {"A":value(F(A0,S)), "B":value(F(B0,S)), "B_from_A0":value(CUT*A0/S)},
        "final": {"A":value(F(A,S)), "B":value(F(B,S))},
        "contributions": {k:value(x) for k,x in totals.items()},
        "outward_rounding": {"A":value(roundingA), "B":value(roundingB)},
        "top_row_cumulative_fraction_of_B": cumulative,
        "groups": categories, "top_rows": ranked[:20],
        "trial": {
            "degree":head["degree"], "subcells":head["subcells"], "order":head["order"], "rays":head["rays"],
            "maximum_step":head["maximum_step"], "minimum_substeps":head["minimum_substeps"],
            "chart_end":rational(chart_end),
            "largest_discarded_sample_coefficient":trial_manifest.get("largest_discarded_sample_coefficient"),
            "discarded_sample_scope":"Finite sampled diagnostic only; not a certified continuum tail bound.",
        },
        "partition_header": partition_header,
        "first_branch_keys": sorted(partition[0]["branches"][0]),
        "component_scope": "Saved eps_v is a joint norm of P,Q,S residuals and eps_e a joint norm of a,b,c residuals. No P/Q/S component conclusion follows from this scalar ledger.",
        "degree_scope": "The saved scalar norm does not separate finite radial degree, retained angular order, exact-profile enclosure, or arithmetic remainder. These require reading existing polynomial numerators on selected cells.",
        "radial_integral_scope": "Reported radial integral of the unrounded scalar envelope is not the pi/2 angular-primitive charge in the separate terminal BVP.",
        "closed_surface_complete": False,
    }
    save(out/"ledger.json", answer)
    save(out/"selected-cells.json", {"metric_rows_sha256":EXPECTED["rows"],
          "selected_cells":[d["cell"] for d in ranked[:12]], "selection":"Largest saved contributions to terminal scalar B, without solving or revalidating."})
    print(json.dumps({
        "read_only_ledger_complete":True, "cells":len(rows),
        "initial":answer["initial"], "final":answer["final"], "contributions":answer["contributions"],
        "outward_rounding":answer["outward_rounding"],
        "by_kind":categories["kind"], "by_chart":categories["chart"],
        "top_row_cumulative_fraction_of_B":cumulative,
        "top_original_cells":categories["original_cell"][:5],
        "top_rows":[{"cell":d["cell"],"original_cell":d["original_cell"],"left":d["left"],"right":d["right"],
                     "eps_e":d["eps_e"]["display"],"eps_v":d["eps_v"]["display"],
                     "B":d["terminal_contributions"]["B_from_both"]["display"]} for d in ranked[:5]],
        "trial":answer["trial"],
        "ledger_sha256":digest(out/"ledger.json"),"selected_cells_sha256":digest(out/"selected-cells.json"),
    }, sort_keys=True))

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: inspect_paid_body_error_ledger.py PAID_ARTIFACT_DIR OUTPUT_DIR")
    main(*sys.argv[1:])
